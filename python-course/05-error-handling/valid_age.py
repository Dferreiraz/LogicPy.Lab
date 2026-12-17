# Exemplo 12 - NÍVEL: fácil
# Repete a pergunta até receber uma idade válida (número).

import os
os.system('cls')

while True:
    try:
        idade = int(input("Idade: "))
        break
    except ValueError:
        print("Valor inválido, tente de novo.")
print(f"Você tem {idade} anos.")
