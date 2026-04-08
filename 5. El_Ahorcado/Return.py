def multiplicar(num1,num2):
    total = num1*num2
    return total

resultado = multiplicar(4,689)
print(resultado)

def invertir_palabra(palabra):
    mayus = palabra[::-1].upper()
    return mayus

p = invertir_palabra('rojo')
print(p)