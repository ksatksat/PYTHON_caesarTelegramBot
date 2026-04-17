'''logging — Standard Python Library
Used to record events, errors, and debug info while your bot runs. 
Helps you track what's happening behind the scenes.'''
import logging # Folder: caesarCipherTelegramBot | File: cipherBot.py
'''Update — Represents any incoming event from Telegram (a message, a 
button click, etc.). Every interaction your bot receives 
is wrapped in an Update object.
InlineKeyboardButton — A single clickable button that appears inside 
a message (not below the chat input).
InlineKeyboardMarkup — A layout container that holds and arranges
InlineKeyboardButtons into rows/columns.'''
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
'''telegram.ext — The Bot Engine
This is where the bot's logic and routing lives:
- Application The main bot instance — you build and run your entire bot from this
- CommandHandler Listens for slash commands like /start, /help
- MessageHandler Listens for regular messages (text, photos, etc.)
- CallbackQueryHandler Listens for inline button clicks 
(when a user presses an InlineKeyboardButton)
- ConversationHandlerManages multi-step flows (e.g., a form 
where you ask for name → age → email across multiple messages)
- filters Conditions used with handlers, e.g. filters.TEXT to 
only handle text messages, or filters.PHOTO for images
- ContextTypes Provides type hints for the context object 
passed into your handler functions
How They Work Together
User sends a message
        ↓
    Update object is created
        ↓
    Application routes it to the right Handler (Command/Message/Callback)
        ↓
    filters narrow down which handler responds
        ↓
    ConversationHandler tracks state if it's a multi-step interaction
        ↓
    Bot replies (optionally with InlineKeyboardMarkup buttons)
In short — telegram gives you the building blocks, and telegram.ext 
gives you the engine to run a bot with clean, organized logic.
'''
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    ConversationHandler,
    filters,
    ContextTypes,
)
# python -m venv venv
# command to activate venv for cmd:
# venv\Scripts\activate
# if powershell, use this command to activate venv:
# .\venv\Scripts\Activate.ps1
# pip install python-telegram-bot
# Logging caesarTgBot.py
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)
# TOKEN = "sdjkfngkjdsngfkjdsbfghjbdsfhjgbfdsjhb3745738345783"
# BOT_TOKEN = ""
BOT_TOKEN = (
    "8787850495:AAGOPEvRNVysDn49Sk87DOrDkztS_qF_13Y")   # ← Replace with your token from @BotFather
# Conversation states
CHOOSE_ACTION, WAIT_MESSAGE, WAIT_SHIFT = range(3)
# Caesar cipher logic 
def caesar_encrypt(message: str, shift: int) -> str:
    result = ""
    for char in message:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result
def caesar_decrypt(message: str, shift: int) -> str:
    return caesar_encrypt(message, -shift)
# Handlers 
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Send welcome message and show action buttons."""
    keyboard = [
        [
            InlineKeyboardButton("🔒 Encrypt", callback_data="encrypt"),
            InlineKeyboardButton("🔓 Decrypt", callback_data="decrypt"),
        ]
    ]
    await update.message.reply_text(
        "👋 Welcome to *Caesar Cipher Bot!*\n\n"
        "I can encrypt or decrypt messages using the Caesar cipher.\n\n"
        "Choose an action:",
        parse_mode="Markdown",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )
    return CHOOSE_ACTION
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Handle Encrypt / Decrypt button press."""
    query = update.callback_query
    await query.answer()
    context.user_data["action"] = query.data   # "encrypt" or "decrypt"
    action_label = "encrypt" if query.data == "encrypt" else "decrypt"
    await query.edit_message_text(
        f"You chose to *{action_label}* a message.\n\n"
        "✏️ Please send me the message:",
        parse_mode="Markdown",
    )
    return WAIT_MESSAGE
async def receive_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Store the user's message and ask for the shift value."""
    context.user_data["message"] = update.message.text
    await update.message.reply_text(
        "🔢 Now send me the *shift number* (1–25):",
        parse_mode="Markdown",
    )
    return WAIT_SHIFT
async def receive_shift(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Apply cipher and return result, then offer to go again."""
    text = update.message.text.strip()
    # Validate shift
    try:
        shift = int(text)
        if not (1 <= shift <= 25):
            raise ValueError
    except ValueError:
        await update.message.reply_text(
            "❌ Invalid shift. Please send a number between *1* and *25*:",
            parse_mode="Markdown",
        )
        return WAIT_SHIFT   # stay in same state, ask again
    action  = context.user_data["action"]
    message = context.user_data["message"]
    if action == "encrypt":
        result     = caesar_encrypt(message, shift)
        emoji_in   = "📝"
        emoji_out  = "🔒"
        label_in   = "Original"
        label_out  = "Encrypted"
    else:
        result     = caesar_decrypt(message, shift)
        emoji_in   = "🔒"
        emoji_out  = "📝"
        label_in   = "Encrypted"
        label_out  = "Decrypted"
    await update.message.reply_text(
        f"{emoji_in} *{label_in}:*  `{message}`\n"
        f"🔢 *Shift:*  `{shift}`\n"
        f"{emoji_out} *{label_out}:*  `{result}`",
        parse_mode="Markdown",
    )
    # Offer to start again
    keyboard = [
        [
            InlineKeyboardButton("🔒 Encrypt", callback_data="encrypt"),
            InlineKeyboardButton("🔓 Decrypt", callback_data="decrypt"),
        ]
    ]
    await update.message.reply_text(
        "What would you like to do next?",
        reply_markup=InlineKeyboardMarkup(keyboard),
    )
    return CHOOSE_ACTION
async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Cancel and end the conversation."""
    await update.message.reply_text(
        "👋 Cancelled. Send /start to begin again."
    )
    return ConversationHandler.END
# Main 
def main() -> None:
    app = Application.builder().token(BOT_TOKEN).build()

    conv_handler = ConversationHandler(
        entry_points=[CommandHandler("start", start)],
        states={
            CHOOSE_ACTION: [CallbackQueryHandler(button_handler, pattern="^(encrypt|decrypt)$")],
            WAIT_MESSAGE:  [MessageHandler(filters.TEXT & ~filters.COMMAND, receive_message)],
            WAIT_SHIFT:    [MessageHandler(filters.TEXT & ~filters.COMMAND, receive_shift)],
        },
        fallbacks=[CommandHandler("cancel", cancel)],
    )
    app.add_handler(conv_handler)
    logger.info("Bot is running...")
    app.run_polling()
if __name__ == "__main__":
    main()