from Día5.Crear_Funciones import saludar_persona

def num_perfumeria():
    for np in range(1, 1000):
        yield f'P-{np}'

def num_famrmacia():
    for nf in range(1, 1000):
        yield f'F-{nf}'

def num_cosmetica():
    for nc in range(1, 1000):
        yield f'C-{nc}'

p = num_perfumeria()
f = num_famrmacia()
c = num_cosmetica()


def decorador(opcion):

    print('Su turno es: ')
    if opcion == 'p':
        print(next(p))
    elif opcion == 'f':
        print(next(f))
    elif opcion == 'c':
        print(next(c))
    print('Aguarde y será atendido.')
