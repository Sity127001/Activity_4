
"""Módulo correspondiente al ejercicio 7."""

import os
from datetime import datetime
from typing import List

import matplotlib.pyplot as plt
import networkx as nx
import pandas as pd


def graf(
    data: pd.DataFrame,
    selected_teams: List[str],
    output_dir: str,
    student_name: str
) -> str:
    """
    Genera un grafo de conexiones entre los equipos seleccionados.
    """
    os.makedirs(output_dir, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"grafica_ex7_{student_name}_{timestamp}.png"
    filepath = os.path.join(output_dir, filename)

    filtered_df = data[
        data["HomeTeam"].isin(selected_teams)
        & data["AwayTeam"].isin(selected_teams)
    ]

    pairs = filtered_df.apply(
        lambda row: tuple(sorted([row["HomeTeam"], row["AwayTeam"]])),
        axis=1
    )

    connections_series = pairs.value_counts()

    G = nx.Graph()
    G.add_nodes_from(selected_teams)

    for (team_a, team_b), weight in connections_series.items():
        G.add_edge(team_a, team_b, weight=weight)

    plt.figure(figsize=(8, 8))

    pos = nx.circular_layout(G)

    nx.draw_networkx_nodes(
        G, pos,
        node_color="lightblue",
        node_size=3000,
        edgecolors="navy"
    )

    nx.draw_networkx_edges(
        G, pos,
        width=2.5,
        edge_color="gray"
    )

    nx.draw_networkx_labels(
        G, pos,
        font_size=10
    )

    edge_labels = nx.get_edge_attributes(G, "weight")

    nx.draw_networkx_edge_labels(
        G, pos,
        edge_labels=edge_labels
    )

    plt.title("Grafo de Conexiones (Top 5 Equipos)")
    plt.axis("off")
    plt.tight_layout()

    plt.savefig(filepath)
    plt.close()

    return filepath
