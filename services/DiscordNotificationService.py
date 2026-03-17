import discord
import os
from dotenv import load_dotenv

load_dotenv()  # reads your .env file

def sendDiscordMessage(message):
    TOKEN = os.getenv("DISCORD_BOT_TOKEN")
    CHANNEL = int(os.getenv("DISCORD_CHANNEL"))

    intents = discord.Intents.default()
    client = discord.Client(intents=intents)

    @client.event
    async def on_ready():
        print(f'Logged in as {client.user}')
        channel = client.get_channel(CHANNEL)
        if channel:
            chunks = [message[i:i+2000] for i in range(0, len(message), 2000)]
            for chunk in chunks: # Discord has a 2000 char limit
                await channel.send(chunk)
        else:
            print("Channel not found")

        await client.close()

    client.run(TOKEN)