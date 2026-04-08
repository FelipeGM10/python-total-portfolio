import bs4
import requests

'''Ingresar a: https://books.toscrape.com/'''

biblio = requests.get('https://books.toscrape.com/')

sopa = bs4.BeautifulSoup(biblio.text, 'lxml')

imagenes = sopa.select('')

imageneshttps = 'https:' + str(imagenes)
print(imageneshttps)

imagen_perfil = requests.get(imageneshttps)
'''ele método .content() arrojará un archivo binario de la imágen según el request'''
print(imagen_perfil)

'''Se crea un archivo para sobreescribirle el contenido de la url extraída mediante wb: writeBinary'''
f = open('mi_imagen.jpeg','wb')
f.write(imagen_perfil.content)
f.close()