import os as o
o.system("cls")

usuario = {
    
}

usuario['nome'] = input("Informe o nome do usuario: ").strip().title()
usuario['idade'] = int(input("Informe a idade do usuario: ").strip())
usuario['email'] = input("Informe o email do usuario: ").strip().lower()
usuario['cpf'] = input("Informe o CPF do usuario:").strip()
usuario['telefone'] = input("Informe o telefone do usuario: ").strip()

#exibe os dados via loop

for chave, valor in usuario.items():
    print(f"{chave.capitalize()}: {valor}")