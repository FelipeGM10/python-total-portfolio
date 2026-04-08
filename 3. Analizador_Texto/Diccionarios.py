cliente = {'nombre':'Juan', 'apellido':'Fernandez', 'peso':88, 'estatura':1.76, 'Dias_habiles':['L','Ma','Mi','J','V']}

print(type(cliente))

consulta = cliente['Dias_habiles'][2]

print(consulta)

dic = {'c1':['a','b','c'], 'c2':['d','e','f']}

print(dic['c2'][1].upper())

#Agregar elementos a diccionarios

dic2 = {'a':'a', 2:['d','e','f']}
dic2[3] = 'c'
dic2['a2'] = 'nuevo'
dic2[2][1] = 'E'
print(dic2)

print(dic2.keys())
print(dic2.values())
print(dic2.items())