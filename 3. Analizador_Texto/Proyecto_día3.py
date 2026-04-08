print('Bienvenido al analizador de texto\n Por favor, complete las siguientes instrucciones:\n')
texto = input('Ingrese un texto: ')
textom = texto.lower()
lista = texto.split(' ')
palabras = len(lista)
print('A continuación, deberá ingresar 3 letras diferentes')

l1 = input('Teclee la primera letra: ').lower()
l2 = input('Teclee la segunda letra: ').lower()
l3 = input('Teclee la tercera letra: ').lower()

lista.reverse()

listar = ' '.join(lista)

dic = {False:'Lo siento, veo que no consideraste "Python dentro de tus palabras"', True:'Veo que tienes presente a Python en tus pensamientos, ya que aparece dentro de tu texto'}
mensaje = 'python' in textom

print('Dentro de su texto ingresado se encontró lo siguiente:')
print(f' - La primera letra "{l1}" aparece {textom.count(l1)} veces')
print(f' - La segunda letra "{l2}" aparece {textom.count(l2)} veces')
print(f' - La tercera letra "{l3}" aparece {textom.count(l3)} veces')
print('------------------------')
print(f'El número de palabras de su texto fue {len(lista)}')
print('------------------------')
print(f'La primera letra o caracter de tu texto fue "{texto[0]}", y la última fue "{texto[-1]}"')
print('------------------------')
print('¿Te preguntas cómo se vería si invirtiéramos el orden de las palabras en tu texto?')
print(f'Pues bien, se vería más menos así: {listar}')
print('------------------------')
print(dic[mensaje])