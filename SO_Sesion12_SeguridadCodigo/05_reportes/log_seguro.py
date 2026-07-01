from datetime import datetime

def registrar(evento, usuario):
    with open("seguridad.log", "a", encoding="utf-8") as f:
        f.write(f"{datetime.now()} | usuario={usuario} | evento={evento}\n")

usuario = "estudiante01"
password = "ClaveSuperSecreta123"  # nunca se registra en el log
registrar("inicio de sesion fallido", usuario)
print("Log generado sin registrar password.")
