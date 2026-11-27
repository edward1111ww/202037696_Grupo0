"""Modulo de la Tarea 3: consulta segura del mapa de registros MPPT.

El diccionario anidado replica la jerarquia direccion -> campos del
hardware. Toda lectura usa .get() para no lanzar KeyError.
"""

from planta.configuracion import (
    ALIAS_REGISTROS,
    MAPA_REGISTROS,
    MAX_INTENTOS_CONSULTA,
)


def normalizar_entrada(texto):
    """Acepta '0X10', ' 0x10 ', 'pv_array' o 'PV_ARRAY'."""
    entrada = texto.strip().lower()
    return ALIAS_REGISTROS.get(entrada, entrada)


def buscar_registro(texto):
    """Devuelve (direccion, registro) o (direccion, None)."""
    direccion = normalizar_entrada(texto)
    return direccion, MAPA_REGISTROS.get(direccion)


def formatear_registro(direccion, registro):
    """Construye el bloque de texto que se muestra al operario."""
    linea = "=" * 44
    return "\n".join([
        linea,
        f"  REGISTRO: {direccion}",
        linea,
        f"  Fuente de hardware : {registro.get('hardware_source', '-')}",
        f"  Valor maximo seguro: {registro.get('max_safe_value', '-')}",
        f"  Bandera del sistema: {registro.get('system_flag', '-')}",
        linea,
    ])


def consultar_registros(leer=input, max_intentos=MAX_INTENTOS_CONSULTA):
    """Ciclo de consulta con limite numerico de intentos."""
    for intento in range(1, max_intentos + 1):
        print(f"\n-- Intento {intento}/{max_intentos} --")
        texto = leer("Direccion hex o nombre de registro ('salir'): ")
        if texto.strip().lower() == "salir":
            print("Consulta finalizada por el operario.")
            return
        direccion, registro = buscar_registro(texto)
        if registro is None:
            print(f"[AVISO] Registro '{texto}' no encontrado.")
            continue
        print(formatear_registro(direccion, registro))
    print(f"\n[LIMITE] {max_intentos} intentos alcanzados. "
          "Cierre por seguridad.")
