import discord
import os
import json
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
intents.message_content = True  # Required to read messages

# Use discord.Client for simple prefix commands
bot = discord.Client(intents=intents)

# File to store memory
MEMORY_FILE = "memory.json"

# Load memory from file if it exists
try:
    with open(MEMORY_FILE, "r") as f:
        user_memory = json.load(f)
except FileNotFoundError:
    user_memory = {}

# Save memory to file
def save_memory():
    with open(MEMORY_FILE, "w") as f:
        json.dump(user_memory, f)

@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")

@bot.event
async def on_message(message):
    # Ignore messages from the bot itself
    if message.author == bot.user:
        return

    user_id = str(message.author.id)

    # Ping test
    if message.content.lower() == "!ping":
        await message.channel.send("Pong! ✅")

    # Urdu teaching command with memory
    elif message.content.lower().startswith("!urdu"):
        prompt = message.content[6:].strip() or "Teach me an Urdu phrase."
        
        # Retrieve user's previous conversation if exists
        history = user_memory.get(user_id, [])
        
        # Add new user prompt to history
        history.append({"role": "user", "content": prompt})

        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "system", "content": "You are a friendly Urdu teacher who explains meanings and pronunciation."}] + history
            )
            
            reply = response.choices[0].message.content
            
            # Add bot's reply to history and save
            history.append({"role": "assistant", "content": reply})
            user_memory[user_id] = history
            save_memory()

            await message.channel.send(reply)
        except Exception as e:
            await message.channel.send(f"❌ Error: {e}")

# Run the bot
bot.run(DISCORD_TOKEN)
