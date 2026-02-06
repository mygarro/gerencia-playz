import os
import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, MessageHandler, filters

# Configuração básica de logs para monitoramento no Render
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Responde ao comando /start."""
    await update.message.reply_text("Bot online. Etapa inicial ativa.")

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Repete a mensagem de texto enviada pelo usuário."""
    if update.message.text:
        await update.message.reply_text(update.message.text)

if __name__ == '__main__':
    # Obtém o token da variável de ambiente
    token = os.environ.get("BOT_TOKEN")
    
    if not token:
        logging.error("A variável de ambiente BOT_TOKEN não foi definida.")
        exit(1)

    # Inicializa a aplicação
    application = ApplicationBuilder().token(token).build()
    
    # Handlers
    application.add_handler(CommandHandler('start', start))
    application.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), echo))
    
    # Inicia o bot via Polling
    logging.info("Bot iniciado...")
    application.run_polling()