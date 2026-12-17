# Exemplo 03 - NÍVEL fácil
# Dividir por zero gera o erro ZeroDivisionError. Podemos traatá-lo.

try:
    a = 10
    b = 0
    print (a / b)
except ZeroDivisionError:
    print("Não dá para dividir por zero!)")