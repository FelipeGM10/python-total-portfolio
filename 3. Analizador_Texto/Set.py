mi_set = set([1,2,3,4,5,(1,2,3)])

print(type(mi_set))
print(len(mi_set))
print(mi_set)
print(2 in mi_set)

s1 = {1,2,3}
s2 = {3,4,5}

s3 = s1.union(s2)
s3.add(6)
s3.remove(3)

#No arroja error ya que, al descartar, no importa que el elememto no se encuentre en el SET
s3.discard(7)
#Elimina un elemento aleatorio?
sorteo = s3.pop()
#limpia y vacia el SET
s2.clear()
print(s3)
print(sorteo)