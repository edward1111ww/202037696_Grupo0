"""Modulo de la Tarea 2: proteccion de un banco de baterias de 24 V.

La jerarquia de los condicionales sigue la prioridad de seguridad del
datasheet: sobretension critica, disipacion termica, descarga profunda y,
por ultimo, operacion nominal en flotacion.
"""

import time

from planta.configuracion import (
    LECTURAS_BATERIA_V,
    PAUSA_ENTRE_LECTURAS_S,
    UMBRALES_BATERIA,
)


def evaluar_voltaje(voltios, umbrales=None):
    """Devuelve (nivel, mensaje, continuar) para una lectura de voltaje."""
    umbrales = umbrales or UMBRALES_BATERIA
    if voltios > umbrales["sobretension_critica_v"]:
        return ("CRITICO",
                "Sobretension extrema. Fusible abierto.",
                False)
    if voltios > umbrales["disipacion_termica_v"]:
        return ("ADVERTENCIA",
                "Disipador termico activado (banco saturado).",
                True)
    if voltios < umbrales["descarga_minima_v"]:
        return ("ADVERTENCIA",
                "Desconexion de carga por descarga (corte bajo).",
                True)
    return ("NORMAL",
            "Sistema operativo en flotacion segura.",
            True)


def simular_banco(lecturas=None, pausa_s=PAUSA_ENTRE_LECTURAS_S):
    """Recorre las lecturas del INA219 y aplica la logica de proteccion."""
    lecturas = LECTURAS_BATERIA_V if lecturas is None else lecturas
    eventos = []
    print("--- INICIANDO SIMULACION DE SENSOR INA219 ---")
    for voltios in lecturas:
        nivel, mensaje, continuar = evaluar_voltaje(voltios)
        eventos.append((voltios, nivel))
        print(f"[INA219] {voltios:5.1f} V -> [{nivel}] {mensaje}")
        if not continuar:
            break
        time.sleep(pausa_s)
    print("=== SIMULACION FINALIZADA ===")
    return eventos
