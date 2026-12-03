from discord.ext import commands
from discord.ext import tasks

from datetime import time
from zoneinfo import ZoneInfo

import json



# Cozi Server
ANNOUNCEMENT_CHANNEL_ID = 1575463302560219268 

class BookClub(commands.Cog):
	
	def __init__(self, bot):
		self.bot = bot
		self.status = None
		self.book = None

	async def cog_load(self):
		self.load_reading()
		self.reading_announcement.start()

	def load_reading(self):
		with open("reading_status.json") as f:
			self.status = json.load(f)

		with open(f"books/{self.status['book']}.json") as f:
			self.book = json.load(f)

	def save_status(self):
		with open("reading_status.json", "w") as f:
			json.dump(self.status, f, indent=4)

	async def cog_unload(self):
		self.reading_announcement.cancel()

	@commands.command()
	async def reading(self, ctx, command: str, command_2: int = None):
		match command:
			case "pause":
				self.status["paused"] = True
				self.save_status()
				await ctx.send("Reading schedule paused!")
			case "resume":
				self.status["paused"] = False
				self.save_status()
				await ctx.send("Reading scheduel resumed!")
			case "book":
				await ctx.send(f"We are currently reading: {self.book['title']}!")
			case "set_chapter":
				if command_2 is None:
					await ctx.send("Please specify a chapter!")
					return
				if not 0 <= command_2 < len(self.book["chapters"]):
					await ctx.send("Invalid chapter for this book!")
					return
				
				self.status["chapter_index"] = command_2
				self.save_status()
				
				chapter = self.book["chapters"][command_2]
				await ctx.send(f"We are now reading: Chapter {chapter['number']}: {chapter['title']}")
			case _:
				await ctx.send(f"Unknown command: {command}")
	
	# Task is executed at 8am daily
	@tasks.loop(time=time(8, 0, tzinfo=ZoneInfo("Europe/Berlin")))
	async def reading_announcement(self):
		if self.status["paused"]:
			return

		index = self.status["chapter_index"]
		if index >= len(self.book["chapters"]):
			return

		chapter = self.book["chapters"][index]		
		channel = self.bot.get_channel(ANNOUNCEMENT_CHANNEL_ID)			
		await channel.send(
			f"Good morning my little ponies! Today we are reading: " 
			f"** Chapter {chapter['number']}: {chapter['title']}** \n"
			f"This Chapter has {chapter['word_count']:,} words! Better get reading! \n"
			f"Remember to post your reflection in the respective forum post afterwards!"
		)
	
		self.status["chapter_index"] += 1
		self.save_status()

	# ensure bot is running and connected before executing task!
	@reading_announcement.before_loop
	async def before_announcement(self):
		await self.bot.wait_until_ready()

async def setup(bot):
	await bot.add_cog(BookClub(bot))
