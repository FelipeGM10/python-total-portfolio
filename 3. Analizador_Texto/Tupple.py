mi_tupple = (1,2,(10,20),4)

mi_tupple = list(mi_tupple)
mi_tupple = tuple(mi_tupple)
print(mi_tupple[2])

#Solo para la misma cantidad de elementos
t = 1,2,3
x,y,z = t
print(x,y,z)
print(len(t))
#cuenta la cantidad de apariciones en el Tupple
print(t.count(1))

#muestra el índice en el cual se encuentra el valor dentro del parentesis
print(t.index(2))