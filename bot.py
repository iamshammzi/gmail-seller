import logging
import os
from telegram import Update, ReplyKeyboardMarkup, KeyboardButton
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# Get token from environment variable (for Render)
TOKEN = os.environ.get("TOKEN", "YOUR_TOKEN_HERE")

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

def get_main_keyboard():
    keyboard = [
        [KeyboardButton("📧 Sell GMAIL 1"), KeyboardButton("📧 Sell GMAIL 2")],
        [KeyboardButton("🛟 SUPPORT"), KeyboardButton("👤 PROFILE")],
        [KeyboardButton("💳 WITHDRAW"), KeyboardButton("👥 REFER")],
        [KeyboardButton("💲 GMAIL PRICES")]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True, input_field_placeholder="Message")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Welcome! Choose an option below:", reply_markup=get_main_keyboard())

async def handle_buttons(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    
    if "Sell GMAIL 1" in text:
        await update.message.reply_text("📧 *Sell GMAIL 1*\n\nProvide Gmail details to sell.", parse_mode='Markdown')
    elif "Sell GMAIL 2" in text:
        await update.message.reply_text("📧 *Sell GMAIL 2*\n\nAlternative selling option.", parse_mode='Markdown')
    elif "SUPPORT" in text:
        await update.message.reply_text("🛟 *Support*\n\nContact @support_username", parse_mode='Markdown')
    elif "PROFILE" in text:
        user = update.effective_user
        await update.message.reply_text(f"👤 *Profile*\n\nUser: @{user.username or 'N/A'}\nID: `{user.id}`\nBalance: $0.00", parse_mode='Markdown')
    elif "WITHDRAW" in text:
        await update.message.reply_text("💳 *Withdraw*\n\nMin: $10\nSend payment details.", parse_mode='Markdown')
    elif "REFER" in text:
        user = update.effective_user
        ref_link = f"https://t.me/{context.bot.username}?start={user.id}"
        await update.message.reply_text(f"👥 *Referral*\n\nLink:\n`{ref_link}`", parse_mode='Markdown')
    elif "GMAIL PRICES" in text:
        await update.message.reply_text("💲 *Prices*\n\n• Fresh: $0.50\n• Aged 1yr: $2.00\n• Aged 5yr: $5.00\n• Business: $3.00", parse_mode='Markdown')
    else:
        await update.message.reply_text("Use buttons below:", reply_markup=get_main_keyboard())

def main():
    application = Application.builder().token(TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_buttons))
    print("Bot running...")
    application.run_polling()

if __name__ == "__main__":
    main()
  
