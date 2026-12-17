import os
os.system('cls')

compras = []

produto = input("Digite o produto da lista ou 0 para encerrar: ")

while True:
    if produto == "0":
        break
    compras.append(produto)
    produto = input("Digite o produto da lista ou 0 para encerrar: ")
    
print(compras)