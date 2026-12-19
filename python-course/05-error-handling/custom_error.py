# Exemplo 18 - NIVEL: médio/avançado
# 'raise' permite DISPARAR UM ERRO DE PROPÓSITO QUANDO UMA REGRA É VIOLADA.

import os
os.system('cls')

def definir_idade(valor):
    if valor < 0:
        raise ValueError("Idade não pode ser negativa!")
    return valor

try:
    idade = definir_idade(-5)
except ValueError as e:
    print("Erro:",e)        #mostra a mensagem do raise
