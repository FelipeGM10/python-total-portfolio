import pyttsx3
import speech_recognition as sr
import pywhatkit
import yfinance as yf
import pyjokes
import webbrowser
import datetime
import wikipedia

#pyttsx3 permite que el sistema pueda hablar con nosotros
#SpeechRecognition permite que el sistema interprete nuestra hablar
#pywhatkit el sistema podrá abrir sitios externos
#yfinance biblioteca: Yahoo Finance
#pyjokes permite contar chistes
#webrowser permite navegar en internet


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


# informar el dia de la semana
def pedir_dia():

    # crear variable con datos de hoy
    dia = datetime.date.today()
    print(dia)

    # crear variable para el dia de semana
    dia_semana = dia.weekday()
    print(dia_semana)

    # diccionario con nombres de días
    calendario = {0: 'Lunes',
                  1: 'Martes',
                  2: 'Miércoles',
                  3: 'Jueves',
                  4: 'Viernes',
                  5: 'Sábado',
                  6: 'Domingo'}

    # decir el dia de la semana
    hablar(f'Hoy es {calendario[dia_semana]}')


# informar qué hora es
def pedir_hora():

    # crear una variable con datos de la hora
    hora = datetime.datetime.now()
    hora = f'En este momento son las {hora.hour} horas con {hora.minute} minutos y {hora.second} segundos'
    print(hora)

    # decir la hora
    hablar(hora)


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


# función central del asistente
def pedir_cosas():

    # activar saludo inicial
    saludo_inicial()

    # variable de corte
    comenzar = True

    # loop central
    while comenzar:

        # activar el micro y guardar el pedido en un string
        pedido = trasformar_audio_en_texto().lower()

        if 'abre youtube' in pedido or 'abrir youtube' in pedido or 'abras youtube' in pedido or 'abriendo youtube' in pedido:
            hablar('Con gusto, estoy abriendo YouTube')
            webbrowser.open('https://www.youtube.com')
            continue
        elif 'abre el navegador' in pedido or 'abrir navegador' in pedido or 'abriendo el navegador' in pedido:
            hablar('Claro, estoy en eso')
            webbrowser.open('https://www.google.com')
            continue
        elif 'qué día es hoy' in pedido:
            pedir_dia()
            continue
        elif 'qué hora es' in pedido:
            pedir_hora()
            continue
        elif 'cómo te llamas' in pedido:
            hablar('Mi nombre es Paulina y estoy para servirte. Es un gusto')
            continue
        elif 'busca en wikipedia' in pedido or 'busques en wikipedia' in pedido :
            hablar('Buscando eso en wikipedia')

            try:
                pedido = pedido.replace('busca en wikipedia', '')
                wikipedia.set_lang('es')
                resultado = wikipedia.summary(pedido, sentences=1)
                hablar('Wikipedia dice lo siguiente:')
                hablar(resultado)
                continue
            except:
                hablar("Parece que no encontré un artículo relacionado, inténtalo con otro concepto")
                continue
        elif 'busca en internet' in pedido:
            hablar('Ya mismo estoy en eso')
            pedido = pedido.replace('busca en internet', '')
            pywhatkit.search(pedido)
            hablar('Esto es lo que he encontrado')
            continue
        elif 'envía un mensaje' in pedido or 'por whatsapp' in pedido or 'mensaje de whatsapp' in pedido:
            hablar('Claro! Díctame el mensaje que quieres enviar')
            pedido = trasformar_audio_en_texto().lower()
            hablar('Muy bien. El mensaje que quieres enviar es: ' + pedido + 'Esto es correcto?')
            pedidosn = trasformar_audio_en_texto().lower()
            if 'sí' in pedidosn or 'si' in pedidosn:
                hablar('¿A quién quieres enviarlo?')
                pedidoto = trasformar_audio_en_texto().lower()
                contactos = {'sofi': '5560773130'}
                destinatario = pedidoto.split('a')[-1].strip()
                print(destinatario)
                try:
                    destinatario_buscado = contactos[destinatario]
                    print(destinatario_buscado)
                    pywhatkit.sendwhatmsg(destinatario_buscado,pedido,0,True)
                    hablar('El mensaje ha sido enviado')
                except:
                    hablar('Lo siento, no se puedo enviar el mensaje')
            else:
                hablar('Lo siento, no se pudo enviar el mensaje')
            continue
        elif 'reproducir' in pedido or 'reproduce' in pedido:
            hablar('Buena idea, ya comienzo a reproducirlo')
            pywhatkit.playonyt(pedido)
            continue
        elif 'chiste' in pedido or 'broma' in pedido:
            hablar(pyjokes.get_joke('es'))
            continue
        elif 'precio de las acciones' in pedido:
            accion = pedido.split('de')[-1].strip()
            print(accion)
            cartera = {'apple':'APPL',
                       'amazon':'AMZN',
                       'google':'GOOGL',
                       'walmart':'WMT',
                       'bimbo':'BIMBOA',
                       'chevrolet':'GM'}
            try:
                accion_buscada = cartera[accion]
                accion_buscada = yf.Ticker(accion_buscada)
                precio_actual = accion_buscada.info['regularMarketPrice']
                hablar(f'La encontré, el precio spot de la acción de {accion} es de {precio_actual}')
                continue
            except:
                hablar("Perdón pero no la he encontrado")
                continue
        elif 'adiós' in pedido:
            hablar("Me voy a descansar, cualquier cosa me avisas")
            break


pedir_cosas()