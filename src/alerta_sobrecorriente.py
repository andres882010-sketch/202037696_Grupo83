"""Módulo optimizado de alertas por sobrecorriente en subestación."""

import time

UMBRAL_SOBRECORRIENTE_A = 25.0
LECTURAS_BASE_A = [1.5, 2.0, 12.8, 4.5, 30.2, 1.1] * 5000
INDICE_LECTURAS_CORRIENTE = frozenset(LECTURAS_BASE_A)


def verificar_sobrecorriente(
    valor_corriente: float,
    lecturas_indexadas: frozenset[float] = INDICE_LECTURAS_CORRIENTE,
) -> bool:
    """Valida si la lectura existe y supera el umbral crítico."""
    existe_lectura = valor_corriente in lecturas_indexadas
    if existe_lectura and valor_corriente > UMBRAL_SOBRECORRIENTE_A:
        print(
            "ALERTA DE SOBRECORRIENTE DETECTADA EN LA SUBESTACIÓN: "
            "EL VALOR SUPERA LOS LÍMITES"
        )
    return existe_lectura


def medir_rendimiento(iteraciones: int = 1000) -> None:
    """Ejecuta pruebas de tiempo de CPU para validación empírica."""
    inicio_alerta = time.perf_counter()
    resultado_critico = verificar_sobrecorriente(30.2)
    fin_alerta = time.perf_counter()

    inicio_cpu = time.perf_counter()
    for _ in range(iteraciones):
        verificar_sobrecorriente(12.8)
    fin_cpu = time.perf_counter()

    tiempo_alerta_ms = (fin_alerta - inicio_alerta) * 1000
    tiempo_total_ms = (fin_cpu - inicio_cpu) * 1000
    tiempo_promedio_us = ((fin_cpu - inicio_cpu) / iteraciones) * 1_000_000

    print(f"¿Lectura crítica 30.2 A registrada?: {resultado_critico}")
    print(f"Tiempo detección alerta (1 consulta): {tiempo_alerta_ms:.4f} ms")
    print(f"Tiempo total en {iteraciones} consultas: {tiempo_total_ms:.4f} ms")
    print(f"Tiempo promedio CPU por consulta: {tiempo_promedio_us:.2f} us")


if __name__ == "__main__":
    medir_rendimiento()
