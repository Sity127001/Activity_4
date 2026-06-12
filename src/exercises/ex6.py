
"""Módulo correspondiente al ejercicio 6."""

import os
from datetime import datetime
from typing import Tuple

import matplotlib.pyplot as plt
import pandas as pd


def fun_total_goals(data: pd.DataFrame) -> Tuple[int, int, int]:
    """
    Devuelve (home_goals, away_goals, total_goals).
    """
    home_goals = int(data["FTHG"].sum())
    away_goals = int(data["FTAG"].sum())
    total_goals = home_goals + away_goals

    return home_goals, away_goals, total_goals


def fun_total_goals_by_team(
    data: pd.DataFrame
) -> Tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """
    Devuelve los goles por equipo en casa, fuera y total.
    """
    home_goals_by_team = data.groupby("HomeTeam")["FTHG"].sum().reset_index()
    home_goals_by_team.columns = ["Equipo", "Goles_Local"]

    away_goals_by_team = data.groupby("AwayTeam")["FTAG"].sum().reset_index()
    away_goals_by_team.columns = ["Equipo", "Goles_Visitante"]

    merged = pd.merge(
        home_goals_by_team,
        away_goals_by_team,
        on="Equipo"
    )

    merged["Goles_Totales"] = (
        merged["Goles_Local"] +
        merged["Goles_Visitante"]
    )

    total_goals_by_team = merged[
        ["Equipo", "Goles_Totales"]
    ].copy()

    return (
        home_goals_by_team,
        away_goals_by_team,
        total_goals_by_team
    )


def fun_summary_1996_2025(
    df_points: pd.DataFrame,
    df_home_goals: pd.DataFrame,
    df_away_goals: pd.DataFrame,
    df_total_goals: pd.DataFrame
) -> pd.DataFrame:
    """
    Crea el dataframe resumen.
    """
    m1 = pd.merge(df_points, df_home_goals, on="Equipo")
    m2 = pd.merge(m1, df_away_goals, on="Equipo")

    summary = pd.merge(
        m2,
        df_total_goals,
        on="Equipo"
    )

    summary = summary.set_index("Equipo")

    summary = summary.sort_values(
        by="Puntos_Totales",
        ascending=False
    )

    return summary


def podium(
    summary_df: pd.DataFrame,
    output_dir: str,
    student_name: str
) -> str:
    """
    Genera la gráfica de podium.
    """
    os.makedirs(output_dir, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"grafica_ex6_{student_name}_{timestamp}.png"
    filepath = os.path.join(output_dir, filename)

    top3 = summary_df.head(3).reset_index()

    equipo1 = top3.iloc[0]["Equipo"]
    equipo2 = top3.iloc[1]["Equipo"]
    equipo3 = top3.iloc[2]["Equipo"]

    pts1 = top3.iloc[0]["Puntos_Totales"]
    pts2 = top3.iloc[1]["Puntos_Totales"]
    pts3 = top3.iloc[2]["Puntos_Totales"]

    nombres = [equipo2, equipo1, equipo3]
    valores = [pts2, pts1, pts3]
    colores = ["silver", "gold", "peru"]

    plt.figure(figsize=(8, 6))

    bars = plt.bar(
        [0, 1, 2],
        valores,
        color=colores,
        alpha=0.9,
        width=0.6
    )

    plt.axis("off")

    for bar, nombre, valor in zip(bars, nombres, valores):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 40,
            f"{nombre}\n({valor} pts)",
            ha="center",
            va="bottom"
        )

    plt.ylim(0, max(valores) * 1.2)

    plt.tight_layout()
    plt.savefig(filepath)
    plt.close()

    return filepath
