"""Entry point: run the SIR epidemic simulation with animated visualization."""

from src.graph import generate_graph, graph_summary
from src.sir import SIRModel
from src.visualization import animate_epidemic

# --- Simulation parameters ---
N_NODES = 80
EDGE_PROB = 0.06
BETA = 0.3
GAMMA = 0.08
MAX_STEPS = 120
RANDOM_STATE = 42
FRAME_INTERVAL_MS = 300


def main() -> None:
    """Build the graph, run the SIR model and display the animated spread."""
    graph = generate_graph(n=N_NODES, p=EDGE_PROB, random_state=RANDOM_STATE)

    summary = graph_summary(graph)
    print("=== Graph summary ===")
    for key, value in summary.items():
        print(f"  {key}: {value}")

    model = SIRModel(
        graph=graph,
        beta=BETA,
        gamma=GAMMA,
        random_state=RANDOM_STATE,
    )
    steps = model.run(max_steps=MAX_STEPS)
    print(f"\nEpidemic finished in {steps} steps")
    print(f"Final state: {model.state_counts()}")

    anim = animate_epidemic(
        model=model,
        interval=FRAME_INTERVAL_MS,
        title=f"SIR Epidemic  (β={BETA}, γ={GAMMA}, n={N_NODES})",
    )
    import matplotlib.pyplot as plt
    plt.show()


if __name__ == "__main__":
    main()
