# Exemplo 13 - NÍVEL: fácil
# Pergunta o nome e salva num arquivo de texto.

import os
os.system('cls')

nome = input("Seu nome: ")
with open("cadastro.txt", "w", encoding="utf-8") as arq:
    arq.write(nome + "\n")
print("Nome salvo em cadastro.txt")
