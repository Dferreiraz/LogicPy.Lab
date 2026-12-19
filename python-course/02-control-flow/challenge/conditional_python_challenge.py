import os
os.system('cls')

mens = {
    "i": 51.50,
    "ii": 65,
    "iii": 80,
    "iv": 100
}

nome = input("Qual seu nome? ")
nivel = input("Qual o nível da sua mensalidade? (I a IV) ").lower()
dia = int(input("Que dia você está pagando a parcela? "))

match (nivel in mens, 1 <= dia <= 31):
    case (False, _):
        print("Nível inválido!")
    case (_, False):
        print("Dia inválido!")
    case (True, True):
        valor = mens[nivel]

if dia == 1 :
    desc = 0.15
elif dia <= 5 :
    desc = 0.10
elif dia <= 10:
    desc = 0.0389
else:
    desc = 0

valor_desc = valor * desc
valor_final = valor - valor_desc

print(f"Olá {nome}, segue abaixo as informações: ")
print()
print(f"Valor da mensalidade: R$ {valor:.2f}")
print(f"Valor do desconto: R$ {valor_desc:.2f}")
print(f"Valor final: R$ {valor_final:.2f}")
