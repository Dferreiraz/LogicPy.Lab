import os
os.system('cls')

"""
# Minha versão:

lista = [
    "Batata", "Arroz", "Feijão", "Cenoura", "Banana",
    "Alho", "Óleo", "Batata Palha", "Tomate",
]

cont = 0

lista.remove("Tomate")
lista.append("Leite")

for item in lista:
    cont+=1
    print(f"Item {cont} -> {item}")
"""

# Versão do professor

compras = []

for i in range(5):
    item = input("Item: ")
    compras.append(item)
    print(f"Sua Lista: {compras}")
