nome = input("Informe seu Nome: ")
massa = input("Informe sua massa: ")
altura = input("Informe sua altura: ").replace(",",".")

nome = str(nome)
massa = int(massa)
altura = float(altura)

imc = massa/(altura**2)

print(f"{nome}, seu IMC é {imc:.2f}")

if imc < 18.5:
    print("Usuario abaixo do peso")
elif imc < 25:
    print("usuario esta no peso ideal")
elif imc < 30:
    print("Você está acima do peso")
elif imc < 35:
    print("usuario esta obeso")
elif imc < 40:
    print("usuario está com obesidade nivel 2")
else:
    print("usuario esta com obesidade morbida")


## a primeira parte pode ser escrita por exemplo:
## altura = float(input("Informe sua altura: ").replace(",","."))