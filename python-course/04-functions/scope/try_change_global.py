import os
os.system('cls')

"""
Exemplo 07 - Nível: Médio
Atribuir a uma variável DENTRO da função cria uma LOCAL nova,
mesmo que exista uma GLOBAL com o mesmo nome. A GLOBAL NÃO muda!
"""

contador = 0 # Global

def incrementar():
    contador = 1 # Cria uma LOCAL, não altera a GLOBAL.
    print(f"dentro: {contador}") # 1

incrementar()
print(f"Fora: {contador}")
