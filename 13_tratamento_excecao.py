try:
    n1 = int(input("Informe um numero inteiro: "))
    print(f"Numero informado foi {n1}")
except Exception as a:
    print(f"não foi possivel verificar o numero. {a}")
