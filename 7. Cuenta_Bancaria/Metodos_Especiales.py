mi_lista = [1,1,1,1,1]
print(len(mi_lista))

class Objeto:
    pass
mi_objeto = Objeto()
print(mi_objeto)


class CD:
    def __init__(self,autor, titulo, canciones):
        self.autor = autor
        self.titulo = titulo
        self.canciones = canciones
    #Se define el comportamiento del método STR cuando este sea invocado en una instancia de la clase
    def __str__(self):
        return f'Album: {self.titulo} de {self.autor}'

    def __len__(self):
        return self.canciones
    def __del__(self):
        print('Se ha eliminado la instancia :(')
mi_CD = CD('Pink Floyd', 'The Wall', 24)

#Si se castea a str aparece la ubicación de objeto, sin embargo, tras aplicar el método especial se muestra así
print(str(mi_CD))
print(mi_CD)
print(len(mi_CD))

#Esta función elimina la instancia que ha sido creada
del mi_CD