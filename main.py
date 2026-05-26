import os
import requests
import asyncio
from dotenv import load_dotenv
from telethon import TelegramClient, events
from deep_translator import GoogleTranslator

# Load environment variables
load_dotenv()

def prompt_for_config():
    """Prompts the user for missing configuration and saves it to .env"""
    print("Welcome to Telegram to Discord Forwarder Setup!")
    print("It looks like this is your first time running or you are missing some config.")
    
    api_id = input("Enter your Telegram API ID (e.g., 2040): ").strip()
    api_hash = input("Enter your Telegram API HASH: ").strip()
    channel_id = input("Enter the Telegram Channel ID or Username to forward (e.g., @channelname): ").strip()
    webhook_url = input("Enter your Discord Webhook URL: ").strip()
    
    with open(".env", "w") as f:
        f.write(f"TG_API_ID={api_id}\n")
        f.write(f"TG_API_HASH={api_hash}\n")
        f.write(f"TG_CHANNEL_ID={channel_id}\n")
        f.write(f"DISCORD_WEBHOOK_URL={webhook_url}\n")
    
    print("Configuration saved to .env file!\n")
    # Reload the environment variables
    load_dotenv()

# Check required variables
if not all([os.getenv('TG_API_ID'), os.getenv('TG_API_HASH'), os.getenv('TG_CHANNEL_ID'), os.getenv('DISCORD_WEBHOOK_URL')]):
    prompt_for_config()

TG_API_ID = os.getenv('TG_API_ID')
TG_API_HASH = os.getenv('TG_API_HASH')
TG_CHANNEL_ID = os.getenv('TG_CHANNEL_ID')
DISCORD_WEBHOOK_URL = os.getenv('DISCORD_WEBHOOK_URL')

# Convert TG_CHANNEL_ID to integer if it's a number, otherwise keep it as string (username)
try:
    TG_CHANNEL_ID = int(TG_CHANNEL_ID)
except ValueError:
    pass

# Initialize the Telegram client
client = TelegramClient('session_name', int(TG_API_ID), TG_API_HASH)

def send_to_discord(message_text):
    """Sends a message to the Discord webhook."""
    data = {
        "content": message_text
    }
    try:
        response = requests.post(DISCORD_WEBHOOK_URL, json=data)
        response.raise_for_status()
        print("Message forwarded to Discord successfully.")
    except requests.exceptions.RequestException as e:
        print(f"Error sending message to Discord: {e}")

@client.on(events.NewMessage(chats=TG_CHANNEL_ID))
async def handler(event):
    """Handles new messages from the specified Telegram channel."""
    print(f"New message received from channel {TG_CHANNEL_ID}")
    message_text = event.message.message
    
    if message_text:
        try:
            # Translate English to Chinese
            translated_text = GoogleTranslator(source='auto', target='zh-CN').translate(message_text)
            
            # Format message with both English and Chinese
            formatted_message = f"**原文 (Original):**\n{message_text}\n\n**翻译 (Translation):**\n{translated_text}"
            
            send_to_discord(formatted_message)
        except Exception as e:
            print(f"Translation failed: {e}")
            # Fallback to sending just the original message if translation fails
            send_to_discord(message_text)
    else:
        print("Message text is empty (might be a media-only message).")

async def main():
    print("Starting Telegram to Discord forwarder...")
    await client.start()
    print(f"Listening for new messages in channel: {TG_CHANNEL_ID}")
    await client.run_until_disconnected()

if __name__ == '__main__':
    asyncio.run(main())
