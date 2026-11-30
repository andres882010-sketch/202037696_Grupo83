"""Sistema integrado de supervision de planta (Tareas 2, 3 y 4)."""

from alerta_sobrecorriente import medir_rendimiento
from control_autoclave import ejecutar_control_autoclave
from control_baterias import simular_banco_baterias
from registros_mpu6050 import consultar_registro_mpu
from registros_sdm630 import consulta_interactiva
from servos import procesar_coordenadas_servo

MENU = """
=== Supervision de planta - Grupo 83 ===
1. Simular banco de baterias (Tarea 2)
2. Simular control termico autoclave MAX31855 (Tarea 2)
3. Consultar registro SDM630 (Tarea 3)
4. Consultar registro MPU6050 (Tarea 3)
5. Procesar angulos de servomotores (Tarea 4)
6. Evaluar alertas de sobrecorriente O(1) (Tarea 4)
0. Salir
"""


def ejecutar_servos() -> None:
    """Procesa las lecturas simuladas y muestra el total."""
    resultado = procesar_coordenadas_servo()
    print(f"{len(resultado)} angulos procesados")


def main() -> None:
    """Muestra el menu hasta que el operario elija salir."""
    acciones = {
        "1": simular_banco_baterias,
        "2": ejecutar_control_autoclave,
        "3": consulta_interactiva,
        "4": consultar_registro_mpu,
        "5": ejecutar_servos,
        "6": medir_rendimiento,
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
