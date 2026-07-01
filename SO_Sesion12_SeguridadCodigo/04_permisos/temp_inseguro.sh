#!/bin/bash
archivo="/tmp/reporte_seguridad.txt"
echo "Reporte generado por $USER" > "$archivo"
ls -l "$archivo"
cat "$archivo"
