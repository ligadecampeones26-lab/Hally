
import discord
from discord.ext import commands
import os

intents = discord.Intents.default()
intents.members = True

bot = commands.Bot(
    command_prefix="!",
    intents=intents
)

@bot.event
async def on_ready():
    print(f"HALLY está activo: {bot.user}")

@bot.event
async def on_disconnect():
    print("HALLY se desconectó")

bot.run(os.environ["DISCORD_TOKEN"])
