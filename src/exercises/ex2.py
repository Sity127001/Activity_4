
"""Módulo correspondiente al ejercicio 2."""

import os
from datetime import datetime

import matplotlib.pyplot as plt
import pandas as pd


def total_matches(data: pd.DataFrame) -> pd.DataFrame:
    """
    Devuelve un dataframe con el número total de partidos
    jugados por cada equipo.
    """
    home_counts = data["HomeTeam"].value_counts()
    away_counts = data["AwayTeam"].value_counts()

    total = home_counts.add(away_counts, fill_value=0).astype(int)

    matches_team_total = total.reset_index()
    matches_team_total.columns = [
        "Equipo",
        "Partidos_Totales"
    ]

    matches_team_total = matches_team_total.sort_values(
        by="Partidos_Totales",
        ascending=False
    )

    return matches_team_total.reset_index(drop=True)


def plot_matches_team_total(
    matches_team_total: pd.DataFrame,
    output_dir: str,
    student_name: str
) -> str:
    """
    Genera la gráfica de partidos totales por equipo
    y devuelve la ruta del fichero generado.
    """
    os.makedirs(output_dir, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    filename = (
        f"grafica_ex2_{student_name}_{timestamp}.png"
    )

    filepath = os.path.join(output_dir, filename)

    plt.figure(figsize=(14, 6))

    plt.bar(
        matches_team_total["Equipo"],
        matches_team_total["Partidos_Totales"]
    )

    plt.xticks(rotation=90, fontsize=9)
    plt.xlabel("Equipos")
    plt.ylabel("Número de partidos total")
    plt.title("Partidos Totales por Equipo (1995-2025)")

    plt.tight_layout()
    plt.savefig(filepath)
    plt.close()

    return filepath
