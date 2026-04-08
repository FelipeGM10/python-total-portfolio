import pyttsx3

id1 = 'com.apple.eloquence.es-MX.Shelley'
id2 = 'com.apple.eloquence.es-MX.Sandy'
id3 = 'com.apple.voice.compact.es-MX.Paulina'
id4 = 'com.apple.eloquence.es-MX.Flo'

# funcion para que el asistente pueda ser escuchado
def hablar(mensaje):

    # encender el motor de pyttsx3. El nombre "engine" es una convención
    engine = pyttsx3.init()
    engine.setProperty('voice', id3)

    # pronunciar mensaje
    engine.say(mensaje)
    engine.runAndWait()

'''engine = pyttsx3.init()
for voz in engine.getProperty('voices'):
    idioma = "['es_MX']"
    voz2 = str(voz)
    if idioma in voz2:
        print(voz2)'''

hablar('Hola, mundo!')