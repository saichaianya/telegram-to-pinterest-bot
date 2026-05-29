from telethon import TelegramClient, events
import requests
import os

API_ID = int(os.getenv("API_ID"))
API_HASH = os.getenv("API_HASH")
BOT_TOKEN = os.getenv("BOT_TOKEN")
CHANNEL = os.getenv("CHANNEL")

client = TelegramClient('bot', API_ID, API_HASH).start(bot_token=BOT_TOKEN)

@client.on(events.NewMessage(chats=CHANNEL))
async def handler(event):
    if event.photo:
        file = await event.download_media()
        caption = event.text or "Best Deal 🔥"

        headers = {
            "Cookie": f"auth_token={os.getenv('PINTEREST_AUTH')}"
        }

        data = {
            "description": caption,
            "link": "https://www.amazon.in"
        }

        requests.post("https://www.pinterest.com/resource/PinResource/create/",
                      headers=headers, data=data)

client.run_until_disconnected()
