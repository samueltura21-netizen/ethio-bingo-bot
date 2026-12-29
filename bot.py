import os
import random
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    ContextTypes
)

numbers = set()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎱 Welcome to ETHIO BINGO BOT!\n\n"
        "Commands:\n"
        "/draw - Call a Bingo number\n"
        "/reset - Start a new game"
    )

async def draw(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global numbers

    available = [n for n in range(1, 76) if n not in numbers]

    if not available:
        await update.message.reply_text("All numbers have been called!")
        return

    number = random.choice(available)
    numbers.add(number)

    await update.message.reply_text(
        f"🎱 BINGO NUMBER: {number}\n"
        f"Called: {len(numbers)}/75"
    )

async def reset(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global numbers
    numbers.clear()
    await update.message.reply_text("🔄 New Bingo game started!")

def main():
    token = os.environ.get("BOT_TOKEN")
    if not token:
        raise RuntimeError("BOT_TOKEN is missing")

    app = ApplicationBuilder().token(token).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("draw", draw))
    app.add_handler(CommandHandler("reset", reset))

    app.run_polling()

if __name__ == "__main__":
    main()
