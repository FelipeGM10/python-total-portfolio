mascota = 'conejo'

if mascota == 'gato':
    print(('Tienes un gato'))
elif mascota == 'pez':
    print('Tienes un pez')
elif mascota == 'perro':
    print('Tienes un perro')
else:
    print('No sé qué animal tienes')

edad = 16
calif = 6

if edad < 18:
    print('Eres menor de edad')
    if calif >= 7:
        print('Felicitaciones! Aprobaste!')
    else:
        print('Parece que no aprobaste :/')
else:
    print('Eres un adulto')