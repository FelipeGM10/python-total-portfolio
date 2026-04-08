import zipfile
from os import write

#el primer parámetro será el nombre de la carpeta en donde será comprimido el archivo
mi_zip = zipfile.ZipFile('archivo_comprimido.zip','w')

mi_zip.write('mi_texto_A.txt')
mi_zip.write('mi_texto_B.txt')

mi_zip.close()

zip_abierto = zipfile.ZipFile('archivo_comprimido.zip','r')
#El método extract() requiere como argumento el archivo a extraer
zip_abierto.extractall()

import shutil

carpeta_origen = '/Users/felipegonzalezylopez/Desktop/Recetas'
archivo_destino = 'Todo_Comprimido'

#Parámetros: nombre del archivo, formato, origen
shutil.make_archive(archivo_destino,'zip',carpeta_origen)

#Parámetros: nombre del archivo, ruta o nombre de la carpeta destino o a ser creada, formato (ya que puede crear archivos . “zip”, “tar”, “gztar”, “bztar”, “xztar”)
shutil.unpack_archive('Todo_Comprimido.zip', 'Extraccion_Terminada', 'zip')