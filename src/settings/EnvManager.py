import os
from dotenv import load_dotenv

load_dotenv()

env_vars = {
    "DISCORD_TOKEN": os.getenv("DISCORD_TOKEN"),
    "BOT_NAME": os.getenv("BOT_NAME") or "!DiceBot"  # Default bot name if not set in .env
}

# Mandatory environment variables
if not env_vars["DISCORD_TOKEN"]:
    raise ValueError("DISCORD_TOKEN is not set in the environment variables.")
