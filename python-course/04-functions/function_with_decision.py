import os
os.system('cls')

def eh_par(n):
    return n % 2 == 0

print(f"{eh_par(4)}")
print(f"{eh_par(7)}")

if eh_par(10):
    print("10 é par")
