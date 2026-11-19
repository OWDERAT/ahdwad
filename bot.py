
import os
import random

import discord
from discord.ext import commands
from discord import app_commands


# ==========================================
# CONFIGURATION
# ==========================================

TOKEN = os.getenv("DISCORD_BOT_TOKEN")

ALLOWED_CHANNEL_ID = 1563850189024792738

WHITELIST = {
    663328038649462784
}


# ==========================================
# ACTIVITIES
# ==========================================

ACTIVITIES = [
    "Larping to Gooning to Conix",
    "Doing Zoinbase calls",
    "Larping completeions",
    "Faking Geometry Dash completions",
    "Claiming to have beaten Avernus",
    "Larping about having a new hardest",
    "Fake verification claims",
    "Inventing impossible progress percentages",
    "Faking extreme demon records",
    "Claiming to have 100% on a level",
    "Larping about being a top player",
    "Making fake leaderboard claims",
    "Claiming to be a secret verifier",
    "Pretending to have beaten Tidal Wave",
    "Faking their Geometry Dash statistics",
    "Claiming to have 1k hours on Geometry Dash",
    "Pretending to be Razy's best friend",
    "Faking moderator permissions",
    "Larping about being Main Mod",
    "Making fake staff announcements",
    "Claiming to own the server",
    "Inventing fake Discord drama",
    "Pretending to have insider information",
    "Faking screenshots of conversations",
    "Claiming to have leaked information",
    "Pretending to be a Discord developer",
    "Larping about having admin",
    "Professional yapper activities",
    "Making up fake achievements",
    "Pretending to be famous",
    "Claiming to be rich",
    "Faking social status",
    "Inventing fake stories",
    "Larping about having connections",
    "Claiming everyone knows them",
    "Making outrageous claims with zero evidence",
    "Being a certified attention seeker",
    "Pretending to be mysterious",
    "Larping about having unlimited money",
    "Fake confidence allegations",
    "Claiming to have impossible statistics",
    "Professional delusion activities",
    "Saying 'trust me bro' without evidence",
    "Making fake promises",
    "Larping about being retired",
    "Pretending to be an OG",
    "Faking achievements for attention",
    "Claiming to have secret connections",
    "Acting like a celebrity",
    "Larping about being untouchable",
    "Making fake predictions",
    "Pretending to know everything",
    "Claiming to have a private jet",
    "Professional cap activities",
    "Larping about being undefeated",
    "Claiming to have infinite aura",
    "Making fake announcements"
]


# ==========================================
# RANK SYSTEM
# ==========================================

def get_rank(percentage):

    if percentage <= 10:
        return "Not a burger"

    elif percentage <= 25:
        return "Slight burger"

    elif percentage <= 40:
        return "Burger"

    elif percentage <= 60:
        return "Certified burger"

    elif percentage <= 75:
        return "Professional burger"

    elif percentage <= 90:
        return "Massive burger"

    elif percentage <= 99:
        return "Ultimate burger"

    return "BURGER FINAL BOSS"


# ==========================================
# BOT CLASS
# ==========================================

class LarpChecker(commands.Bot):

    async def setup_hook(self):

        synced = await self.tree.sync()

        print("--------------------------------")
        print(f"Synced {len(synced)} global commands.")
        print("Slash commands are ready!")
        print("--------------------------------")


intents = discord.Intents.default()

bot = LarpChecker(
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
    print("Larp Checker is running!")
    print("--------------------------------")


# ==========================================
# /LARP
# ==========================================

@bot.tree.command(
    name="larp",
    description="Check someone's random larp percentage."
)
@app_commands.describe(
    user="Who do you want to investigate?"
)
async def larp(
    interaction: discord.Interaction,
    user: discord.Member
):

    # Channel restriction with whitelist bypass
    if (
        interaction.channel_id != ALLOWED_CHANNEL_ID
        and interaction.user.id not in WHITELIST
    ):

        await interaction.response.send_message(
            f"This command can only be used in <#{ALLOWED_CHANNEL_ID}>!",
            ephemeral=True
        )

        return

    # Generate completely random results
    percentage = random.randint(0, 100)

    rank = get_rank(percentage)

    activity = random.choice(ACTIVITIES)

    # Progress bar
    filled = percentage // 10

    progress = (
        "█" * filled
        + "░" * (10 - filled)
    )

    # Embed colors
    if percentage >= 90:
        color = discord.Color.red()

    elif percentage >= 60:
        color = discord.Color.orange()

    else:
        color = discord.Color.green()

    # Create embed
    embed = discord.Embed(
        title="LARP DETECTOR",
        description=(
            f"**Investigated user:** {user.mention}\n\n"
            f"**Larp percentage:** `{percentage}%`\n"
            f"`{progress}`\n\n"
            f"**Burger status:** 🍔 {rank}\n\n"
            f"**Detected activity:**\n"
            f"・{activity}"
        ),
        color=color
    )

    embed.set_thumbnail(
        url=user.display_avatar.url
    )

    embed.set_footer(
        text="Larp Detector • 100% scientifically unverified"
    )

    await interaction.response.send_message(
        embed=embed
    )

    print(
        f"{interaction.user} checked {user} - {percentage}%"
    )


# ==========================================
# START BOT
# ==========================================

if not TOKEN:

    raise RuntimeError(
        "DISCORD_BOT_TOKEN environment variable is missing!"
    )

bot.run(TOKEN)
