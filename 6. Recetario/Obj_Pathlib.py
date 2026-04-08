from pathlib import Path, PureWindowsPath

carpeta = Path('/Users/felipegonzalezylopez/Desktop/Ruta alternativa Python/otro_archivo.txt')
ruta_windows = PureWindowsPath(carpeta)

#Al importar el objeto path, no es necesario abrir el archivo para leerlo
print(carpeta.read_text())
#Devuelve el nombre del archivo junto con su extención
print(carpeta.name)
#Devuelve solo la extención del archivo
print(carpeta.suffix)
#Devuelve solo el nombre del archivo
print(carpeta.stem)

if not carpeta.exists():
    print('Este archivo no existe')
else:
    print('Genial! Existe')

print(f'La ruta de windows sería: {ruta_windows}')

