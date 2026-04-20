"""Static and animated visualization for the SIR epidemic model."""

from typing import Dict, List, Optional, Tuple

import matplotlib.pyplot as plt
import networkx as nx
import numpy as np

from src.sir import State, SIRModel

NODE_COLORS: Dict[State, str] = {
    State.SUSCEPTIBLE: "#4C9BE8",
    State.INFECTED: "#E84C4C",
    State.RECOVERED: "#4CE87A",
}


def plot_graph(
    graph: nx.Graph,
    states: Dict[int, State],
    title: str = "SIR Epidemic State",
    pos: Optional[Dict] = None,
    ax: Optional[plt.Axes] = None,
) -> Tuple[plt.Figure, plt.Axes]:
    """Render the graph with nodes colored by their SIR state.

    Args:
        graph: The contact network to draw.
        states: Mapping from node ID to its current State.
        title: Title displayed above the plot.
        pos: Pre-computed node positions. If None, spring layout is computed.
        ax: Matplotlib axes to draw on. If None, a new figure is created.

    Returns:
        Tuple of (figure, axes).
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=(8, 6))
    else:
        fig = ax.get_figure()

    if pos is None:
        pos = nx.spring_layout(graph, seed=42)

    node_colors = [NODE_COLORS[states[node]] for node in graph.nodes()]

    nx.draw_networkx(
        graph,
        pos=pos,
        ax=ax,
        node_color=node_colors,
        node_size=120,
        edge_color="#CCCCCC",
        with_labels=False,
        width=0.6,
    )

    legend_elements = [
        plt.Line2D([0], [0], marker="o", color="w", markerfacecolor=NODE_COLORS[State.SUSCEPTIBLE], markersize=10, label="Susceptible"),
        plt.Line2D([0], [0], marker="o", color="w", markerfacecolor=NODE_COLORS[State.INFECTED], markersize=10, label="Infected"),
        plt.Line2D([0], [0], marker="o", color="w", markerfacecolor=NODE_COLORS[State.RECOVERED], markersize=10, label="Recovered"),
    ]
    ax.legend(handles=legend_elements, loc="upper right", framealpha=0.9)
    ax.set_title(title)
    ax.axis("off")

    return fig, ax


def plot_sir_curves(
    model: SIRModel,
    ax: Optional[plt.Axes] = None,
) -> Tuple[plt.Figure, plt.Axes]:
    """Plot S, I, R population curves over simulation time.

    Args:
        model: A SIRModel instance after running at least one step.
        ax: Matplotlib axes to draw on. If None, a new figure is created.

    Returns:
        Tuple of (figure, axes).
    """
    if ax is None:
        fig, ax = plt.subplots(figsize=(8, 4))
    else:
        fig = ax.get_figure()

    n = model.graph.number_of_nodes()
    steps = range(len(model.history))

    s_counts = [sum(1 for s in snap.values() if s == State.SUSCEPTIBLE) / n for snap in model.history]
    i_counts = [sum(1 for s in snap.values() if s == State.INFECTED) / n for snap in model.history]
    r_counts = [sum(1 for s in snap.values() if s == State.RECOVERED) / n for snap in model.history]

    ax.plot(steps, s_counts, color=NODE_COLORS[State.SUSCEPTIBLE], linewidth=2, label="S")
    ax.plot(steps, i_counts, color=NODE_COLORS[State.INFECTED], linewidth=2, label="I")
    ax.plot(steps, r_counts, color=NODE_COLORS[State.RECOVERED], linewidth=2, label="R")

    ax.set_xlabel("Time step")
    ax.set_ylabel("Fraction of population")
    ax.set_title(f"SIR Curves  (β={model.beta}, γ={model.gamma})")
    ax.legend()
    ax.set_ylim(0, 1.05)
    ax.grid(alpha=0.3)

    return fig, ax
