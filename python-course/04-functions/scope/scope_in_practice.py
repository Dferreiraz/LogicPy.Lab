import os
os.system('cls')

""" 
Exemplo 10 - Nível: Avançado (para o nível da aula)
Juntando tudo: uma constante global + funções que só usam locais.
cada Função é uma "caixinha" independente, fácil de entender e testar.
"""

TAXA_SERVICO = 0.10 # global (constante)

def calcular_total(valor_conta):
    servico = valor_conta * TAXA_SERVICO # local
    total = valor_conta + servico        # local
    return total

def dividir_conta(total, pessoas):
    return total / pessoas              # locais

conta = 200
total = calcular_total(conta)
print(f"Total com serviço: R$ {total}")
print(f"Por Pessoa (4): R$ {dividir_conta(total, 4)}")