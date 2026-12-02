Nome = input("informe seu nome : ").lower().strip()

print(" 1 = Sim")
print(" 2 = Não")


qcb = int(input("informe sua opção: ").strip())
ticket = 0
qtck = int(input("Quer comprar quantos tickets ? :  "))


if qcb == 1:
    while ticket <= qtck:
        ticket = ticket + 1
        print(ticket - 1)

print(f"{Nome} comprou {ticket} tickets.")

dcd = str(input("Deseja comprar novamente? : ").lower().strip())
print("Responda apenas com sim ou não")

while dcd == "sim":
    ticket = ticket + 1
    print(f"Agora você tem {ticket}")
    dcd = input("Mais um ? : ").lower().strip()
    if dcd == "não":
        print("Bom filme!")