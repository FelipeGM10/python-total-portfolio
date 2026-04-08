def suma():
    n1 = int(input('Número 1: '))
    n2 = int(input('Número 2: '))
    print(n1+n2)
    print('Gracias por sumar')

try:
    #Código que se quiere intentar
    suma()
except TypeError:
    #Código a ejecutar si no hay error
    print('Estas intentando concatenar tipos distintos de datos')
except ValueError:
    print('Ese no es un número')
else:
    #Código a ejecutar si NO hay error. En algunas ocasiones se usará
    print('Hiciste todo bien')
finally:
    #Código que se ejecutará de todos modos; este no tiene tanta aplicación
    print('Eso fue todo')

def pedir_numero():

    while True:
        try:
            numero = int(input('Dame un número: '))
        except:
            print('Ese No es un número')
        else:
            print(f'Ingresaste el número {numero}')
            break
    print('Gracias')

pedir_numero()

def cociente(num1,num2):
    try:
        print(num1/num2)
    except TypeError:
        print("Los argumentos a ingresar deben ser números")
    except ZeroDivisionError:
        print("El segundo argumento no debe ser cero")

def abrir_archivo(nombre_archivo):
    try:
        archivo = open(nombre_archivo)
    except FileNotFoundError:
        print("El archivo no fue encontrado")
    except:
        print("Error desconocido")
    else:
        print("Abriendo exitosamente")
    finally:
        print("Finalizando ejecución")