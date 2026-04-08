from collections import Counter, defaultdict, namedtuple

print('\n********************* Counter *********************')
numeros = [3,2,6,3,3,2,4,1,3,1,6,7,2,8,1,3,1,4,6]
print(Counter(numeros))

frase = 'Al pan pan y al vino vino'
print(Counter(frase.split()))

serie = Counter([1,1,1,1,1,2,2,3,2,3,4,2,1,1,])
#Top 3 de los más comunes
print(serie.most_common(3))
#imprime los elementos sin repetir
print(list(serie))

print('\n********************* defaultdict *********************')
mi_dic = {'uno':'verde', 'dos':'azul', 'tres':'rojo'}
try:
    print(mi_dic['cuatro'])
except:
    print('Arroja error, el elemento no se encontró')
#En el caso de que se realice un barrido de los elementos de las claves de un diccionario y no se tenga con un elemento, para evitar errores, se usa defaultdic
mi_dic = defaultdict(lambda: 'Nada')
print(mi_dic['cuatro'])

print('\n********************* namedtuple *********************')
mi_tupla = (500,18,25)
print(mi_tupla[1])
#En ligar de acceder a los valores a través de un índice, se podrá acceder a través de un nombre
Persona = namedtuple('Persona', ['nombre','altura','peso'])
ariel = Persona('Ariel',1.70,68)

print(ariel.altura)
print(ariel[1])