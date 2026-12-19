import os
os.system('cls')

def soma_print(a,b):
    print(f"Usando o print: {a+b}.")
def soma_return(a,b):
    return a + b

soma_print(2,3)
total = soma_return(2,3)
print(f"Usando o retorno: {total}.")
