# Metodología — Modelo de Madurez de Gestión Agroindustrial

## 1. Propósito

El modelo entrega un lenguaje común para evaluar **qué tan madura es la gestión**
de una empresa agroindustrial, más allá de su desempeño productivo. Permite pasar
de percepciones ("creo que estamos mal en costos") a una medición estructurada y
comparable en el tiempo.

## 2. Las 6 dimensiones

Cada dimensión agrupa un conjunto de prácticas observables:

1. **Estrategia y planificación** — Dirección clara, presupuestos y planificación de temporada.
2. **Indicadores y datos** — Qué se mide, con qué calidad y con qué frecuencia se reporta.
3. **Procesos operacionales** — Estandarización, trazabilidad y control de calidad.
4. **Costos y rentabilidad** — Costeo por centro, control de mermas y análisis de márgenes.
5. **Personas y capacidades** — Roles, capacitación y gestión del conocimiento crítico.
6. **Tecnología** — Sistemas, integración de datos y automatización.

## 3. Escala de madurez

| Nivel | Nombre | Descripción |
|-------|--------|-------------|
| 1 | Inicial | Práctica ausente o informal; depende de personas puntuales. |
| 2 | En desarrollo | Existen esfuerzos parciales, sin estandarizar. |
| 3 | Definido | Práctica documentada y aplicada de forma consistente. |
| 4 | Gestionado | Se mide, se controla y se mejora con datos. |
| 5 | Optimizado | Mejora continua e integración con decisiones estratégicas. |

## 4. Proceso de evaluación

1. **Levantamiento** — Se aplica el cuestionario (ver `cuestionario.md`)
   a través de entrevistas y revisión documental.
2. **Calificación** — Cada pregunta se puntúa de 1 a 5.
3. **Cálculo** — El motor (`diagnostico.py`) promedia por dimensión y obtiene la madurez global.
4. **Priorización** — Se identifican las brechas más bajas y de mayor impacto.
5. **Hoja de ruta** — Se proponen quick-wins (0–3 meses) y proyectos de fondo (3–12 meses).

## 5. Cómo se protege la confidencialidad

Esta metodología se publica de forma **abstracta y reutilizable**. Los datos de
ejemplo del repositorio son sintéticos, generados para ilustrar el funcionamiento
del modelo. En proyectos reales:

- Los resultados se entregan únicamente al cliente.
- No se publican nombres, cifras, ni resultados de empresas reales.
- El repositorio solo contiene el **método**, no los **casos**.

## 6. Limitaciones

El modelo es una herramienta de diagnóstico, no un sustituto del criterio experto.
Los puntajes orientan la conversación; la priorización final debe considerar el
contexto específico, la etapa del negocio y la capacidad de ejecución de cada empresa.
