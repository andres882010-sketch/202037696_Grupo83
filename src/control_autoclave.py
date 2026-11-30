"""Módulo de control térmico para autoclave de alimentos (MAX31855)."""

TEMP_CRITICA_C = 130
TEMP_MIN_ESTABLE_C = 115
TEMP_MAX_ESTABLE_C = 121
MAX_CICLOS = 60


def ejecutar_control_autoclave(temp_inicial: int = 20) -> None:
    """Simula el lazo de control térmico del autoclave industrial."""
    sistema_activo = True
    temperatura = temp_inicial
    ciclo = 0

    while sistema_activo and ciclo < MAX_CICLOS:
        if temperatura > TEMP_CRITICA_C:
            print("ALERTA CRÍTICA: Parada de emergencia")
            sistema_activo = False
        elif temperatura < TEMP_MIN_ESTABLE_C:
            print("Estado: Calentando autoclave")
            temperatura += 2
        elif TEMP_MIN_ESTABLE_C <= temperatura <= TEMP_MAX_ESTABLE_C:
            print("Estado: Fase estable de esterilización")
            temperatura += 1
        else:
            print("Estado: Enfriamiento activo")
            temperatura -= 3
        ciclo += 1


if __name__ == "__main__":
    ejecutar_control_autoclave()
