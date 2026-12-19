import os
os.system('cls')

cont = 0

for par in range(0,11,2):
    cont += 1
    print(par)
print(f"A quantidade de números pares exibidos foram: {cont}")

# =============================================================
"""
versão professor:

quantidade = 0

for n in range(1,11)
    if n % 2 == 0:
        quantidade+=1
print(f"Quantidade de pares: {quantidade}")
"""
