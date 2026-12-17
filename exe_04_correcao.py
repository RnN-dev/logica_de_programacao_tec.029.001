import os

os.system("cls")

print("1 - Adicionar nome na lista e exibir lista")
print("2 - Sair do programa")


lista = []


while True:
    opcao = input("Escolha uma opção: ").strip()
    match opcao:
        case "1":
            novo_nome = input("Informe o novo nome: ").strip().title()
            lista.append(novo_nome)
            print("Novo nome cadastrado com sucesso!")
            lista.sort()
            for i,nome in enumerate(lista, start=1):
                print(f"{i}º - {nome}")
            continue
        case "2":
            print("Saindo do programa...")
            break
        case _:
            print("Opção inválida!")
            continue