
"""Fichero principal de ejecución del proyecto."""

import argparse
from pathlib import Path

from exercises.ex1 import load_and_eda, plot_home_away_goals
from exercises.ex2 import total_matches, plot_matches_team_total
from exercises.ex3 import goals_distribution, plot_goals_distribution
from exercises.ex4 import FTR, plot_FTR
from exercises.ex5 import add_points, fun_total_points, alltime_winner
from exercises.ex6 import (
    fun_total_goals,
    fun_total_goals_by_team,
    fun_summary_1996_2025,
    podium
)
from exercises.ex7 import graf


BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "LaLiga_Matches.csv"
IMG_DIR = BASE_DIR / "img"

STUDENT_NAME = "Tatyana_Silchenko"


parser = argparse.ArgumentParser(
    description="Ejecución incremental de los ejercicios"
)

parser.add_argument(
    "-ex",
    type=int,
    choices=range(1, 8),
    required=True,
    help="Ejercicio máximo a ejecutar (1-7)"
)

args = parser.parse_args()


# =====================
# EJERCICIO 1
# =====================

df = load_and_eda(DATA_FILE)

if args.ex >= 1:
    print("\n=== EJERCICIO 1 ===")
    print(df.head())
    print(df.tail())

    ruta = plot_home_away_goals(
        df,
        str(IMG_DIR),
        STUDENT_NAME
    )

    print(f"Gráfica guardada: {ruta}")


# =====================
# EJERCICIO 2
# =====================

if args.ex >= 2:
    print("\n=== EJERCICIO 2 ===")

    matches_team_total = total_matches(df)

    print(matches_team_total.head(10))

    max_partidos = matches_team_total["Partidos_Totales"].max()

    equipos_max = matches_team_total[
        matches_team_total["Partidos_Totales"] == max_partidos
    ]["Equipo"].tolist()

    print("Equipos siempre en Primera:")
    print(equipos_max)

    ruta = plot_matches_team_total(
        matches_team_total,
        str(IMG_DIR),
        STUDENT_NAME
    )

    print(f"Gráfica guardada: {ruta}")


# =====================
# EJERCICIO 3
# =====================

if args.ex >= 3:
    print("\n=== EJERCICIO 3 ===")

    distr_home, distr_away = goals_distribution(df)

    print(distr_home)
    print(distr_away)

    ruta = plot_goals_distribution(
        distr_home,
        distr_away,
        str(IMG_DIR),
        STUDENT_NAME
    )

    print(f"Gráfica guardada: {ruta}")


# =====================
# EJERCICIO 4
# =====================

if args.ex >= 4:
    print("\n=== EJERCICIO 4 ===")

    ftr = FTR(df)

    print(ftr)

    total_partidos = ftr["Partidos"].sum()

    partidos_locales = ftr[
        ftr["Resultado"] == "H"
    ]["Partidos"].iloc[0]

    porcentaje_local = (
        partidos_locales / total_partidos
    ) * 100

    print(
        f"Porcentaje victorias locales: "
        f"{porcentaje_local:.2f}%"
    )

    ruta = plot_FTR(
        ftr,
        str(IMG_DIR),
        STUDENT_NAME
    )

    print(f"Gráfica guardada: {ruta}")


# =====================
# EJERCICIO 5
# =====================

if args.ex >= 5:
    print("\n=== EJERCICIO 5 ===")

    df = add_points(df)

    series_puntos, df_puntos = fun_total_points(df)

    print(df_puntos.head(10))

    ganador_historico = alltime_winner(df_puntos)

    print(f"Ganador histórico: {ganador_historico}")


# =====================
# EJERCICIO 6
# =====================

if args.ex >= 6:
    print("\n=== EJERCICIO 6 ===")

    hg, ag, tg = fun_total_goals(df)

    print(
        f"Locales={hg} "
        f"Visitantes={ag} "
        f"Total={tg}"
    )

    home_g, away_g, total_g = (
        fun_total_goals_by_team(df)
    )

    summary = fun_summary_1996_2025(
        df_puntos,
        home_g,
        away_g,
        total_g
    )

    print(summary.head())

    ruta = podium(
        summary,
        str(IMG_DIR),
        STUDENT_NAME
    )

    print(f"Gráfica guardada: {ruta}")


# =====================
# EJERCICIO 7
# =====================

if args.ex >= 7:
    print("\n=== EJERCICIO 7 ===")

    top5 = summary.head(5).index.tolist()

    ruta = graf(
        df,
        top5,
        str(IMG_DIR),
        STUDENT_NAME
    )

    print(f"Gráfica guardada: {ruta}")
