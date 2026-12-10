#todo: exe_03.py
#crie um prograsma para um cinema, onde o usuario informa o nome 
#e a idade, e em seguida, limpa o terminal e exibe uma lista de 
# 5 filmes, suas respestivas salas do filme desejado, e o programa  
#devera imprimer o ingresso e encerrar, caso o usuario tenha a 
#idade minima para ver o filme . senao, o programa deve bloquear 
#a entrada do usuario e re-exibeir o menu para que o mesmo possa 
#escolher outro filme 

import os 

nome = input('informe seu nome: ').strip().lower()
idade = int(input("informe sua idade:  "))

os.system('cls')

filme1 = "1 - VINGADORES"
filme2=  "2 - HOMEM ARANHA"
filme3 = "3 - HULK"
filme4 = "4 - CORINGA"
filme5 = "5 - INVOCAÇÃO DO MAL"

#####
class10 = int(10)
class12 = int(12)
class16 = int(16)
class18 = int(18)
######

while True:
    os.system('cls')

    print(f"{filme1} sala 1 \n {filme2} sala 2 \n {filme3} sala 3 \n {filme4} sala 4 \n {filme5} sala 5 ")

    try:
        selecao = int(input("Quer assistir qual filme ? :  "))

        filmes = {
            1: (filme1, 1, class10),
            2: (filme2, 2, class12),
            3: (filme3, 3, class10),
            4: (filme4, 4, class16),
            5: (filme5, 5, class18),
        }

        if selecao not in filmes:
            print("Opção inválida. Escolha um número de 1 a 5.")
            input("Pressione Enter para escolher novamente...")
            continue

        filme, sala, idade_minima = filmes[selecao]

        if idade < idade_minima:
            print(f"Você não pode assistir a {filme}")
            print(f"Idade minima: {idade_minima} anos")
            input("Pressione Enter para escolher outro filme")
            continue

        print("====== INGRESSO ========")
        print(f"Nome: {nome}")
        print(f"Idade: {idade} anos")
        print(f"Filme: {filme}")
        print(f"Sala: {sala}")
        print("=============")
        break

    except Exception as a :
        print(f"Digite apenas um número de 1 a 5. Motivo : {a}")
        input(f"Pressione Enter para tentar novamente. Motivo : {a}")



