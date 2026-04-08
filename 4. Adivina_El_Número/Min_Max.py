lista = [1321,3,12,2,32,457,42]
print(f'El mayor es {max(lista)} y el menor es {min(lista)}')

nombres = ['juan','pablo', 'alicia', 'carlos']
print(min(nombres))

#En caracteres, considera primero a las Mayúsculas, si 'C' fuera minúscula, consideraría alfabéticamente a la 'a' como la mínima o más pequeña
nombre = 'Carlos'
print(min(nombre))
print(min(nombre.lower()))

dic = {'C1':12 , 'C2':11}
#Considera solo las claves
print(min(dic))
#considera el Tuple de diccionarios
print(min(dic.items()))
#considera solo los valores
print(min(dic.values()))