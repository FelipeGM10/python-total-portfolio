class Pajaro:
    alas = True

    #Se está creándo el método construcutor que asignará atributos a la clase
    def __init__(self, mi_parametro,especie):
        self.atributo = mi_parametro
        self.especie = especie

mi_pajaro = Pajaro('Negro','Tucán')

print(f'Mi pajaro es un {mi_pajaro.especie} y es de color {mi_pajaro.atributo}')
print(Pajaro.alas)
print(mi_pajaro.alas)