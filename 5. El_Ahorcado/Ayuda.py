dic = {'Clave1':100, 'Clave2':200 }

a = dic.popitem()

print(a)
print(dic)

'''#lstrip: remueve los caracteres designados'''
t = ",:_#,,,,,,:::____##Pyt%on_ _Total,,,,,,::#"
texto = t.lstrip(',:_#,,,,,,:::____##')
print(texto)

'''#insert: inserta un elemento en el índice indicado'''
frutas = ["mango", "banana", "cereza", "ciruela", "pomelo"]
frutas.insert(3,"naranja")
print(frutas)

'''#isdisjoint: compara si no hay elementos en común entre dos SETs'''
marcas_smartphones = {"Samsung", "Xiaomi", "Apple", "Huawei", "LG"}
marcas_tv = {"Sony", "Philips", "Samsung", "LG"}
conjuntos_aislados = marcas_smartphones.isdisjoint(marcas_tv)
