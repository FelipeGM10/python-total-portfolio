from pathlib import Path

base = Path.home()
guia  = Path(base, 'Europa', Path('Barcelona', 'Sagrada_Familia.txt'))
guia2 = guia.with_name('La pedrera.txt')
print(base)
print(guia)
#Devuelve el antecesor de una ruta determinada, para seleccionar una porcion de la ruta
print(guia.parent)
print(guia2)


#Sea un a rama de carpetas cuya madre sea Europa y contenga España y Francia, en cuyas carpetas habrán ciudades con sus respectivos archivos:

guiaEu = Path(Path.home(),'Europa')

#Para llamar todos los archivos dentro de la ruta especificada, se usa simplemente "*.txt". Lo siguiente mostrará TODOS los archivos dentro de todas las subcarpetas de la ruta
for txt in Path(guiaEu).glob('**/*.txt'):
    print(txt)

#Se utiliza para recuperar rutas relacionadas con una ruta más larga
guia3 =Path('Europa', 'España', 'Barcelona', 'Sagrada_Familia.txt')
en_europa = guia3.relative_to(Path('Europa'))
en_espania = guia3.relative_to(Path('Europa', 'España'))
en_barcelona = guia3.relative_to(Path('Europa', 'España', 'Barcelona'))
print(en_europa)
print(en_espania)