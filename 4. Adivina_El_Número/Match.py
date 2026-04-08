serie = 'N-02'

'''if serie == 'N-01':
    print('Samsung')
elif serie == 'N-02':
    print('Nokia')
elif serie == 'N-03':
    print('Motorola')
else:
    print('No existe el producto')'''

match serie:
    case 'N-01':
        print('Samsung')
    case 'N-02':
        print('Nokia')
    case 'N-03':
        print('Motorola')
    case _:
        print('No existe el producto')

cliente = {'nombre':'Felipe',
           'edad':28,
           'ocupacion':'Desarrollador'}
pelicula = {'titulo':'Matrix',
            'ficha_tecnica':{'prota':'Keanu Reeves',
                             'director':'Lana y Lili Wachowski'}}
elementos = [cliente, pelicula, 'libro']

for e in elementos:
    match e:
        case {'nombre':nombre,
              'edad':edad,
              'ocupacion':ocupacion}:
            print('Es un Cliente')
            print(nombre,edad,ocupacion)
        case {'titulo':titulo,
              'ficha_tecnica':{'prota':prota,
                             'director':director}}:
            print('Es una peli')
            print(titulo,prota,director)
        case _:
            print('No sé qué es esto')
