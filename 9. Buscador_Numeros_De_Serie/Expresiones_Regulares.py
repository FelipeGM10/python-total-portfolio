import re

texto = 'Si necesitas ayuda, marca al (550)-234-1754 las 24 H. Servicio de ayuda online'

patron = 'ayuda'

busqueda = re.search(patron,texto)
#SPAN: da la ubicación de la palabra encontrada; start: índice del comienzo; end: índice del fin
print(busqueda)

busqueda2 = re.findall(patron,texto)
print(busqueda2)

#Para encontrar todas la ubicaciones:
for hallazgo in re.finditer(patron,texto):
    print(hallazgo.span())


texto1  = 'Llama al 234-455-8872 ya mismo'
patron = re.compile(r'(\d{3})-(\d{3})-(\d{4})')

resul = re.search(patron,texto1)
print(resul)
#mostrará solo la coincidencia, y el parámetro será el número de grupo
print(resul.group())

clave = input('Clave: ')

patron_clave = r'\D{1}\w{7}'
chequear = re.search(patron_clave,clave)
if chequear:
    print('Bienvenido')
    print(chequear)
else:
    print('Clave inválida')


texto2 = 'No atendemos los martes por las tardes'
busca = re.search(r'lunes|martes', texto2)
print(busca)
busca2 = re.search(r'...demos...', texto2)
print(busca2)

#Para buscar la coincidencia con el inicio: ^; para buscar al final del texto: $
busca_inicio = re.search(r'^\D', texto2)
print(busca_inicio)

#Jugando con exclusiones:
#Los paréntesis cuadrados con ^ dentro excluyen el caracter [^]
bus1 = re.findall(r'[^\s]',texto2)
bus2 = re.findall(r'\S', texto2)

print(bus1)
print(bus2)
#Al poner + al final, buscará todas las veces que exista la exclusión del espacio vació y construirá una lista de palabras ya que cada vez que encuentre un espacio vacío, encontrará el grupo
bus3 = re.findall(r'[^\s]+',texto2)
print(''.join(bus3))


#Valudación email:
def verificar_email(email):
    patron = r'@\w+\.com'
    #En caso de terminar con .com r'@.+\.com$'
    busca = re.search(patron, email)

    if busca:
        print("Ok")
    else:
        print("La dirección de email es incorrecta")


#Validación inicio Saludo:
def verificar_saludo(frase):
    prueba = r'^Hola'
    busca = re.search(prueba, frase)
    if busca:
        print("Ok")
    else:
        print("No has saludado")

#Verificar CP
def verificar_cp(cp):
    prueba = r'\w{2}\d{4}'
    busca = re.search(prueba, cp)
    if busca:
        print("Ok")
    else:
        print("El código postal ingresado no es correcto")