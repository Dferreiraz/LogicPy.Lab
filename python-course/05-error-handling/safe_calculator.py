# Exemplo 11 - NÍVEL: iniciante
# Uma divisão protegida contra os dois erros possíveis:
# texto no lugar de número (ValueError) e divisão por zero.

import os
os.system('cls')

try:
    a = float(input("Numerador: ")) 
    b = float(input("Denominador: "))
    print ("Resultado:", a / b)
except ValueError:
    print ("Digite apenas números.")
except ZeroDivisionError:
    print("Não dá para dividir por zero..") 