async def welcome_message(channel, callname):
    await channel.send(
        f"Olá, mestres👋! Será um prazer ajudar vocês em seus jogos. 🤓\n"
        f"Para me chamar, basta digitar o meu nome: **{callname}** seguido do comando que deseja executar. \n"
        f"Se precisar ver os comandos disponíveis, digite **{callname} ajuda**. \n"
    )


async def help_message(channel, callname):
    await channel.send(
        f"Aqui segue está a lista de comandos disponíveis:\n \n"
        f"**{callname} ajuda** - Mostra esta mensagem de ajuda. \n"
        f"**{callname} rolar <quantidade> d<faces>** - Rola os dados especificados. \n"
        f"    Exemplo: **{callname} rolar 2d6** - Rola dois dados de seis faces. \n"
        f"    Exemplo: **{callname} rolar d20** - Rola um dado de vinte faces. \n"
    )