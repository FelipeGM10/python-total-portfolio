# Python Total Portfolio

Coleccion de proyectos y practicas desarrolladas durante un curso intensivo de Python. Cada carpeta corresponde a un dia de aprendizaje enfocado en una habilidad concreta y, cuando aplica, en un proyecto pequeno que integra lo aprendido.

Este repositorio esta curado para funcionar como portafolio: conserva la progresion del curso, destaca los proyectos mas representativos y excluye archivos temporales, entornos virtuales y artefactos generados.

## Objetivo

Mostrar de forma ordenada la evolucion de mis habilidades en Python, desde fundamentos del lenguaje hasta proyectos con interfaces graficas, scraping web, automatizacion, reconocimiento facial y desarrollo web con Django.

## Habilidades Demostradas

- Sintaxis base, tipos de datos, control de flujo y funciones.
- Manipulacion de strings, colecciones y archivos.
- Programacion orientada a objetos.
- Generadores, decoradores, manejo de errores y pruebas basicas.
- Expresiones regulares, `pathlib`, `os` y automatizacion local.
- Web scraping con `requests`, `BeautifulSoup` y `lxml`.
- Interfaces graficas con `tkinter`.
- Desarrollo de videojuegos con `pygame`.
- Integracion con voz, busquedas web y librerias externas.
- Vision por computadora con `OpenCV` y `face_recognition`.
- Desarrollo web con Django, autenticacion y CRUD.

## Proyectos Destacados

| Proyecto | Descripcion | Tecnologias |
| --- | --- | --- |
| [8. Consola_Turnos](./8.%20Consola_Turnos) | Sistema de turnos por rubro para farmacia usando generadores. | Python, generadores, pruebas unitarias |
| [9. Buscador_Numeros_De_Serie](./9.%20Buscador_Numeros_De_Serie) | Busqueda automatizada de numeros de serie en una estructura de directorios. | Python, regex, `os`, `pathlib` |
| [10. Invasion_Espacial](./10.%20Invasio%CC%81n_Espacial) | Juego estilo Space Invaders con puntaje, audio y colisiones. | Python, `pygame` |
| [11. Extractor_Datos_Web](./11.%20Extractor_Datos_Web) | Extraccion de libros con alta calificacion desde Books to Scrape. | Python, `requests`, `bs4`, `lxml` |
| [12. Gestor_Grafico_Restaurante](./12.%20Gestor_Gra%CC%81fico_Restaurante) | Sistema de facturacion con interfaz grafica y generacion de recibos. | Python, `tkinter` |
| [13. Asistente_De_Voz](./13.%20Asistente_De_Voz) | Asistente virtual por voz con consultas, busquedas y automatizaciones basicas. | Python, voz, APIs |
| [14. Controlador_Asistencia](./14.%20Controlador_Asistencia) | Registro de asistencia mediante reconocimiento facial. | Python, `opencv`, `face_recognition` |
| [16. WebApp_ToDoApp](./16.%20WebApp_ToDoApp) | Aplicacion web de tareas con autenticacion de usuarios y CRUD. | Python, Django, SQLite |

## Ruta de Aprendizaje

| Dia | Enfoque |
| --- | --- |
| 1 | Entradas, salidas y primer proyecto simple. |
| 2 | Variables, operaciones y calculo de comisiones. |
| 3 | Strings, listas, diccionarios, sets y analisis de texto. |
| 4 | Condicionales, bucles y juego de adivinar el numero. |
| 5 | Funciones y proyecto de ahorcado. |
| 6 | Archivos, rutas y recetario en consola. |
| 7 | POO y simulacion de cuenta bancaria. |
| 8 | Generadores, decoradores, pruebas y consola de turnos. |
| 9 | Regex, tiempo, rutas y buscador de numeros de serie. |
| 10 | Videojuego en `pygame`. |
| 11 | Web scraping y analisis de contenido HTML. |
| 12 | Interfaz grafica para restaurante con `tkinter`. |
| 13 | Asistente de voz con librerias externas. |
| 14 | Reconocimiento facial y control de asistencia. |
| 16 | Web app de tareas con Django. |

## Como Ejecutar

1. Crea y activa un entorno virtual:

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Instala dependencias generales:

```bash
pip install -r requirements.txt
```

3. Entra a la carpeta del proyecto que quieras ejecutar y sigue las instrucciones de su `README.md`.

## Nota

- Algunos proyectos requieren recursos locales como imagenes, audio, camara web o microfono.
- Varios ejercicios mantienen nombres originales del curso para conservar el contexto de aprendizaje.
- Las dependencias del archivo `requirements.txt` cubren los proyectos principales del portafolio; no todos los dias necesitan todas las librerias.
