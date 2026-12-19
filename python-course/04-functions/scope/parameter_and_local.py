import os
os.system('cls')

"""
Exemplo 05 - Nível Fácil
Os PARÂMETROS também são variáveis locais: existem só durante a função.
"""

def dobrar(n):
    dobro = n * 2
    return dobro

print(dobrar(8)) # 16
# print(n) # Erro: NameError: name 'n' is not defined
