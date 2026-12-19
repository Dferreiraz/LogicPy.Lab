import os
os.system('cls')

agenda = {
    "João": "99999-8888",
    "Maria": "98888-7777",
    "Pedro": "97766-5544"
}

print("==== Minha Agenda ====")
for nome, telefone in agenda.items():
    print(f"{nome}.........{telefone}")
print(f"Total de contatos: {len(agenda)}")
