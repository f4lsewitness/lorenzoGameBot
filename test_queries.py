"""
Bateria de pruebas de RECUPERACION.
Corre varias queries y muestra el top-3 de cada una, para evaluar si el
sistema recomienda lo razonable. Edita la lista QUERIES para probar las tuyas.

    python test_queries.py
"""
import rag_test as rag
import config

QUERIES = [
    # (query del usuario, que esperarias ver en el top aprox.)
    ("quiero estrategia historica para jugar con amigos",      "Age of Empires II"),
    ("algo relajante y tranquilo para desconectar",            "Stardew Valley / Journey"),
    ("un roguelike dificil con mucha rejugabilidad",           "Hades / Isaac / Slay"),
    ("juego de terror para pasar miedo con amigos",            "Phasmophobia"),
    ("shooter competitivo rapido en linea",                    "CS2 / COD"),
    ("una buena historia rpg con decisiones",                  "Witcher / Disco Elysium"),
    ("construir y crear sin presion",                          "Minecraft / Terraria"),
    ("juego para dos personas en pareja",                      "It Takes Two"),
    ("carreras divertidas con amigos",                         "Mario Kart / Rocket League"),
    ("resolver acertijos y pensar",                            "Portal 2 / Slay the Spire"),
]

print(f"SCORE_THRESHOLD={config.SCORE_THRESHOLD}  LEXICAL_BONUS={config.LEXICAL_BONUS}\n")
print("=" * 78)
for query, esperado in QUERIES:
    chunks = rag.retrieve(query, collection=config.GAMES_COLLECTION)
    print(f"\nQUERY:    {query}")
    print(f"ESPERADO: {esperado}")
    if not chunks:
        print("  (sin resultados sobre el umbral)")
    else:
        for c in chunks[:3]:
            print(f"  {c['similarity']:.4f}  {c.get('name')}  [{c.get('genre')} / {c.get('mode')}]")
    print("-" * 78)