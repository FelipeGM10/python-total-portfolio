from pathlib import Path

carpeta = Path('/Users/felipegonzalezylopez/Desktop/Ruta alternativa Python')
archivo = carpeta / 'otro_archivo.txt'

mi_archivo = open(archivo)

print(mi_archivo.read())

