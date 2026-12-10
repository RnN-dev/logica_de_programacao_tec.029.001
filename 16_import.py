1# importa biblioteca
import os


#limpa terminal 
os.system('cls')

#entrada de dados 
nome = input('informe seu nome: ').strip().title()
email = input('informe sei e-mail: ').strip().lower()
cpf = input('informe seu cpf: ').strip()

os.system('cls')

#saida de dados 
print(f'nome:{nome}')
print(f'e-mail:{email}')
print(f'cpf:{cpf}')