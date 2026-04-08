class Animal:

    def __init__(self,edad,color):
        self.edad = edad
        self.color = color

    def nacer(self):
        print('Este animal ha nacido')

    def hablar(self):
        print('Este animal emite un sonido')


class Pajaro(Animal):

    def __init__(self, edad, color, altura_vuelo):
        super().__init__(edad,color)
        self.altura_vuelo = altura_vuelo

    def hablar(self):
        print('Pio')
    def volar(self, metros):
        print(f'El pájaro vuela {metros} metros')

burra = Pajaro(46,'Verde',3)
#Método heredado:
burra.nacer()
#Métido modificado
burra.hablar()
#Método nuevo
burra.volar(0)


class Padre:
    def hablar(self):
        print('Hola')

class Madre:
    def reir(self):
        print('Jajaja')

    def hablar(self):
        print('Qué tal?')

#El orden de búsqueda prioriza las primeras herencias (Padre)
class Hijo(Padre, Madre):
    pass

class Nieto(Hijo):
    pass

mi_nieto = Nieto()
mi_nieto.reir()
mi_nieto.hablar()
#MRO: Method Order Resolution: muestra el orden de resolución de herencias
print(Hijo.__base__)
print(Nieto.__base__)
print(Nieto.mro())