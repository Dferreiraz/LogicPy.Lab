import os
os.system('cls')

m1 = 51.50
m2 = 60.00
m3 = 80.00
m4 = 100.00

print("="*30)
print("\tEscola Tio Sam")
print("="*30)
print(
    "escola o nível: \n 1 para Nível I \n 2 para Nível II \n"
    " 3 para Nível III \n 4 para Nível IV"
)
print("="*30)

nivel = input("Digite o nível: ")
data = int(input("Digite a data do pagamento: "))

match nivel:
    case "1":
        if data == 1:
            mensalidade = m1-(m1*0.15)
            print(f"Valor a pagar: R${mensalidade:.2f}")
        elif data > 1 and data <= 5:
            mensalidade = m1-(m1*0.10)
            print(f"Valor a pagar: R${mensalidade:.2f}")
        elif data > 5 and data <= 10:
            mensalidade = m1-(m1*0.389)
            print(f"Valor a pagar: R${mensalidade:.2f}")
        else:
            print(f"Valor a pagar: R${m1}")
    case "2":
        if data == 1:
            mensalidade = m2-(m2*0.15)
            print(f"Valor a pagar: R${mensalidade:.2f}")
        elif data > 1 and data <= 5:
            mensalidade = m2-(m2*0.10)
            print(f"Valor a pagar: R${mensalidade:.2f}")
        elif data > 5 and data <= 10:
            mensalidade = m2-(m2*0.389)
            print(f"Valor a pagar: R${mensalidade:.2f}")
        else:
            print(f"Valor a pagar: R${m2}")
    case "3":
        if data == 1:
            mensalidade = m3-(m3*0.15)
            print(f"Valor a pagar: R${mensalidade:.2f}")
        elif data > 1 and data <= 5:
            mensalidade = m3-(m3*0.10)
            print(f"Valor a pagar: R${mensalidade:.2f}")
        elif data > 5 and data <= 10:
            mensalidade = m3-(m3*0.389)
            print(f"Valor a pagar: R${mensalidade:.2f}")
        else:
            print(f"Valor a pagar: R${m3}")
    case "4":
        if data == 1:
            mensalidade = m4-(m4*0.15)
            print(f"Valor a pagar: R${mensalidade:.2f}")
        elif data > 1 and data <= 5:
            mensalidade = m4-(m4*0.10)
            print(f"Valor a pagar: R${mensalidade:.2f}")
        elif data > 5 and data <= 10:
            mensalidade = m4-(m4*0.389)
            print(f"Valor a pagar: R${mensalidade:.2f}")
        else:
            print(f"Valor a pagar: R${m4}")
