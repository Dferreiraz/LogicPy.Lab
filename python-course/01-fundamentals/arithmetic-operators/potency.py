import os
import math
os.system('cls')

# print(2 ** 3)   # -> 8
# print(2 ** 64)  # -> 18.446.744.073.709.551.616 quintilhões
# print(9 ** 0.5) # -> 3.0

pot1 = 2 ** 3
pot2 = 2 ** 64  
pot3 = 9 ** 0.5 

print("1° Potência:", pot1)
print("2° Potência:", pot2)
print("Raíz da 3° Potência:", pot3)

# ============================================================

# print(math.pow(2,3))
# print(math.pow(2,64))
# print(math.sqrt(9))

print()

base = 2
exp1 = 3
exp2 = 64
numero_raiz = 9

pot1 = math.pow(base, exp1)
pot2 = math.pow(base, exp2)
raiz = math.sqrt(numero_raiz)

print("1° Potência:", pot1)
print("2° Potência:", pot2)
print("Raíz da 3° Potência:", raiz)