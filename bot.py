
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

UPDATE_REPLY = (
    "The new update releases likely this week or next week :3"
)

DOWNGRADE_REPLY = (
    "Downgrade guide: https://beatacvr.github.io/downgrade/"
)

DELETE_DELAY = 4


# ==========================================
# UPDATE KEYWORDS
# ==========================================

UPDATE_KEYWORDS = [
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
# DOWNGRADE KEYWORDS
# ==========================================

DOWNGRADE_KEYWORDS = [
    "outdated",
    "downgrade",
    "downgrading",
    "how to downgrade",
    "downgrade gd",
    "downgrade geometry dash",
    "old version",
    "older version",
    "previous version",
    "2.2081",
    "2.208",
    "geode not working",
    "geode compatibility",
    "can't use geode",
    "cannot use geode",
    "gd version",
    "wrong version",
    "version mismatch",
    "how do i downgrade",
    "how can i downgrade",
    "gd is outdated",
    "geometry dash is outdated",
]


# ==========================================
# DETECTION FUNCTIONS
# ==========================================

def normalize_text(content):

    return unicodedata.normalize(
        "NFKC",
        content.lower()
    )


def is_update_message(content):

    text = normalize_text(content)

    if any(keyword in text for keyword in UPDATE_KEYWORDS):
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

    if (
        words & update_context
        and words & game_context
    ):
        return True

    if "2.209" in text and words & update_context:
        return True

    return False


def is_downgrade_message(content):

    text = normalize_text(content)

    if any(
        keyword in text
        for keyword in DOWNGRADE_KEYWORDS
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
        print("2.209 detection enabled.")
        print("Downgrade detection enabled.")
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

    # Only monitor configured channel
    if message.channel.id != ALLOWED_CHANNEL_ID:
        return

    content = message.content

    # Downgrade detection takes priority
    if is_downgrade_message(content):

        reply = DOWNGRADE_REPLY
        detection_type = "Downgrade"

    elif is_update_message(content):

        reply = UPDATE_REPLY
        detection_type = "2.209 Update"

    else:

        await bot.process_commands(message)
        return

    try:

        # Send automatic reply
        bot_message = await message.reply(
            reply,
            mention_author=False
        )

        print("--------------------------------")
        print(f"Matched user: {message.author}")
        print(f"Detection: {detection_type}")
        print(f"Message: {content}")
        print("Automatic reply sent!")
        print("--------------------------------")

        # Delete bot reply after 4 seconds
        await bot_message.delete(delay=DELETE_DELAY)

        print("Reply deleted after 4 seconds.")

    except discord.HTTPException as error:

        print(f"Discord error: {error}")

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
