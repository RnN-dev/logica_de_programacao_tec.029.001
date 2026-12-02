n1 = float(input("informe o valor de x: ").replace(',','.'))
n2 = float(input("Informe o segundo numero: ").replace(',','.'))

print(" 1 = Soma")
print(" 2 = Subtração")
print(" 3 = Multiplicação")
print(" 4 = Divisão")


opcao = input("informe o tipo de operação: ").strip()

match opcao:
    case "1":
        print(n1+n2)
    case "2":
        print(n1-n2)
    case "3":
        print(n1*n2)
    case "4":
        print(n1/n2) 
    case _:
        print("Operação inexistente")
    
## Detalhe, eu achava que Switch era padrão para todas linguagens, mas aparentemente python usa match.
##
