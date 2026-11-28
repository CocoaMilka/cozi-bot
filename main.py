import discord
from discord.ext import commands

import pandas as pd
import asyncio

from os import environ
from dotenv import load_dotenv


load_dotenv()

# Modules
import plane_api

DISCORD_TOKEN = environ["DISCORD_TOKEN"]


names = {"cocoa": "b93ebabb-81d4-474d-8443-cb31b8ce2333", "cookie": "26cf0f14-4959-4af3-9a04-a3562c6e72e8", "tiz": "078ba16a-2d6b-456e-bb79-c943bb664e34"}

# Discord setup stuffs
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
	print(f"Logged in as {bot.user}!! :3")

# this is executed after bot 
async def main():
	async with bot:
		await bot.load_extension("cogs.bookclub")
		# await bot.load_extension("cogs.plane_api")
		await bot.start(environ["DISCORD_TOKEN"])

asyncio.run(main())
