
"""Módulo correspondiente al ejercicio 5."""

from typing import Tuple

import pandas as pd


def add_points(data: pd.DataFrame) -> pd.DataFrame:
    """
    Añade las columnas points_home y points_away.
    """
    data["points_home"] = 0
    data["points_away"] = 0

    data.loc[data["FTR"] == "H", "points_home"] = 3
    data.loc[data["FTR"] == "H", "points_away"] = 0

    data.loc[data["FTR"] == "A", "points_home"] = 0
    data.loc[data["FTR"] == "A", "points_away"] = 3

    data.loc[data["FTR"] == "D", "points_home"] = 1
    data.loc[data["FTR"] == "D", "points_away"] = 1

    return data


def fun_total_points(data: pd.DataFrame) -> Tuple[pd.Series, pd.DataFrame]:
    """
    Calcula los puntos totales acumulados por equipo.
    """
    home_pts = data.groupby("HomeTeam")["points_home"].sum()
    away_pts = data.groupby("AwayTeam")["points_away"].sum()

    total_pts_series = home_pts.add(
        away_pts,
        fill_value=0
    ).astype(int)

    total_pts_series = total_pts_series.sort_values(
        ascending=False
    )

    df_total_points = total_pts_series.reset_index()
    df_total_points.columns = [
        "Equipo",
        "Puntos_Totales"
    ]

    return total_pts_series, df_total_points


def alltime_winner(df_total_points: pd.DataFrame) -> str:
    """
    Devuelve el equipo con más puntos acumulados.
    """
    return str(df_total_points.iloc[0]["Equipo"])
