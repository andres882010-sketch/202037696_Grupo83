"""Sistema integrado de supervision de planta (Tareas 2, 3 y 4)."""

from control_baterias import simular_banco_baterias
from registros_sdm630 import consulta_interactiva
from servos import procesar_coordenadas_servo

MENU = """
=== Supervision de planta ===
1. Simular banco de baterias
2. Consultar registro SDM630
3. Procesar angulos de servomotores
0. Salir
"""


def ejecutar_servos():
    """Procesa las lecturas simuladas y muestra el total."""
    resultado = procesar_coordenadas_servo()
    print(f"{len(resultado)} angulos procesados")


def main():
    """Muestra el menu hasta que el operario elija salir."""
    acciones = {
        "1": simular_banco_baterias,
        "2": consulta_interactiva,
        "3": ejecutar_servos,
    }
    while True:
        opcion = input(MENU + "Opcion: ").strip()
        if opcion == "0":
            break
        accion = acciones.get(opcion)
        if accion is None:
            print("Opcion no valida.")
            continue
        accion()


if __name__ == "__main__":
    main()
