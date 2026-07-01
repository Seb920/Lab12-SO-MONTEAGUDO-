#!/bin/bash
# backup_seguro.sh — Script de backup con buenas practicas de seguridad
set -euo pipefail

# --- Validacion de parametros ---
if [ "$#" -ne 2 ]; then
    echo "Uso: $0 <carpeta_origen> <carpeta_destino>" >&2
    exit 1
fi

origen="$1"
destino="$2"

if [ ! -d "$origen" ]; then
    echo "Error: la carpeta origen '$origen' no existe." >&2
    exit 2
fi

if [ ! -d "$destino" ]; then
    echo "Error: la carpeta destino '$destino' no existe." >&2
    exit 3
fi

# --- Generacion de nombre unico para el backup ---
fecha=$(date +"%Y%m%d_%H%M%S")
nombre_backup="backup_${fecha}.tar.gz"
ruta_backup="${destino}/${nombre_backup}"

# --- Crear backup con tar ---
echo "Creando backup de '$origen' en '$ruta_backup'..."
tar -czf "$ruta_backup" -C "$(dirname "$origen")" "$(basename "$origen")"

# --- Permisos restrictivos ---
chmod 600 "$ruta_backup"

# --- Verificacion final ---
if [ -f "$ruta_backup" ]; then
    echo "Backup creado exitosamente: $ruta_backup"
    ls -lh "$ruta_backup"
else
    echo "Error: el backup no fue creado." >&2
    exit 4
fi
