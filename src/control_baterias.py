"""Modulo de control del banco de baterias (Tarea 2)."""

UMBRAL_DESCARGA = 21.0
UMBRAL_FLOTACION = 27.5
UMBRAL_CRITICO = 30.0
CICLOS_PRUEBA = 10


def evaluar_voltaje(voltios):
    """Devuelve (mensaje, nuevo_voltaje, es_critico) para una lectura."""
    if voltios > UMBRAL_CRITICO:
        mensaje = "PELIGRO: Sobretension extrema. Fusible abierto."
        return mensaje, voltios, True
    if voltios < UMBRAL_DESCARGA:
        mensaje = "Proteccion: Desconexion de carga por descarga"
        return mensaje, voltios + 1.0, False
    if voltios <= UMBRAL_FLOTACION:
        mensaje = "Proteccion: Sistema operativo en flotacion"
        return mensaje, voltios + 0.2, False
    mensaje = "Proteccion: Disipador termico activado"
    return mensaje, voltios - 1.5, False


def simular_banco_baterias(voltios=24.0, ciclos=CICLOS_PRUEBA):
    """Simula el monitoreo y detiene el ciclo en condicion critica."""
    for _ in range(ciclos):
        mensaje, voltios, es_critico = evaluar_voltaje(voltios)
        print(mensaje)
        if es_critico:
            break
    return voltios


if __name__ == "__main__":
    simular_banco_baterias()
