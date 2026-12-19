import os

os.system('cls')


def somar(a, b):
    print(f"Resultado: {a + b}")


def subtrair(a, b):
    print(f"Resultado: {a - b}")


def multiplicar(a, b):
    print(f"Resultado: {a * b}")


def dividir(a, b):
    if b == 0:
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
