#Cuando se requiere crear una lista a partir de un loop con la función append

palabra = 'Python'
lista  = []
for letra in palabra:
    lista.append(letra)
print(lista)


#comprensión:
palabra = 'Python'
#Una lista compuesta en donde cada letra será cada letra de la palabra. en este caso 'letra' debe llamarse igual antes y dentro del for
lista  = [letra for letra in palabra]
print(lista)

lista2  = [letra for letra in 'palabra']
print(lista2)

#Es posible hacer operaciones en los elementos que conformarán la lista (n/2), así como agregar una condicional al final
lista3  = [n/2 for n in range(0,21,2) if n*2 > 10]
print(lista3)

#la condición, en caso de haber un else, dede ir después del valor a agregar en la lista
lista4  = [n/2 if n*2 > 10 else 'no' for n in range(0,21,2) ]
print(lista4)

#conversión de medidas
pies = [10,20,30,40]
metros = [round(p/3.281, 2) for p in pies]
print(metros)

#filtar valores pares en una lista:
valores = [1, 2, 3, 4, 5, 6, 9.5]
valores_pares = [n for n in valores if n%2 == 0]