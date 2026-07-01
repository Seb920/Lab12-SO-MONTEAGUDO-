import re
import os
import sys

CARPETA_PERMITIDA = "datos"
CARACTERES_PELIGROSOS = re.compile(r'[;|$&<>`\'\"\\]')

def validar_ruta(ruta):
    # Rechazar rutas absolutas
    if os.path.isabs(ruta):
        return False, "Ruta absoluta no permitida."

    # Rechazar caracteres peligrosos
    if CARACTERES_PELIGROSOS.search(ruta):
        return False, "Caracteres peligrosos detectados."

    # Normalizar y rechazar traversal con ..
    ruta_normalizada = os.path.normpath(ruta)
    if ".." in ruta_normalizada.split(os.sep):
        return False, "Traversal de directorio (..) no permitido."

    # Aceptar solo rutas dentro de datos/
    if not ruta_normalizada.startswith(CARPETA_PERMITIDA + os.sep) and \
       ruta_normalizada != CARPETA_PERMITIDA:
        return False, f"Solo se permiten rutas dentro de '{CARPETA_PERMITIDA}/'."

    return True, "Ruta valida."


# Casos de prueba
pruebas = [
    "datos/reporte.txt",
    "datos/notas/informe.pdf",
    "datos/archivo_2024.csv",
    "/etc/passwd",
    "../etc/shadow",
    "datos/../secreto.txt",
    "datos/arch;ivo.txt",
    "otro_dir/archivo.txt",
]

print(f"{'Ruta':<35} {'Resultado':<12} {'Razon'}")
print("-" * 75)
for ruta in pruebas:
    valida, razon = validar_ruta(ruta)
    estado = "ACEPTADA" if valida else "RECHAZADA"
    print(f"{ruta:<35} {estado:<12} {razon}")
