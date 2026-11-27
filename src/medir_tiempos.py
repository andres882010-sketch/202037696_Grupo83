"""Compara la version original y la optimizada de servos (Tarea 4)."""
import timeit

from servos import ANGULOS_EJE_ROBOT, procesar_coordenadas_servo


def procesar_original(angulos):
    """Version ineficiente: conversion float -> str -> int."""
    angulos_enteros = []
    for angulo in angulos:
        cadena_texto = str(angulo)
        parte_entera = cadena_texto.split(".")[0]
        angulos_enteros.append(int(parte_entera))
    return angulos_enteros


def medir(funcion, repeticiones=100):
    """Devuelve el tiempo medio por llamada en milisegundos."""
    total = timeit.timeit(
        lambda: funcion(ANGULOS_EJE_ROBOT), number=repeticiones
    )
    return total / repeticiones * 1000


if __name__ == "__main__":
    t_orig = medir(procesar_original)
    t_opt = medir(procesar_coordenadas_servo)
    mejora = (t_orig - t_opt) / t_orig * 100
    print(f"Original:   {t_orig:.3f} ms")
    print(f"Optimizada: {t_opt:.3f} ms")
    print(f"Mejora:     {mejora:.2f} %")
    iguales = (
        procesar_original(ANGULOS_EJE_ROBOT) == procesar_coordenadas_servo()
    )
    print(f"Mismo resultado: {iguales}")
