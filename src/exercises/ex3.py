
"""Módulo correspondiente al ejercicio 3."""

import os
from datetime import datetime
from typing import Tuple

import matplotlib.pyplot as plt
import pandas as pd


def goals_distribution(data: pd.DataFrame) -> Tuple[pd.DataFrame, pd.DataFrame]:
    """
    Devuelve dos dataframes con la distribución de goles locales y visitantes.
    """
    home_counts = data["FTHG"].value_counts().sort_index()
    away_counts = data["FTAG"].value_counts().sort_index()

    distr_goals_home = pd.DataFrame(home_counts)
    distr_goals_home.columns = ["Partidos"]
    distr_goals_home.index.name = "FTHG"

    distr_goals_away = pd.DataFrame(away_counts)
    distr_goals_away.columns = ["Partidos"]
    distr_goals_away.index.name = "FTAG"

    return distr_goals_home, distr_goals_away


def plot_goals_distribution(
    distr_goals_home: pd.DataFrame,
    distr_goals_away: pd.DataFrame,
    output_dir: str,
    student_name: str
) -> str:
    """
    Genera una figura con dos gráficos de distribución de goles.
    """
    os.makedirs(output_dir, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"grafica_ex3_{student_name}_{timestamp}.png"
    filepath = os.path.join(output_dir, filename)

    _, axes = plt.subplots(1, 2, figsize=(12, 5), sharey=True)

    axes[0].bar(distr_goals_home.index, distr_goals_home["Partidos"])
    axes[0].set_title("Distribución Frecuencias - Goles Local")
    axes[0].set_xlabel("Goles marcados (FTHG)")
    axes[0].set_ylabel("Número de partidos")

    axes[1].bar(distr_goals_away.index, distr_goals_away["Partidos"])
    axes[1].set_title("Distribución Frecuencias - Goles Visitante")
    axes[1].set_xlabel("Goles marcados (FTAG)")

    plt.tight_layout()
    plt.savefig(filepath)
    plt.close()

    return filepath
