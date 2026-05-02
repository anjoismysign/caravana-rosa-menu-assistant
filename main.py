import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, CommandHandler, filters, ContextTypes
from config import TELEGRAM_TOKEN, ALLOWED_USER_IDS
from agent import responder, construir_system_prompt

logging.basicConfig(level=logging.INFO)

conversaciones: dict[int, list] = {}
system_prompt: str = ""

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if user_id not in ALLOWED_USER_IDS:
        return  # Ignora silenciosamente usuarios no autorizados

    texto = update.message.text
    if not texto:
        return

    await update.message.chat.send_action("typing")
    respuesta = await responder(user_id, texto, system_prompt, conversaciones)
    await update.message.reply_text(respuesta)

async def handle_reset(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if user_id not in ALLOWED_USER_IDS:
        return
    conversaciones.pop(user_id, None)
    await update.message.reply_text("Conversación reiniciada. ¿En qué te puedo ayudar?")

def main():
    global system_prompt
    system_prompt = construir_system_prompt()

    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
    app.add_handler(CommandHandler("reset", handle_reset))
    app.add_handler(CommandHandler("nuevo", handle_reset))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    print("Bot iniciando...")
    app.run_polling()

if __name__ == "__main__":
    main()
