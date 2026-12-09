try:
    nome = input("Informe seu nome: ")
    idade = int(input("Informe sua idade: "))
    altura = float(input("Informe sua altura : ")).replace(",",".")
    print(f"Nome : {nome}, Idade: {idade} e Altura: {altura}")
except Exception as a:
    print(f"Não foi possivel verificar as informações. {a}")
