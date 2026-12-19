# Exemplo 16 - NíVEL: Médio
# Lê várias notas e grava todas num arquivo, uma por linha.

import os
os.system('cls')

quantas = int(input("Quantas notas? "))
with open("notas.txt", "w", encoding="utf-8") as arq:
    for i in range(quantas):
        nota = input(f"Nota {i+1}: ")
        arq.write(nota + "\n")
print("Notas salvas em notas.txt")
