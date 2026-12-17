import os
os.system("cls")

notas = []
quant = int(input("Quantas notas deseja inserir? "))

for i in range(quant):
    nota = float(input(f"Digite sua {i+1}° nota:  "))
    notas.append(nota)

if notas:
    media = sum(notas) / len(notas)
    print(f"Média: {media:.2f}")
else:
    print("Nenhuma nota foi inserida.")
