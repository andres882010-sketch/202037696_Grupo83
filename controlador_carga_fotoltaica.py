"""Consulta de registros simulados de un controlador de carga solar Phocos MPPT."""

mppt_phocos = {
    "0x10": {
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True,
    },
    "0x11": {
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True,
    },
    "0x15": {
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False,
    },
}

intentos = 0
max_intentos = 2

while intentos < max_intentos:
    intentos += 1
    consulta = input("Escribe el nombre o registro del hardware: ").strip()

    # Busca primero por clave hexadecimal (ej. "0x10")
    resultado = mppt_phocos.get(consulta)

    # Si no coincide por clave, busca por hardware_source (ej. "pv_array" o "BATTERY")
    if not resultado:
        for clave, datos in mppt_phocos.items():
            if datos.get("hardware_source") == consulta.upper():
                resultado = datos
                break

    if resultado:
        print("\n¡Registro encontrado!")
        print("Hardware:", resultado.get("hardware_source"))
        print("Valor seguro:", resultado.get("max_safe_value"))
        print("Sistema:", resultado.get("system_flag"))
        break

    print("No se encontró el registro. Intenta de nuevo.")

    if intentos >= max_intentos:
        print("\nLímite de intentos alcanzado. Fin del programa.")
        