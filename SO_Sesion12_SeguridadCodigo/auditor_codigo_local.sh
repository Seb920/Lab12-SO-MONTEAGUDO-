#!/bin/bash
set -u

proyecto="${1:-}"
if [ -z "$proyecto" ] || [ ! -d "$proyecto" ]; then
    echo "Uso: $0 <carpeta_proyecto_existente>"
    exit 1
fi

mkdir -p "$proyecto/reportes"
reporte="$proyecto/reportes/auditoria_seguridad_codigo.log"
: > "$reporte"

echo "Auditoria local de codigo - $(date)" | tee -a "$reporte"
echo "Proyecto: $proyecto"               | tee -a "$reporte"
echo "--------------------------------------" | tee -a "$reporte"

echo "[1] Archivos detectados" | tee -a "$reporte"
find "$proyecto" -type f \( -name "*.c" -o -name "*.h" -o -name "*.sh" -o -name "*.py" \) \
    | tee -a "$reporte"

echo "" >> "$reporte"
echo "[2] Patrones de riesgo" | tee -a "$reporte"
grep -RInE "strcpy|strcat|gets\(|sprintf\(|system\(|chmod 777|password\s*=|token\s*=" \
    "$proyecto" --include="*.c" --include="*.h" --include="*.sh" --include="*.py" \
    | tee -a "$reporte" || true

echo "" >> "$reporte"
echo "[3] cppcheck" | tee -a "$reporte"
if find "$proyecto" -type f \( -name "*.c" -o -name "*.h" \) | grep -q .; then
    cppcheck --enable=all --inconclusive "$proyecto" 2>> "$reporte" || true
else
    echo "No se encontraron archivos C/C++." | tee -a "$reporte"
fi

echo "" >> "$reporte"
echo "[4] shellcheck" | tee -a "$reporte"
find "$proyecto" -type f -name "*.sh" -print0 | while IFS= read -r -d '' sh; do
    echo "Revisando $sh" | tee -a "$reporte"
    shellcheck "$sh" >> "$reporte" 2>&1 || true
done

echo ""
echo "Reporte generado en: $reporte"
