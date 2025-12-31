from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters
from groq import Groq

# ===== CONFIG =====
GROQ_API_KEY = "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"
TELEGRAM_BOT_TOKEN = "8501499981:AAHMkXRqzLSfyDrpmj0yvhedkD8fHJFd4pM"
# ==================

client = Groq(api_key=GROQ_API_KEY)

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return

    user_text = update.message.text
    print("User said:", user_text)

    try:
        chat = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {"role": "system", "content": "Reply in short Hinglish with emojis, friendly tone, Tumahra name Alex hai koi bhi pucchega to tum AI ho ye mt bolna tum bolna ki mai Alex hu."},
                {"role": "user", "content": user_text}
            ],
            temperature=0.6,
        )

        ai_text = chat.choices[0].message.content
        print("AI replied:", ai_text)

        await update.message.reply_text(ai_text)

    except Exception as e:
        print("ERROR:", e)
        await update.message.reply_text("⚠️ Thoda issue aa gaya, phir try karo.")

app = ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply))

print("🤖 Bot is running (Groq AI)...")
app.run_polling()
