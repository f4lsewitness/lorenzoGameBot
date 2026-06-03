"""
Ingesta de las fichas de videojuegos a Qdrant.

La fuente son las fichas descriptivas de games_data.py. Cada juego es un punto
de la coleccion; el payload guarda nombre, genero y modo para mostrarlos luego.
El texto se normaliza (sin acentos) antes de embeber, igual que la consulta.

Ejecutar para poblar (o repoblar) la coleccion:
    python ingest_games.py
"""

from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct
from ollama import Client

import config
from games_data import GAMES
from text_utils import normalizar

_client = Client(host="http://localhost:11434")


def ingest_games():
    client = QdrantClient(host=config.QDRANT_HOST, port=config.QDRANT_PORT)

    # Recrea la coleccion desde cero para evitar duplicados al re-ejecutar
    if client.collection_exists(config.GAMES_COLLECTION):
        print(f"[+] Borrando coleccion previa '{config.GAMES_COLLECTION}'...")
        client.delete_collection(config.GAMES_COLLECTION)

    print(f"[+] Creando coleccion '{config.GAMES_COLLECTION}'...")
    client.create_collection(
        collection_name=config.GAMES_COLLECTION,
        vectors_config=VectorParams(size=config.VECTOR_SIZE, distance=Distance.COSINE),
    )

    print(f"[+] Generando embeddings para {len(GAMES)} juegos...")
    points = []
    for idx, game in enumerate(GAMES):
        # Se embebe el texto normalizado (sin acentos); el payload guarda el original
        texto = normalizar(game["text"])
        resp = _client.embed(
            model=config.EMBED_MODEL,
            input=f"search_document: {texto}",
        )
        points.append(
            PointStruct(
                id=idx,
                vector=resp["embeddings"][0],
                payload={
                    "name":    game["name"],
                    "genre":   game["genre"],
                    "mode":    game["mode"],
                    "content": game["text"],
                    "source":  "games_data",
                },
            )
        )

    client.upsert(collection_name=config.GAMES_COLLECTION, points=points)
    print(f" Ingesta completada: {len(points)} juegos en Qdrant.")
    print("[!] Verifica en: http://localhost:6333/dashboard")


if __name__ == "__main__":
    ingest_games()