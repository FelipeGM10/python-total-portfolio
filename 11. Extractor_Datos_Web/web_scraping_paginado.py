import bs4
import requests

# crear url sin numero de pagina
url_base = 'https://books.toscrape.com/catalogue/page-{}.html'

for n in range(1,51):
    '''El método format permite insertar dentro de las llaves {} algún valor'''
    print(url_base.format(n))