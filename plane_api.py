import aiohttp

from os import environ
from dotenv import load_dotenv

PLANE_TOKEN = environ["PLANE_API"]
BASE_URL = environ["PLANE_URL"] 
PROJECT_ID = environ["PLANE_PROJECT_ID"]

async def get_tasks():
	url = f"{BASE_URL}/workspaces/lilpip/projects/{PROJECT_ID}/issues/"
	headers = {"X-API-Key": PLANE_TOKEN}

	async with aiohttp.ClientSession() as session:
		async with session.get(url, headers=headers) as response:
			response.raise_for_status()
			return await response.json()
