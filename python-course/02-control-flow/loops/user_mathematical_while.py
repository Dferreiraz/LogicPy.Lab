import os
import time
os.system('cls')

cont = 0
acm = 0

while cont < 10:
    num = int(input("Digite um número: "))
    acm = acm + num
    cont+=1
    
print(f"A soma das valores é: {acm}")