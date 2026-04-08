import pygame
import random
import math
from pygame import mixer
import io

#Inicializar pygame
pygame.init()

#Crear pantalla; set_mode((alto px, ancho px)
pantalla = pygame.display.set_mode((800,600))

#Título e ícono
pygame.display.set_caption('Invasión Espacial')
#Para el tamaño ideál del ícono es de 32px
icono = pygame.image.load('ovni.png')
pygame.display.set_icon(icono)
fondo = pygame.image.load('Fondo.jpg')

#Agregar música
mixer.music.load('hero-epic-opener-229762.mp3')
mixer.music.set_volume(0.3)
#Si no se coloca parámetro, se repetiría infinitamente, con '-1', se repite cada que acabe
mixer.music.play(-1)

#Convertir Fuentes
def fuente_bytes(fuente):
    #Abre el archivo TTF en modo lectura binaria
    with open(fuente,'rb') as f:
        #Lee todos los bytes del archivo y los almacena en una variable
        ttf_byte = f.read()
        #Crea un objeto ByteIO a partir de los bytes del archivo TTF
        return io.BytesIO(ttf_byte)

#Variables de Jugador
img_jugador = pygame.image.load('StarWars2.png')
jugador_x = 368
jugador_y = 500
jugador_x_cambio = 0


#Variables de Enemigo
img_enemigo = []
enemigo_x = []
enemigo_y = []
enemigo_x_cambio = []
enemigo_y_cambio = []
cantidad_enemigos = 8

for e in range(cantidad_enemigos):
    img_enemigo.append(pygame.image.load('enemigo.png'))
    enemigo_x.append(random.randint(0,736))
    enemigo_y.append(random.randint(50, 200))
    enemigo_x_cambio.append(0.2)
    enemigo_y_cambio.append(40)


#Variables de Bala
balas = []
img_bala = pygame.image.load('bala.png')
bala_x = 0
bala_y = 500
bala_x_cambio = 0
bala_y_cambio = 1
bala_visible = False

#Puntaje
puntaje = 0
fuente_como_byte = fuente_bytes('FreeSansBold.ttf')
fuente = pygame.font.Font(fuente_como_byte, 32)
texto_x = 10
texto_y = 10

#Texto Final del Juego
fuente_final =  pygame.font.Font(fuente_como_byte, 40)

#Función de GameOver
def texto_final():
    mi_fuente_final = fuente_final.render('GAME OVER', True, (255,255,255))
    pantalla.blit(mi_fuente_final, (260, 250))

#Función para mostar puntaje
def mostrar_puntaje(x,y):
    texto = fuente.render(f'Puntaje: {puntaje}', True, (255,255,255))
    pantalla.blit(texto,(x,y))

#Función del Jugador
def jugador(x,y):
    #El método blit sirve para 'arrojar'
    pantalla.blit(img_jugador, (x,y))

#Función del Enemigo
def enemigo(x,y, ene):
    pantalla.blit(img_enemigo[ene], (x,y))

#Función disparar bala
def disparar_bala(x,y):
    #Esto nos da acceso a la variable
    global bala_visible
    bala_visible = True
    pantalla.blit(img_bala,(x + 16,y + 10))

#Función detectar colisiones
def hay_colision(x_1,y_1,x_2,y_2):
    distancia = math.sqrt(math.pow(x_2 - x_1,2) + math.pow(y_2 - y_1,2))
    if distancia < 27:
        return True
    else:
        return False

#Loop del juego
se_ejecuta = True
while se_ejecuta:
    #El RGB se coloca al principio para no 'tapar' nada
    '''pantalla.fill((205, 144, 224))'''
    #Incertar imagen en el fondo
    pantalla.blit(fondo,(0,0))

    #Por cada evento que suceda en pygame; Todo lo que ocurra en pantalla es un evento: clic, load, scroll, etc.
    for evento in pygame.event.get():
        #Evento para cerrar el juego
        if evento.type == pygame.QUIT:
            se_ejecuta = False
        #KEYDOW se refiere al evento de presionar CUALQUIER tecla
        if evento.type == pygame.KEYDOWN:
            #En específico, la clave K refiere a la tecla y se desambigüa con _
            if evento.key == pygame.K_LEFT:
                jugador_x_cambio = -0.5
            if evento.key == pygame.K_RIGHT:
                jugador_x_cambio = 0.5
            if evento.key == pygame.K_SPACE:
                sonido_bala = mixer.Sound('disparo.mp3')
                sonido_bala.play()
                nueva_bala = {
                    "x": jugador_x,
                    "y": jugador_y,
                    "velocidad": -5
                }
                balas.append(nueva_bala)
                #if not bala_visible es igual a if bala_visible == False
                if not bala_visible:
                    bala_x = jugador_x
                    disparar_bala(bala_x,bala_y_cambio)

        #Evento para soltar tecla
        if evento.type == pygame.KEYUP:
            if evento.key == pygame.K_LEFT or evento.key == pygame.K_RIGHT:
                jugador_x_cambio = 0

    #Modificar posición del jugador
    jugador_x += jugador_x_cambio

    #Mantener dentro de bordes al Jugador
    if jugador_x <= 0:
        jugador_x = 0
    elif jugador_x >= 736:
        jugador_x = 736

    #Modificar posición del enemigo
    for e in range(cantidad_enemigos):

        #Fin del juego
        if enemigo_y[e] > 500:
            for k in range(cantidad_enemigos):
                enemigo_y[k] = 1000
            texto_final()
            break

        enemigo_x[e] += enemigo_x_cambio[e]

    #Mantener dentro de bordes al enemigo
        if enemigo_x[e] <= 0:
            enemigo_x_cambio[e] = 0.2
            enemigo_y[e] += enemigo_y_cambio[e]
        elif enemigo_x[e] >= 736:
            enemigo_x_cambio[e] = -0.2
            enemigo_y[e] += enemigo_y_cambio[e]

        # Colisión
        for bala in balas:
            colision_bala_enemigo = hay_colision(enemigo_x[e], enemigo_y[e], bala["x"], bala["y"])
            if colision_bala_enemigo:
                sonido_colision = mixer.Sound("medium-explosion-40472.mp3")
                sonido_colision.play()
                balas.remove(bala)
                puntaje += 1
                enemigo_x[e] = random.randint(0, 736)
                enemigo_y[e] = random.randint(20, 200)
                break

        enemigo(enemigo_x[e], enemigo_y[e], e)

    #Movimiento Bala
    for bala in balas:
        bala["y"] += bala["velocidad"]
        pantalla.blit(img_bala, (bala["x"] + 16, bala["y"] + 10))
        if bala["y"] < 0:
            balas.remove(bala)


    jugador(jugador_x,jugador_y)


    #Mostrar puntaje
    mostrar_puntaje(texto_x,texto_y)

    #Actualizar
    pygame.display.update()