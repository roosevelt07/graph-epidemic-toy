<div align="center">

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:0a0a1a,50:1a1a3a,100:2C4A7A&height=160&section=header&text=Graph%20Epidemic%20Toy&fontSize=42&fontColor=ffffff&fontAlignY=40&desc=%F0%9F%A6%A0%20SIR%20Model%20over%20Random%20Graphs%20%7C%20Discrete-Time%20Epidemic%20Simulation&descAlignY=65&descSize=14&animation=fadeIn" />

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![NetworkX](https://img.shields.io/badge/NetworkX-2E7D32?style=for-the-badge)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=for-the-badge)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)

</div>

---

> 📚 **Study prototype** — built to consolidate the theoretical foundations (graph theory, epidemic spreading dynamics) ahead of my actual thesis project.
>
> The thesis (*Computational Modeling of Epidemics — Ant Colony Optimization*) uses a different, more complex approach and is currently being revised. It will be published separately once ready.

---

## 🧭 Overview

Educational simulation of **epidemic spreading on random graphs** using the **discrete-time SIR model**. Instead of solving the classic system of differential equations, the population is modeled as a network — nodes are individuals, edges are contacts — and infection spreads step by step through the graph structure.

The goal isn't epidemiological accuracy (the limitations section is explicit about that) — it's building correct intuition for how network topology changes epidemic dynamics compared to the mean-field assumption behind the continuous model.

---

## 🦠 The SIR Model

The population is divided into three compartments:

| Compartment | Symbol | Description |
|:---|:---:|:---|
| Susceptible | **S** | Healthy individuals who can be infected |
| Infected | **I** | Individuals carrying and spreading the disease |
| Recovered | **R** | Individuals who recovered and are now immune |

**Continuous-time formulation** (classic ODE system):

```
dS/dt = -β · S · I / N
dI/dt =  β · S · I / N  - γ · I
dR/dt =  γ · I
```

**This project implements the discrete-time, network-based variant instead:**

- The population is a graph — nodes are individuals, edges are contacts
- At each time step:
  1. Each **Infected** node recovers with probability **γ**
  2. Each **Infected** node transmits to each **Susceptible** neighbor independently with probability **β**
- Updates are **synchronous** — all transitions are computed from the current snapshot before applying changes, avoiding order-dependent artifacts

**Basic Reproduction Number:**

```
R₀ ≈ β · <k> / γ
```

Where `<k>` is the average node degree. `R₀ > 1` → epidemic spreads. `R₀ < 1` → it dies out.

**Contact network:** generated as an Erdős-Rényi random graph `G(n, p)` — `n` nodes, each possible edge included independently with probability `p`, producing average degree `<k> ≈ (n-1) · p`.

---

## ⚙️ How It Works

```
┌─────────────────────────────────────────────────────────┐
│                    generate_graph(n, p)                  │
│         Erdős-Rényi random graph — the contact network   │
└───────────────────────────┬───────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────┐
│                       SIRModel(G, β, γ)                   │
│                                                           │
│   Each step, synchronously, for every node:               │
│     Infected  → recovers with prob. γ                     │
│     Infected  → infects Susceptible neighbors w/ prob. β  │
└───────────────────────────┬───────────────────────────────┘
                            │ .run(max_steps)
                            ▼
┌─────────────────────────────────────────────────────────┐
│                      visualization.py                     │
│                                                           │
│   plot_graph()        → static snapshot, colored by state │
│   plot_sir_curves()   → S/I/R counts over time             │
│   animate_epidemic()  → frame-by-frame spread animation    │
└─────────────────────────────────────────────────────────┘
```

---

## 🏗️ Design Decisions

### Why discrete-time on a graph instead of the continuous ODE system?

The continuous SIR model assumes **homogeneous mixing** — every individual is equally likely to contact every other. Real contact patterns aren't like that: some people have many contacts, others few. Representing the population as a graph makes the contact structure explicit, so the simulation captures how topology (not just β and γ) shapes the outbreak — something the ODE system can't do by construction.

### Why Erdős-Rényi and not a more realistic network model?

Erdős-Rényi is the simplest random graph model — one parameter (`p`) controls density, and it has well-understood theoretical properties (average degree, connectivity threshold). Starting here isolates the effect of network structure in general before adding the complexity of clustering or heavy-tailed degree distributions, which is explicitly out of scope for this toy model (see Limitations).

### Why synchronous updates instead of updating nodes one by one?

Updating nodes sequentially makes the outcome depend on iteration order — a node processed early in the loop can infect a neighbor that then recovers before its own turn, producing artifacts that have nothing to do with the disease dynamics. Computing all transitions from a frozen snapshot of the current state, then applying them together, keeps the simulation's behavior independent of implementation order.

### Why Matplotlib for the animation instead of a web-based viz?

The simulation is a local, single-run educational tool — there's no need for a server or interactivity beyond play/pause. `FuncAnimation` gives frame-by-frame control tied directly to the simulation's internal state (`model.states` at each step), with zero additional infrastructure.

---

## 🛠️ Tech Stack

| Layer | Technology | Responsibility |
|:---|:---|:---|
| Graph | **NetworkX** | Random graph generation, degree/neighbor queries |
| Simulation | **Python** (pure) | Discrete-time SIR transition logic |
| Numerics | **NumPy** | Random draws for infection/recovery events |
| Visualization | **Matplotlib** | Static plots, SIR curves, frame-by-frame animation |

---

## 📦 Installation

**Requirements:** Python 3.9+

```bash
git clone https://github.com/roosevelt07/graph-epidemic-toy.git
cd graph-epidemic-toy
pip install -r requirements.txt
```

---

## ▶️ Usage

### Run the animated simulation

```bash
python main.py
```

This generates a random Erdős-Rényi graph, runs the SIR simulation until the epidemic ends, and displays a frame-by-frame animation of the spread.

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

## 📋 Parameters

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

## 📁 Project Structure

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

## ⚠️ Limitations

- **Homogeneous mixing within neighborhoods only** — the model assumes contacts are fixed for the entire simulation; real contact networks change over time
- **No vital dynamics** — births, deaths and re-infection are not modeled
- **No latent period** — there is no Exposed (E) compartment; infection is immediate upon contact (SIR, not SEIR)
- **Discrete time introduces approximation** — for large β or γ, results may diverge from the continuous ODE solution
- **Erdős-Rényi is not realistic** — real contact networks exhibit clustering, community structure and heavy-tailed degree distributions not captured by G(n, p)
- **No real epidemic data** — this is a purely educational toy model; it does not fit or predict any real outbreak

---

## 👤 Author

**Roosevelt Bispo** — Software Engineer | Python · TypeScript · AI & Automation

[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=flat-square&logo=linkedin&logoColor=white)](https://linkedin.com/in/roosevelt-bispo)
[![GitHub](https://img.shields.io/badge/GitHub-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/roosevelt07)

<div align="center">
<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:2C4A7A,50:1a1a3a,100:0a0a1a&height=80&section=footer&animation=fadeIn" />
</div>
