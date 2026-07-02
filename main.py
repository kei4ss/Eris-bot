'''
@Author: Miquéias Ferreira Dos Santos
@Date: 2026-07-02
'''

import discord

class client(discord.Client):
    def __init__(self, intents):
        super().__init__(intents=intents)

        self.useInChannel = set()
        self.callname = "bebezinho"

    async def on_ready(self):
        print(f'Logged in as {self.user} (ID: {self.user.id})')
        print('------')

    async def on_message(self, message):
        if message.author == self.user:
            return

        if message.content.startswith(self.callname):
            msg = message.content[len(self.callname):].lstrip()
            
            # comandos independentes do canal
            match msg:
                case 'comandos':
                    await message.channel.send(f'Comandos disponíveis:\n- {self.callname} use esse canal\n- {self.callname} pare de usar esse canal\n- {self.callname} comandos')

                case 'use esse canal':
                    self.useInChannel.add(message.channel.id)
                    await message.channel.send(f'Agora estou usando este canal!')

                case 'pare de usar esse canal':
                    self.useInChannel.discard(message.channel.id)
                    await message.channel.send(f'Não estou mais usando este canal!')

                case _:
                    if not message.channel.id in self.useInChannel:
                        await message.channel.send(f'Não estou usando este canal! Use "{self.callname} use esse canal" para me fazer usar este canal.')
                        return
            
            # comandos dependentes do canal
            match msg:
                case 'você sabe o que fazer':
                    while True:
                        for i in range(5):
                            await message.channel.send(f'{"="*i}')

                case _:
                    await message.channel.send(f'Comando não reconhecido. Use "{self.callname} comandos" para ver os comandos disponíveis.')

intents = discord.Intents.default()
intents.message_content = True

client = client(intents=intents)
client.run("DISCORD_TOKEN")