"""Módulo de supervisión de nivel de tanque con sensor ultrasónico."""

monitoreo = True
nivel = 13  # Valor inicial

while monitoreo:
    if nivel == 0 or nivel == 100:
        print(f"ERROR: Falla de lectura del sensor ({nivel}%)")
        monitoreo = False
    elif nivel < 15:
        print(f"Control: Bomba encendida - Nivel bajo ({nivel}%)")
        nivel += 3
    elif nivel >= 15 and nivel <= 85:
        print(f"Control: Operación hidráulica normal ({nivel}%)")
        nivel += 3
    else:
        print(f"Control: Bomba apagada - Tanque lleno ({nivel}%)")
        monitoreo = False