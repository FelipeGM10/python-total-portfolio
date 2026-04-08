nombres = ['Ana', 'Hugo', 'Valeria']
edades = [63, 29, 42]
ciudades = ['Lima', 'Barcelona', 'CDMX']

# se combinarán hasta el largo de la lista más corta, el resto de los elementos será ignorado.
combinados = zip(nombres,edades, ciudades)
#No se podrán ver inmediatamente los Tuples
print(combinados)

combinados = list(combinados)

#Es necesario castearlo en una lista
print(combinados)

for nombre, edad, ciudad in combinados:
    print(f'{nombre} tiene {edad} años y vive en {ciudad}')