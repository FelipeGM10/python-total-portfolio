def suma(*args):
    total = 0
    #Por fines pedagógicos, se usó el iterable, sin embargo, puede usarse la función sum(args)
    for e in args:
        total += e
    return total

print(suma(4,5,2,343,23))

#Suma de cuadrados
def suma_cuadrados(*args):
    suma = 0
    for e in args:
        suma += e ** 2

    return suma

#Suma de Absolutos abs()

def suma_absolutos(*args):
    suma = 0

    for e in args:
        suma += abs(e)

    return suma

#Suma de una lista excepto el primer elemento NO SIRVE
lista = ['Felipe',3,2,4,5,2,3]


def numeros_persona(*args):
    lista = list(args)
    nombre = lista[0]
    lista.pop(0)
    suma_numeros = sum(lista)

    print(f'{nombre}, la suma de tus números es {suma_numeros}')


numeros_persona(lista)