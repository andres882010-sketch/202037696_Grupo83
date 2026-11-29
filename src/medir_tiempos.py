"""Compara la version original y la optimizada de servos (Tarea 4)."""

from collections.abc import Callable
import timeit

from servos import ANGULOS_EJE_ROBOT, procesar_coordenadas_servo


def procesar_original(angulos: list[float]) -> list[int]:
    """Version ineficiente: conversion float -> str -> int."""
    angulos_enteros = []
    for angulo in angulos:
        cadena_texto = str(angulo)
        parte_entera = cadena_texto.split(".")[0]
        angulos_enteros.append(int(parte_entera))
    return angulos_enteros


def medir(
    funcion: Callable[[list[float]], list[int]],
    repeticiones: int = 100,
) -> float:
    """Devuelve el tiempo medio por llamada en milisegundos."""
    total = timeit.timeit(
        lambda: funcion(ANGULOS_EJE_ROBOT),
        number=repeticiones,
    )
    return total / repeticiones * 1000


if __name__ == "__main__":
    tiempo_original = medir(procesar_original)
    tiempo_optimizado = medir(procesar_coordenadas_servo)
    mejora = (tiempo_original - tiempo_optimizado) / tiempo_original * 100
    print(f"Original:   {tiempo_original:.3f} ms")
    print(f"Optimizada: {tiempo_optimizado:.3f} ms")
    print(f"Mejora:     {mejora:.2f} %")
    iguales = (
        procesar_original(ANGULOS_EJE_ROBOT) == procesar_coordenadas_servo()
    )
    print(f"Mismo resultado: {iguales}")
