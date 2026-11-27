"""Parametros fisicos del sistema tomados de los datasheets.

Todos los umbrales viven en este unico modulo para que un operario o
tecnico pueda ajustarlos sin tocar la logica de control (principio DUA:
variables accesibles y flexibles).
"""

# --- Tarea 2: banco de baterias de 24 V medido con sensor INA219 ---
UMBRALES_BATERIA = {
    "sobretension_critica_v": 30.0,   # abre el fusible (corte fisico)
    "disipacion_termica_v": 27.5,     # activa el disipador del banco
    "descarga_minima_v": 21.0,        # desconecta la carga
}

LECTURAS_BATERIA_V = [24.0, 26.5, 28.5, 29.5, 31.0]

# --- Tarea 3: controlador de carga solar PHOCOS MPPT ---
MAPA_REGISTROS = {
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

ALIAS_REGISTROS = {
    "pv_array": "0x10",
    "battery": "0x11",
    "load_relay": "0x15",
}

MAX_INTENTOS_CONSULTA = 5

# --- Tarea 4: caldera con transductor RTD PT100 ---
LECTURAS_CALDERA_C = [110.5, 112.3, 115.8, 111.2, 118.4]
REPETICIONES_LECTURAS = 2000
RANGO_PT100_C = (-200.0, 850.0)       # rango fisico del sensor
UMBRAL_ALERTA_CALDERA_C = 118.0       # pico de temperatura a reportar

# --- Accesibilidad para operarios (DUA) ---
PAUSA_ENTRE_LECTURAS_S = 0.5          # 0 para pruebas, mayor si se
#                                       requiere mas tiempo de lectura
