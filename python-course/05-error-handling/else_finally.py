# Exemplo 05 - NÍVEL: médio
# else: roda só se NÃO deu erro. finally: roda SEMPRE (Ddeu erro ou não).

try:
    n = int(input("Número: "))
except ValueError:
    print ("Não era número.")
else:
    print("Deu certo! O número é ", n)
finally:
    print("Fim da tentativa.")  # aparece sempre