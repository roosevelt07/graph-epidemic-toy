"""Random graph generation for epidemic simulation."""

from typing import Dict, Optional, Any

import networkx as nx


def generate_graph(
    n: int,
    p: float,
    random_state: Optional[int] = None,
) -> nx.Graph:
    """Generate an Erdős-Rényi random graph G(n, p).

    Args:
        n: Number of nodes. Must be >= 2.
        p: Probability of edge creation between any pair of nodes. Must be in (0, 1].
        random_state: Seed for reproducibility. If None, uses system randomness.

    Returns:
        An undirected NetworkX graph with n nodes.

    Raises:
        ValueError: If n < 2 or p is outside (0, 1].
    """
    if n < 2:
        raise ValueError(f"n must be >= 2, got {n}")
    if not (0 < p <= 1):
        raise ValueError(f"p must be in (0, 1], got {p}")

    return nx.erdos_renyi_graph(n=n, p=p, seed=random_state)


def graph_summary(graph: nx.Graph) -> Dict[str, Any]:
    """Return basic structural metrics of a graph.

    Args:
        graph: A NetworkX undirected graph.

    Returns:
        Dictionary with keys: nodes, edges, density, avg_degree,
        is_connected, num_components.
    """
    degrees = [d for _, d in graph.degree()]
    avg_degree = sum(degrees) / len(degrees) if degrees else 0.0

    return {
        "nodes": graph.number_of_nodes(),
        "edges": graph.number_of_edges(),
        "density": round(nx.density(graph), 4),
        "avg_degree": round(avg_degree, 2),
        "is_connected": nx.is_connected(graph),
        "num_components": nx.number_connected_components(graph),
    }
