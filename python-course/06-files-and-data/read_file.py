# Exemplo 08 - NÍVEL: médio
# Ler todo o conteúdo de um arquivo com o modo "r" (read).
# (Rode o exemplo 07 antes, para o arquivo existir.)

with open("saudacao.txt", "r" , encoding="utf-8") as arquivo:
    conteudo = arquivo.read()

print("Conteúdo do arquivo.")
print(conteudo)

