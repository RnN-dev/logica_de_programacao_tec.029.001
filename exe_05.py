##Crie um programa em que o usuario possa cadastrar quantos
##usuarios quiser, com o seguintes dados
##Nome
##idade
## email
## Cpf
## telefone
## ao final, o programa exibe a lista com os dados dos usuarios
# cadastrados
## bom programa

usuarios = []


while True:
    print("1 - Para cadastrar novo usuario")
    print("2 - Para exibir a lista de usuarios")
    print("3 - Para encerrar o programa")
    
    opcao = input("Deseja cadastrar um usuário?: ").strip().lower()
    match opcao:
        case "1":
             usuario = {}
             usuario['nome'] = input("Informe o nome do usuario: ").strip().title()
             usuario['idade'] = int(input("Informe a idade do usuario: ").strip())
             usuario['email'] = input("Informe o email do usuario: ").strip().lower()
             usuario['cpf'] = input("Informe o CPF do usuario:").strip()
             usuario['telefone'] = input("Informe o telefone do usuario: ").strip()
                
             usuarios.append(usuario)
             print("Usuário cadastrado com sucesso!")
             continue

        case "2":
            for user in usuarios:
                for chave,valor in user.items():
                    print(f"{chave.capitalize()}: {valor}")
                print(f"\n{'-'*40 }\n")
        case "3":
            print("Encerrando o programa")
            break
        case _:
            print("Comando inexistente")
            continue