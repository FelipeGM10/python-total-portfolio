class Pajaro:
    alas = True

    #Se está creándo el método construcutor que asignará atributos a la clase
    def __init__(self, color, especie):
        self.color = color
        self.especie = especie

    def piar(self):
        print(f'Pio pio, mi color es {self.color}')

    def volar(self, metros):
        print(f'El pájaro ha volado {metros} metros')

piolin = Pajaro('Amarillo','Canario')

piolin.volar(50)
piolin.piar()