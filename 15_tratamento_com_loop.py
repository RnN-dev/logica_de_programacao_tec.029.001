while True:
    print("1 - Calcular IMC")
    print("2 - Sair do Programa")

    try:
        opcao = input("Opção desejada : ")

        match opcao:
            case "1":
                nome = input("Informe o nome: ")
                idade = int(input("Informe a Idade: "))
                massa = float(input("Informe a massa em kg : ").replace(",","."))
                altura = float(input("Informe a altura em metros: ").replace(",","."))
                imc = massa/(altura**2)

                print(f"Valor do Imc é {imc:.2f}")
                continue
            case "2":
                print("Saindo do programa")
                break
            case _:
                print("Opção invalida")
                continue

    except Exception as a:
        print(f"Não foi possivel rodar o programa , Motivo : {a}")