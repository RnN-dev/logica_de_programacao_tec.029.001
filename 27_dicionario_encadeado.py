import os as o


#lista de dicionarios

usuarios = [
    {
        'nome': "Renan",
        'idade': 18,
        'email' : "renan@gmail.com"
    },
    {
        'nome': "João",
        'idade': 20,
        'email': "joao@gmail.com"
    },
    {
        'nome': "Mario",
        'idade': 26,
        'email': "mario@gmail.com"
    }
]

o.system("cls")

for usuario in usuarios:
    for chave, valor in usuario.items():
        print(f"{chave.capitalize()}: {valor}")
    print(f"\n{'-'*40 }\n")

