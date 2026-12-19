import os
os.system('cls')

def apresentar (nome, idade):
    print(f"{nome} tem {idade} anos.")

apresentar("Davi", 18)
nome = input("Qual seu nome? ")
idade = int(input("Qual sua idade? "))
apresentar(nome, idade)
