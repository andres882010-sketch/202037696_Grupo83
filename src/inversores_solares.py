"""Validación de frecuencia de red para un inversor solar."""


def validar_frecuencia_red(frecuencias_nodo):
    """Evalúa las frecuencias del nodo y reporta desfases fuera de rango.

    Revisa cada valor en `frecuencias_nodo` e imprime una alerta si está por
    debajo de 59.5 Hz o por encima de 60.5 Hz. Retorna `True` al finalizar
    el recorrido.
    """
    for frecuencia in frecuencias_nodo:
        if frecuencia < 59.5 or frecuencia > 60.5:
            print("DESFASE DETECTADO EN EL INVERSOR SOLAR")

    return True


if __name__ == "__main__":
    # Prueba con una lista masiva (4000 elementos)
    historial_freq_grande = [60.1, 59.9, 60.0, 59.6, 60.4] * 800
    validar_frecuencia_red(historial_freq_grande)