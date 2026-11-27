"""Modulo de posicionamiento de servomotores (Tarea 4)."""

ANGULOS_EJE_ROBOT = [45.5, 90.2, 12.3, 179.9] * 4000


def procesar_coordenadas_servo(angulos=None):
    """Convierte los angulos del robot a valores enteros."""
    if angulos is None:
        angulos = ANGULOS_EJE_ROBOT
    return [int(angulo) for angulo in angulos]


if __name__ == "__main__":
    resultado = procesar_coordenadas_servo()
    print(f"{len(resultado)} angulos procesados")
