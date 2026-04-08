class Animal:

    def __init__(self,edad,color):
        self.edad = edad
        self.color = color

    def nacer(self):
        print('Este animal ha nacido')


class Pajaro(Animal):
    pass

#Muestra los padres de la clase
print(Pajaro.__base__)
#Muestra los hijos de la clase
print(Animal.__subclasses__())

kekeke = Pajaro(2, 'Amarillo')

kekeke.nacer()
print(kekeke.color)