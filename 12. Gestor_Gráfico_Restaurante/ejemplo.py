eje = 'Hola'

def imprimir_cambio():
    # la sencencia global permitirá que, las acciones que sean realizadas a la variable se vean reflejadas en todo el código.
    global eje
    eje = '3'

def imprimir():
    eje = '2'
    print(eje)

# Solo hasta que se ejecuta la función, la variable cambiará
imprimir_cambio()

# Este cambio solo es global
imprimir()

#La variable tendrá el valor original hasta que, en el código o dentro de una función donde ésta sea declarada global, experimentará un cambio.
print(eje)


