import os
os.system('cls')

idade = int(input("Idade: "))
tem_cnh = input("Tem CNH? (S/N): ")

# if idade >= 18 and tem_cnh == "s":
if idade >= 18 and tem_cnh in ("s", "S"):
    print("Pode dirigir!")
else:
    print("Não pode dirigir")
