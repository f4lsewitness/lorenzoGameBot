import re
import time
 
from ollama import Client
_client = Client(host="http://localhost:11434")
 
from qdrant_client import QdrantClient
 
import config
from text_utils import normalizar
 
 
# ─────────────────────────────────────────────────────────────
# 1. RETRIEVAL
# ─────────────────────────────────────────────────────────────
 
def embed_query(query: str) -> list[float]:
    # Se normaliza igual que en la ingesta, para que los acentos no afecten
    texto = normalizar(query)
    resp = _client.embed(model=config.EMBED_MODEL, input=f"search_query: {texto}")
    return resp["embeddings"][0]
 
 
def search_qdrant(vector: list[float], collection: str) -> list:
    """Busqueda semantica: devuelve los N hits mas similares de Qdrant."""
    client = QdrantClient(host=config.QDRANT_HOST, port=config.QDRANT_PORT)
    result = client.query_points(
        collection_name=collection,
        query=vector,
        limit=config.RETRIEVAL_LIMIT
    )
    return result.points
 
 
def hybrid_rerank(hits: list, query: str) -> list[dict]:
    """
    Reranking hibrido = score semantico (Qdrant) + bonus lexical.
 
    El bonus premia chunks que contienen los mismos terminos de la pregunta.
    El filtro por SCORE_THRESHOLD se aplica aqui, antes de cualquier salida.
    """
    terms = [w for w in re.findall(r"\w+", normalizar(query).lower()) if len(w) > 3]
 
    scored = []
    for hit in hits:
        content = hit.payload.get("content", "")
        bonus   = sum(config.LEXICAL_BONUS for t in terms if t in normalizar(content).lower())
        scored.append({
            "source":     hit.payload.get("source", "?"),
            "page":       hit.payload.get("page"),
            "name":       hit.payload.get("name"),
            "genre":      hit.payload.get("genre"),
            "mode":       hit.payload.get("mode"),
            "content":    content,
            "similarity": hit.score + bonus,
        })
 
    scored.sort(key=lambda x: x["similarity"], reverse=True)
    return [c for c in scored if c["similarity"] >= config.SCORE_THRESHOLD]
 
 
def retrieve(query: str, collection: str = config.COLLECTION_NAME) -> list[dict]:
    """
    Orquesta el proceso completo de recuperacion:
      embed -> search -> rerank -> filter
    Devuelve los chunks relevantes listos para el generador.
    """
    t0     = time.perf_counter()
    vector = embed_query(query)
    hits   = search_qdrant(vector, collection)
    chunks = hybrid_rerank(hits, query)
    print(f"[RETRIEVAL] {len(chunks)} chunks relevantes  ({time.perf_counter() - t0:.2f}s)")
    return chunks
 
 
# ─────────────────────────────────────────────────────────────
# 2. GENERATION
# ─────────────────────────────────────────────────────────────
 
def build_context(chunks: list[dict]) -> str:
    """
    Ensambla los chunks recuperados en un bloque de texto estructurado.
    La pagina solo se muestra cuando el chunk la tiene (ingesta de PDF);
    en fichas de juegos no aplica y se omite.
    """
    lines = []
    for i, c in enumerate(chunks, 1):
        page = c.get("page")
        ref  = f"fuente: {c['source']}" + (f", p.{page}" if page is not None else "")
        lines.append(f"--- Fragmento {i} ({ref}) ---")
        lines.append(c["content"])
    return "\n".join(lines)
 
 
def generate(query: str, chunks: list[dict]) -> str:
    """
    Construye el prompt RAG e invoca el LLM.
    El sistema obliga a responder SOLO con el contexto recuperado.
    """
    system = (
        "Eres un asistente de recuperacion documental. "
        "Responde EXCLUSIVAMENTE con la informacion presente en el contexto. "
        "Si la respuesta no aparece alli, di: "
        "'No encontre esa informacion en los documentos recuperados.'"
    )
    user = (
        f"Contexto recuperado:\n{build_context(chunks)}\n\n"
        f"Pregunta: {query}\n\nRespuesta:"
    )
 
    t0   = time.perf_counter()
    resp = _client.chat(
        model=config.LLM_MODEL,
        messages=[
            {"role": "system", "content": system},
            {"role": "user",   "content": user},
        ]
    )
    print(f"[GENERATION] LLM respondio en {time.perf_counter() - t0:.2f}s")
    return resp["message"]["content"]
 
 
# ─────────────────────────────────────────────────────────────
# 3. PIPELINE COMPLETO (consulta a documentos)
# ─────────────────────────────────────────────────────────────
 
def ask(query: str, collection: str = config.COLLECTION_NAME) -> str:
    """
    Funcion principal del flujo de consulta a documentos.
    Recibe una pregunta y devuelve la respuesta generada.
    """
    chunks = retrieve(query, collection)
    if not chunks:
        return "No se encontraron fragmentos relevantes para esa pregunta."
    return generate(query, chunks)
 