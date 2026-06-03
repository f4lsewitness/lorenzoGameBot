"""
Diagnostico: compara la busqueda CRUDA contra lo que devuelve retrieve()
(que aplica hybrid_rerank). Si difieren, el bug esta en hybrid_rerank.
"""
import rag_test as rag
import config

QUERY = "busco un shooter 2d violento"

print(f"Query: {QUERY}")
print(f"LEXICAL_BONUS = {config.LEXICAL_BONUS}   SCORE_THRESHOLD = {config.SCORE_THRESHOLD}\n")

# 1. Busqueda cruda de Qdrant
vector = rag.embed_query(QUERY)
hits = rag.search_qdrant(vector, config.GAMES_COLLECTION)
print("A) Ranking CRUDO de Qdrant:")
for i, h in enumerate(hits, 1):
    print(f"   {i}. {h.score:.4f}  {h.payload.get('name','?')}")

# 2. Lo que realmente devuelve retrieve() -> lo que usa recommender
chunks = rag.retrieve(QUERY, collection=config.GAMES_COLLECTION)
print("\nB) Lo que devuelve retrieve() (esto usa recommender, toma el [0]):")
for i, c in enumerate(chunks, 1):
    print(f"   {i}. sim={c['similarity']:.4f}  name={c.get('name')!r}  source={c.get('source')!r}")

print(f"\n>>> recommender tomaria: {chunks[0].get('name') if chunks else 'NADA'}")