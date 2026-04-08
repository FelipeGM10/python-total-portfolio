lista = ['a', 'b', 'c']

for item in enumerate(lista):
    print(item)

for indice,item in enumerate(lista):
        print(indice,item)

mi_tuple = list(enumerate(lista))
print(mi_tuple)
print(mi_tuple[1][1])

lista_nombres = ["Marcos", "Laura", "Mónica", "Javier", "Celina", "Marta", "Darío", "Emiliano", "Melisa"]

for i,numbre in enumerate(lista_nombres):
    if numbre.startswith('M'):
        print(i)