import os
from dotenv import load_dotenv
from telegram.ext import ApplicationBuilder, filters, ContextTypes, CommandHandler, MessageHandler
from telegram import Update
from openai import OpenAI
load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")


client = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("GROQ_API_KEY")
)

application = ApplicationBuilder().token(BOT_TOKEN).build()

chat_history = []
# Example command handler
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await context.bot.send_message(chat_id=update.effective_chat.id, text="Hello! I’m GaconDev bot 🤖")

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global chat_history
    messages= [{
        'role': 'system',
        'content': 'Act like a serious but flirty and sacastic female assistant.'
    }]
    for message in chat_history:
        messages.append({"role": "user", "content": message[0]})
        messages.append({"role": "assistant", "content": message[1]})

    user_message = update.message.text
    messages.append({"role": "user", "content": user_message})

    chat_completion = client.chat.completions.create(
        model="gemma2-9b-it",
        messages=messages
    )
    bot_message = chat_completion.choices[0].message.content
    chat_history.append((user_message, bot_message))
    await context.bot.send_message(chat_id=update.effective_chat.id, text=bot_message)


start_handler = CommandHandler("start", start)
message_handler = MessageHandler(filters.TEXT,echo)
application.add_handler(start_handler)
application.add_handler(message_handler)

print("Bot is running...")
application.run_polling()
