# Exemplo 10 - NÍVEL: avançado (para o nível da aula)
# Juntando tudo: tentar abrir um arquivo que pode NÃO existir,
# tratando o FileNotFoundError para o programa não quebrar.

import os
os.system('cls')

nome="inexistente.txt"

try:
    with open(nome,"r", encoding="utf-8") as arquivo:
        print(arquivo.read())
except FileNotFoundError:
    print(f"O arquivo '{nome}' não foi encontrado.")
    print("Verifique o nome e tente novamente.")
