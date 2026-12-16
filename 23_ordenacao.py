import os as o

o.system("cls")

cidades = [
    "Rio de Janeiro",
    "Curitiba",
    "Goiânia",
    "Cuiabá",
    "Fortaleza",
    "Brasilia",
    "Natal",
    ]

cidades.sort()

for cidade in cidades:
    print(cidade)