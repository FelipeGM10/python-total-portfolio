from os import system

nombre = input('Dime tu nombre: ')
edad = input('Dime tu edad: ')
#Para el caso de Windows debe ser system('cls')
system('clear')

print(f'Tu nombre es {nombre} y tienes {edad}')