# Exemplo 20 - NIVEL: médio/avançado
# Um "diário": cada frase digitada é acrescentada ao arquivo (modo "a").
# Encerra quando o usuário digitar 'sair'.

# import os
# os.system('cls')

ARQUIVO = "agenda.txt"

def adicionar():
    nome = input("Nome: ")
    tel = input("Telefone: ")
    with open(ARQUIVO, "a", encoding="utf-8") as arq:
        arq.write(f"{nome} - {tel}\n")
    print("Contato salvo!")

def listar():
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as arq:
            print("\n--- CONTATOS ---")
            print(arq.read(), end="")
            print("----------------")
    except FileNotFoundError:
        print("Nenhum contato cadastrado ainda.")

while True:
    print("\n1 - Adicionar | 2 - Listar | 3 - Sair")
    op = input("Escolha: ")
    if op == "1":
        adicionar()
    elif op == "2":
        listar()
    elif op == "3":
        break
    else:
        print("Opção inválida.")
