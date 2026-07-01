import os
import hashlib
from datetime import datetime

ARCHIVO_LOG = "auditoria.log"
SAL = "ucsm_so_2024"

def anonimizar_usuario(usuario):
    dato = (SAL + usuario).encode("utf-8")
    return hashlib.sha256(dato).hexdigest()[:12]

def registrar_evento(tipo, usuario, recurso, detalle=""):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    usuario_hash = anonimizar_usuario(usuario)

    linea = (
        f"{timestamp} | "
        f"tipo={tipo} | "
        f"usuario={usuario_hash} | "
        f"recurso={recurso}"
    )
    if detalle:
        linea += f" | detalle={detalle}"
    linea += "\n"

    with open(ARCHIVO_LOG, "a", encoding="utf-8") as f:
        f.write(linea)

    print(f"[LOG] {linea.strip()}")


# --- Crear archivo con permisos restrictivos ---
if not os.path.exists(ARCHIVO_LOG):
    open(ARCHIVO_LOG, "w").close()
os.chmod(ARCHIVO_LOG, 0o600)

# --- Evento 1: Acceso permitido ---
registrar_evento(
    tipo="ACCESO_PERMITIDO",
    usuario="estudiante01",
    recurso="/datos/reporte.txt",
    detalle="lectura exitosa"
)

# --- Evento 2: Acceso rechazado ---
registrar_evento(
    tipo="ACCESO_RECHAZADO",
    usuario="estudiante02",
    recurso="/datos/config.cfg",
    detalle="permisos insuficientes"
)

# --- Evento 3: Error de validacion ---
registrar_evento(
    tipo="ERROR_VALIDACION",
    usuario="estudiante01",
    recurso="/datos/notas.csv",
    detalle="formato de entrada invalido"
)

# --- Mostrar log y permisos ---
print("\n--- Contenido del log ---")
with open(ARCHIVO_LOG, "r", encoding="utf-8") as f:
    print(f.read())

print("--- Permisos del archivo ---")
os.system(f"ls -l {ARCHIVO_LOG}")
