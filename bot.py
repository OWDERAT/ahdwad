import os
import re
import unicodedata

import discord
from discord.ext import commands
from dotenv import load_dotenv

load_dotenv()


# ==========================================
# CONFIGURATION
# ==========================================

TOKEN = os.getenv("DISCORD_BOT_TOKEN")

TOKEN = os.getenv("DISCORD_BOT_TOKEN")

ALLOWED_CHANNEL_ID = 1553381648425287792
LOG_CHANNEL_ID = 1575864733163331755

UPDATE_REPLY = (
    "The new update releases likely this week or next week :3"
)

DOWNGRADE_REPLY = (
    "Downgrade guide: https://beatacvr.github.io/downgrade/"
)

DOWNLOAD_REPLY = (
    "Download mod at <#1556313791153705091>"
)


# ==========================================
# UPDATE KEYWORDS
# ==========================================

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
# DOWNLOAD KEYWORDS
# ==========================================

DOWNLOAD_KEYWORDS = [
    "where to download",
    "where can i download",
    "where do i download",
    "where can i get",
    "download the mod",
    "download mod",
    "mod download",
    "mod downloads",
    "download link",
    "download links",
    "where is the download",
    "where is the mod",
    "where to get the mod",
    "how to get the mod",
    "how do i get the mod",
    "razy mod",
    "razy's mod",
    "razys mod",
    "razy frame counter",
    "razy's frame counter",
    "frame counter download",
    "frame counter mod",
    "download frame counter",
    "where to get frame counter",
    "where is the frame counter",
    "how to get frame counter",
    "where can i get frame counter",
    "where can i find the mod",
    "where can i find the frame counter",
    "mod link",
    "mods download",
]


# ==========================================
# TEXT NORMALIZATION
# ==========================================

def normalize_text(content):

    return unicodedata.normalize(
        "NFKC",
        content.lower()
    )


# ==========================================
# UPDATE DETECTION
# ==========================================

def is_update_message(content):

    text = normalize_text(content)

    if any(keyword in text for keyword in UPDATE_KEYWORDS):
        return True

    words = set(
        re.findall(r"[a-z0-9.]+", text)
    )

    update_context = {
        "update", "release", "releasing",
        "released", "coming", "when",
        "2209", "2.209"
    }

    game_context = {
        "razy", "razys", "geometry",
        "dash", "gd"
    }

    if words & update_context and words & game_context:
        return True

    if "2.209" in text and words & update_context:
        return True

    return False


# ==========================================
# DOWNGRADE DETECTION
# ==========================================

def is_downgrade_message(content):

    text = normalize_text(content)

    return any(
        keyword in text
        for keyword in DOWNGRADE_KEYWORDS
    )


# ==========================================
# DOWNLOAD DETECTION
# ==========================================

def is_download_message(content):

    text = normalize_text(content)

    return any(
        keyword in text
        for keyword in DOWNLOAD_KEYWORDS
    )


# ==========================================
# BOT CLASS
# ==========================================

class UpdateDetector(commands.Bot):

    async def setup_hook(self):

        print("--------------------------------")
        print("Update Detector initialized.")
        print("2.209 detection enabled.")
        print("Downgrade detection enabled.")
        print("Download detection enabled.")
        print("Logging enabled.")
        print("--------------------------------")


intents = discord.Intents.default()
intents.message_content = True
intents.messages = True

bot = UpdateDetector(
    command_prefix="!",
    intents=intents
)


# ==========================================
# LOGGING SYSTEM
# ==========================================

async def send_log(embed):

    try:

        channel = bot.get_channel(LOG_CHANNEL_ID)

        if channel is None:
            channel = await bot.fetch_channel(LOG_CHANNEL_ID)

        await channel.send(embed=embed)

    except discord.HTTPException as error:

        print(f"Logging failed: {error}")


async def log_detection(message, detection_type):

    embed = discord.Embed(
        title="Automatic Detection",
        color=discord.Color.blue(),
        timestamp=discord.utils.utcnow()
    )

    embed.add_field(
        name="Detection Type",
        value=detection_type,
        inline=True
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

    embed.add_field(
        name="Original Message",
        value=discord.utils.escape_markdown(
            message.content[:1000]
        ) or "*No text content*",
        inline=False
    )

    embed.set_footer(
        text="Razy Update Detector"
    )

    await send_log(embed)


# ==========================================
# BOT READY
# ==========================================

@bot.event
async def on_ready():

    print("--------------------------------")
    print(f"Logged in as: {bot.user}")
    print(f"Bot ID: {bot.user.id}")
    print(f"Allowed channel: {ALLOWED_CHANNEL_ID}")
    print(f"Logging channel: {LOG_CHANNEL_ID}")
    print("Razy Update Detector is running!")
    print("--------------------------------")

    if not getattr(bot, "startup_logged", False):

        embed = discord.Embed(
            title="Bot Online",
            description=(
                f"**Bot:** {bot.user.mention}\n"
                f"**Monitoring:** <#{ALLOWED_CHANNEL_ID}>\n"
                f"**Logging:** <#{LOG_CHANNEL_ID}>\n\n"
                "All detection systems are active."
            ),
            color=discord.Color.green(),
            timestamp=discord.utils.utcnow()
        )

        await send_log(embed)

        bot.startup_logged = True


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

    # Detection priority
    if is_download_message(content):

        reply = DOWNLOAD_REPLY
        detection_type = "Mod Download"

    elif is_downgrade_message(content):

        reply = DOWNGRADE_REPLY
        detection_type = "Downgrade"

    elif is_update_message(content):

        reply = UPDATE_REPLY
        detection_type = "2.209 Update"

    else:

        await bot.process_commands(message)
        return

    try:

        # Send permanent reply
        await message.reply(
            reply,
            mention_author=False
        )

        print("--------------------------------")
        print(f"Matched user: {message.author}")
        print(f"Detection: {detection_type}")
        print(f"Message: {content}")
        print("Automatic reply sent!")
        print("--------------------------------")

        # Log detection in logging channel
        await log_detection(
            message,
            detection_type
        )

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
