from random import *
print('Bienvenido al juego: ADIVINA EL NÚMERO\n Este juego consigue en lo siguiente:\n\t- Deberás ingresar un número entre 1 y el 100\n\t- Solo tendrás 8 oportunidades para adivinar el número\n\t- Solo puedes ingresar números enteros positivos\n\t- El sistema te irá guiando hasta que encuentres el número antes de que se te acaban las oportunidades')
print('\n')

nombre = input('Ingresa tu nombre: ')

print(f'Hola, {nombre}! Comencemos!')

rand = randint(1,101)

for intento in range(1,9):
    print(f'\nIntento número: {intento}')
    numero = float(input('Ingresa un número: '))
    numero = round(numero)
    if numero == rand:
        print(f'¡FELICIDADES, {nombre}! Adivinaste el número: {rand} y solo te tomó {intento} intentos')
        break
    elif intento == 8 and numero != rand:
        print(f'Lo siento, parece que tus oportunidades se han acabado. Suerte para la próxima! El número era {rand}')
    elif numero >= 101 or numero <= 0:
        print('Ups, creo que ingresaste un número que no está permitido, debe ser un número entre el 1 y el 100')
    elif numero > rand:
        print('Uff... creo que te pasaste')
    elif numero < rand:
        print('Rayos! Quedaste abajo')



