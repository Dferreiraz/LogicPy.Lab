# Exemplo 06 - NÍVEL : médio
# Padrão MUIO útil: repetir até o usuário digitar um valor válido.

while True:
    try:
        idade = int(input("Sua idade: "))
        break
    except ValueError:
        print("Digite apenas números. Tente de novo.")
print("Idade registrada: ",idade)
