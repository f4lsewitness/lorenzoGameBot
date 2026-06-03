"""
Utilidades de texto compartidas.
 
La normalizacion quita acentos para que el texto sea estable ante variaciones
de escritura.
"""
 
import unicodedata
 
 
def normalizar(texto: str) -> str:
    """Quita acentos y diacriticos, dejando el resto del texto intacto."""
    return "".join(
        c for c in unicodedata.normalize("NFD", texto)
        if unicodedata.category(c) != "Mn"
    )
 