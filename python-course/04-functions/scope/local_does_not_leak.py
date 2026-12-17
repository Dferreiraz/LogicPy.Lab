import os 
os.system('cls')

"""
Exeplo 02 - Nível iniciante
A Variável local "não vaza" para fora. Tentar usá-la fora dá erro
(A linha do erro está comentada para o programa rodar.) 
"""

def calcular():
    resultado = 10 + 5 # local
    print(f"Dentro: {resultado}")

calcular()
# print(f"Fora {resultado}") # NameError: name 'resultado is not defined
print("O programa continua normalmente.")