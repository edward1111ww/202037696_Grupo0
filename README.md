# 202037696_GrupoXX – Sistema integrado de monitoreo de planta

Proyecto final del curso **Lenguajes Interpretados (202037696)** – UNAD,
Escuela de Ciencias Básicas, Tecnología e Ingeniería.

Integra en una sola arquitectura los módulos desarrollados durante el
periodo bajo la metodología de Aprendizaje Basado en Retos (ABR):

| Módulo | Origen | Hardware | Función |
|---|---|---|---|
| `planta/control_baterias.py` | Tarea 2 | Sensor INA219, banco 24 V | Protección por sobretensión, disipación y descarga |
| `planta/mapa_registros.py` | Tarea 3 | Controlador solar PHOCOS MPPT | Consulta segura de registros 0x10, 0x11, 0x15 |
| `planta/filtro_termico.py` | Tarea 4 | Caldera con RTD PT100 | Promedio acumulado O(n) y alertas térmicas |
| `planta/configuracion.py` | Integración | — | Umbrales del datasheet en un solo lugar |

## Estructura

```
202037696_GrupoXX/
├── main.py                    # menú del operario
├── planta/                    # módulos integrados
├── benchmarks/                # medición de CPU (timeit)
├── tests/                     # pruebas unitarias
├── notebooks/                 # cuaderno de Google Colab
└── docs/codigo_original/      # código antes de la auditoría PEP 8
```

## Uso

```bash
python main.py                              # sistema integrado
python -m unittest discover -s tests -v     # pruebas
python -m benchmarks.medir_rendimiento      # tiempos de CPU
```

No requiere librerías externas (solo Python 3.12 o superior).

## Estándar de estilo (PEP 8)

- Indentación de 4 espacios, sin tabulaciones.
- Variables y funciones en `snake_case`; constantes en `MAYUSCULAS`.
- Ninguna línea supera 79 caracteres (ver `setup.cfg`).

## Resultados de rendimiento (filtro térmico)

| Datos | Original O(n²) | Optimizado O(n) | Aceleración |
|---|---|---|---|
| 5 lecturas | 0,89 µs | 0,32 µs | 2,8× |
| 10 000 lecturas | 1 189,2 ms | 0,745 ms | ≈1 596× |

## Roles

Por la regla de contingencia de roles de la guía, el integrante activo
asume todos los roles:

- **Líder de Integración, Auditor PEP 8, Redactor Técnico y Revisor de
  Calidad:** Edward José Ramírez Cáceres.
