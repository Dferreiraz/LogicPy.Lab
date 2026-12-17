import os 
os.system('cls')

""" 
Exemplo 03 - Nível: Fácil
Uma variável criada FORA de todas as funções é GLOBAL.
As funçõesconseguem LER o valor dela.
"""

PI = 3.14159 # global

def area_circulo(raio):
    return PI * raio * raio # lê a global PI

print(area_circulo(5))
print(area_circulo(10))