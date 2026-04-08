def ceros(*args):
    lista = list(args)
    valor_anterior = -1

    for v in lista:
        if v == 0 and valor_anterior == 0:
            return True
            break
        else:
            valor_anterior = v
    return False

print(ceros(0,2,5,1,0,3,0))