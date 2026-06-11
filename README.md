# 🌱 Agro Gestión Toolkit

> Framework abierto para **diagnóstico de madurez de gestión** en empresas agroindustriales.

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/)
[![Status](https://img.shields.io/badge/status-activo-success.svg)]()

Este repositorio reúne herramientas, metodologías y plantillas que utilizo en proyectos de
consultoría de gestión para la agroindustria. Todo el contenido es **genérico y reutilizable**:
los datos incluidos son **100% sintéticos** y no representan a ninguna organización real.

---

## 🎯 ¿Qué resuelve?

Muchas empresas agroindustriales operan con excelentes capacidades técnicas en campo, pero con
sistemas de gestión inmaduros: indicadores dispersos, decisiones basadas en intuición y poca
trazabilidad. Este toolkit ofrece un **modelo de diagnóstico estructurado** para:

- Medir el nivel de madurez de gestión en 6 dimensiones clave.
- Priorizar brechas con mayor impacto sobre el negocio.
- Generar una hoja de ruta de mejora con quick-wins y proyectos de fondo.

---

## 🧩 Modelo de madurez (6 dimensiones)

| # | Dimensión | Qué evalúa |
|---|-----------|------------|
| 1 | **Estrategia y planificación** | Objetivos, presupuestos, planificación de temporada |
| 2 | **Indicadores y datos** | KPIs, calidad de datos, reportería |
| 3 | **Procesos operacionales** | Estandarización, trazabilidad, control de calidad |
| 4 | **Costos y rentabilidad** | Costeo por centro, márgenes, control de mermas |
| 5 | **Personas y capacidades** | Roles, capacitación, gestión del conocimiento |
| 6 | **Tecnología** | Sistemas, integración, automatización |

Cada dimensión se evalúa en una escala de madurez de **1 (inicial)** a **5 (optimizado)**.

---

## 🚀 Uso rápido

```bash
# 1. Clonar
git clone https://github.com/cgraniffo/agro-gestion-toolkit.git
cd agro-gestion-toolkit

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Ejecutar diagnóstico sobre los datos de ejemplo
python diagnostico.py respuestas_ejemplo.csv
```

Salida esperada:

```
=== Diagnóstico de Madurez de Gestión ===
Empresa evaluada: Agrícola Demo S.A. (datos sintéticos)

Estrategia y planificación ....... 2.8 / 5  [Definido]
Indicadores y datos .............. 2.2 / 5  [En desarrollo]   <- brecha prioritaria
Procesos operacionales ........... 3.3 / 5  [Definido]
Costos y rentabilidad ............ 2.7 / 5  [Definido]
Personas y capacidades ........... 3.0 / 5  [Definido]
Tecnología ....................... 2.3 / 5  [En desarrollo]

Madurez global: 2.7 / 5
Top 3 brechas a abordar: Indicadores y datos, Tecnología, Costos y rentabilidad
```

---

## 📂 Estructura del repositorio

```
agro-gestion-toolkit/
├── README.md
├── LICENSE
├── requirements.txt
├── metodologia.md          # Marco conceptual del modelo
├── diagnostico.py          # Motor de cálculo de madurez
├── respuestas_ejemplo.csv  # Datos sintéticos de demostración
└── cuestionario.md         # Cuestionario de levantamiento
```

---

## 🔐 Sobre la privacidad

Este proyecto sintetiza años de experiencia en consultoría **sin exponer información de clientes**.
Todos los nombres, cifras y resultados son ficticios y generados con fines demostrativos.

---

## 👤 Autor

**Christian** — Fundador de BData, consultoría especializada en herramientas de gestión
para la agroindustria chilena.

- GitHub: [@cgraniffo](https://github.com/cgraniffo)

## 📄 Licencia

Distribuido bajo licencia MIT. Ver [`LICENSE`](LICENSE).
