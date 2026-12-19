import os
os.system('cls')

# nome = ["Ana", "Bruno", "Carlos", "Daniela", "Eduardo", "Fernanda",
#         "Gabriel", "Helena", "Igor", "Juliana"]
nomes = []

nome = input("Qual seu nome: ")
nomes.append(nome)

def saudar(nome):
    print(f"Olá, {nome}!")

for n in nomes:
    saudar(n)
