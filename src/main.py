'''
@Author: Miquéias Ferreira Dos Santos
@Date: 2026-07-02
'''

import discord
import settings.EnvManager as envManager
import controller.diceController as diceController

class client(discord.Client):
    def __init__(self, intents):
        super().__init__(intents=intents)

        self.useInChannel = set()
        self.callname = envManager.env_vars["BOT_NAME"]

    async def on_ready(self):
        print(f'Logged in as {self.user} (ID: {self.user.id}) 👍 ')
        print('------')

    async def on_message(self, message):
        if message.author == self.user:
            return

        if message.content.startswith(self.callname):
            command = message.content[len(self.callname):].strip().lower()

            if command.startswith('rolar'):
                await diceController.rolar(message, command.split()[1:])

intents = discord.Intents.default()
intents.message_content = True

client = client(intents=intents)
client.run(envManager.env_vars["DISCORD_TOKEN"])