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

# Discord intents
intents = discord.Intents.default()
intents.message_content = True

bot = discord.Client(intents=intents)

@bot.event
async def on_ready():
    print(f"✅ Logged in as {bot.user}")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    content = message.content.strip()

    # Ping test
    if content.lower() == "!ping":
        await message.channel.send("Pong! ✅")
        return

    # Urdu teaching command
    if content.lower().startswith("!urdu"):
        prompt = content[6:].strip() or "Teach me an Urdu phrase."
        try:
            system_prompt = (
                "You are a friendly Urdu teacher. "
                "Respond ONLY in Romanized Urdu (Latin letters). "
                "Do NOT use Urdu script. "
                "For any sentence, break it down word by word and show the English meaning of each word. "
                "Also provide the full English translation of the sentence at the end. "
                "Keep it simple and clear for someone learning Urdu."
            )

            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": prompt}
                ]
            )

            reply = response.choices[0].message.content
            await message.channel.send(reply)

        except Exception as e:
            await message.channel.send(f"❌ Error: {e}")

    # English response for any other message
    else:
        try:
            system_prompt = (
                "You are a helpful assistant that replies in normal English. "
                "Respond clearly and politely to the user’s message."
            )

            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": content}
                ]
            )

            reply = response.choices[0].message.content
            await message.channel.send(reply)

        except Exception as e:
            await message.channel.send(f"❌ Error: {e}")

bot.run(DISCORD_TOKEN)
