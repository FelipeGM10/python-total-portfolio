def cadena(palabra):
    palabra = list(set(palabra))
    palabra.sort()
    return palabra

print(cadena('entretenido'))