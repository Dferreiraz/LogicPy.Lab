import os
os.system('cls')

""" 
Exemplo 04 - Nível fácil
Uma variável local pode ter o mesmo nome de uma global.
dentro da função, vale a LOCAL, fora, continua valendo a GLOBAL.
"""

x = 100 # global

def teste():
    x = 99 # local (diferente da global!)
    print(f"Dentro: {x}") # 1

teste()
print(f"Fora: {x}")