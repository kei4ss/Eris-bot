'''
@Author: Miquéias Ferreira Dos Santos
@Date: 2026-07-02
'''

import discord
import settings.EnvManager as envManager
import controller.diceController as diceController
import util.MessageUtil as messageUtil


# -----------------------------------
#  CLASSE PRINCIPAL
# -----------------------------------
class client(discord.Client):
    def __init__(self, intents):
        super().__init__(intents=intents)
        self.useInChannel = set()
        self.callname = "/" +envManager.env_vars["BOT_NAME"]

    # -----------------------------------
    #  FUNÇÕES AUXILIARES
    # -----------------------------------
    async def __welcome_message(self, channel, me):
        permission = channel.permissions_for(me)
        if permission.send_messages:
            await messageUtil.welcome_message(channel, self.callname)
            return True

    # -----------------------------------
    #  EVENTOS DO BOT
    # -----------------------------------
    async def on_ready(self):
        print(f'Logged in as {self.user} (ID: {self.user.id}) 👍 ')
        print('------')

    async def on_guild_join(self, guild):
        '''
        Dispara quando o bot entra em um servidor
        '''
        if guild.system_channel:
            if await self.__welcome_message(guild.system_channel, guild.me): return
        for channel in guild.text_channels:
            if await self.__welcome_message(channel, guild.me): return

    async def on_message(self, message):
        '''
        Dispara quando o bot recebe uma mensagem
        Comandos:
            - /rolar <quantidade> d<faces> - Rola os dados especificados.
            - /ajuda - Mostra a lista de comandos disponíveis.
        '''
        
        if message.author == self.user:
            return

        if message.content.startswith(self.callname):
            command = message.content[len(self.callname):].strip().lower()

            if command.startswith('rolar'):
                await diceController.rolar(message, command.split()[1:])
            
            if command.startswith('ajuda'):
                await messageUtil.help_message(message.channel, self.callname)
            

intents = discord.Intents.default()
intents.message_content = True

client = client(intents=intents)
client.run(envManager.env_vars["DISCORD_TOKEN"])