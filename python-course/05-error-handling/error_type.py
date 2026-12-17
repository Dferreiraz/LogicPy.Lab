# Exemplo 04 - NÍVEL: fácil
# Dá para tratar erros DIFERENTES de formas diferentes, nomeando o tipo.

try:
    numero = int(input("Digite um número: "))
    print("Dobro: ", numero * 2)
except ValueError:
    print("Erro: você não digitou um número.")
