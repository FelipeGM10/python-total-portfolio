texto = 'Este es un texto de prueba'
resultado1 = texto[11:16].upper()
resultado2 = texto.lower()
resultado3 = texto.split('t')
resultado4 = texto.replace('e','x')

print(resultado4)

a = 'Aprender'
b = 'Python'
c = 'es'
d = 'genial'
e = ', '.join([a,b,c,d])

print(e.center(10,'*'))

prueba = '150093'
resultado6 = prueba.isnumeric()

print(resultado6)