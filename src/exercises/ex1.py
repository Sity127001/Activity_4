
"""Módulo correspondiente al ejercicio 1."""

import os
from datetime import datetime

import matplotlib.pyplot as plt
import pandas as pd


def load_and_eda(file: str) -> pd.DataFrame:
    """
    Carga el dataset y elimina las columnas HTHG, HTAG y HTR.
    """
    df = pd.read_csv(file)
    df = df.drop(columns=["HTHG", "HTAG", "HTR"], errors="ignore")
    return df


def plot_home_away_goals(
    data: pd.DataFrame,
    output_dir: str,
    student_name: str
) -> str:
    """
    Genera un boxplot de goles locales y visitantes
    y devuelve la ruta de la imagen guardada.
    """
    os.makedirs(output_dir, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"grafica_ex1_{student_name}_{timestamp}.png"
    filepath = os.path.join(output_dir, filename)

    _, axes = plt.subplots(1, 2, figsize=(10, 5))

    axes[0].boxplot(data["FTHG"].dropna())
    axes[0].set_title("Distribución Goles Casa")
    axes[0].set_ylabel("Goles")

    axes[1].boxplot(data["FTAG"].dropna())
    axes[1].set_title("Distribución Goles Fuera")
    axes[1].set_ylabel("Goles")

    plt.tight_layout()
    plt.savefig(filepath)
    plt.close()

    return filepath
