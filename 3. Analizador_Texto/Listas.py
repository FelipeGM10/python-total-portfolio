lista1 = ['a','b','c']
lista2 = ['hola', 34, 5.092]
lista3 = lista1 +  lista2
resultado = lista1[1:2]

#Método append puede agregar nuevos elementos a una lista
lista3.append('nuevo elemento')

#POP puede eliminar el elemento indicado, si no se indica, elimina el último
eliminado = lista3.pop(0)

lista3[0] = 'alpha'

print(type(lista1))
print(len(lista2))
print(resultado)
print(lista3)
print(f'el elemento eliminado fue "{eliminado}"')

lista_desordenada = ['g', 'd', 't','a','r']
#Almacena la lista ordenada en orden alfabético
lista_ordenada = lista_desordenada.sort()

#Ordena la lista, modifica en el lugar pero no almacena el resultado.
lista_desordenada.sort()
lista_desordenada.reverse()
lista_orden = lista_desordenada
print(lista_orden)
print(len(lista_desordenada))

