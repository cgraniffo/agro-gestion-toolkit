"""
Motor de diagnóstico de madurez de gestión para empresas agroindustriales.

Lee un archivo CSV con respuestas a un cuestionario de evaluación y calcula
el nivel de madurez (1 a 5) por dimensión, identificando las brechas prioritarias.

Uso:
    python diagnostico.py respuestas_ejemplo.csv

Los datos de entrada son sintéticos y con fines demostrativos. No representan
a ninguna empresa real.

Autor: Christian (BData) — https://github.com/cgraniffo
Licencia: MIT
"""

import csv
import sys
from collections import defaultdict

# Etiquetas de nivel de madurez
NIVELES = {
    1: "Inicial",
    2: "En desarrollo",
    3: "Definido",
    4: "Gestionado",
    5: "Optimizado",
}

# Orden y nombres legibles de las dimensiones
DIMENSIONES = {
    "estrategia": "Estrategia y planificación",
    "indicadores": "Indicadores y datos",
    "procesos": "Procesos operacionales",
    "costos": "Costos y rentabilidad",
    "personas": "Personas y capacidades",
    "tecnologia": "Tecnología",
}


def etiqueta_nivel(score: float) -> str:
    """Convierte un puntaje continuo en su etiqueta de madurez."""
    return NIVELES[max(1, min(5, round(score)))]


def cargar_respuestas(ruta: str) -> dict:
    """Lee el CSV y agrega los puntajes por dimensión.

    Formato esperado del CSV:
        dimension,pregunta,puntaje
        estrategia,Existe plan anual formalizado,3
        ...
    """
    acumulado = defaultdict(list)
    with open(ruta, newline="", encoding="utf-8") as f:
        for fila in csv.DictReader(f):
            dim = fila["dimension"].strip().lower()
            if dim in DIMENSIONES:
                acumulado[dim].append(float(fila["puntaje"]))
    return acumulado


def calcular_madurez(acumulado: dict) -> dict:
    """Promedia los puntajes de cada dimensión."""
    return {
        dim: round(sum(vals) / len(vals), 1)
        for dim, vals in acumulado.items()
        if vals
    }


def imprimir_reporte(scores: dict, empresa: str = "Agrícola Demo S.A. (datos sintéticos)"):
    print("=== Diagnóstico de Madurez de Gestión ===")
    print(f"Empresa evaluada: {empresa}\n")

    # Identificar la brecha más baja para marcarla
    if not scores:
        print("No se encontraron respuestas válidas en el archivo.")
        return

    min_score = min(scores.values())
    for clave, nombre in DIMENSIONES.items():
        if clave not in scores:
            continue
        s = scores[clave]
        marca = "  <- brecha prioritaria" if s == min_score else ""
        relleno = "." * (33 - len(nombre))
        print(f"{nombre} {relleno} {s:.1f} / 5  [{etiqueta_nivel(s)}]{marca}")

    global_score = round(sum(scores.values()) / len(scores), 1)
    print(f"\nMadurez global: {global_score} / 5")

    top3 = sorted(scores, key=scores.get)[:3]
    print("Top 3 brechas a abordar: " + ", ".join(DIMENSIONES[d] for d in top3))


def main():
    if len(sys.argv) < 2:
        print("Uso: python diagnostico.py <archivo_respuestas.csv>")
        sys.exit(1)

    acumulado = cargar_respuestas(sys.argv[1])
    scores = calcular_madurez(acumulado)
    imprimir_reporte(scores)


if __name__ == "__main__":
    main()
