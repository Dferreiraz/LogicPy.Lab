import os
os.system('cls')

"""
Exemplo 01 - Nível: Iniciante
Uma variável criada DENTRO de uma função é LOCAL: só existe
dentro do escopo.
"""

def mostrar():
    mensagem = "Olá de dentro da função!" # variável local
    print(mensagem)

mostrar()
# print(mensagem) # NameError: name 'mensagem' is not defined
