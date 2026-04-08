from random import *
#Arroja un número entero aleatorio
aleatorio1 = randint(1,6)
print(aleatorio1)

#arroja un número float aleatorio
aleatorio2 = round(uniform(1,5),2)
print(aleatorio2)

#arroja un número decimal entre 0 y 1 (fracción de un entero)
aleatorio3 = random()
print(aleatorio3)

#Permite seleccionar un elemento aleatorio dentro de una lista
colores = ['azul','amarillo','rojo','verde']
alea4 = choice(colores)
print(alea4)

#Mezcla la lista en orde aleatorio. Este método "transforma" la lista pero no arroja resultado ya que los strings son inmutables.
#Es decir, genera una modificación in-situ
num = list(range(5,50,5))
print(num)
shuffle(num)
print(num)
