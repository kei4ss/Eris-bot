# Eris: Dice Discord Bot

Eris is a simple Discord bot written in Python (using `discord.py`) that lets players roll dice directly in a text channel — handy for tabletop RPG sessions and similar games.

## Requirements

- Python 3.10+ (the bundled virtual environment uses Python 3.14)
- A Discord bot application/token (create one at the [Discord Developer Portal](https://discord.com/developers/applications))
- The **Message Content Intent** enabled for your bot in the Developer Portal, since the bot reads message text to detect commands

## Project structure

```
dice-bot-discord/
├── src/
│   ├── main.py                     # Bot entry point and Discord event handling
│   ├── controller/
│   │   └── diceController.py       # Handles the "rolar" (roll) command
│   ├── service/
│   │   └── DiceService.py          # Core dice-rolling logic and validation
│   ├── settings/
│   │   └── EnvManager.py           # Loads environment variables (.env)
│   └── util/
│       └── MessageUtil.py          # Welcome and help message templates
├── requirements.txt
└── .env.example
```

## Setup

1. **Clone the repository** and move into the project folder:
   ```bash
   git clone <repository-url>
   cd dice-bot-discord
   ```

2. **Create and activate a virtual environment** (optional, but recommended if you don't want to reuse the one included in the repo):
   ```bash
   python -m venv .venv
   ```
   - Windows: `.venv\Scripts\activate`
   - macOS/Linux: `source .venv/bin/activate`

3. **Install the dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables.** Copy `.env.example` to `.env` and fill it in:
   ```bash
   cp .env.example .env
   ```
   | Variable | Required | Description |
   |---|---|---|
   | `DISCORD_TOKEN` | Yes | Your Discord bot's token |
   | `BOT_NAME` | No | The name/prefix used to call the bot (defaults to `!DiceBot` if not set) |

5. **Invite the bot** to your Discord server using the OAuth2 URL generator in the Developer Portal (with the `bot` scope and permission to read/send messages).

## Running the bot

From the project root, run:

```bash
python src/main.py
```

If everything is configured correctly, you should see a `Logged in as <bot name> (ID: ...)` message in the console, and the bot will come online in Discord.

## Commands

The bot listens for messages that start with its call name, which is `/` followed by the value of `BOT_NAME` (e.g. `/!DiceBot` if you use the default, or `/YourBotName` if you set a custom `BOT_NAME`).

| Command | Description | Example |
|---|---|---|
| `<callname> ajuda` | Shows the list of available commands. | `/!DiceBot ajuda` |
| `<callname> rolar <quantity> d<faces>` | Rolls the specified dice. `<quantity>` is optional and defaults to `1`. `<faces>` must be between 1 and 100. | `/!DiceBot rolar 2d6` (rolls two six-sided dice) <br> `/!DiceBot rolar d20` (rolls one twenty-sided die) |

When the bot joins a new server, it automatically posts a welcome message explaining how to call it and how to see the help command.

### Behavior notes

- Messages are currently in Portuguese (the bot's responses, e.g. "Você rolou...", "Resultado:", error messages, etc.), since that's the bot's original language — only this README has been translated to English.
- If the dice value is invalid (less than 1 or greater than 100), or the command format is wrong, the bot replies with an error message instead of crashing.
