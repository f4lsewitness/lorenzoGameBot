# ── Base de datos vectorial ──────────────────────────────────
QDRANT_HOST     = "localhost"
QDRANT_PORT     = 6333
COLLECTION_NAME = "rag_collection"
VECTOR_SIZE     = 768         

# ── Modelos Ollama ───────────────────────────────────────────
EMBED_MODEL     = "nomic-embed-text"
LLM_MODEL       = "llama3.2"  

# ── Chunking ─────────────────────────────────────────────────
CHUNK_SIZE      = 900
CHUNK_OVERLAP   = 200

# ── Recuperación ─────────────────────────────────────────────
RETRIEVAL_LIMIT = 6       
SCORE_THRESHOLD = 0.55   
LEXICAL_BONUS   = 0.0 #decidimos quitarlo, no sirve de mucho en esta aplicación.
# ── Recomendación ─────────────────────────────────────────────
MIN_CONFIDENCE = 0.60  # score minimo del top-1 para confiar en la recomendacion.
# ── Telegram  ─────────────────────────────────────────────────
TELEGRAM_TOKEN   = "8553960965:AAHHCmEayrerUZXslaMCLT8WAN35juZPBOM"
GAMES_COLLECTION = "games_collection"