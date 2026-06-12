
"""Módulo correspondiente al ejercicio 4."""

import os
from datetime import datetime

import matplotlib.pyplot as plt
import pandas as pd


def FTR(data: pd.DataFrame) -> pd.DataFrame:
    """
    Devuelve un dataframe con el conteo de resultados H, A y D.
    """
    counts = data["FTR"].value_counts()

    ftr = counts.reset_index()
    ftr.columns = ["Resultado", "Partidos"]

    return ftr


def plot_FTR(
    ftr: pd.DataFrame,
    output_dir: str,
    student_name: str
) -> str:
    """
    Genera la gráfica de resultados finales.
    """
    os.makedirs(output_dir, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"grafica_ex4_{student_name}_{timestamp}.png"
    filepath = os.path.join(output_dir, filename)

    plt.figure(figsize=(8, 5))

    plt.bar(
        ftr["Resultado"],
        ftr["Partidos"],
        color="purple",
        alpha=0.75,
        width=0.6
    )

    plt.xlabel("H, A, D")
    plt.ylabel("Número de partidos")
    plt.title("Distribución de Resultados Finales (FTR)")

    plt.tight_layout()
    plt.savefig(filepath)
    plt.close()

    return filepath
