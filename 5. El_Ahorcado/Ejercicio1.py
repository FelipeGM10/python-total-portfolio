def devolver_distintos(n1, n2, n3):
    suma = n1 + n2 + n3
    mayor = 0
    menor = 0
    intermedio = 0

    if n1>n2 and n1>n3:
        mayor = n1
    elif n2>n1 and n2>n3:
        mayor = n2
    else:
        mayor = n3

    if n1<n2 and n1<n3:
        menor = n1
    elif n2<n1 and n2<n3:
        menor = n2
    else:
        menor = n3

    intermedio = suma - mayor - menor

    if suma > 15:
        return mayor
    elif suma < 10:
        return menor
    else:
        return intermedio


print(devolver_distintos(5,2,9))

#Usando listas:
''' 
 lista = [n1,n2,n3]
 if suma > 15:
     return max(lista)
 elif suma < 10:
     return min(lista)
 else:  
     return suma - max(lista) - min(lista)'''