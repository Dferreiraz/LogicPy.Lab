# Exemplo 17 - Nível: médio / Avançado
# Lê as notas salvas no arquivo e calcula a média.
# (Rode o exmplo 16 antes para criar o notas.txt.)


try:
    with open("notas.txt", "r", encoding="utf-8") as arq:
        notas = [float(linha) for linha in arq]   # converte cada linha
    media = sum(notas) / len(notas)
    print(f"Média das {len(notas)} notas: {media}")
except FileNotFoundError:
    print("Arquivo notas.txt não encontrado.")
except ZeroDivisionError:
    print("O arquivo está vazio.")
