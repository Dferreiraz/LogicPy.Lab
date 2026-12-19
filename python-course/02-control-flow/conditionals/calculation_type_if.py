import os
os.system('cls')

num1 = float(input("Digite um número: "))
num2 = float(input("Digite um número: "))
print("=" * 36)
tipo = input("Opções: + | - | * | /\nQual calculo quer fazer? ")
print("=" * 36)

if tipo == "+":
    resultado = num1 + num2
elif tipo == "-":
    resultado = num1 - num2
elif tipo == "*":
    resultado = num1 * num2
elif tipo == "/":
    resultado = num1 / num2
else:
    print("Número ou operação inválida")

print(f"O resultado do calculo é: {resultado}")

print("=" * 36)
