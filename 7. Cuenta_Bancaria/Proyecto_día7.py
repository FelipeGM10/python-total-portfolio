import os
from os import system

class Persona:
    def __init__(self, nombre, apellido):
        self.nombre = nombre
        self.apellido = apellido


class Cliente(Persona):
    def __init__(self,  nombre, apellido, numero_cuenta, balance = 0):
        super().__init__(nombre, apellido)
        self.numero_cuenta = numero_cuenta
        self.balance = balance

    def __str__(self):
        return f'{self.nombre} {self.apellido}.\nNo. de Cuenta: {self.numero_cuenta}\tBalance: ${self.balance}'

    def depositar(self, monto):
        self.balance += int(monto)
        print('Depósito exitoso.')

    def retirar(self, monto):

        if int(monto) > self.balance:
            return print('No es posible retirar esa cantidad. Saldo Insuficiente.')
        else:
            self.balance -= int(monto)
            return print(f'Usted ha retirado: ${monto}. Su saldo disponible es de: ${self.balance}')

def crear_cliente():
    print('A continuación le daremos de alta como cliente.\n')
    nombre = input('Ingrese su primer nombre: ')
    apellido = input('Ingrese su primer apellido: ')
    ncuenta = input('Teclee su número de cuenta: ')

    return nombre, apellido, ncuenta


def inicio():
    system('clear')
    print('*' * 50)
    print('*' * 8 + '¡Bienvenido al servicio de cajero!' + '*' * 8)
    print('*' * 50)
    print('\n')

    nombre, apellido, ncuenta = crear_cliente()

    cliente1 = Cliente(nombre, apellido, ncuenta)

    print('Cliente creado satisfactoriamente: \n')
    return cliente1

def eleccion():
    system('clear')

    eleccion_menu = 'x'
    while not eleccion_menu.isnumeric() or int(eleccion_menu) not in range(1,5):
        print('Elige una opción:')
        print('''
        [1] - Imprimir datos 
        [2] - Depositar
        [3] - Retirar
        [4] - Salir del programa
        ''')
        eleccion_menu = input()

    return int(eleccion_menu)

def volver_inicio():
    eleccion_regresar = 'x'

    while eleccion_regresar.lower() != 'v':
        eleccion_regresar = input('\nPresione V para volver al menu: ')

finalizar_programa = False

cliente = inicio()

while not finalizar_programa:
    menu = eleccion()

    if menu == 1:
        print(cliente)
        volver_inicio()
    elif menu == 2:
        monto = int(input('Ingrese el monto que quiere depositar: $'))
        cliente.depositar(monto)
        volver_inicio()
    elif menu == 3:
        montor = int(input('Ingrese el monto que quiere retirar: $'))
        cliente.retirar(montor)
        volver_inicio()
    elif menu == 4:
        finalizar_programa = True