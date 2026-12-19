import os
os.system('cls')

# print((8 > 3) and (2 < 5)) # -> True
# print((8 > 3) and (2 > 5)) # -> False
# print((1 > 9) or (4 == 4)) # -> True
# print(not (10 > 1)) # -> False

# ================================================================

log1 = (8 > 3) and (2 < 5)
log2 = (8 > 3) and (2 > 5)
log3 = (1 > 9) or (4 == 4)
log4 = not (10 > 1)

print("Operador E com ambas verdadeiras ((8 > 3) and (2 < 5)):", log1)
print("Operador E com uma falsa ((8 > 3) and (2 > 5)):", log2)
print("Operador OU com uma verdadeira ((1 > 9) or (4 == 4)):", log3)
print("Operador NÃO invertendo verdadeiro (not (10 > 1)):", log4)
