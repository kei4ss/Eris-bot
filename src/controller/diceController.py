import service.DiceService as diceService

async def rolar(message, values):
    try:
        parameters = diceService.getParameters(values)
    except ValueError as e:
        await message.channel.send(e)
        return
    
    try:
        result = diceService.rollDice(parameters["dice"], parameters["quantity"])
        
        summaryMessage = f'📜 Você rolou {parameters["quantity"]} d{parameters["dice"]}. 📜'
        resultsMessage = f'🎲 Resultado: {
            " + ".join(str(r) for r in result) + " = " +str(sum(result)) if parameters["quantity"] > 1 
            else str(result[0])}'
        
        await message.channel.send("\n" + summaryMessage + "\n" + resultsMessage)
    except ValueError as e:
        await message.channel.send(f'Erro: {e}')