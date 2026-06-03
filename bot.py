"""
Bot de Telegram: interfaz del recomendador.

ORDEN DE ARRANQUE:
  1. docker-compose up -d        (Qdrant + Ollama)
  2. python ingest_games.py      (poblar la coleccion, una sola vez)
  3. ngrok http 8443             (en otra terminal; deja ngrok corriendo)
  4. python bot.py               (obtiene la URL de ngrok solo y arranca)

Formas de interactuar:
  - BOTONES: /start -> genero -> modo -> recomendacion.
  - TEXTO LIBRE: el usuario escribe lo que busca; va directo a recommend().
  - VER OTRA: tras una recomendacion, un boton ofrece el siguiente candidato
    del RAG (del mismo catalogo, sin volver a consultar ni inventar juegos).

Memoria: se usa context.user_data (memoria por conversacion de Telegram) para
guardar la lista de candidatos y por cual vamos. Asi 'ver otra' sabe cual sigue.

Instalar dependencias:
    pip install "python-telegram-bot[webhooks]" requests
"""

import requests

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    filters,
    ContextTypes,
)

import config
from recommender import recommend, present


WEBHOOK_PORT = 8443
NGROK_API = "http://localhost:4040/api/tunnels"

GENRES = {
    "accion":        "de accion y disparos",
    "estrategia":    "de estrategia",
    "rpg":           "RPG con buena historia",
    "roguelike":     "roguelike con mucha rejugabilidad",
    "supervivencia": "de supervivencia y construccion",
    "simulacion":    "de simulacion relajante",
}
MODES = {
    "solo":  "para jugar solo",
    "multi": "para jugar con otros en multijugador",
}


def get_ngrok_url() -> str:
    """Consulta la API local de ngrok y devuelve la URL publica https."""
    try:
        resp = requests.get(NGROK_API, timeout=5)
        resp.raise_for_status()
    except requests.RequestException:
        raise RuntimeError(
            "No pude conectar con ngrok en http://localhost:4040.\n"
            "Asegurate de haber corrido primero:  ngrok http 8443"
        )
    for t in resp.json().get("tunnels", []):
        if t.get("public_url", "").startswith("https"):
            return t["public_url"]
    raise RuntimeError("ngrok esta corriendo pero no encontre una URL https.")


# ─── Nucleo: arrancar una busqueda y presentar candidatos ────────────────

async def _iniciar_busqueda(query: str, context: ContextTypes.DEFAULT_TYPE, responder):
    """
    Lanza una busqueda nueva: guarda en memoria la lista de candidatos y la
    query, fija el indice en 0 y presenta el primero. 'responder' es la corutina
    con la que se envia el mensaje (difiere entre boton y texto).
    """
    r = recommend(query)
    if not r["found"]:
        await responder(r["redirect"])
        return

    # Guardar en memoria de la conversacion
    context.user_data["candidates"] = r["candidates"]
    context.user_data["query"] = query
    context.user_data["idx"] = 0

    await _presentar_actual(context, responder)


async def _presentar_actual(context: ContextTypes.DEFAULT_TYPE, responder):
    """Presenta el candidato en el indice actual y ofrece el boton 'Ver otra'."""
    cands = context.user_data.get("candidates", [])
    idx   = context.user_data.get("idx", 0)
    query = context.user_data.get("query", "")

    if idx >= len(cands):
        await responder("Ya no tengo mas opciones para esa busqueda. "
                        "Escribeme otra cosa o usa /start.")
        return

    p = present(cands[idx], query)

    # Boton 'Ver otra' solo si quedan mas candidatos despues de este
    teclado = None
    if idx + 1 < len(cands):
        teclado = InlineKeyboardMarkup(
            [[InlineKeyboardButton("Ver otra opcion", callback_data="otra")]]
        )

    await responder(_format(p), teclado)


def _format(p: dict) -> str:
    msg = (
        f"Te recomiendo: {p['game']}\n"
        f"({p['genre']} - {p['mode']})\n\n"
        f"{p['justification']}\n"
    )
    steam = p.get("steam")
    if steam:
        etiqueta = "Ver en Steam" if steam["direct"] else "Buscar en Steam"
        msg += f"\n{etiqueta}:\n{steam['url']}"
    return msg


# ─── Handlers ────────────────────────────────────────────────────────────

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    botones = [
        [InlineKeyboardButton(texto.capitalize(), callback_data=f"genre:{key}")]
        for key, texto in GENRES.items()
    ]
    await update.message.reply_text(
        "Hola! Te ayudo a encontrar tu proximo videojuego.\n\n"
        "Puedes elegir con los botones, o escribirme que buscas (por ejemplo: "
        "'algo relajante para jugar con mi pareja' o 'un roguelike dificil').\n\n"
        "Que tipo de juego buscas?",
        reply_markup=InlineKeyboardMarkup(botones),
    )


async def on_button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data

    # Boton "Ver otra opcion": avanza el indice y presenta el siguiente
    if data == "otra":
        # Guard: si no hay candidatos en memoria (bot reiniciado o sesion vieja),
        # el boton viejo ya no es valido; pedir una busqueda nueva.
        if not context.user_data.get("candidates"):
            await query.message.reply_text(
                "Esa busqueda ya expiro. Escribeme que juego buscas o usa /start."
            )
            return

        context.user_data["idx"] = context.user_data.get("idx", 0) + 1

        async def responder(texto, teclado=None):
            await query.message.reply_text(texto, reply_markup=teclado,
                                           disable_web_page_preview=False)
        await query.message.reply_text("Buscando otra opcion...")
        await _presentar_actual(context, responder)
        return

    # Botones de genero / modo
    tipo, valor = data.split(":", 1)
    if tipo == "genre":
        context.user_data["genre"] = GENRES[valor]
        botones = [
            [InlineKeyboardButton("Solo", callback_data="mode:solo")],
            [InlineKeyboardButton("Multijugador", callback_data="mode:multi")],
        ]
        await query.edit_message_text(
            "Y como prefieres jugarlo?",
            reply_markup=InlineKeyboardMarkup(botones),
        )

    elif tipo == "mode":
        genero = context.user_data.get("genre", "")
        modo = MODES[valor]
        user_query = f"Quiero un juego {genero} {modo}."
        await query.edit_message_text("Buscando la mejor recomendacion...")

        async def responder(texto, teclado=None):
            await query.message.reply_text(texto, reply_markup=teclado,
                                           disable_web_page_preview=False)
        await _iniciar_busqueda(user_query, context, responder)


async def on_text(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Texto libre: se pasa directo como una busqueda nueva."""
    user_query = update.message.text
    await update.message.reply_text("Buscando la mejor recomendacion...")

    async def responder(texto, teclado=None):
        await update.message.reply_text(texto, reply_markup=teclado,
                                        disable_web_page_preview=False)
    await _iniciar_busqueda(user_query, context, responder)


def main():
    public_url = get_ngrok_url()
    webhook_url = f"{public_url}/{config.TELEGRAM_TOKEN}"
    print(f"URL publica de ngrok: {public_url}")

    app = Application.builder().token(config.TELEGRAM_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(on_button))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, on_text))

    print(f"Bot corriendo en modo webhook (puerto {WEBHOOK_PORT}).")
    print("Abre Telegram y escribe /start o escribe que juego buscas.")
    app.run_webhook(
        listen="0.0.0.0",
        port=WEBHOOK_PORT,
        url_path=config.TELEGRAM_TOKEN,
        webhook_url=webhook_url,
    )


if __name__ == "__main__":
    main()