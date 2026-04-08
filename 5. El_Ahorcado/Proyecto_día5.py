from random import *

#Crear lista de palabras y presentar el juego
def palabra():
    lista = ['trampa','angel']
    return choice(lista)

#Construir lista de lineas
def lineas_str(palabra_secreta):
    lineas = '-'*len(palabra_secreta)
    return lineas

#Pedir letra
def pedir_letra():
    letra = input('Ingresa una letra: ')

    while not letra.isalpha() or len(letra) >= 2:
        letra = input('Por favor, ingresa una letra válida: ')

    return letra.lower()

#Verificar la construcción de la palabra
def verificar(palabra,letra,lineas):
    contador = 0
    lineas  = list(lineas)
    lista_lineas = []
    for n in palabra:
        if letra == n:
            lista_lineas.append(n)
        else:
            lista_lineas.append('-')

    for l in lista_lineas:
        if l != '-':
            lineas[contador] = lista_lineas[contador]
        else:
            pass
        contador +=1

    lineas = ''.join(lineas)
    return lineas

#Verificar ganador
def ganador(lista):
    contador = 0
    for l in lista:
        if l != '-':
            contador +=1
        else:
            pass

    if contador == len(lista):
        return True
    else:
        pass

#Conteo de vidas (6 vidas)
vidas = 6
palabra_secreta = palabra()
lineas1 = lineas_str(palabra_secreta)

print('Bienvenido al juego del ahorcado\nDebes adivinar la palabra ingresando una letra.\n')

print('La palabra secreta tiene la siguiente forma:')
print(lineas1)

lineas = lineas1
lineas_anterior = lineas

while vidas >=1:
    letra = pedir_letra()
    lineas = verificar(palabra_secreta,letra,lineas)
    print(lineas)
    if ganador(lineas):
        print('Has ganado!! Felicidades!')
        break
    else:
        pass

    if lineas == lineas_anterior:
        vidas -=1
    else:
        pass
    print(f'\tTe quedan {vidas}!')
    lineas_anterior = lineas

if vidas >=1:
    pass
else:
    print(f'Lo siento, tus vidas se han acabado, la palabra era: {palabra_secreta}')