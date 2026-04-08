import bs4
import requests

# crear url sin numero de pagina
url_base = 'https://books.toscrape.com/catalogue/page-{}.html'

# lista de titulos con 4 o 5 estrellas
titulos_rating_alto = []
titulos_cinco = []
imagenes_cinco = []

# iterar paginas
for pagina in range(1, 51):

    # crear sopa en cada pagina

    url_pagina = url_base.format(pagina)
    resultado = requests.get(url_pagina)
    sopa = bs4.BeautifulSoup(resultado.text, 'lxml')

    # seleccionar datos de los libros
    libros = sopa.select('.product_pod')

    # iterar libros
    for libro in libros:

        # validar que tengan 4 o 5 estrellas
        '''.star-rating debe de ir seguido por la clase Four dentro del Método select'''
        if len(libro.select('.star-rating.Four')) != 0 or len(libro.select('.star-rating.Five')) != 0:

            # guardar titulo en variable
            '''El elemento [1] pertenece al anchor del título del libro, mientras que el [0] refiere al <a> de la imagen'''
            titulo_libro = libro.select('a')[1]['title']

            # agregar libro a la lista
            titulos_rating_alto.append(titulo_libro)

            if len(libro.select('.star-rating.Five')) != 0:
                titulo_libro_cinco = libro.select('a')[1]['title']
                titulos_cinco.append(titulo_libro_cinco)
                imagen_libro_cinco = libro.select('img')[0]['src']
                imagenes_cinco.append(imagen_libro_cinco)

# ver libros 4 u 5 estrellas en consola
'''for t in titulos_rating_alto:
    print(t)'''

print(len(imagenes_cinco))

# Para descargar las imágenes de los títulos cuyo rank sea 5:
'''
titulo_imagen = 'mi_imagen-{}.jpg'

for n in range(1,len(imagenes_cinco)+1):
    titulo_probicional = titulo_imagen.format(n)

    #Es necesario agregar la URL del sitio y extraer los primeros catacteres
    imageneshttps = 'https://books.toscrape.com/' + str(imagenes_cinco[n-1])[2:]
    imagen = requests.get(imageneshttps)


    f = open(titulo_probicional, 'wb')
    f.write(imagen.content)
    f.close()
'''

