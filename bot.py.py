import os
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes

# Token & Channel ID ambil dari Environment Variable
TOKEN = os.getenv("TOKEN")
CHANNEL_ID = int(os.getenv("CHANNEL_ID"))

async def handle_question(update: Update, context: ContextTypes.DEFAULT_TYPE):
    question = update.message.text

    # Forward ke channel
    await context.bot.send_message(
        chat_id=CHANNEL_ID,
        text=f"📩 Soalan baru:\n❓ {question}"
    )

    # Balas kat user
    await update.message.reply_text("✅ Soalan anda sudah dihantar ke admin.")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_question))
    app.run_polling()

if __name__ == "__main__":
    main()