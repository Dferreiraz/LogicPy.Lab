import os
os.system('cls')

while True:
    resp = input("Escolha (S) para continuar e (N) para encerrar: ").lower()
    if resp == "n":
        break
    print("_"*30)
    print("\tEscolha a opção desejada:")
    print("1 - para testar")
    print("S - para continuar")
    print("N - para encerrar")
    print("_"*30)
