import os
os.system('cls')

""" 
Exemplo 06 - Nível: Médio
Funções diferentes podem LER a mesma variável global.
"""

TAXA = 0.10

def com_desconto(preco):
    return preco - preco * TAXA

def valor_desconto(preco):
    return preco * TAXA

print(f"Com desconto: {com_desconto(200)}")  # 180.0
print(f"Desconto de: {valor_desconto(200)}") # 20.0