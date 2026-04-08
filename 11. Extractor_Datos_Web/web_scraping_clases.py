import bs4
import requests

'''Ingresar a: https://escueladirecta-blog.blogspot.com/'''

resultado = requests.get('https://escueladirecta-blog.blogspot.com/')

sopa = bs4.BeautifulSoup(resultado.text, 'lxml')

columna_lateral = sopa.select('.first-items li>a')

for li in columna_lateral:
    print(li.getText())