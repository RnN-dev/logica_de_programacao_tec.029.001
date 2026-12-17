import os

os.system("cls")

# declaração de dictionary

usuario = {
    'nome': "Renan",
    'idade': 18,
    'email' : "renan@gmail.com",
    'cpf' : "123.456.789-00",
    }

print(f"Nome: {usuario.get('nome')}")
print(f"Idade: {usuario.get('idade')}")
print(f"Email: {usuario.get('email')}")
print(f"CPF: {usuario.get('cpf')}")