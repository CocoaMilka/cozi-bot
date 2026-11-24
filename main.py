import discord
from discord.ext import commands

from os import environ
from dotenv import load_dotenv


load_dotenv()

import plane_api

DISCORD_TOKEN = environ["DISCORD_TOKEN"]

# Discord setup stuffs
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.event
async def on_ready():
	print(f"Logged in as {bot.user}!! :3")
	# additional startup... json stuffs

@bot.command()
async def tasks(ctx):
	response = await plane_api.get_tasks()
	
	for task in response["results"]:
		await ctx.send(task["name"])

bot.run(DISCORD_TOKEN)
