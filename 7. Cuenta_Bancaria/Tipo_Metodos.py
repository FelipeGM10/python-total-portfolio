class Pajaro:
    alas = True

    #Se está creándo el método construcutor que asignará atributos a la clase
    def __init__(self, color, especie):
        self.color = color
        self.especie = especie
    #Método de instancia
    def piar(self):
        print(f'Pio pio, mi color es {self.color}')

    # Método de instancia
    def volar(self, metros):
        print(f'El pájaro ha volado {metros} metros')
        self.piar()

    def pintar_negro(self):
        self.color = 'Negro'
        print(f'El pájaro ahora es {self.color}')

    #Método de clase: No se pueden modificar los atributos de las instancias pero sí de las clases
    @classmethod
    def poner_huevos(cls, cantidad):
        print(f'Puso {cantidad} huevos')

    #Método estático: : Utilizado para evitar que se modifiquen los atritbutos de las clases e instancias
    @staticmethod
    def mirar():
        print('El pájaro mira')

piolin = Pajaro('Amarillo','Canario')

piolin.volar(50)
piolin.pintar_negro()
piolin.alas = False

print(piolin.alas)
print(Pajaro.alas)

Pajaro.poner_huevos(2)
Pajaro.mirar()

#Para revivir un personaje
class Jugador:
    vivo = False

    @classmethod
    def revivir(cls):
        cls.vivo = True

#Para restar disparos disponibles
class Personaje:

    def __init__(self, cantidad_flechas):
        self.cantidad_flechas = cantidad_flechas

    def lanzar_flecha(self):
        self.cantidad_flechas -= 1