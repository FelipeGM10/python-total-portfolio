import os

#getcwd: significa Current Working Directory
'''ruta = os.getcwd()
print(ruta)'''

#Permite cambiar la ruta actual de trabajo
ruta = os.chdir('/Users/felipegonzalezylopez/Desktop/Ruta alternativa Python')

#es posible crear una nueva carpeta/directorio mendiante mkdir
'''ruta1 = os.mkdir('/Users/felipegonzalezylopez/Desktop/Ruta alternativa Python/otra')'''

#rmdir(): Para eliminar directorios
'''os.rmdir('/Users/felipegonzalezylopez/Desktop/Ruta alternativa Python/otra')'''

archivo = open('otro_archivo.txt', 'w')
archivo.write('Nuevo texto')
print(archivo)
archivo.close()

#Sea una ruta específica:
ruta2 = '/Users/felipegonzalezylopez/Desktop/Ruta alternativa Python/prueba.txt'

arch = os.path.basename(ruta2)
rutarch = os.path.dirname(ruta2)

elementos = os.path.split(ruta2)

print(arch)
print(rutarch)
print(elementos)

otro_archivo = open('/Users/felipegonzalezylopez/Desktop/Pytho TOTAL/Dia6/Prueba.txt')
print(otro_archivo.read())