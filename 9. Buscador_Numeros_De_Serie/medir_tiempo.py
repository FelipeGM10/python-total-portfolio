import time
import timeit


def prueba_for(numero):
    lista = []
    for num in range(1,numero + 1):
        lista.append(num)
    return lista

def prueba_while(numero):
    lista = []
    contador = 1
    while contador <= numero:
        lista.append(contador)
        contador += 1
    return lista

inicio = time.time()
prueba_for(15)
fin = time.time()
print(fin - inicio)

inicio = time.time()
prueba_while(15)
fin = time.time()
print(fin - inicio)


declaracion = '''
prueba_for(15)
'''

mi_setup = '''
def prueba_for(numero):
    lista = []
    for num in range(1,numero + 1):
        lista.append(num)
    return lista
'''

duracion = timeit.timeit(declaracion,mi_setup,number=1000)

declaracion1 = '''
prueba_while(15)
'''

mi_setup1 = '''
def prueba_while(numero):
    lista = []
    contador = 1
    while contador <= numero:
        lista.append(contador)
        contador += 1
    return lista
'''

duracion2 = timeit.timeit(declaracion1,mi_setup1,number=1000)

print(duracion)

print(duracion2)
#La prueba FOR es más eficiente