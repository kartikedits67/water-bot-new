import logging, random
from datetime import datetime
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

BOT_TOKEN = "8742565063:AAFyqhB7_78HjdKTIGt_0Pr5mpb5bXHvThs"
REMINDER_INTERVAL_HOURS = 1
REMINDER_START_HOUR = 8
REMINDER_END_HOUR = 23

logging.basicConfig(level=logging.INFO)

WATER_MESSAGES = [
    "💧 Hey love, time to drink some water! Staying hydrated makes you glow even brighter ✨",
    "🥤 Psst! Your body is 60% water and 100% amazing — keep it topped up! 💕",
    "💦 Hydration check! Drink a glass of water right now, okay? I'll know if you don't 👀💗",
    "🌸 Reminder from someone who adores you: please drink water! You deserve to feel your best 💖",
    "☁️ A little water break for the sweetest person I know! Go on, take a sip 🌊💓",
    "🍃 Hey cutie! Your body is asking nicely for some water. Don't leave it hanging 💧😘",
    "🌷 Water o'clock! A tall glass of water = a happy, glowing you 💗✨",
    "🐣 Quick reminder: drink water! I care about you way too much not to nag you about this 💕",
    "🌙 Hey you! Yes, you! Put down whatever you're doing and drink some water 💧💞",
    "🍀 Fun fact: drinking water makes you even more beautiful. Not that you need it, but still 💖",
    "⭐ The stars said you should drink water right now. Who am I to argue? 🌊💗",
    "🦋 A gentle nudge from me to you: water time, my love! 💧🥰",
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id
    chat_name = update.effective_chat.first_name or update.effective_chat.title or "there"
    job_name = f"reminder_{chat_id}"
    if not context.job_queue.get_jobs_by_name(job_name):
        context.job_queue.run_repeating(send_reminder, interval=REMINDER_INTERVAL_HOURS*3600, first=10, chat_id=chat_id, name=job_name)
    await update.message.reply_text(f"💧 Hi {chat_name}! I'm your hydration fairy 🧚‍♀️\nI'll remind you to drink water every hour between 8AM and 11PM 💖\n\n/stop — pause reminders\n/water — instant reminder 💦")

async def stop(update: Update, context: ContextTypes.DEFAULT_TYPE):
    chat_id = update.effective_chat.id
    for job in context.job_queue.get_jobs_by_name(f"reminder_{chat_id}"):
        job.schedule_removal()
    await update.message.reply_text("💔 Reminders paused! Type /start to bring me back 💧")

async def instant_water(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(random.choice(WATER_MESSAGES))

async def send_reminder(context: ContextTypes.DEFAULT_TYPE):
    if REMINDER_START_HOUR <= datetime.now().hour < REMINDER_END_HOUR:
        await context.bot.send_message(chat_id=context.job.chat_id, text=random.choice(WATER_MESSAGES))

app = Application.builder().token(BOT_TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("stop", stop))
app.add_handler(CommandHandler("water", instant_water))
print("💧 Bot is running!")
app.run_polling(drop_pending_updates=True)
