import pyttsx3
import speech_recognition as sr
import datetime

# opciones de voz / idioma
id1 = 'com.apple.eloquence.es-MX.Shelley'
id2 = 'com.apple.eloquence.es-MX.Sandy'
id3 = 'com.apple.voice.compact.es-MX.Paulina'
id4 = 'com.apple.eloquence.es-MX.Flo'


# escuchar nuestro micrófono y devolver el audio como texto
def trasformar_audio_en_texto():

    # almacenar recognizer en variable
    r = sr.Recognizer()

    # configurar el micrófono
    with sr.Microphone() as origen:

        # tiempo de espera
        r.pause_threshold = 0.8

        # informar que comenzó la grabación
        print("Ya puedes hablar")

        # guardar lo que escuche como audio
        audio = r.listen(origen)

        try:
            # buscar en google
            pedido = r.recognize_google(audio, language="es-mx")

            # prueba de que pudo ingresar
            print("Dijiste: " + pedido)

            # devolver pedido
            return pedido

        # en caso de que no comprenda el audio
        except sr.UnknownValueError:

            # prueba de que no comprendió el audio
            print("Ups, no entendí")

            # devolver error
            return "Sigo esperando..."

        # en caso de no resolver el pedido
        except sr.RequestError:

            # prueba de que no comprendió el audio
            print("Ups, no hay servicio")

            # devolver error
            return "Sigo esperando..."

        # error inesperado
        except:

            # prueba de que no comprendio el audio
            print("Ups, algo ha salido mal")

            # devolver error
            return "Sigo esperando..."


# función para que el asistente pueda ser escuchado
def hablar(mensaje):

    # encender el motor de pyttsx3. El nombre "engine" es una convención
    engine = pyttsx3.init()
    engine.setProperty('voice', id3)

    # pronunciar mensaje
    engine.say(mensaje)
    engine.runAndWait()

# función saludo inicial
def saludo_inicial():

    # crear variable con datos de hora
    hora = datetime.datetime.now()
    if hora.hour < 6 or hora.hour > 19:
        momento = 'Buenas noches'
    elif 6 <= hora.hour < 11:
        momento = 'Buen día'
    else:
        momento = 'Buenas tardes'

    # decir el saludo
    hablar(f'{momento}, soy Paulina, tu asistente personal. Por favor, dime en qué te puedo ayudar')

saludo_inicial()