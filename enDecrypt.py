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
'''telegram.ext — Explained
It's a high-level framework built on top of the core telegram library. The ext stands for extensions.

Two Layers of the Library
telegram          →  raw building blocks (Update, Message, User, Chat...)
telegram.ext      →  the engine that runs your bot (handlers, routing, scheduling...)
Think of it like:
telegram      =  the car parts  (engine, wheels, seats...)
telegram.ext  =  the car itself (you just drive it)

What telegram.ext Gives You
ComponentJobApplicationThe main bot engine — starts, runs, and manages everythingCommandHandlerListens for /commandsMessageHandlerListens for regular messagesCallbackQueryHandlerListens for button clicksConversationHandlerManages multi-step conversationsfiltersConditions to narrow down which messages to handleJobQueueSchedule tasks (e.g. send a message every day at 9am)ContextTypesType hints for the context object

Without telegram.ext
You would have to manually:

Constantly ask Telegram "any new messages?" (polling)
Figure out what type each update is
Route it to the right function yourself
Track conversation states yourself

telegram.ext handles all of that automatically — you just write the handler functions and it does the rest.

In Short

telegram.ext is the backbone of your bot — without it you'd have raw data but no structure to build a real bot with.

telegram.ext — The Bot Engine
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
'''logging.basicConfig(...) — Global Configuration
This configures how all log messages in your app will look and 
behave. You only call this once, usually at the top of your program.
This defines the template for every log line. Each %(...)s is a placeholder:
Placeholder     |   What it shows           |   Example output
------------------------------------------------------------------------------
%(asctime)s     |   Date & time of the log  |   2024-01-15 10:23:45,123
%(name)s        |   Name of the logger      |   __main__ or bot
%(levelname)s   |   Severity level          |   INFO, WARNING, ERROR
%(message)s     |   Your actual log message |   Bot started successfully
------------------------------------------------------------------------------
So a real log line would look like:
2024-01-15 10:23:45,123 - __main__ - INFO - Bot started successfully
level=logging.INFO
This sets the minimum severity of messages to display. Python has 5 levels:
DEBUG → INFO → WARNING → ERROR → CRITICAL
Setting INFO means you'll see INFO, WARNING, ERROR, and CRITICAL — 
but not DEBUG (which is very verbose/detailed).
'''
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
'''logger = logging.getLogger(__name__)
This creates a logger object specific to your current file/module.

__name__ is a built-in Python variable that holds the current module's name
If the file is run directly → __name__ is "__main__"
If it's imported → __name__ is the file name (e.g., "bot")

After this line, you use logger throughout your code like:
logger.info("Bot is starting...")
logger.warning("No API key found!")
logger.error("Failed to connect to Telegram")
The Big Picture
basicConfig(...)        # Set the rules once for the whole app
      ↓
getLogger(__name__)     # Get a named logger for THIS file
      ↓
logger.info(...)        # Use it anywhere in your code
      ↓
# Output → "2024-01-15 10:23:45 - __main__ - INFO - your message"
Think of basicConfig as setting up the printing press, and logger as the pen 
you write with in each file.

If your file is imported, __name__ will be "CeasarCipherTelegramBot" 
— no .py extension.

Direct vs Imported — Explained
Running Directly
When you run a file yourself from the terminal:
bashpython CeasarCipherTelegramBot.py
Python says "this is the main file, the entry point" and 
sets __name__ = "__main__".

Importing
When another file pulls your code in:
python# In some other file, e.g. main.py
import CeasarCipherTelegramBot
Python says "this is not the main file, it's a helper" 
and sets __name__ = "CeasarCipherTelegramBot".

Why does this matter? — The Famous Pattern
You've probably seen or will see this in Python files:
pythonif __name__ == "__main__":
    run_bot()
This is saying → "only run this code if the file was launched 
directly, not imported."
This is useful because sometimes you want to reuse functions 
from a file without triggering the whole program. For example:
python# CeasarCipherTelegramBot.py

def encrypt(text, shift):
    # your caesar cipher logic
    ...

def run_bot():
    # starts the telegram bot
    ...

if __name__ == "__main__":
    run_bot()  # ✅ runs only when YOU execute this file directly
Now if someone imports your file just to use encrypt(), the bot 
won't accidentally start:
python# another_file.py
from CeasarCipherTelegramBot import encrypt  # ✅ safe, bot doesn't start

Quick Summary
Situation__name__ valuepython CeasarCipherTelegramBot.py"__main__"
import CeasarCipherTelegramBot"CeasarCipherTelegramBot"from 
CeasarCipherTelegramBot import encrypt"CeasarCipherTelegramBot"
'''
logger = logging.getLogger(__name__)
# TOKEN = "sdjkfngkjdsngfkjdsbfghjbdsfhjgbfdsjhb3745738345783"
# BOT_TOKEN = ""
BOT_TOKEN = (
    "8787850495:AAGOPEvRNVysDn49Sk87DOrDkztS_qF_13Y")   # ← Replace with your token from @BotFather
# Conversation states - Consider it as a C# enum
'''CHOOSE_ACTION, WAIT_MESSAGE, WAIT_SHIFT = range(3) — Explained
First, what is range(3)?
range(3) generates a sequence of numbers: 0, 1, 2

What's happening here?
This is multiple assignment — Python unpacks the sequence into 3 variables at once:
pythonCHOOSE_ACTION = 0
WAIT_MESSAGE  = 1
WAIT_SHIFT    = 2
It's just a shorter, cleaner way to write those 3 lines.

But why? — The Context
These are conversation states for your ConversationHandler (which we covered earlier). Remember, ConversationHandler manages multi-step flows.
Think of your Caesar Cipher bot — it probably works like this:
User: /start
Bot:  "What do you want to do?" → [Encrypt] [Decrypt]   ← CHOOSE_ACTION (state 0)
        ↓
User: clicks "Encrypt"
Bot:  "Send me your message"                             ← WAIT_MESSAGE (state 1)
        ↓
User: "Hello World"
Bot:  "Now send me the shift number"                     ← WAIT_SHIFT (state 2)
        ↓
User: 3
Bot:  "Result: Khoor Zruog" ✅
Each state tells the ConversationHandler what to expect next from the user.

Why use names instead of plain numbers?
python# ❌ Hard to read — what does 0 mean here?
if current_state == 0:
    ...

# ✅ Clear and readable
if current_state == CHOOSE_ACTION:
    ...
The names make your code self-documenting — anyone reading it immediately understands what each state represents.

The Big Picture
range(3) → [0, 1, 2]
               ↓
   CHOOSE_ACTION = 0  → Bot is waiting for user to pick an action
   WAIT_MESSAGE  = 1  → Bot is waiting for the text to encrypt/decrypt
   WAIT_SHIFT    = 2  → Bot is waiting for the shift number
'''
CHOOSE_ACTION, WAIT_MESSAGE, WAIT_SHIFT = range(3)
# Caesar cipher logic 
'''caesar_encrypt — Explained
Function Signature
pythondef caesar_encrypt(message: str, shift: int) -> str:
PartMeaningmessage: strInput text to encryptshift: intHow many 
positions to shift each letter-> strThe function returns a string

The Core Idea — Caesar Cipher
You shift every letter by a fixed number. With shift=3:
A → D
B → E
H → K
Hello → Khoor

Step by Step
1. Start with an empty result
pythonresult = ""
We'll build the encrypted string character by character.

2. Loop through every character
pythonfor char in message:
For "Hello" → loops through H, e, l, l, o one at a time.

3. Is it a letter?
pythonif char.isalpha():
Letters get encrypted. Everything else (spaces, !, 3, etc.) gets 
added as-is. That's the else at the bottom:
pythonelse:
    result += char  # spaces, numbers, symbols → unchanged

4. Find the base
pythonbase = ord('A') if char.isupper() else ord('a')

ord() converts a character to its ASCII number
ord('A') = 65, ord('a') = 97

We need the base to handle uppercase and lowercase separately, 
so both stay in their own range after shifting.
Uppercase: A=65, B=66, C=67 ... Z=90
Lowercase: a=97, b=98, c=99 ... z=122

5. The encryption formula
pythonresult += chr((ord(char) - base + shift) % 26 + base)
Let's break it down piece by piece with char='H', shift=3:
pythonord(char)        # ord('H') = 72
- base           # 72 - 65  = 7      → position in alphabet (0=A, 7=H)
+ shift          # 7  + 3   = 10     → shifted position
% 26             # 10 % 26  = 10     → wrap around if > 25
+ base           # 10 + 65  = 75     → back to ASCII number
chr(75)          # → 'K'  ✅
The % 26 is the clever part — it wraps around the alphabet:
X + 3 = A  (not some character outside the alphabet)
Y + 3 = B
Z + 3 = C

Full Walkthrough — caesar_encrypt("Hi!", 3)
charisalpha?baseformularesultH✅65 (upper)(72-65+3)%26+65 = 
75Ki✅97 (lower)(105-97+3)%26+97 = 108l!❌—unchanged!
Output → "Kl!"

The Big Picture
For each character:
    ├── Letter? → convert to 0-25 position
    │             → add shift
    │             → wrap around with % 26
    │             → convert back to character
    │
    └── Not a letter? → keep it unchanged'''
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
'''Thank you!async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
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
    return CHOOSE_ACTIONCould you please explain this code ?Show more3:12 AMstart Function — Explained
Function Signature
pythonasync def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
PartMeaningasync defThis is an asynchronous function (can pause and wait without freezing the bot)update: UpdateThe incoming event from Telegram (contains message, user info, etc.)context: ContextTypes.DEFAULT_TYPEExtra bot data and utilities provided automatically-> intReturns an integer — which is a conversation state (CHOOSE_ACTION = 0)

1. Building the Keyboard
pythonkeyboard = [
    [
        InlineKeyboardButton("🔒 Encrypt", callback_data="encrypt"),
        InlineKeyboardButton("🔓 Decrypt", callback_data="decrypt"),
    ]
]
This is a list of lists — think of it as rows and columns:
[ row1[ button1, button2 ] ]
So both buttons appear side by side in one row:
| 🔒 Encrypt | 🔓 Decrypt |
Each InlineKeyboardButton has two parts:
PartMeaning"🔒 Encrypt"The text the user sees on the buttoncallback_data="encrypt"The hidden value sent to your bot when clicked
When a user clicks 🔒 Encrypt, your bot receives "encrypt" behind the scenes — you never see it, but your CallbackQueryHandler catches it.

2. Sending the Message
pythonawait update.message.reply_text(
    "👋 Welcome to *Caesar Cipher Bot!*\n\n"
    "I can encrypt or decrypt messages using the Caesar cipher.\n\n"
    "Choose an action:",
    parse_mode="Markdown",
    reply_markup=InlineKeyboardMarkup(keyboard),
)
Breaking down each part:
The text:
python"👋 Welcome to *Caesar Cipher Bot!*\n\n"
"I can encrypt or decrypt messages using Caesar cipher.\n\n"
"Choose an action:"

*text* → bold in Markdown
\n\n → double line break (empty line)
Python automatically joins string literals written side by side

parse_mode="Markdown" → tells Telegram to format the text, so *bold* actually renders as bold
reply_markup=InlineKeyboardMarkup(keyboard) → wraps your keyboard list into a proper Telegram keyboard object and attaches it to the message
await → since this sends a network request to Telegram's servers, we await it — meaning "pause here until Telegram confirms it was sent, then continue"

3. Returning the State
pythonreturn CHOOSE_ACTION
This tells ConversationHandler what state the conversation is now in — so it knows what to expect from the user next:
User typed /start
      ↓
start() runs → sends welcome message + buttons
      ↓
returns CHOOSE_ACTION (0)
      ↓
ConversationHandler now waits for a button click

The Big Picture — What the User Sees
User:  /start

Bot:   👋 Welcome to Caesar Cipher Bot!

       I can encrypt or decrypt messages
       using the Caesar cipher.

       Choose an action:
       | 🔒 Encrypt | 🔓 Decrypt |
And behind the scenes, the conversation is now sitting in state CHOOSE_ACTION, patiently waiting for the user to press a button.Thank you! What is ConversationHandler , could you please give short answer?4:03 AMConversationHandler — In Short
It's a state machine that tracks where a user is in a multi-step conversation and routes their input to the right function based on the current state.
/start → [CHOOSE_ACTION] → button click → [WAIT_MESSAGE] → text → [WAIT_SHIFT] → number → Done ✅
Think of it like a flowchart manager — at each step it knows:

What state the user is currently in
What input to expect
Which function to call next

Without it, your bot would have no memory of what step the user is on — every message would feel like the first one.Thank you!CHOOSE_ACTION, WAIT_MESSAGE, WAIT_SHIFT = range(3)Could you please give short explanation? Can I consider this as a (enum in context of C#) ?4:07 AMYes! It's essentially the same concept as a C# enum.
csharp// C#
enum ConversationState {
    ChooseAction = 0,
    WaitMessage  = 1,
    WaitShift    = 2,
}
python# Python equivalent
CHOOSE_ACTION, WAIT_MESSAGE, WAIT_SHIFT = range(3)
# Same as: 0, 1, 2
The only real difference is that Python doesn't have a built-in enum keyword for this pattern — so developers just use range() as a quick and clean shortcut to assign sequential integers to named constants.
The purpose is identical — replace meaningless numbers with readable names that represent states/categories.

Python actually does have an Enum class if you want the full C# experience, but range() is the common shortcut in Telegram bots specifically.'''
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
'''## `button_handler` Function — Explained

### Function Signature
```python
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
```
Same pattern as `start` — async function, receives `update` and `context`, returns a conversation state integer.

---

### 1. Capturing the Button Click
```python
query = update.callback_query
await query.answer()
```
- `update.callback_query` — when a user clicks an inline button, Telegram wraps that event in a `callback_query` object. We store it in `query` for convenience.
- `await query.answer()` — this is a **required acknowledgment** sent back to Telegram. Without it, the button shows a loading spinner forever. It tells Telegram *"yes, we received the click"*. You can optionally show a small popup:
```python
await query.answer("Got it!")  # shows a small toast notification
```

---

### 2. Saving the User's Choice
```python
context.user_data["action"] = query.data   # "encrypt" or "decrypt"
```
- `query.data` — this is the `callback_data` value from the button the user clicked. Remember from `start()`:
```python
InlineKeyboardButton("🔒 Encrypt", callback_data="encrypt")
#                                                  ↑
#                                          this is query.data
```
- `context.user_data` — a **dictionary that persists across the conversation** for this specific user. Think of it as temporary memory:
```python
context.user_data["action"] = "encrypt"  # saved here
# ... later in another function ...
action = context.user_data["action"]     # retrieved here
```

---

### 3. Preparing the Label
```python
action_label = "encrypt" if query.data == "encrypt" else "decrypt"
```
This is a Python **ternary operator** — same as C#:
```csharp
// C#
string actionLabel = query.Data == "encrypt" ? "encrypt" : "decrypt";
```
In this specific code it's a bit redundant since `query.data` is already `"encrypt"` or `"decrypt"`, but it makes the intent explicit and readable.

---

### 4. Editing the Message
```python
await query.edit_message_text(
    f"You chose to *{action_label}* a message.\n\n"
    "✏️ Please send me the message:",
    parse_mode="Markdown",
)
```
- `query.edit_message_text()` — instead of sending a **new** message, this **replaces** the existing button message. So the buttons disappear and are replaced with the prompt text. The chat looks clean:
```
Before click:          After click:
| 🔒 Encrypt |    →   You chose to encrypt a message.
| 🔓 Decrypt |
                       ✏️ Please send me the message:
```
- `f"..."` — an **f-string**, lets you embed variables directly inside the string with `{}`
- `*{action_label}*` — wraps the action in Markdown bold

---

### 5. Returning the State
```python
return WAIT_MESSAGE
```
Moves the conversation to the next state — `ConversationHandler` now knows to expect a **text message** from the user next.

---

### The Big Picture
```
User clicks "🔒 Encrypt"
        ↓
query.answer()        → acknowledge the click (removes spinner)
query.data            → "encrypt"
context.user_data     → saves "encrypt" for later functions
query.edit_message_text → replaces buttons with a text prompt
        ↓
returns WAIT_MESSAGE  → bot now waits for the user's message
```
'''
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Handle Encrypt / Decrypt button press."""
    query = update.callback_query
    await query.answer("Это сообщение появится когда я нажму одну из кнопок.")#а можно оставить пустым
    context.user_data["action"] = query.data   # "encrypt" or "decrypt"
    action_label = "encrypt" if query.data == "encrypt" else "decrypt"
    await query.edit_message_text(
        f"You chose to *{action_label}* a message.\n\n"
        "✏️ Please send me the message:",
        parse_mode="Markdown",
    )
    return WAIT_MESSAGE
'''receive_message Function — Explained
Purpose
This function runs when the user sends their text message to encrypt/decrypt. It saves the message and asks for the shift number.

1. Saving the User's Message
pythoncontext.user_data["message"] = update.message.text

update.message.text — the actual text the user just typed and sent
Saves it into context.user_data dictionary for later use

So now context.user_data holds:
python{
    "action":  "encrypt",   # saved in button_handler
    "message": "Hello World" # saved here ← 
}
Think of context.user_data as a growing backpack — each function adds something to it, and the final function uses everything collected.

2. Asking for the Shift Number
pythonawait update.message.reply_text(
    "🔢 Now send me the *shift number* (1–25):",
    parse_mode="Markdown",
)
Simple reply asking the user for the next piece of information needed — the shift value for the Caesar cipher.
Note that this time there's no inline keyboard — just plain text, because we expect the user to type a number.

3. Returning the State
pythonreturn WAIT_SHIFT
Moves the conversation to the final state — ConversationHandler now expects a shift number from the user next.

The Big Picture — Conversation So Far
/start
  ↓
[CHOOSE_ACTION] → user clicks "🔒 Encrypt"
  ↓
button_handler  → saves "encrypt", asks for message
  ↓
[WAIT_MESSAGE]  → user types "Hello World"
  ↓
receive_message → saves "Hello World", asks for shift   ← we are here
  ↓
[WAIT_SHIFT]    → waiting for shift number...
This function is the middle step — it's a simple bridge that collects the message and moves the conversation forward.'''
async def receive_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Store the user's message and ask for the shift value."""
    context.user_data["message"] = update.message.text
    await update.message.reply_text(
        "🔢 Now send me the *shift number* (1–25):",
        parse_mode="Markdown",
    )
    return WAIT_SHIFT
'''## `receive_shift` Function — Explained

### Purpose
This is the **final step** of the conversation — it receives the shift number, validates it, applies the cipher, shows the result, and offers to start again.

---

### 1. Getting the Input
```python
text = update.message.text.strip()
```
- `update.message.text` — what the user typed
- `.strip()` — removes any accidental spaces or newlines from both ends:
```python
"  3  "  →  "3"
"3\n"    →  "3"
```

---

### 2. Validating the Shift
```python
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
```
This is a **try/except** block — same as C#'s `try/catch`:

| Scenario | What happens |
|---|---|
| User sends `"abc"` | `int("abc")` fails → jumps to `except` |
| User sends `"50"` | `int("50")` = 50, but `1 <= 50 <= 25` is False → `raise ValueError` → jumps to `except` |
| User sends `"3"` | `int("3")` = 3, `1 <= 3 <= 25` is True → continues normally ✅ |

The clever part is `return WAIT_SHIFT` inside the `except` — it keeps the conversation **in the same state** and asks again, instead of crashing or moving forward with bad data.

---

### 3. Retrieving Saved Data
```python
action  = context.user_data["action"]
message = context.user_data["message"]
```
Pulls everything saved earlier from the **backpack**:
```python
{
    "action":  "encrypt",      # from button_handler
    "message": "Hello World",  # from receive_message
}
```

---

### 4. Applying the Cipher
```python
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
```
Based on the saved `action`, it either encrypts or decrypts. Along with the result, it also prepares **labels and emojis** that will make the output message dynamic and clear:

| action | label_in | label_out | emoji_in | emoji_out |
|---|---|---|---|---|
| `"encrypt"` | `"Original"` | `"Encrypted"` | 📝 | 🔒 |
| `"decrypt"` | `"Encrypted"` | `"Decrypted"` | 🔒 | 📝 |

---

### 5. Showing the Result
```python
await update.message.reply_text(
    f"{emoji_in} *{label_in}:*  `{message}`\n"
    f"🔢 *Shift:*  `{shift}`\n"
    f"{emoji_out} *{label_out}:*  `{result}`",
    parse_mode="Markdown",
)
```
- `` `text` `` — backticks render as **monospace/code font** in Markdown
- `*text*` — renders as **bold**

For encrypt with `"Hello World"`, shift `3` the output looks like:
```
📝 Original:   Hello World
🔢 Shift:      3
🔒 Encrypted:  Khoor Zruog
```

---

### 6. Offering to Start Again
```python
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
```
After showing the result, it brings back the **same buttons from `start()`** and returns `CHOOSE_ACTION` — resetting the conversation back to the beginning without the user needing to type `/start` again.

---

### The Big Picture — Full Conversation Flow
```
/start
  ↓
[CHOOSE_ACTION] → user clicks "🔒 Encrypt"
  ↓
button_handler  → saves "encrypt", asks for message
  ↓
[WAIT_MESSAGE]  → user types "Hello World"
  ↓
receive_message → saves "Hello World", asks for shift
  ↓
[WAIT_SHIFT]    → user types "3"
  ↓
receive_shift   → validates "3" ✅
                → retrieves "encrypt" + "Hello World"
                → caesar_encrypt("Hello World", 3)
                → shows result "Khoor Zruog"
                → shows buttons again
  ↓
[CHOOSE_ACTION] → loop back to beginning ♻️
```'''
async def receive_shift(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Apply cipher and return result, then offer to go again."""
    text = update.message.text.strip()
    # Validate shift
    try:
        shift = int(text)
        '''It's actually **AND** — Python chains comparisons automatically.

---

### What Python actually does
```python
(1 <= shift <= 25)
# Python expands this to:
(1 <= shift) and (shift <= 25)
```

So **both** conditions must be `True` at the same time.

---

### Proof with examples

| shift | `1 <= shift` | `shift <= 25` | AND result |
|---|---|---|---|
| `13` | `True` | `True` | `True` ✅ |
| `0` | `False` | `True` | `False` ❌ |
| `26` | `True` | `False` | `False` ❌ |
| `-5` | `False` | `True` | `False` ❌ |

---

### C# Equivalent
Python's chained comparison doesn't exist in C#, you'd write it explicitly:
```csharp
// C#
if (shift >= 1 && shift <= 25)

// Python equivalent
if 1 <= shift <= 25
```

Same logic, Python just lets you write it in a cleaner, more **mathematical** way — just like you'd write it on paper:
```
1 ≤ shift ≤ 25
```'''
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
'''## `cancel` Function — Explained

### Purpose
This function runs when the user types `/cancel` at any point during the conversation — it **cleanly exits** the conversation flow.

---

### 1. Sending the Goodbye Message
```python
await update.message.reply_text(
    "👋 Cancelled. Send /start to begin again."
)
```
Simple reply — no Markdown, no buttons. Just a plain message telling the user the conversation was cancelled and how to restart.

---

### 2. Returning the Special End State
```python
return ConversationHandler.END
```
This is the key part. `ConversationHandler.END` is a **special constant** built into `telegram.ext` — it equals `-1`:

```python
ConversationHandler.END = -1  # defined internally by the library
```

It tells `ConversationHandler` to **completely exit and clean up** the conversation for this user. After this:
- No state is active
- No handler is listening
- `context.user_data` gets cleared
- The conversation is dead until `/start` is called again

---

### How `/cancel` Gets Registered
This function doesn't work alone — it needs to be registered in `ConversationHandler` as a `cancel` command. It typically looks like this:

```python
ConversationHandler(
    entry_points=[CommandHandler("start", start)],
    states={
        CHOOSE_ACTION: [...],
        WAIT_MESSAGE:  [...],
        WAIT_SHIFT:    [...],
    },
    fallbacks=[CommandHandler("cancel", cancel)]  # ← registered here
)
```

`fallbacks` means — **"if the user sends this command at ANY state, run this function"**. So `/cancel` works whether the user is at `CHOOSE_ACTION`, `WAIT_MESSAGE`, or `WAIT_SHIFT`.

---

### The Big Picture
```
User types /cancel  (at any point in conversation)
        ↓
cancel() runs
        ↓
Bot replies "👋 Cancelled..."
        ↓
returns ConversationHandler.END (-1)
        ↓
ConversationHandler cleans up all state
        ↓
Conversation is completely reset
```

| Return value | Meaning |
|---|---|
| `CHOOSE_ACTION (0)` | Move to this state |
| `WAIT_MESSAGE (1)` | Move to this state |
| `WAIT_SHIFT (2)` | Move to this state |
| `ConversationHandler.END (-1)` | **Exit conversation entirely** |'''
async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
    """Cancel and end the conversation."""
    await update.message.reply_text(
        "👋 Cancelled. Send /start to begin again."
    )
    return ConversationHandler.END
# Main 
'''## `main` Function — Explained

### 1. Building the Application
```python
app = Application.builder().token(BOT_TOKEN).build()
```
This is a **builder pattern** — chained method calls that configure and create the bot:

```
Application.builder()   → creates a builder object
.token(BOT_TOKEN)       → sets your bot's secret token
.build()                → finalizes and creates the Application instance
```
`BOT_TOKEN` is a string like `"123456:ABC-DEF..."` that you get from **@BotFather** on Telegram. It's how Telegram knows which bot is yours.

---

### 2. Building the ConversationHandler
```python
conv_handler = ConversationHandler(
    entry_points=[CommandHandler("start", start)],
    states={
        CHOOSE_ACTION: [CallbackQueryHandler(button_handler, pattern="^(encrypt|decrypt)$")],
        WAIT_MESSAGE:  [MessageHandler(filters.TEXT & ~filters.COMMAND, receive_message)],
        WAIT_SHIFT:    [MessageHandler(filters.TEXT & ~filters.COMMAND, receive_shift)],
    },
    fallbacks=[CommandHandler("cancel", cancel)],
)
```

It has 3 sections:

---

**`entry_points`**
```python
entry_points=[CommandHandler("start", start)]
```
Defines **how the conversation begins** — only `/start` can kick it off. Nothing else starts the flow.

---

**`states`**
Each state defines **what input it accepts** and **which function handles it**:

**State `CHOOSE_ACTION`:**
```python
CallbackQueryHandler(button_handler, pattern="^(encrypt|decrypt)$")
```
- Listens for **button clicks only**
- `pattern="^(encrypt|decrypt)$"` is a **regex** that only matches exactly `"encrypt"` or `"decrypt"` — nothing else triggers `button_handler`

```
^            → start of string
(encrypt|decrypt)  → exactly one of these two words
$            → end of string
```

**States `WAIT_MESSAGE` and `WAIT_SHIFT`:**
```python
MessageHandler(filters.TEXT & ~filters.COMMAND, receive_message)
MessageHandler(filters.TEXT & ~filters.COMMAND, receive_shift)
```
- `filters.TEXT` → only accept text messages
- `~filters.COMMAND` → the `~` means **NOT** — exclude messages that start with `/`
- `&` → **AND** — both conditions must be true

So combined: *"accept text messages that are NOT commands"*

```python
"Hello World"  → ✅ accepted  (text, not a command)
"3"            → ✅ accepted  (text, not a command)
"/start"       → ❌ rejected  (it's a command)
"/cancel"      → ❌ rejected  (it's a command, goes to fallbacks instead)
```

---

**`fallbacks`**
```python
fallbacks=[CommandHandler("cancel", cancel)]
```
A safety net — if the user sends `/cancel` at **any state**, it always runs `cancel()` and exits the conversation.

---

### 3. Registering the Handler
```python
app.add_handler(conv_handler)
```
Plugs the entire `ConversationHandler` into the bot engine. Without this line the bot would run but **ignore all messages**.

---

### 4. Starting the Bot
```python
logger.info("Bot is running...")
app.run_polling()
```
- `logger.info(...)` → logs a startup message to the console
- `run_polling()` → starts a loop that **constantly asks Telegram** *"any new updates?"* every few seconds — this is called **polling** as opposed to webhooks

---

### 5. Entry Point
```python
if __name__ == "__main__":
    main()
```
As we covered before — only runs `main()` if this file is **executed directly**, not imported.

---

### The Big Picture — Everything Connected
```
if __name__ == "__main__"
        ↓
      main()
        ↓
   app = Application    → bot engine created with your token
        ↓
   ConversationHandler
   ├── entry_points     → /start kicks off the conversation
   ├── states
   │   ├── CHOOSE_ACTION → waits for encrypt/decrypt button click
   │   ├── WAIT_MESSAGE  → waits for text (not a command)
   │   └── WAIT_SHIFT    → waits for text (not a command)
   └── fallbacks        → /cancel exits from any state
        ↓
   app.add_handler()    → plugs conversation into the engine
        ↓
   app.run_polling()    → bot goes live, listens forever ♾️
```

This `main()` function is the **assembly line** that wires every piece we've discussed together into a running bot.'''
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