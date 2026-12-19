import os
os.system('cls')

aluno = {
    "nome": "Davi",
    "idade": 18
    }

for chave, valor in aluno.items():
    print(f"{chave}: {valor}")
print("="*15)

aluno["curso"] = "Python"
aluno["idade"] = 19

for chave, valor in aluno.items():
    print(f"{chave}: {valor}")
