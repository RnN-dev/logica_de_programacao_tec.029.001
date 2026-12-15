import calendar
import os


os.system("cls")

while True:
    print("1 - Consultar calendário")
    print("2 - Sair do programa")

    opcao = int(input("Escolha uma opção: "))
    match opcao:
        case 1:
            ano = int(input("Digite o ano:"))
            mes = int(input("Digite o mes: "))
            os.system("cls")
            if mes <= 12 and mes >= 1:
                print(calendar.month(ano, mes))
            else:
                print("Mês inválido.")
            continue
        case 2:
            break
        case _:
            print("Opção inválida.")

        