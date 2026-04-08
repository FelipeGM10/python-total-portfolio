from random import *

# Lista inicial
palitos = ['-','--','---','----']

#Función de mezcla palitos
def mezclar(lista):
    shuffle(lista)
    return lista

#Pedir al usuario escoja un palito
def probar_suerte():
    intento = 0

    while intento not in ['1','2','3','4']:
        intento = input('Escoge un número del 1 al 4: ')
    return int(intento)

#Comprobar el intento
def chequear_intento(lista,intento):
    if lista[intento-1] == '-':
        print('Has perdido :(')
    else:
        print('Te salvaste!')

    print(f'Te ha tocado {lista[intento-1]}')

palitos_mezclados = mezclar(palitos)
seleccion = probar_suerte()
chequear_intento(palitos_mezclados,seleccion)

#Lanzar dos dados

from random import *


def lanzar_dados():
    dado1 = randint(1, 6)
    dado2 = randint(1, 6)
    return dado1, dado2


def evaluar_jugada(dado1, dado2):
    suma = dado1 + dado2

    if suma <= 6:
        print(f'La suma de tus dados es {suma}. Lamentable. Tiro: {dado1} y {dado2}')
    elif suma > 6 and suma < 10:
        print(f'La suma de tus dados es {suma}. Tienes buenas chances. Tiro: {dado1} y {dado2}')
    else:
        print(f'La suma de tus dados es {suma}. Parece una jugada ganadora. Tiro: {dado1} y {dado2}')


dado1,dado2 = lanzar_dados()
evaluar_jugada(dado1,dado2)

#Eliminar duplicados y sacar promedio

lista_numeros = [1, 2, 15, 7, 2, 8]


def reducir_lista(lista):
    lista = list(set(lista))
    lista.sort()
    lista.pop(-1)
    return lista


def promedio(lista):
    valor_medio = sum(lista) / len(lista)
    return valor_medio

#Cara o Cruz, elimina o permanece la lista

from random import *

lista_numeros = [2, 12, 76, 43, 60]


def lanzar_moneda():
    lanzamiento = ['Cara', 'Cruz']
    return choice(lanzamiento)


def probar_suerte(lanzamiento, lista_numeros):
    if lanzamiento == 'Cara':
        print('La lista se autodestruirá')
        return lista_numeros.clear()
    else:
        print('La lista fue salvada')
        return lista_numeros

lanzamiento = lanzar_moneda()
probar_suerte(lanzamiento,lista_numeros)
