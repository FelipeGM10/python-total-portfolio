def chequear_3_cifras(lista):
    lista_3_cifras = []
    for n in lista:
        if n in range(100,1000):
            lista_3_cifras.append(n)
        else:
            pass
    return lista_3_cifras


resultado = chequear_3_cifras([424,82,132])
print(resultado)


def todos_positivos(lista):
    for n in lista:
        if n >= 0:
            pass
        else:
            return False
    return True


lista_numeros = [12, 432, 45]
resultadol = todos_positivos(lista_numeros)

print(resultadol)


def suma_menores(lista):
    suma = 0
    for n in lista:
        if n > 0 and n < 1000:
            suma += n

    return suma


lista_numeros = [1000, 12, 29, -2]
resultados = suma_menores(lista_numeros)

print(resultados)

