# graph-epidemic-toy

> Educational simulation of epidemic spreading on random graphs using the discrete-time SIR model.

---

## Theory

### The SIR Model

The **SIR model** divides a population into three compartments:

| Compartment | Symbol | Description |
|:---|:---:|:---|
| Susceptible | **S** | Healthy individuals who can be infected |
| Infected | **I** | Individuals carrying and spreading the disease |
| Recovered | **R** | Individuals who recovered and are now immune |

In the **continuous-time** formulation, the dynamics are governed by:

```
dS/dt = -β · S · I / N
dI/dt =  β · S · I / N  - γ · I
dR/dt =  γ · I
```

Where:
- **β** (beta) — transmission rate: how fast susceptible individuals become infected
- **γ** (gamma) — recovery rate: how fast infected individuals recover
- **N** — total population size

### Discrete-Time on Graphs

This project implements a **discrete-time, network-based** variant of the SIR model:

- The population is represented as a graph where **nodes are individuals** and **edges are contacts**
- At each time step:
  1. Each **Infected** node recovers with probability **γ**
  2. Each **Infected** node transmits the disease to each **Susceptible** neighbor independently with probability **β**
- Updates are **synchronous** — all transitions are computed from the current snapshot before applying changes, avoiding order-dependent artifacts

### Basic Reproduction Number

The basic reproduction number **R₀** estimates the average number of secondary infections caused by a single infected individual in a fully susceptible population:

```
R₀ ≈ β · <k> / γ
```

Where `<k>` is the average node degree. If **R₀ > 1**, the epidemic spreads. If **R₀ < 1**, it dies out.

### Random Graph — Erdős-Rényi G(n, p)

The contact network is generated as an **Erdős-Rényi random graph** `G(n, p)`:
- `n` nodes are created
- Each possible edge is included independently with probability `p`
- This produces a graph with average degree `<k> ≈ (n-1) · p`

---

## Installation

**Requirements:** Python 3.9+

```bash
# Clone the repository
git clone https://github.com/roosevelt07/graph-epidemic-toy.git
cd graph-epidemic-toy

# Install dependencies
pip install -r requirements.txt
```

---

## Usage

### Run the animated simulation

```bash
python main.py
```

This will:
1. Generate a random Erdős-Rényi graph
2. Run the SIR simulation until the epidemic ends
3. Display a frame-by-frame animation of the epidemic spreading

### Use as a library

```python
from src.graph import generate_graph, graph_summary
from src.sir import SIRModel
from src.visualization import plot_graph, plot_sir_curves, animate_epidemic
import matplotlib.pyplot as plt

# Build the contact network
G = generate_graph(n=100, p=0.05, random_state=42)
print(graph_summary(G))

# Run the epidemic
model = SIRModel(G, beta=0.3, gamma=0.1, random_state=42)
steps = model.run(max_steps=150)
print(f"Finished in {steps} steps: {model.state_counts()}")

# Static plot of the final state
plot_graph(G, model.states, title="Final State")
plt.show()

# SIR curves over time
plot_sir_curves(model)
plt.show()

# Animated spread
anim = animate_epidemic(model, interval=200)
plt.show()
```

---

## Parameters

### `generate_graph(n, p, random_state)`

| Parameter | Type | Description |
|:---|:---:|:---|
| `n` | `int` | Number of nodes (individuals). Must be ≥ 2 |
| `p` | `float` | Edge probability. Must be in `(0, 1]` |
| `random_state` | `int \| None` | Seed for reproducibility |

### `SIRModel(graph, beta, gamma, initial_infected, random_state)`

| Parameter | Type | Description |
|:---|:---:|:---|
| `graph` | `nx.Graph` | Contact network |
| `beta` | `float` | Transmission probability per step. Must be in `(0, 1]` |
| `gamma` | `float` | Recovery probability per step. Must be in `(0, 1]` |
| `initial_infected` | `int \| None` | Seed node for the outbreak. Random if `None` |
| `random_state` | `int \| None` | Seed for reproducibility |

---

## Project Structure

```
graph-epidemic-toy/
├── .gitignore
├── requirements.txt        # networkx, matplotlib, numpy
├── README.md
├── main.py                 # entry point with animation
└── src/
    ├── __init__.py
    ├── graph.py            # random graph generation
    ├── sir.py              # discrete-time SIR model
    └── visualization.py    # static and animated plots
```

---

## Limitations

- **Homogeneous mixing within neighborhoods only** — the model assumes contacts are fixed for the entire simulation; real contact networks change over time
- **No vital dynamics** — births, deaths and re-infection are not modeled
- **No latent period** — there is no Exposed (E) compartment; infection is immediate upon contact (SIR, not SEIR)
- **Discrete time introduces approximation** — for large β or γ, results may diverge from the continuous ODE solution
- **Erdős-Rényi is not realistic** — real contact networks exhibit clustering, community structure and heavy-tailed degree distributions not captured by G(n, p)
- **No real epidemic data** — this is a purely educational toy model; it does not fit or predict any real outbreak
