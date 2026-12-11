import os

os.system('cls')

nome = input('informe seu nome: ').strip().title()
idade = int(input('informe sua idade: '))
idade_minima = 0
filme = None


os.system('cls')

while True:
    print("Sala 1 - Roda Quadrada - Livre")
    print("Sala 2 - A volta dos que não foram - 12 anos")
    print("Sala 3 - Poeira em alto mar - 14 anos")
    print("Sala 4 - As tranças do rei careca - 16 anos")
    print("Sala 5 = A vingança do peixe frito - 18 anos")
    sala = input("Informe a sala que deseja assistir: ").strip()
    os.system('cls')
    match sala:
        case '1':
            filme = "Roda Quadrada"
            idade_minima = idade

        case '2':
            filme = "A volta dos que não foram"
            idade_minima = 12
        case '3':
            filme = "Poeira em alto mar"
            idade_minima = 14
        case '4':
            filme = "As tranças do rei careca"
            idade_minima = 16
        case '5':
            filme = "A vingança do peixe frito"
            idade_minima = 18
        case _:
            print("Opção inválida. Escolha uma sala de 1 a 5")
            input("Pressione enter para escolher novamente")
            continue
    if idade >= idade_minima:
        print(f"Ingresso para filme {filme} liberado, tenha um bom filme {nome}")
        break
    else:
        print(f"Você não pode assistir ao filme {filme}, idade mínima: {idade_minima} anos")
        print(f"Escolha outro filme {nome}")