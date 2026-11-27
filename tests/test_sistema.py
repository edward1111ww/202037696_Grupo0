"""Pruebas del Revisor de Calidad.

Ejecutar desde la raiz del repositorio:
    python -m unittest discover -s tests -v
"""

import unittest

from planta import control_baterias, filtro_termico, mapa_registros


class PruebasControlBaterias(unittest.TestCase):

    def test_niveles_de_proteccion(self):
        casos = {31.0: "CRITICO", 28.5: "ADVERTENCIA",
                 20.0: "ADVERTENCIA", 24.0: "NORMAL"}
        for voltios, nivel_esperado in casos.items():
            nivel, _, _ = control_baterias.evaluar_voltaje(voltios)
            self.assertEqual(nivel, nivel_esperado)

    def test_corte_por_sobretension_detiene_simulacion(self):
        eventos = control_baterias.simular_banco(
            [24.0, 31.0, 25.0], pausa_s=0)
        self.assertEqual(len(eventos), 2)


class PruebasMapaRegistros(unittest.TestCase):

    def test_busqueda_por_direccion_y_alias(self):
        for texto in ("0x10", "0X10", " pv_array ", "PV_ARRAY"):
            direccion, registro = mapa_registros.buscar_registro(texto)
            self.assertEqual(direccion, "0x10")
            self.assertEqual(registro["max_safe_value"], 150.0)

    def test_registro_inexistente_no_lanza_error(self):
        _, registro = mapa_registros.buscar_registro("0xFF")
        self.assertIsNone(registro)


class PruebasFiltroTermico(unittest.TestCase):

    def test_ambas_versiones_dan_el_mismo_resultado(self):
        datos = filtro_termico.generar_lecturas(20)
        original = filtro_termico.filtrar_ruido_termico_original(datos)
        optimizado = filtro_termico.filtrar_ruido_termico(datos)
        for a, b in zip(original, optimizado):
            self.assertAlmostEqual(a, b, places=9)

    def test_alerta_por_pico(self):
        alertas = filtro_termico.detectar_alertas([110.5, 118.4, 900.0])
        tipos = [tipo for _, _, tipo in alertas]
        self.assertEqual(tipos, ["PICO_TEMPERATURA", "LECTURA_INVALIDA"])


if __name__ == "__main__":
    unittest.main()
