import bs4
import requests

'''Ingresar a: https://escueladirecta-blog.blogspot.com/'''

'''Requests permite enviar requisiciones a sitios web externos'''
resultado = requests.get('https://escueladirecta-blog.blogspot.com/')

'''BeautifulSoup permitirá navegar en el texto extraído por Requests'''
sopa = bs4.BeautifulSoup(resultado.text, 'lxml')

'''Se colocarán en el select el nombre de la etiqueta que se está buscando'''
print(sopa.select('a')[0])
'''Para obtener solo el texto de la lista de elementos se utiliza el método getText()'''
print(sopa.select('a')[0].getText())
print(len(sopa.select('a')))

parrafo_especial = sopa.select('span')[3].getText()
print(parrafo_especial)