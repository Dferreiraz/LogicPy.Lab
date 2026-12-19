# Exemplo 02 - NÍVEL: inciante
# Com try/except, o programa NÃO quebra: se der erro no try,
# o Python pela para o except e continua vivo.

import os
os.system('cls')

try:
    idade = int(input("Sua idade: "))
    print("Ano que ve:",idade + 1)
except ValueError:
    print("Esse não é um número válido")
