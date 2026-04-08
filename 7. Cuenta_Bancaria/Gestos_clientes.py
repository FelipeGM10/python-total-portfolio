import os
from os import system

from Día7.Turnos import num_perfumeria, decorador, num_famrmacia, num_cosmetica


def inicio():
    system('clear')
    print('*'*61)
    print('*'* 5 +'¡Bienvenido a la tienda departamental SimiSanborns!'+ '*'* 5)
    print('\nPara ser atendido, deberá seleccionar un departamento y tomar sus turno.')

def seleccion():
    while True:

        print('Elija el departamento al que se dirige: ')
        print('''
                [P] - Perfumería 
                [C] - Cosméticos
                [F] - Farmacia
                [S] - Salir del programa
                ''')
        try:
            eleccion_menu = input().lower()
            ['p','c','f','s'].index(eleccion_menu)

        except ValueError:
            print('Esa no es una opción válida')
        else:
            return eleccion_menu.lower()




def volver_inicio():
    eleccion_regresar = 'x'

    while eleccion_regresar.lower() != 'v':
        eleccion_regresar = input('\nPresione V para volver al menú: ')


finalizar_programa = False
inicio()
c = num_cosmetica()

while not finalizar_programa:
    menu = seleccion()
    if menu == 's':
        break
    else:
        decorador(menu)
        volver_inicio()

