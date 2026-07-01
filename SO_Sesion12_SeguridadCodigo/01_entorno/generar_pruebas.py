import subprocess
import random
import string

PROGRAMA = "./validar_numero"
TOTAL_PRUEBAS = 50

def generar_entrada():
    tipo = random.choice([
        "numero_valido",
        "numero_limite",
        "numero_negativo",
        "numero_grande",
        "texto",
        "simbolos",
        "vacio",
        "espacios",
        "mixto"
    ])

    if tipo == "numero_valido":
        return str(random.randint(0, 120))
    elif tipo == "numero_limite":
        return random.choice(["0", "120", "119", "1"])
    elif tipo == "numero_negativo":
        return str(random.randint(-999, -1))
    elif tipo == "numero_grande":
        return str(random.randint(121, 99999))
    elif tipo == "texto":
        largo = random.randint(1, 15)
        return ''.join(random.choices(string.ascii_letters, k=largo))
    elif tipo == "simbolos":
        return ''.join(random.choices("!@#$%^&*();|`~", k=random.randint(1, 10)))
    elif tipo == "vacio":
        return ""
    elif tipo == "espacios":
        return " " * random.randint(1, 5)
    elif tipo == "mixto":
        return ''.join(random.choices(string.printable, k=random.randint(1, 20)))


aceptadas = 0
rechazadas = 0
errores = 0

print(f"{'#':<4} {'Entrada':<25} {'Resultado':<12} {'Salida'}")
print("-" * 70)

for i in range(1, TOTAL_PRUEBAS + 1):
    entrada = generar_entrada()

    try:
        resultado = subprocess.run(
            [PROGRAMA, entrada],
            capture_output=True,
            text=True,
            timeout=3
        )

        if resultado.returncode == 0:
            aceptadas += 1
            estado = "ACEPTADA"
            salida = resultado.stdout.strip()
        else:
            rechazadas += 1
            estado = "RECHAZADA"
            salida = resultado.stderr.strip()

    except subprocess.TimeoutExpired:
        errores += 1
        estado = "TIMEOUT"
        salida = "El programa no respondio"
    except Exception as e:
        errores += 1
        estado = "ERROR"
        salida = str(e)

    entrada_display = repr(entrada)[:24]
    print(f"{i:<4} {entrada_display:<25} {estado:<12} {salida}")

print("\n" + "=" * 70)
print(f"RESUMEN: {TOTAL_PRUEBAS} pruebas ejecutadas")
print(f"  Aceptadas : {aceptadas}")
print(f"  Rechazadas: {rechazadas}")
print(f"  Errores   : {errores}")
print(f"CONCLUSION: El programa {'NO fallo' if errores == 0 else 'FALLO en ' + str(errores) + ' casos'}.")
