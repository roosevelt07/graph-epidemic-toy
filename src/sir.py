"""Discrete-time SIR epidemic model on graphs."""

import random
from enum import IntEnum
from typing import Dict, List, Optional

import networkx as nx


class State(IntEnum):
    """Epidemiological state of a node."""

    SUSCEPTIBLE = 0
    INFECTED = 1
    RECOVERED = 2


class SIRModel:
    """Discrete-time SIR epidemic model on an undirected graph.

    At each time step:
      - Each INFECTED node recovers with probability gamma.
      - Each INFECTED node transmits the disease to each SUSCEPTIBLE
        neighbor independently with probability beta.

    Args:
        graph: Undirected NetworkX graph representing the contact network.
        beta: Transmission probability per infected-susceptible edge per step.
            Must be in (0, 1].
        gamma: Recovery probability per infected node per step.
            Must be in (0, 1].
        initial_infected: Node ID to seed the infection. If None, a random
            node is chosen.
        random_state: Seed for reproducibility. If None, uses system randomness.

    Raises:
        ValueError: If beta or gamma are outside (0, 1], or if initial_infected
            is not in the graph.
    """

    def __init__(
        self,
        graph: nx.Graph,
        beta: float,
        gamma: float,
        initial_infected: Optional[int] = None,
        random_state: Optional[int] = None,
    ) -> None:
        if not (0 < beta <= 1):
            raise ValueError(f"beta must be in (0, 1], got {beta}")
        if not (0 < gamma <= 1):
            raise ValueError(f"gamma must be in (0, 1], got {gamma}")
        if initial_infected is not None and initial_infected not in graph:
            raise ValueError(f"initial_infected node {initial_infected} not in graph")

        self.graph = graph
        self.beta = beta
        self.gamma = gamma
        self._rng = random.Random(random_state)

        self.states: Dict[int, State] = {
            node: State.SUSCEPTIBLE for node in graph.nodes()
        }

        seed_node = initial_infected if initial_infected is not None else self._rng.choice(list(graph.nodes()))
        self.states[seed_node] = State.INFECTED

        self.history: List[Dict[int, State]] = [dict(self.states)]

    def step(self) -> None:
        """Advance the simulation by one discrete time step.

        Transitions are computed from the current state snapshot to avoid
        order-dependent artifacts (synchronous update).
        """
        current = self.states
        next_states = dict(current)

        for node in self.graph.nodes():
            if current[node] == State.INFECTED:
                if self._rng.random() < self.gamma:
                    next_states[node] = State.RECOVERED

                for neighbor in self.graph.neighbors(node):
                    if current[neighbor] == State.SUSCEPTIBLE:
                        if self._rng.random() < self.beta:
                            next_states[neighbor] = State.INFECTED

        self.states = next_states
        self.history.append(dict(self.states))

    def state_counts(self) -> Dict[str, int]:
        """Return counts of nodes in each state at the current step.

        Returns:
            Dictionary with keys 'S', 'I', 'R' and their node counts.
        """
        counts: Dict[str, int] = {"S": 0, "I": 0, "R": 0}
        for state in self.states.values():
            if state == State.SUSCEPTIBLE:
                counts["S"] += 1
            elif state == State.INFECTED:
                counts["I"] += 1
            else:
                counts["R"] += 1
        return counts

    def is_active(self) -> bool:
        """Return True if there are still infected nodes in the population."""
        return any(s == State.INFECTED for s in self.states.values())

    def run(self, max_steps: int = 100) -> int:
        """Run the simulation until no infected nodes remain or max_steps is reached.

        Args:
            max_steps: Maximum number of steps to simulate.

        Returns:
            Number of steps actually executed.
        """
        if max_steps < 1:
            raise ValueError(f"max_steps must be >= 1, got {max_steps}")

        steps = 0
        while self.is_active() and steps < max_steps:
            self.step()
            steps += 1
        return steps
