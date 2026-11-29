"""Modulo de consulta de registros del analizador SDM630 (Tarea 3)."""

REGISTROS_SDM630 = {
    "0x00": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 250,
    },
    "0x06": {
        "phase": "L1",
        "data_format": "Float32",
        "alarm_threshold": 100,
    },
    "0x46": {
        "phase": "System",
        "data_format": "Float32",
        "alarm_threshold": 52,
    },
}

NOMBRES_REGISTROS = {
    "voltaje l1": "0x00",
    "corriente l1": "0x06",
    "frecuencia de red": "0x46",
}

MAX_INTENTOS = 3


def normalizar_entrada(entrada: str) -> str | None:
    """Convierte una direccion o nombre en la clave del diccionario."""
    texto = entrada.strip().lower()
    if texto.startswith("0x"):
        return "0x" + texto[2:].upper()
    return NOMBRES_REGISTROS.get(texto)


def consultar_registro(entrada: str) -> tuple[str | None, dict | None]:
    """Devuelve (clave, registro) o (None, None) si no existe."""
    clave = normalizar_entrada(entrada)
    return clave, REGISTROS_SDM630.get(clave)


def consulta_interactiva() -> dict | None:
    """Pide la consulta al operario con un maximo de intentos."""
    print("=== Consulta de registros SDM630 ===")
    for intento in range(1, MAX_INTENTOS + 1):
        entrada = input("Direccion (0x00, 0x06, 0x46) o nombre: ")
        clave, registro = consultar_registro(entrada)
        if registro is None:
            print(
                f"Registro no encontrado. "
                f"Intento {intento} de {MAX_INTENTOS}."
            )
            continue
        print(f"\nRegistro {clave}")
        print(f"  Fase:             {registro.get('phase')}")
        print(f"  Formato de datos: {registro.get('data_format')}")
        print(f"  Umbral de alarma: {registro.get('alarm_threshold')}")
        return registro
    print("Maximo de intentos alcanzado. Fin del programa.")
    return None


if __name__ == "__main__":
    consulta_interactiva()
