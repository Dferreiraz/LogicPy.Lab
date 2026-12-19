import os
os.system('cls')

"""
Exemplo 08 - Nível: médio
Para REALMENTE alterar a global dentro da função, usamos a palavra 'global'.
(Use com parcimônia - veja a dica no e-book.)
"""

contador = 0

def incrementar():
    global contador # avisa: vou mexer na global
    contador += 1

incrementar()
incrementar()
print(f"Contador: {contador}") # 2
