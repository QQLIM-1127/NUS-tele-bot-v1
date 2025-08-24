from telegram import Update
from telegram.ext import Application, CommandHandler
from datetime import datetime

async def week(update: Update, context):
    # HARDCODE EVERYTHING FOR NOW
    sem_start = datetime(2025, 8, 11)
    today = datetime.now()
    
    # Simple week calculation
    days = (today - sem_start).days
    week_num = (days // 7) + 1
    
    message = f"""
📅 Today: {today.strftime('%d %B %Y')}
📚 Current: Week {week_num}
🎓 Semester 1 2025/2026
    
Debug:
- Sem start: {sem_start}
- Days since: {days}
- Week: {week_num}
"""
    
    await update.message.reply_text(message)

TOKEN = "8427402095:AAGdRIcLLcROWjXYthqHM9OJTFI64ucdLP8"  # ADD YOUR TOKEN!

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("week", week))

print("SIMPLE BOT RUNNING - TRY /week")
app.run_polling()