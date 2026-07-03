from random import randint

def checkDice(func):
    def wrapper(dice:int, quantity:int = 1):
        if dice < 1:
            raise ValueError("O valor do dado deve ser maior ou igual a 1.")
        elif dice > 100:
            raise ValueError("O valor do dado deve ser menor ou igual a 100.")
        
        return func(dice, quantity)
    return wrapper


@checkDice
def rollDice(dice:int, quantity:int = 1)->list:
    results = []
    for _ in range(quantity):
        results.append(randint(1, dice))
    return results


def getParameters(parameters:list)->dict:
    result = {}
    
    result["quantity"] = int(parameters.pop(0)) if parameters and parameters[0].isdigit() else 1

    for param in parameters:
        if param.startswith("d"):
            if not param[1:].isdigit():
                raise ValueError("O valor do dado deve ser um número inteiro.")
            result["dice"] = int(param[1:]) 
    
    if "dice" not in result:
        raise ValueError("O valor do dado deve ser especificado no formato 'dX', onde X é o número de lados do dado.")
        
    return result