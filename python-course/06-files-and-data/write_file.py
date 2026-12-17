# Exemplo 07 - NÍVEL: medio
# Gravar texto num arquivo. O modo "w" (write) CRIA ou SUBSTITUI o arquivo.
# O "with" cuida de fechar o arquivo ao final.

with open("saudacao.txt", "w",encoding="utf-8") as arquivo:
    arquivo.write("Olá, mundo!\n")
    arquivo.write("Estou aprendendo arquivos em Python.\n")

print("Arquivo 'saudacao.txt' criado com sucesso.")
