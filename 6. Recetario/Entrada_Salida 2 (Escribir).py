archivo = open('PruebaEj.txt', 'w') #El modo 'a' es muy utilizado para llevar un control de logs en archivos

#Para escribir es necesario abrir en modo 'w' o 'a'; en el primer caso, se sobreescribe, en el segundo, el texto se incerta al final
archivo.write('Soy el nuevo texto\n')
archivo.write('Hola')
archivo.write('Mundo')
archivo.write('''Hola Mundo
aquí estoy sin saltos
y con saltos''')

#En contraste con el nombre, no escribe lineas sino que escribe los strings uno detras del otro
archivo.writelines(['Hola','mundo','todo','junto'])

#Incertar por for
lineas = ['Hola','mundo','todo','junto']
for l in lineas:
    archivo.writelines(l  + '\n')

archivo.close()

mi_archivo = open('PruebaEj.txt', 'r')
print(mi_archivo.read())

mi_archivo.close()