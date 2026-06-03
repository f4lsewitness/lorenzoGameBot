"""
Orquestador del recomendador.

Disenado para soportar "ver otra opcion":
  - recommend(query)        -> filtra intencion/confianza y devuelve la LISTA
                               de candidatos del RAG (sin justificar todavia).
  - present(cand, query)    -> justifica UN candidato con el LLM + busca Steam.

Asi el bot recupera una vez, guarda la lista en memoria de la conversacion,
y va presentando candidatos (1o, 2o, 3o...) sin volver a consultar el RAG.

ANTI-INVENCION: el LLM solo justifica el juego que el RAG ya eligio; nunca
sugiere otros juegos. Las alternativas salen SIEMPRE del catalogo via el RAG,
no del conocimiento propio del modelo.
"""

import rag_test as rag
import config
from steam_client import search_game
from text_utils import normalizar


# Filtro A (reglas): frases que delatan una pregunta informativa, no recomendacion.
_PATRONES_INFO = [
    "que sabes", "que es", "que tal es", "cuentame", "hablame",
    "informacion de", "informacion sobre", "describe", "describeme",
    "como es", "de que trata", "explicame", "quien hizo", "cuando salio",
]

# Mensajes de redireccion, distintos segun el motivo:
#  A: la query no parece una peticion de recomendacion (pregunta informativa).
#  B: se entendio, pero el catalogo no tiene nada lo bastante parecido.
_REDIRECCION_A = (
    "Soy un recomendador de videojuegos. Cuentame que tipo de juego buscas "
    "(genero, si quieres jugar solo o con amigos, el estilo que te gusta) y "
    "te sugiero uno."
)
_REDIRECCION_B = (
    "Entendi lo que buscas, pero no encontre en mi catalogo un juego que "
    "encaje bien con eso. Prueba con otro genero o estilo (por ejemplo: "
    "estrategia, terror, roguelike, relajante, cooperativo...)."
)


def _es_peticion_recomendacion(query: str) -> bool:
    """
    Filtro A: False si la query parece una pregunta informativa.
    Se compara el INICIO de la frase (con un espacio detras del patron) para
    evitar falsos positivos por subcadenas: 'que es' no debe disparar dentro de
    'algo que este bueno', ni 'como es' dentro de 'como estrategia'.
    """
    q = normalizar(query).lower().strip()
    return not any(q == p or q.startswith(p + " ") for p in _PATRONES_INFO)


def _hay_confianza(chunks: list[dict]) -> bool:
    """Filtro B: False si ni el mejor resultado supera el minimo de confianza."""
    return chunks[0]["similarity"] >= config.MIN_CONFIDENCE


def recommend(query: str) -> dict:
    """
    Aplica los filtros y recupera. Devuelve:
      { found: True, candidates: [ {name, genre, mode}, ... ] }  o
      { found: False, redirect: str }
    NO justifica todavia (eso lo hace present, solo del candidato a mostrar).
    """
    if not _es_peticion_recomendacion(query):
        return {"found": False, "redirect": _REDIRECCION_A}

    chunks = rag.retrieve(query, collection=config.GAMES_COLLECTION)
    if not chunks:
        return {"found": False, "redirect": _REDIRECCION_B}

    if not _hay_confianza(chunks):
        return {"found": False, "redirect": _REDIRECCION_B}

    # Lista de candidatos lista para presentar uno a uno. Guardamos el chunk
    # entero porque present() necesita su contexto para justificar.
    candidates = []
    for c in chunks:
        candidates.append({
            "name":  c.get("name", c.get("source", "?")),
            "genre": c.get("genre", "—"),
            "mode":  c.get("mode", "—"),
            "chunk": c,
        })
    return {"found": True, "candidates": candidates}


def present(candidate: dict, query: str) -> dict:
    """
    Justifica UN candidato (LLM) y le busca su pagina de Steam.
    Devuelve { game, genre, mode, justification, steam }.
    """
    justification = _justify(query, candidate, candidate["chunk"])
    steam = search_game(candidate["name"])
    return {
        "game":          candidate["name"],
        "genre":         candidate["genre"],
        "mode":          candidate["mode"],
        "justification": justification,
        "steam":         steam,
    }


def _justify(query: str, game: dict, chunk: dict) -> str:
    """
    Pide al LLM una justificacion breve del juego YA elegido.
    Prompt endurecido contra invencion: prohibe mencionar otros juegos.
    """
    system = (
        "Eres un asistente que recomienda videojuegos de un catalogo cerrado. "
        "Tu unica tarea es explicar, en 2 o 3 frases, por que el juego indicado "
        "encaja con lo que pide el usuario, usando SOLO la informacion del "
        "contexto. Reglas estrictas:\n"
        "- Habla UNICAMENTE del juego recomendado indicado.\n"
        "- NUNCA menciones, nombres ni sugieras otros videojuegos.\n"
        "- No inventes datos que no esten en el contexto.\n"
        "- Se directo y cercano, sin listas ni despedidas."
    )
    contexto = rag.build_context([chunk])
    user = (
        f"Gustos del usuario: {query}\n\n"
        f"Juego recomendado (el unico del que puedes hablar): {game['name']}\n\n"
        f"Contexto:\n{contexto}\n\nJustificacion:"
    )
    resp = rag._client.chat(
        model=config.LLM_MODEL,
        messages=[
            {"role": "system", "content": system},
            {"role": "user",   "content": user},
        ],
    )
    return resp["message"]["content"].strip()


if __name__ == "__main__":
    pruebas = [
        "quiero un juego de puzzles para dos jugadores",
        "que sabes sobre el The Binding of Isaac",   # debe redirigir (filtro A)
    ]
    for q in pruebas:
        print(f"\nQuery: {q}")
        r = recommend(q)
        if not r["found"]:
            print(f"  -> REDIRIGE: {r['redirect']}")
            continue
        cands = r["candidates"]
        print(f"  Candidatos: {[c['name'] for c in cands]}")
        # Presenta el primero y, como demo, el segundo (la 'otra opcion')
        for i in (0, 1):
            p = present(cands[i], q)
            etiqueta = "1a opcion" if i == 0 else "otra opcion"
            print(f"  [{etiqueta}] {p['game']} ({p['genre']}, {p['mode']})")
            print(f"     {p['justification']}")
            print(f"     Steam: {p['steam']['url']}")