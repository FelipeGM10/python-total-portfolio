# Controlador de Asistencia

Proyecto que identifica rostros a partir de una base de imagenes y registra la asistencia de empleados en un archivo CSV.

## Lo que demuestra

- Vision por computadora con `OpenCV`.
- Reconocimiento facial con `face_recognition`.
- Trabajo con archivos y registro de eventos.
- Integracion entre hardware y software mediante webcam.

## Archivo principal

- `asistencia.py`

## Como ejecutarlo

```bash
cd "14. Controlador_Asistencia"
python asistencia.py
```

## Requisitos

- Webcam disponible.
- Dependencias `opencv-python`, `face-recognition` y `numpy`.
- Imagenes de referencia dentro de la carpeta `Empleados/`.

## Nota

El archivo `registro.csv` se actualiza conforme se reconocen nuevos ingresos.
