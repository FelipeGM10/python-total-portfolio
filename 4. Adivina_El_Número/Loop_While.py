moneda = 5

while moneda > 0:
    print(f'Tengo {moneda} monedas')
    # -= se utiliza para restar a la variable, análogamente para la suma: +=
    moneda -= 1
else:
    print('No tengo más dinero')

respuesta = 's'

while respuesta == 's':
    respuesta = input('Quieres seguir? (s/n)')
else:
    print('Gracias!')

#PASS: palabra reservada para pasar el código y "hacer nada"

while respuesta == 's':
    pass
print('Esperando a ver qué se me ocurre')

#BREAK: interrumpe el ciclo y sale de este
#CONTINUE: interrumpe la iteración actual y vuelve a la parte superior del bucle para continuar ejecutándose

nombre = input('Tu nombre:')

for letra in nombre:
    if letra == 'r':
        continue
    print(letra)