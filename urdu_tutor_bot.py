import discord
import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Initialize OpenAI client
client = OpenAI(api_key=OPENAI_API_KEY)

# Set up Discord intents
intents = discord.Intents.default()
intents.message_content = True  # Required for reading messages

# Use discord.Client for simple prefix commands
bot = discord.Client(intents=intents)

@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")

@bot.event
async def on_message(message):
    # Ignore messages from the bot itself
    if message.author == bot.user:
        return

    # Ping test
    if message.content.lower() == "!ping":
        await message.channel.send("Pong! ✅")

    # Urdu teaching command
    if message.content.lower().startswith("!urdu"):
        prompt = message.content[6:].strip() or "Teach me an Urdu phrase."
        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": "You are a friendly Urdu teacher who explains meanings and pronunciation."},
                    {"role": "user", "content": prompt}
                ]
            )
            reply = response.choices[0].message.content
            await message.channel.send(reply)
        except Exception as e:
            await message.channel.send(f"❌ Error: {e}")

# Run the bot
bot.run(DISCORD_TOKEN)
