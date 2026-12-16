# todo. exe_04.py
# Crie um programa em que o usuario monta uma lista de nomes de 
#pessoas,  e o programa exibe a lista em ordem alfabética.

import os
os.system("cls")

lista = []
while True:
    print("1 - Adicionar nome na lista")
    print("2 - exibir lista")
    print("3 - Sair do programa")
    opcao = input("Escolha uma opção: ").strip()
    match opcao:
        case "1":
            nome = input("Informe o novo nome: ").strip().title()
            lista.append(nome)
            print(f"{nome} cadastrado com sucesso!")
        case "2"    :
            lista.sort()
            for i,lista in enumerate(lista, start=1):
                print(f"{i}º - {lista}")
                continue
                
        case "3":
            break

        case _:
            print("Opção invalida. Tente novamente.")
            continue