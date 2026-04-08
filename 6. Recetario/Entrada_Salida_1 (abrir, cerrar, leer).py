mi_archivo = open('Prueba.txt')
'''print(mi_archivo.read())'''

#Pasar un parámetro indica la cantidad de caracteres a incluir
una_linea = mi_archivo.readline(1)
#se pueden utilizar los métodos propios de los strings
print(una_linea.upper())
#El sistema sabe cuándo fue la última lectura y desde ahí comienza a leer
una_linea = mi_archivo.readline()
#rstrip: elimina el salto de linea que lee del archivo
print(una_linea.rstrip())

una_linea = mi_archivo.readline()
print(una_linea)

#Leer cada linea en ciclo for: (No se muestra ya que el sistema llegó hasta el final del archivo)
for l in mi_archivo:
    print('Aquí dice: ' + l)

#Se genera una lista de todos los elementos (lineas) del archivo.
todas = mi_archivo.readlines()
print(todas)

mi_archivo.close()