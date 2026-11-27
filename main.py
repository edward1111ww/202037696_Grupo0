"""Punto de entrada del sistema integrado de monitoreo de planta.

Ejecutar con:  python main.py
"""

from planta import control_baterias, filtro_termico, mapa_registros

MENU = """
==============================================
  SISTEMA INTEGRADO DE MONITOREO DE PLANTA
==============================================
  1. Proteccion del banco de baterias (INA219)
  2. Consulta del mapa de registros (MPPT)
  3. Filtrado termico de la caldera (PT100)
  0. Salir
"""


def ejecutar_filtro_termico():
    """Filtra las lecturas de la caldera y reporta alertas."""
    lecturas = filtro_termico.generar_lecturas(repeticiones=1)
    filtradas = filtro_termico.filtrar_ruido_termico(lecturas)
    for crudo, filtrado in zip(lecturas, filtradas):
        print(f"PT100: {crudo:6.1f} C -> promedio {filtrado:7.2f} C")
    for posicion, valor, tipo in filtro_termico.detectar_alertas(lecturas):
        print(f"[ALERTA] Lectura {posicion + 1}: {valor} C ({tipo})")


def main():
    """Menu numerico simple para el operario."""
    acciones = {
        "1": control_baterias.simular_banco,
        "2": mapa_registros.consultar_registros,
        "3": ejecutar_filtro_termico,
    }
    while True:
        print(MENU)
        opcion = input("Seleccione una opcion: ").strip()
        if opcion == "0":
            print("Sistema detenido.")
            break
        accion = acciones.get(opcion)
        if accion is None:
            print("[AVISO] Opcion no valida. Escriba 0, 1, 2 o 3.")
            continue
        accion()


if __name__ == "__main__":
    main()
