import bs4
import requests

'''Ingresar a: https://escueladirecta-blog.blogspot.com/'''

resultado = requests.get('https://escueladirecta-blog.blogspot.com/')

sopa = bs4.BeautifulSoup(resultado.text, 'lxml')

imagenes = sopa.select('.profile-img')[0]['src']

imageneshttps = 'https:' + str(imagenes)
print(imageneshttps)

imagen_perfil = requests.get(imageneshttps)
'''ele método .content() arrojará un archivo binario de la imágen según el request'''
print(imagen_perfil)

'''Se crea un archivo para sobreescribirle el contenido de la url extraída mediante wb: writeBinary'''
f = open('mi_imagen.jpeg','wb')
f.write(imagen_perfil.content)
f.close()