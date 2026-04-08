lista = ['a','b', 'c']

for letra in lista:
    numero_letra = lista.index(letra)
    print(f'Letra: "{letra}" y está en el índice {numero_letra}')

l1 = ['pablo', 'laura', 'fede', 'luis', 'julia']

for nombre in l1:
    if nombre.startswith('l'):
        print(nombre)
    else:
        print('El nombre no comienza con "l"')
# if n == mi_valor:
   #     print('Mi valor está en la lista')
   # else:
    #    print('Mi valor no está en la lista')

numeros = [1,2,3,4,5]
mi_valor = 0

for n in numeros:
    mi_valor = mi_valor + n
    print(mi_valor)


for letra in 'pyhton':
    print(letra)

for a,b in [[1,2],[3,4],[5,6]]:
    print(a)
    print(b)

dic = {'clave1':'a', 'clave2':'b', 'clave3':'c'}

for itemc,item in dic.items():
    print(itemc, item)


lista_numeros = [1, 5, 8, 7, 6, 8, 2, 5, 2, 6, 4, 8, 5, 9, 8, 3, 5, 4, 2, 5, 6, 4]
suma_pares = 0
suma_impares = 0

for n in lista_numeros:
    if n % 2 == 0:
        suma_pares = suma_pares + n
    else:
        suma_impares = suma_impares + n

print(suma_pares)
print(suma_impares)