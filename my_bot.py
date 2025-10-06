import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes, CallbackQueryHandler

# Enable logging
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)

TOKEN = '8470944858:AAEP92hD_sHZfOmGyhSWU3qzQXSwPlCArw8'  # <-- REPLACE WITH YOUR TOKEN

# ---------------- KNOWLEDGE BASE ----------------
# We structure this as a dictionary where the key is a unique code for the question,
# and the value is the answer. This makes it easy to handle button clicks.

FAQ_DATABASE = {
    "website_issue": """
🚧 *WEBSITE NOT WORKING?* 🚧

Follow these steps immediately:
1.  **Clear Cache:** Clear your browser's cache & cookies.
2.  **Try Incognito Mode:** Open the site in a private/incognito window.
3.  **Check Internet:** Restart your router or try mobile data.
4.  **Global Check:** See if it's down for everyone: [DownForEveryoneOrJustMe](https://downforeveryoneorjustme.com)

*Still having trouble? Reply with the exact website URL.*
""",
    "account_issue": """
✅ *CPA ACCOUNT NOT APPROVED?* ✅

This is common. Here's what to do:
•   **Wait 24-48 hours.** Most networks manually approve accounts.
•   **Check Spam/Junk Folder** for the approval email.
•   **Be Honest:** Did you use real info and describe your experience correctly?

*Tip:* If rejected, apply again with a better application. If pending for more than 3 days, reply to their welcome email to ask politely.
""",
    "beginner_guide": """
🎯 *NEW TO CPA MARKETING?* 🎯

Start here:
1.  **Learn Basics:** CPA = Cost Per Action. You get paid for leads/sales.
2.  **Choose a Niche:** Health, Finance, Gaming, etc.
3.  **Join a Network:** Start with **CPAGrip** or **OgAds** (easy approval).
4.  **Pick an Offer:** Start with a simple "Email Submit" offer.
5.  **Drive Traffic:** Use free methods (Social Media, SEO) or paid ads.

*Need a network link? Just ask!*
"""
}

# ---------------- TELEGRAM HANDLER FUNCTIONS ----------------
async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Sends a welcome message with a clickable inline keyboard of common questions."""
    welcome_text = """
🤖 *CPA Marketing Student Support Bot* 🤖

*I'm here to provide instant solutions to your most common problems.*

👇 *Click your question below to get an instant answer:* 👇
"""
    # Create an Inline Keyboard with buttons for each question
    keyboard = [
        [InlineKeyboardButton("🌐 Website Not Working", callback_data='website_issue')],
        [InlineKeyboardButton("✅ Account Not Approved", callback_data='account_issue')],
        [InlineKeyboardButton("🎯 How to Start & Make Money", callback_data='beginner_guide')],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(welcome_text, parse_mode='Markdown', reply_markup=reply_markup)

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Shows the help message, also with the clickable keyboard."""
    help_text = """
🆘 *Need Help?*

Click one of the common questions below for an instant solution, or type your issue.
"""
    keyboard = [
        [InlineKeyboardButton("🌐 Website Not Working", callback_data='website_issue')],
        [InlineKeyboardButton("✅ Account Not Approved", callback_data='account_issue')],
        [InlineKeyboardButton("🎯 How to Start", callback_data='beginner_guide')],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(help_text, parse_mode='Markdown', reply_markup=reply_markup)

async def button_click_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handles the clicks on the inline keyboard buttons."""
    query = update.callback_query
    await query.answer()  # This is required to stop the loading animation on the button

    # Get the data from the clicked button (e.g., 'website_issue')
    clicked_button_data = query.data

    # Find the corresponding answer in our database
    answer = FAQ_DATABASE.get(clicked_button_data, "Sorry, I don't have an answer for that right now.")

    # Edit the original message to show the answer, or send a new one.
    # Editing is cleaner as it keeps the chat tidy.
    await query.edit_message_text(text=answer, parse_mode='Markdown')

# ---------------- MAIN FUNCTION ----------------
def main():
    """Start the bot."""
    application = Application.builder().token(TOKEN).build()

    # Add handlers
    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CallbackQueryHandler(button_click_handler)) # <- Handles button clicks

    # Start the Bot
    print("🤖 CPA Student Support Bot is Active! Now with Clickable Questions!")
    application.run_polling()

if __name__ == "__main__":
    main()