class Vaca:
    def __init__(self,nombre):
        self.nombre = nombre

    def hablar(self):
        print(f'{self.nombre} dice muuu')

class Oveja:
    def __init__(self,nombre):
        self.nombre = nombre

    def hablar(self):
        print(f'{self.nombre} dice beee')


vaca1 = Vaca('Aurora')
oveja1 = Oveja('Nube')

animales = [vaca1,oveja1]

for animal in animales:
    animal.hablar()

def animal_habla(animal):
    animal.hablar()

animal_habla(vaca1)


#La función len() posee polimorfismo al arrojar resultados propios para strings, listas, tuplas, etc.
palabra = "polimorfismo"
lista = ["Clases", "POO", "Polimorfismo"]
tupla = (1, 2, 3, 80)

items  = [palabra,lista,tupla]

for item in items:
    print(len(item))