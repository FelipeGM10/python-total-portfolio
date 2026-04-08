print('Bienvenido al gestor de comisiones\n Por favor, responda las siguientes preguntas:\n')
nombre = input('¿Cuál es su nombre? ')
ventas = float(input('Ingrese el monto total de sus ventas de este mes: '))

comision = round(ventas*13/100,2)

print(f'Muchas gracias, {nombre}. Con base a sus ventas de ${ventas} usted es acreedor a un total de ${comision} por concepto de comisiones.\n\tGracias por valioso trabajo!')
