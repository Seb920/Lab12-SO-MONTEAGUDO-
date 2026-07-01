#!/bin/bash
archivo=$(mktemp /tmp/reporte_seguridad.XXXXXX) || exit 1
chmod 600 "$archivo"
echo "Reporte generado por $USER" > "$archivo"
ls -l "$archivo"
cat "$archivo"
