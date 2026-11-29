"""Módulo de consulta segura del mapa de registros del sensor MPU6050."""

MAX_INTENTOS = 3

REGISTRO_MPU = {
    "0x3B": {
        "register_name": "ACCEL_XOUT_H",
        "bit_mask": 0xFF,
        "sampling_rate": 1000,
    },
    "0x3D": {
        "register_name": "ACCEL_YOUT_L",
        "bit_mask": 0xE0,
        "sampling_rate": 1000,
    },
    "0x6B": {
        "register_name": "PWR_MGMT_1",
        "bit_mask": 0x40,
        "sampling_rate": 100,
    },
}


def consultar_registro_mpu() -> None:
    """Consulta de forma segura registros hexadecimales del MPU6050."""
    intentos = 0
    print("--- Sistema de Consulta de Registros MPU6050 ---")

    while intentos < MAX_INTENTOS:
        consulta = input(
            "Ingrese la dirección hexadecimal del registro (ej. 0x3B): "
        ).strip()
        resultado = REGISTRO_MPU.get(consulta)

        if resultado:
            tasa = resultado.get("sampling_rate")
            print(f"\n[+] Especificaciones para la dirección {consulta}:")
            print(f" - Nombre: {resultado.get('register_name')}")
            print(f" - Máscara de bits: {hex(resultado.get('bit_mask'))}")
            print(f" - Tasa de muestreo: {tasa} Hz\n")
            break

        intentos += 1
        print(
            f"[-] Error: Registro no encontrado. "
            f"Intento {intentos} de {MAX_INTENTOS}.\n"
        )

    if intentos == MAX_INTENTOS:
        print(
            "[!] Límite de consultas alcanzado. "
            "Bloqueando acceso por seguridad."
        )


if __name__ == "__main__":
    consultar_registro_mpu()
