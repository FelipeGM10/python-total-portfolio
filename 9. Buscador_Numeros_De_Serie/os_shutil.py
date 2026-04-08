import os
import shutil
import send2trash

print(os.getcwd())
archivo = open('curso.txt', 'w')
archivo.write('Texto de ejemplo')
archivo.close()

print(os.listdir())
#A partir del objeto shutil, mueve un archivo
'''shutil.move('curso.txt', '/Users/felipegonzalezylopez/Desktop/Python_TOTAL/Día9')'''

#Para eliminar un archivo, unlink: elimina un archivo según la ruta que se provee. rmdir: elimina una carpeta vacía. rmtree: elimina una ruta que sea indicada (nunca usar)
#mandando a papelera mediante el objeto send2trash
'''send2trash.send2trash('curso.txx')'''

#Muestra el arbol de archivos y carpetas de la ruta pasada. Este es un generador que no ocupa espacio en memoria sino que provee según la exigencia del iterador
print(os.walk('/Users/felipegonzalezylopez/Desktop/Python_TOTAL'))

ruta = '/Users/felipegonzalezylopez/Desktop/Recetas'

for carpeta, subcarpeta, archivo in os.walk(ruta):
    print(f'En la carpeta: {carpeta}')
    print('las subcarpetas son: ')
    for subc in subcarpeta:
        print(f'\t{subc}')
    print('Los archivos son: ')
    for arx in archivo:
        if arx.startswith('Ensalada'):
            print(f'\t{arx}')
    print('\n')