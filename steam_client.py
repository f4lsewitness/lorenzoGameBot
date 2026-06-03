"""
Cliente de Steam.
 
Dado el nombre de un juego, busca su pagina en la tienda de Steam:
  1. Intenta encontrar el juego exacto via la API de busqueda de la tienda
     (storefront) y devuelve el link DIRECTO a su pagina.
  2. Si la busqueda falla o no encuentra nada, cae a un link de BUSQUEDA
     generico en Steam, que nunca falla.
 
La API de storefront no es oficial pero es estable y no requiere clave.
"""
 
import urllib.parse
 
import requests
 
STORE_SEARCH = "https://store.steampowered.com/api/storesearch"
 
 
def _link_busqueda(game_name: str) -> str:
    """Link de respaldo: la busqueda de Steam por nombre. Siempre funciona."""
    termino = urllib.parse.quote(game_name)
    return f"https://store.steampowered.com/search/?term={termino}"
 
 
def search_game(game_name: str) -> dict:
    """
    Busca el juego en Steam. Devuelve siempre un dict con:
      { name, url, direct }
    'direct' es True si es el link exacto del juego, False si es el de busqueda.
    """
    params = {"term": game_name, "l": "spanish", "cc": "co"}
    try:
        resp = requests.get(STORE_SEARCH, params=params, timeout=10)
        resp.raise_for_status()
        items = resp.json().get("items", [])
        if items:
            top = items[0]
            appid = top.get("id")
            if appid:
                return {
                    "name":   top.get("name", game_name),
                    "url":    f"https://store.steampowered.com/app/{appid}/",
                    "direct": True,
                }
    except (requests.RequestException, ValueError, KeyError) as e:
        print(f"[!] Error consultando Steam: {e}")
 
    # Respaldo: link de busqueda generico
    return {
        "name":   game_name,
        "url":    _link_busqueda(game_name),
        "direct": False,
    }
 
 
if __name__ == "__main__":
    for nombre in ["Age of Empires II", "The Witcher 3", "Hades"]:
        r = search_game(nombre)
        tipo = "DIRECTO" if r["direct"] else "BUSQUEDA"
        print(f"[{tipo}] {r['name']} -> {r['url']}")