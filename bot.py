import os
import re
import unicodedata

import discord
from discord.ext import commands
from dotenv import load_dotenv


# ============================================================
# CONFIGURATION
# ============================================================

load_dotenv()

TOKEN = os.getenv("DISCORD_BOT_TOKEN")

ALLOWED_CHANNEL_ID = 1553381648425287792
LOG_CHANNEL_ID = 1575864733163331755

UPDATE_REPLY = "The new update releases likely this week or next week :3"

DOWNGRADE_REPLY = (
    "Downgrade guide: https://beatacvr.github.io/downgrade/"
)

DOWNLOAD_REPLY = (
    "Download mod at <#1556313791153705091>"
)


# ============================================================
# UPDATE KEYWORDS
# ============================================================

UPDATE_KEYWORDS = [
    "2.209", "2 209", "2209", "2_209", "2-209", "2,209",
    "razy update", "razys update", "razy's update",
    "razy's new update",
    "new update", "next update", "gd update",
    "geometry dash update",
    "update release", "update releases",
    "when update", "when does it release",
    "when is it releasing", "release date",
    "coming out", "update coming",
    "when is 2.209", "when 2.209",
    "2.209 release", "2.209 releasing",
    "2.209 coming", "2.209 when",
]


# ============================================================
# DOWNGRADE KEYWORDS
# ============================================================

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


# ============================================================
# DOWNLOAD KEYWORDS
# ============================================================

DOWNLOAD_KEYWORDS = [

    # General download questions
    "where to download",
    "where can i download",
    "where do i download",
    "where download",
    "where is download",
    "where's the download",
    "where is the download",
    "where can i find the download",
    "how to download",
    "how do i download",
    "how can i download",
    "how do you download",
    "how to get",
    "how do i get",
    "how can i get",
    "where to get",
    "where can i get",
    "where do i get",

    # Mod downloads
    "download the mod",
    "download mod",
    "download mods",
    "mod download",
    "mod downloads",
    "where is the mod",
    "where's the mod",
    "where to get the mod",
    "how to get the mod",
    "how do i get the mod",
    "how can i get the mod",
    "where can i find the mod",
    "where do i find the mod",
    "how to install the mod",
    "where is mod download",
    "mod installation",

    # Razy mod
    "razy mod",
    "razy's mod",
    "razys mod",
    "download razy",
    "download razys",
    "download razy's",
    "where to download razy",
    "where to download razys",
    "how to download razy",
    "how to download razys",
    "how do i download razy",
    "how do i download razys",
    "where can i get razy",
    "where can i get razys",

    # Frame counter
    "razy frame counter",
    "razy's frame counter",
    "razys frame counter",
    "download frame counter",
    "download the frame counter",
    "download razys frame counter",
    "download razy frame counter",
    "how to download frame counter",
    "how to download razys frame counter",
    "how do i download frame counter",
    "how do i download razys frame counter",
    "where to download frame counter",
    "where to download razys frame counter",
    "where can i download frame counter",
    "where can i download razys frame counter",
    "where can i get frame counter",
    "where can i get razys frame counter",
    "where to get frame counter",
    "where to get razys frame counter",
    "how to get frame counter",
    "how do i get frame counter",
    "where is the frame counter",
    "where's the frame counter",
    "where can i find the frame counter",
    "where do i find the frame counter",
    "frame counter download",
    "frame counter mod",
    "framecounter download",
    "framecounter mod",

    # Short / casual wording
    "where download mod",
    "where download it",
    "where get mod",
    "how get mod",
    "how download mod",
    "how download razy",
    "how download frame counter",
    "anyone got the mod",
    "anyone have the mod",
    "anyone got frame counter",
    "anyone have frame counter",
    "need the mod",
    "need frame counter",
    "looking for the mod",
    "looking for frame counter",
    "got the download",
    "got a download",
    "where is it downloaded",
    "how to install razy",
    "how to install frame counter",

    # Geode version compatibility
    "is the mod up to the latest geode version",
    "is the mod up to date with geode",
    "is the mod updated for the latest geode",
    "is the mod compatible with the latest geode",
    "does the mod support the latest geode",
    "does the mod work with the latest geode",
    "is the mod compatible with geode",
    "is the mod updated for geode",
    "does the mod work on the latest geode version",
    "does the mod support the newest geode version",
    "is the mod up to date",
    "is the mod updated",
    "is the mod outdated",
    "mod geode compatibility",
    "geode compatibility",
    "latest geode version",
    "newest geode version",
    "latest version of geode",
    "newest version of geode",
    "does it work with the latest geode",
    "does it work on the latest geode",
    "does it support the latest geode",
    "does it support the newest geode",
    "will the mod work with geode",
    "will the mod work on geode",
    "mod supported geode version",
    "what geode version does the mod support",
    "what version of geode does the mod support",
    "which geode version does the mod support",
    "what geode version is supported",
    "mod not working on latest geode",
    "mod not compatible with geode",
    "mod doesn't work with geode",
    "mod doesnt work with geode",
    "geode update broke the mod",
    "does the latest geode update break the mod",
    "has the mod been updated for geode",
    "when will the mod support the latest geode",
    "when is the mod getting updated for geode",

]


# ============================================================
# TEXT NORMALIZATION
# ============================================================

def normalize_text(content):
    content = unicodedata.normalize("NFKC", content)
    return content.lower().strip()


# ============================================================
# MESSAGE DETECTION
# ============================================================

def is_download_message(content):
    text = normalize_text(content)

    return any(
        keyword in text
        for keyword in DOWNLOAD_KEYWORDS
    )


def is_downgrade_message(content):
    text = normalize_text(content)

    return any(
        keyword in text
        for keyword in DOWNGRADE_KEYWORDS
    )


def is_update_message(content):
    text = normalize_text(content)

    if any(keyword in text for keyword in UPDATE_KEYWORDS):
        return True

    context_words = [
        "update",
        "release",
        "releasing",
        "released",
        "coming",
        "when",
        "2209",
        "2.209",
    ]

    game_words = [
        "razy",
        "razys",
        "geometry",
        "dash",
        "gd",
    ]

    has_context = any(
        word in text
        for word in context_words
    )

    has_game_context = any(
        word in text
        for word in game_words
    )

    return has_context and has_game_context


# ============================================================
# BOT CLASS
# ============================================================

class UpdateDetector(commands.Bot):

    async def setup_hook(self):
        print("Update detector systems enabled.")


# ============================================================
# INTENTS
# ============================================================

intents = discord.Intents.default()

intents.message_content = True
intents.messages = True

bot = UpdateDetector(
    command_prefix="!",
    intents=intents
)


# ============================================================
# LOGGING
# ============================================================

async def send_log(embed):

    try:
        channel = bot.get_channel(LOG_CHANNEL_ID)

        if channel is None:
            channel = await bot.fetch_channel(LOG_CHANNEL_ID)

        await channel.send(embed=embed)

    except discord.Forbidden:
        print(
            "Logging failed: Missing Permissions. "
            "Give the bot View Channel, Send Messages "
            "and Embed Links permissions in the log channel."
        )

    except discord.HTTPException as error:
        print(f"Logging failed: {error}")

    except Exception as error:
        print(f"Unexpected logging error: {error}")


async def log_detection(message, detection_type):

    embed = discord.Embed(
        title="Message Detection",
        color=discord.Color.blue(),
        timestamp=discord.utils.utcnow()
    )

    embed.add_field(
        name="Detection Type",
        value=detection_type,
        inline=False
    )

    embed.add_field(
        name="User",
        value=f"{message.author.mention}\n`{message.author.id}`",
        inline=True
    )

    embed.add_field(
        name="Channel",
        value=message.channel.mention,
        inline=True
    )

    content = message.content or "[No text content]"

    if len(content) > 1000:
        content = content[:997] + "..."

    embed.add_field(
        name="Message",
        value=content,
        inline=False
    )

    embed.set_footer(
        text="Razy Update Detector"
    )

    await send_log(embed)


# ============================================================
# BOT STARTUP
# ============================================================

@bot.event
async def on_ready():

    print("=" * 50)
    print(f"Logged in as: {bot.user}")
    print(f"Bot ID: {bot.user.id}")
    print("Razy Update Detector is running!")
    print("=" * 50)

    if not getattr(bot, "startup_logged", False):

        bot.startup_logged = True

        embed = discord.Embed(
            title="Bot Online",
            description="Razy Update Detector is now running!",
            color=discord.Color.green(),
            timestamp=discord.utils.utcnow()
        )

        embed.add_field(
            name="Bot",
            value=f"{bot.user} (`{bot.user.id}`)",
            inline=False
        )

        embed.add_field(
            name="Monitored Channel",
            value=f"<#{ALLOWED_CHANNEL_ID}>",
            inline=True
        )

        embed.add_field(
            name="Logging Channel",
            value=f"<#{LOG_CHANNEL_ID}>",
            inline=True
        )

        embed.set_footer(
            text="Razy Update Detector"
        )

        await send_log(embed)


# ============================================================
# MESSAGE HANDLER
# ============================================================

@bot.event
async def on_message(message):

    if message.author.bot:
        return

    # Only monitor the configured channel
    if message.channel.id != ALLOWED_CHANNEL_ID:
        await bot.process_commands(message)
        return

    content = message.content

    # Priority 1: Download questions
    if is_download_message(content):

        await message.reply(
            DOWNLOAD_REPLY,
            mention_author=False
        )

        print(
            f"[DOWNLOAD] {message.author} | {content}"
        )

        await log_detection(
            message,
            "Download Question"
        )

    # Priority 2: Downgrade questions
    elif is_downgrade_message(content):

        await message.reply(
            DOWNGRADE_REPLY,
            mention_author=False
        )

        print(
            f"[DOWNGRADE] {message.author} | {content}"
        )

        await log_detection(
            message,
            "Downgrade Question"
        )

    # Priority 3: Update questions
    elif is_update_message(content):

        await message.reply(
            UPDATE_REPLY,
            mention_author=False
        )

        print(
            f"[UPDATE] {message.author} | {content}"
        )

        await log_detection(
            message,
            "Update Question"
        )

    await bot.process_commands(message)


# ============================================================
# ERROR HANDLER
# ============================================================

@bot.event
async def on_error(event, *args, **kwargs):

    print(f"Error in event: {event}")


# ============================================================
# START BOT
# ============================================================

if not TOKEN:

    raise RuntimeError(
        "DISCORD_BOT_TOKEN is missing! "
        "Check that your .env file exists and contains the token."
    )


bot.run(TOKEN)
