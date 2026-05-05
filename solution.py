"""
TrendKargo Distribution Network Optimization
=============================================
Finds the least-cost delivery paths from the Istanbul main warehouse
to all regional distribution centres using Dijkstra's algorithm.

Course  : Quantitative Analysis for Management Information Systems
Model   : Shortest Path (Dijkstra)
Library : NetworkX + Matplotlib

Cost methodology (2026):
  Vehicle        : 3.5-ton cargo van (standard e-commerce delivery)
  Fuel           : Diesel, 12 L/100 km
  Diesel price   : 76.49 TL/L  (EPDK, April 2026)
  Variable cost  : 9.18 TL/km fuel × 1.4 overhead = ~13 TL/km
  Fixed per edge : actual motorway/bridge toll (KGM 2026 tariffs)
  Total cost_tl  : (distance_km × 13) + toll_tl
"""

import os
import networkx as nx
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import pandas as pd

# ---------------------------------------------------------------------------
# 1. LOAD DATA
# ---------------------------------------------------------------------------
BASE_DIR    = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH   = os.path.join(BASE_DIR, "data",    "network_data.csv")
RESULTS_DIR = os.path.join(BASE_DIR, "results")
os.makedirs(RESULTS_DIR, exist_ok=True)

df = pd.read_csv(DATA_PATH)
print("=== Edge data (2026 costs) ===")
print(df.to_string(index=False))
print()

# ---------------------------------------------------------------------------
# 2. BUILD THE GRAPH
# ---------------------------------------------------------------------------
# Undirected weighted graph — trucks travel both directions on every route.
# Optimisation weight is `cost_tl` (total shipping cost including tolls).
G = nx.Graph()

for _, row in df.iterrows():
    G.add_edge(
        row["source"],
        row["target"],
        distance_km   = row["distance_km"],
        cost_tl       = row["cost_tl"],
        toll_tl       = row["toll_tl"],
        duration_hours= row["duration_hours"],
    )

print(f"Nodes  : {G.number_of_nodes()}  (minimum required: 6)")
print(f"Edges  : {G.number_of_edges()}  (minimum required: 8)")
print(f"Nodes  : {list(G.nodes())}")
print()

# ---------------------------------------------------------------------------
# 3. RUN DIJKSTRA'S ALGORITHM
# ---------------------------------------------------------------------------
SOURCE = "Istanbul"
costs, paths = nx.single_source_dijkstra(G, SOURCE, weight="cost_tl")

print("=== Shortest-path results (optimised by cost_tl) ===")
output_lines = []
output_lines.append("TrendKargo — Shortest Path Results (Dijkstra, weight=cost_tl)")
output_lines.append("=" * 70)
output_lines.append(f"Source node  : {SOURCE} (main warehouse)")
output_lines.append(f"Vehicle      : 3.5-ton cargo van")
output_lines.append(f"Cost basis   : 13 TL/km variable + motorway tolls (2026 rates)")
output_lines.append("")

for destination, path in sorted(paths.items()):
    if destination == SOURCE:
        continue
    total_cost = costs[destination]
    total_km   = sum(G[path[i]][path[i+1]]["distance_km"]    for i in range(len(path)-1))
    total_hrs  = sum(G[path[i]][path[i+1]]["duration_hours"] for i in range(len(path)-1))
    total_toll = sum(G[path[i]][path[i+1]]["toll_tl"]        for i in range(len(path)-1))
    route_str  = " → ".join(path)

    line = (
        f"To {destination:<12} | Cost: {total_cost:>7,.0f} TL"
        f" | Toll: {total_toll:>5,.0f} TL"
        f" | Distance: {total_km:>5.0f} km"
        f" | Duration: {total_hrs:>5.1f} h"
        f"\n{'':>17} Route: {route_str}"
    )
    print(line)
    output_lines.append(line)

output_path = os.path.join(RESULTS_DIR, "solution_output.txt")
with open(output_path, "w", encoding="utf-8") as f:
    f.write("\n".join(output_lines))
print(f"\nResults saved → {output_path}")

# ---------------------------------------------------------------------------
# 4. VISUALISE THE NETWORK
# ---------------------------------------------------------------------------
pos = {
    "Istanbul" : (29.0, 41.0),
    "Bursa"    : (29.1, 40.2),
    "Ankara"   : (32.9, 39.9),
    "Izmir"    : (27.1, 38.4),
    "Konya"    : (32.5, 37.9),
    "Antalya"  : (30.7, 36.9),
    "Kayseri"  : (35.5, 38.7),
    "Adana"    : (35.3, 37.0),
}

fig, ax = plt.subplots(figsize=(13, 8))
ax.set_facecolor("#f0f4f8")
fig.patch.set_facecolor("#e8edf2")

# Collect optimal path edges
optimal_edges = set()
for destination, path in paths.items():
    if destination == SOURCE:
        continue
    for i in range(len(path) - 1):
        optimal_edges.add((path[i], path[i+1]))
        optimal_edges.add((path[i+1], path[i]))

highlight = [(u, v) for u, v in G.edges() if (u, v) in optimal_edges or (v, u) in optimal_edges]

# Draw all edges (grey background)
nx.draw_networkx_edges(G, pos, ax=ax, edge_color="#b0bec5", width=1.8, alpha=0.5)

# Draw optimal path edges (red highlight)
nx.draw_networkx_edges(G, pos, edgelist=highlight, ax=ax,
                       edge_color="#e53935", width=3.2, alpha=0.88)

# Draw nodes
node_colors = ["#e53935" if n == SOURCE else "#1565c0" for n in G.nodes()]
nx.draw_networkx_nodes(G, pos, ax=ax, node_color=node_colors, node_size=750, alpha=0.95)

# Labels on nodes
nx.draw_networkx_labels(G, pos, ax=ax, font_size=9, font_color="white", font_weight="bold")

# Edge cost labels (TL)
edge_labels = {(u, v): f"{d['cost_tl']:,.0f} TL\n{d['distance_km']} km"
               for u, v, d in G.edges(data=True)}
nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, ax=ax,
                             font_size=7, font_color="#37474f",
                             bbox=dict(boxstyle="round,pad=0.2", fc="white", alpha=0.75))

legend_elements = [
    mpatches.Patch(color="#e53935", label="Istanbul main warehouse / optimal paths"),
    mpatches.Patch(color="#1565c0", label="Regional distribution centre"),
    mpatches.Patch(color="#b0bec5", label="Available road connection"),
]
ax.legend(handles=legend_elements, loc="lower left", fontsize=8, framealpha=0.9)
ax.set_title(
    "TrendKargo — Distribution Network Shortest Paths\n"
    "(Dijkstra algorithm · cost_tl = 13 TL/km variable + motorway tolls · 2026 rates)",
    fontsize=12, fontweight="bold", pad=14
)
ax.axis("off")
plt.tight_layout()

viz_path = os.path.join(RESULTS_DIR, "network_visualization.png")
plt.savefig(viz_path, dpi=180, bbox_inches="tight")
print(f"Visualisation saved → {viz_path}")
plt.show()
