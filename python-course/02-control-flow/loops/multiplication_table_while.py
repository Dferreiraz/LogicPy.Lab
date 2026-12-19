import os
import time
os.system('cls')

cont = 1

num = int(input("Digite um número: "))
print("="*20)
print(f"Tabuada do {num}")
print("="*20)

while cont <= 10:
    total = num * cont
    print(f"{num} x {cont} = {total}") # print(f"{num} x {cont} = {num * cont}")
    time.sleep(0.7)
    cont+=1

print("="*20)
