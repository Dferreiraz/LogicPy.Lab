# Exemplo 01 - NÍVEL: inciciante
# SEM tratamento: se o usuário digitar um texto onde se espera número,
# o programa QUEBRA (encerra com erro). Rode e digite "abc"para ver.

import os
os.system('cls')

idade = int(input("Sua idade: "))  # se não for número -> ValueError
print("Ano que vem:",idade + 1)


