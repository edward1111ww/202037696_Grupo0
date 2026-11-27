"""Mide el tiempo de CPU del filtro termico original y del optimizado.

Ejecutar desde la raiz del repositorio:
    python -m benchmarks.medir_rendimiento
"""

import timeit

from planta.filtro_termico import (
    filtrar_ruido_termico,
    filtrar_ruido_termico_original,
    generar_lecturas,
)


def medir(funcion, datos, repeticiones, numero):
    """Devuelve el mejor tiempo por ejecucion en segundos."""
    tiempos = timeit.repeat(lambda: funcion(datos),
                            repeat=repeticiones, number=numero)
    return min(tiempos) / numero


def main():
    """Compara ambas versiones con 5 y con 10 000 lecturas."""
    escenarios = [
        ("5 lecturas", generar_lecturas(1), 7, 10000),
        ("10 000 lecturas", generar_lecturas(2000), 5, 1),
    ]
    for nombre, datos, repeticiones, numero in escenarios:
        t_original = medir(filtrar_ruido_termico_original, datos,
                           repeticiones, numero)
        t_optimizado = medir(filtrar_ruido_termico, datos,
                             repeticiones, numero)
        print(f"\n{nombre}")
        print(f"  Original   O(n^2): {t_original * 1e6:14.2f} us")
        print(f"  Optimizado O(n)  : {t_optimizado * 1e6:14.2f} us")
        print(f"  Aceleracion      : {t_original / t_optimizado:14.1f} x")


if __name__ == "__main__":
    main()
