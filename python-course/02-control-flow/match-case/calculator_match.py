import os
os.system('cls')

num1 = float(input("Digite um número: "))
num2 = float(input("Digite um número: "))
print("=" * 36)
tipo = input("Opções: + | - | * | /\nQual cálculo quer fazer? ")
print("=" * 36)

resultado = None
erro = ""

match tipo:
    case "+":
        resultado = num1 + num2
    case "-":
        resultado = num1 - num2
    case "*":
        resultado = num1 * num2
    case "/":
        if num2 == 0:
            erro = "Erro: não dá para dividir por 0."
        else:
            resultado = num1 / num2
    case _:
        erro = "Operação inválida."

if resultado is not None:
    print(f"O resultado do cálculo é: {resultado}")
else:
    print(erro)

print("=" * 36)
