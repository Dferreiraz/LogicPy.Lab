"""
import os
os.system('cls')

def somar(num1, num2):
    total = num1 + num2
    print(f"A soma dos valores é: {total}")
def subtrair(num1, num2):
    total = num1 - num2
    print(f"A subtração dos valores é: {total}")
    
somar(5, 10)
subtrair(5, 10)
"""

import os
os.system('cls')

def somar(a, b): 
    print(f"Resultado: {a + b}")
def subtrair(a, b): 
    print(f"Resultado: {a - b}")
def multiplicar(a, b): 
    print(f"Resultado: {a * b}")
def dividir(a, b):  
    if a == 0:
        print("Erro: divisão por 0.")
    elif b == 0:
        print("Erro: divisão por 0.")
    else:
        print(f"Resultado: {a / b}")

num1 = float(input("Número 1: "))
num2 = float(input("Número 2: "))
tipo = input("Operação (+ | - | * | /): ")

match tipo:
    case "+": 
        somar(num1, num2)
    case "-": 
        subtrair(num1, num2)
    case "*": 
        multiplicar(num1, num2)
    case "/": 
        dividir(num1, num2)
    case _: 
        print("Operação inválida.")