# Exemplo 09 - NÍVEL: médio/avançado
# Percorrer um arquivo LINHA a LINHA com for.
# .strip() remove o "pula-linha" do fim de cada linha.

with open("saudacao.txt", "r", encoding="utf-8") as arquivo:
    numero = 1
    for linha in arquivo:
        print(f"{numero}: {linha.strip()}")
        numero +=1
