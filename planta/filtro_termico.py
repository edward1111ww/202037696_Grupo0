"""Modulo de la Tarea 4: filtrado de ruido termico de una caldera.

Promedio acumulado de las lecturas del transductor RTD PT100. La version
optimizada reutiliza la suma anterior y baja la complejidad de O(n^2) a
O(n).
"""

from planta.configuracion import (
    LECTURAS_CALDERA_C,
    RANGO_PT100_C,
    REPETICIONES_LECTURAS,
    UMBRAL_ALERTA_CALDERA_C,
)


def generar_lecturas(repeticiones=REPETICIONES_LECTURAS):
    """Replica las 5 lecturas simuladas del transductor."""
    return LECTURAS_CALDERA_C * repeticiones


def filtrar_ruido_termico_original(temperaturas):
    """Version de referencia O(n^2), solo para medir rendimiento."""
    temperaturas_filtradas = []
    for i in range(len(temperaturas)):
        suma_temporal = 0
        for j in range(i + 1):
            suma_temporal += temperaturas[j]
        temperaturas_filtradas.append(suma_temporal / (i + 1))
    return temperaturas_filtradas


def filtrar_ruido_termico(temperaturas):
    """Version optimizada O(n) con variable acumuladora."""
    temperaturas_filtradas = []
    suma_temporal = 0.0
    for indice, temperatura in enumerate(temperaturas, start=1):
        suma_temporal += temperatura
        temperaturas_filtradas.append(suma_temporal / indice)
    return temperaturas_filtradas


def detectar_alertas(temperaturas):
    """Lista de alertas segun los limites fisicos del PT100 y la caldera."""
    minimo_c, maximo_c = RANGO_PT100_C
    alertas = []
    for posicion, temperatura in enumerate(temperaturas):
        if not minimo_c <= temperatura <= maximo_c:
            alertas.append((posicion, temperatura, "LECTURA_INVALIDA"))
        elif temperatura >= UMBRAL_ALERTA_CALDERA_C:
            alertas.append((posicion, temperatura, "PICO_TEMPERATURA"))
    return alertas
