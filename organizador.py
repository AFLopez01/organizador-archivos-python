import os
import shutil
import sys

ruta_carpeta = os.path.dirname(sys.executable)


for archivo in os.listdir(ruta_carpeta):
    ruta_completa = os.path.join(ruta_carpeta, archivo)

    if os.path.isfile(ruta_completa) and not archivo.endswith('.exe'):
        nombre, extension = os.path.splitext(archivo)

        if extension:
            extension = extension[1:]  # Eliminar el punto inicial
            carpeta_destino = os.path.join(ruta_carpeta, extension)

            if not os.path.exists(carpeta_destino):
                os.makedirs(carpeta_destino)

            shutil.move(ruta_completa, carpeta_destino)
