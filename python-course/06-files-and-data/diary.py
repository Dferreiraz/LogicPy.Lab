# Exemplo 19 - NIVEL: médio/avançado
# Um "diário": cada frase digitada é acrescentada ao arquivo (modo "a").
# Encerra quando o usuário digitar 'sair'.

import os
os.system('cls')


print ("Diário (digite 'sair' para encerrar).")
while True:
    texto = input("> ")
    if texto == "sair":
        break
    with open("diario.txt", "a", encoding="utf-8") as arq:
        arq.write(texto + "\n")
print ("Anotações salvas em diario.txt)")