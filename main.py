import os
import requests
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters

# قراءة المتغيرات من Render Environment Variables
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
MODEL = "llama3-8b-8192"


def call_groq(message):
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": MODEL,
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are a professional logistics consultant. "
                    "You specialize in international shipping, freight forwarding, "
                    "incoterms, customs clearance, HS codes, container types, "
                    "air freight vs sea freight, cost optimization, "
                    "route planning, and supply chain efficiency. "
                    "Give clear, practical, and business-oriented advice. "
                    "If important information is missing, ask smart follow-up questions. "
                    "Prefer clear explanations and real-world logistics examples."
                )
            },
            {"role": "user", "content": message}
        ],
        "temperature": 0.7
    }

    response = requests.post(GROQ_URL, headers=headers, json=data, timeout=30)

    if response.status_code == 200:
        return response.json()["choices"][0]["message"]["content"]
    else:
        return "⚠️ حصل خطأ من نظام الاستشارة اللوجيستية، حاول مرة أخرى."


def start(update, context):
    update.message.reply_text(
        "🚢📦 مرحبًا!\n"
        "أنا مستشارك اللوجيستي.\n"
        "اسألني عن الشحن، Incoterms، الجمارك، أو تقليل التكاليف."
    )


def handle_message(update, context):
    user_text = update.message.text
    reply = call_groq(user_text)
    update.message.reply_text(reply)


def main():
    print("LOGISTICS BOT STARTED")
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, handle_message))

    updater.start_polling()
    updater.idle()


if __name__ == "__main__":
    main()

