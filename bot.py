import os
import re
import unicodedata

import discord
from discord.ext import commands


# ==========================================
# CONFIGURATION
# ==========================================

TOKEN = os.getenv("DISCORD_BOT_TOKEN")

ALLOWED_CHANNEL_ID = 1553381648425287792

REPLY_MESSAGE = (
    "The new update releases likely this week or next week :3"
)


# ==========================================
# UPDATE KEYWORDS
# ==========================================

KEYWORDS = [
    "2.209",
    "2 209",
    "2209",
    "2_209",
    "2-209",
    "2,209",

    "razy update",
    "razys update",
    "razy's update",
    "razy's new update",

    "new update",
    "next update",
    "gd update",
    "geometry dash update",

    "update release",
    "update releases",
    "when update",
    "when does it release",
    "when is it releasing",
    "release date",
    "coming out",
    "update coming",

    "when is 2.209",
    "when 2.209",
    "2.209 release",
    "2.209 releasing",
    "2.209 coming",
    "2.209 when",
]


# ==========================================
# UPDATE DETECTION
# ==========================================

def is_update_message(content):

    text = unicodedata.normalize(
        "NFKC",
        content.lower()
    )

    # Direct keyword matching
    if any(keyword in text for keyword in KEYWORDS):
        return True

    words = set(
        re.findall(r"[a-z0-9.]+", text)
    )

    update_context = {
        "update",
        "release",
        "releasing",
        "released",
        "coming",
        "when",
        "2209",
        "2.209",
    }

    game_context = {
        "razy",
        "razys",
        "geometry",
        "dash",
        "gd",
    }

    has_update = bool(words & update_context)

    has_game = bool(words & game_context)

    # Detect combinations of related terms
    if has_update and has_game:
        return True

    # Detect 2.209 with release-related wording
    if (
        "2.209" in text
        and has_update
    ):
        return True

    return False


# ==========================================
# BOT CLASS
# ==========================================

class UpdateDetector(commands.Bot):

    async def setup_hook(self):

        print("--------------------------------")
        print("Update Detector initialized.")
        print("Automatic message detection enabled.")
        print("--------------------------------")


intents = discord.Intents.default()

intents.message_content = True
intents.messages = True

bot = UpdateDetector(
    command_prefix="!",
    intents=intents
)


# ==========================================
# BOT READY
# ==========================================

@bot.event
async def on_ready():

    print("--------------------------------")
    print(f"Logged in as: {bot.user}")
    print(f"Bot ID: {bot.user.id}")
    print(f"Allowed channel: {ALLOWED_CHANNEL_ID}")
    print("Razy Update Detector is running!")
    print("--------------------------------")


# ==========================================
# MESSAGE DETECTION
# ==========================================

@bot.event
async def on_message(message):

    # Ignore bots
    if message.author.bot:
        return

    # Only monitor the configured channel
    if message.channel.id != ALLOWED_CHANNEL_ID:
        return

    # Check message content
    if is_update_message(message.content):

        try:

            await message.reply(
                REPLY_MESSAGE,
                mention_author=False
            )

            print("--------------------------------")
            print(f"Matched user: {message.author}")
            print(f"Message: {message.content}")
            print(f"Channel: {message.channel.id}")
            print("Automatic reply sent!")
            print("--------------------------------")

        except discord.HTTPException as error:

            print(
                f"Failed to send update reply: {error}"
            )

    await bot.process_commands(message)


# ==========================================
# ERROR HANDLING
# ==========================================

@bot.event
async def on_error(event, *args, **kwargs):

    print(f"Error in event: {event}")


# ==========================================
# START BOT
# ==========================================

if not TOKEN:

    raise RuntimeError(
        "DISCORD_BOT_TOKEN environment variable is missing!"
    )

bot.run(TOKEN)
