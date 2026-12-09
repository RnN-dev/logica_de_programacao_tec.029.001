while True:
    #menu
    print('1 - Calcular média de aluno')
    print('2 - Sair do Programa')
    opção = input("Opção desejada : ").strip()
    match opção:
        case '1':
            aluno = input("Nome do Aluno : ")
            nota1 = int(input("Informe a primeira nota : "))
            nota2 = int(input("Informe a segunda nota : "))
            media = (nota1+nota2)/2

            print(f"Media do Aluno {aluno} é {media} ")

            if media >= 7:
                print(f"{aluno} está aprovado.")
            else:
                print(f"{aluno} está reprovado")


            continue

        case "2":
            print("Programa encerrado")
            break

        case _:
            print("Sua opção é invalida.")
            continue