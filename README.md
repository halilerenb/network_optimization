# TrendKargo Distribution Network Optimization

> **Course:** Quantitative Analysis for Management Information Systems
> **Model:** Shortest Path (Dijkstra's Algorithm)
> **Tools:** Python · NetworkX · Matplotlib · Pandas

---

## 1. Project Title

**Optimizing Last-Mile Delivery Routes for a Turkish E-Commerce Firm Using the Shortest Path Algorithm**

---

## 2. Real-World Problem Context

Turkey's e-commerce sector has grown significantly in recent years, making logistics infrastructure one of the most critical competitive differentiators for online retailers. A mid-sized Turkish e-commerce company — modelled here as **TrendKargo** — operates a single main warehouse in Istanbul and serves seven major cities through regional distribution centres.

As shipping volume increases, the company faces rising transportation costs caused by suboptimal routing decisions made by individual drivers or regional managers. There is no centralized system that guarantees the least-cost route from the Istanbul warehouse to each destination city. This project addresses that gap by applying a network optimisation model to the company's road network.

---

## 3. Problem Definition

**Objective:** Determine the minimum-cost delivery route from the Istanbul main warehouse to each of the seven regional distribution centres (Bursa, Ankara, İzmir, Konya, Antalya, Kayseri, Adana).

**Constraints:**
- Trucks can only travel on defined road connections (edges in the graph).
- Each edge has a total shipping cost (TL) composed of variable costs (fuel + driver + overhead) and fixed motorway/bridge tolls.
- The optimisation criterion is **total shipping cost in Turkish Lira (TL)**.

**Decision variable:** Which sequence of intermediate cities (if any) minimises the total cost from Istanbul to each destination?

**Cost model (2026 rates):**
- Vehicle: 3.5-ton cargo van (standard Turkish e-commerce delivery)
- Diesel price: 76.49 TL/L (EPDK, April 2026)
- Fuel consumption: 12 L/100 km
- Variable cost: 9.18 TL/km fuel × 1.4 overhead multiplier ≈ **13 TL/km**
- Fixed cost per edge: actual motorway/bridge toll (KGM 2026 tariffs)
- Formula: `cost_tl = (distance_km × 13) + toll_tl`

---

## 4. Network Model

The delivery network is represented as an **undirected weighted graph** G = (V, E) where:

| Symbol | Meaning |
|--------|---------|
| V | Set of 8 city nodes (warehouse + distribution centres) |
| E | Set of 11 road connections between cities |
| w(e) | Weight of edge e — total shipping cost in TL |

The graph is **undirected** because trucks can travel in both directions on every route. The graph is **weighted** because different routes carry different costs. Dijkstra's algorithm finds the single-source shortest path tree rooted at Istanbul, guaranteeing the globally optimal solution for non-negative edge weights.

---

## 5. Nodes and Edges

### Nodes (V = 8)

| Node | Role | Approx. Coordinates |
|------|------|----------------------|
| Istanbul | **Main Warehouse** (source) | 29.0°E, 41.0°N |
| Bursa | Regional distribution centre | 29.1°E, 40.2°N |
| Ankara | Regional distribution centre | 32.9°E, 39.9°N |
| İzmir | Regional distribution centre | 27.1°E, 38.4°N |
| Konya | Regional distribution centre | 32.5°E, 37.9°N |
| Antalya | Regional distribution centre | 30.7°E, 36.9°N |
| Kayseri | Regional distribution centre | 35.5°E, 38.7°N |
| Adana | Regional distribution centre | 35.3°E, 37.0°N |

### Edges (E = 11)

| Source | Target | Distance (km) | Cost (TL) | Toll (TL) | Duration (h) |
|--------|--------|:---:|:---:|:---:|:---:|
| Istanbul | Bursa | 244 | 4,200 | 1,056 | 3.1 |
| Istanbul | Ankara | 450 | 6,600 | 710 | 5.3 |
| Bursa | İzmir | 375 | 5,300 | 380 | 4.7 |
| Bursa | Ankara | 400 | 5,600 | 400 | 5.0 |
| Ankara | Konya | 260 | 3,700 | 280 | 3.1 |
| Ankara | Kayseri | 340 | 4,700 | 300 | 4.3 |
| İzmir | Antalya | 480 | 6,700 | 450 | 6.0 |
| Konya | Antalya | 305 | 4,300 | 300 | 3.8 |
| Konya | Kayseri | 230 | 3,250 | 250 | 2.9 |
| Kayseri | Adana | 335 | 4,700 | 300 | 4.2 |
| Antalya | Adana | 560 | 7,800 | 500 | 7.5 |

---

## 6. Selected Algorithm

**Dijkstra's Single-Source Shortest Path Algorithm**

Dijkstra's algorithm solves the single-source shortest path problem on a graph with non-negative edge weights. Starting from a source node, it greedily expands the frontier to the nearest unvisited node at each step, guaranteeing an optimal solution when all weights are ≥ 0.

**Cost basis (2026):**
- Vehicle: 3.5-ton cargo van (standard Turkish e-commerce delivery)
- Diesel: 76.49 TL/L (EPDK, April 2026)
- Variable cost: 12 L/100 km × 76.49 TL/L × 1.4 overhead ≈ **13 TL/km**
- Fixed cost: actual motorway/bridge tolls per edge (KGM 2026 tariffs)
- Formula: `cost_tl = (distance_km × 13) + toll_tl`

**Time complexity:** O((V + E) log V) with a binary-heap priority queue
**Space complexity:** O(V)

This algorithm is appropriate here because:
1. All shipping costs are strictly positive (non-negative weights).
2. We need the optimal path to **all** destinations simultaneously (single-source).
3. The graph is small enough (V=8, E=11) that runtime is trivial.

**Implementation:** `networkx.single_source_dijkstra(G, source, weight="cost_tl")`

---

## 7. Python Implementation

**Repository structure:**

```
network-optimization/
├── data/
│   └── network_data.csv        ← edge list with weights
├── src/
│   └── solution.py             ← main algorithm + visualisation
├── notebooks/
│   └── analysis.ipynb          ← step-by-step analysis
├── results/
│   ├── network_visualization.png
│   └── solution_output.txt
├── references/
│   └── references.md
├── requirements.txt
└── README.md
```

**How to run:**

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/network-optimization.git
cd network-optimization

# 2. Create a virtual environment (optional but recommended)
python -m venv .venv
source .venv/bin/activate        # macOS/Linux
.venv\Scripts\activate           # Windows

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the solution
python src/solution.py
```

Key libraries used:

| Library | Purpose |
|---------|---------|
| `networkx` | Graph construction and Dijkstra's algorithm |
| `matplotlib` | Network visualisation |
| `pandas` | CSV loading and data inspection |

---

## 8. Results

After running Dijkstra's algorithm with `cost_tl` as the edge weight, the optimal routes from Istanbul are:

| Destination | Optimal Route | Total Cost (TL) | Toll (TL) | Distance (km) | Duration (h) |
|-------------|---------------|:---:|:---:|:---:|:---:|
| Bursa | Istanbul → Bursa | **4,200** | 1,056 | 244 | 3.1 |
| Ankara | Istanbul → Ankara | **6,600** | 710 | 450 | 5.3 |
| İzmir | Istanbul → Bursa → İzmir | **9,500** | 1,436 | 619 | 7.8 |
| Konya | Istanbul → Ankara → Konya | **10,300** | 990 | 710 | 8.4 |
| Kayseri | Istanbul → Ankara → Kayseri | **11,300** | 1,010 | 790 | 9.6 |
| Antalya | Istanbul → Ankara → Konya → Antalya | **14,600** | 1,290 | 1,015 | 12.2 |
| Adana | Istanbul → Ankara → Kayseri → Adana | **16,000** | 1,310 | 1,125 | 13.8 |

**Network totals (one full delivery cycle):**
- Total cost: **72,500 TL** — of which 89.2% variable (64,698 TL), 10.8% tolls (7,802 TL)
- Total distance: **4,953 km**
- Total duration: **60.2 hours**
- Average cost efficiency: **14.6 TL/km**

The visualisation (`results/network_visualization.png`) shows all 8 nodes in their approximate geographic positions. Optimal path edges are highlighted in red; unused connections are shown in grey.

---

## 9. Managerial Interpretation

The results carry several actionable implications for TrendKargo's logistics management:

**1. Ankara is a strategic hub — and a single point of failure.**
Five of the seven destination routes pass through Ankara (Ankara itself, plus Antalya, Kayseri, Konya, and Adana). This is confirmed quantitatively by betweenness centrality: Ankara scores **0.333**, the highest in the network, meaning it lies on one-third of all shortest paths. A disruption on the Istanbul–Ankara corridor would simultaneously delay deliveries to five cities. Management should negotiate a backup carrier contract on an alternative route (e.g., Istanbul → Bursa → Ankara) for continuity.

**2. Bursa and İzmir are the most resilient nodes.**
Both routes use the Osmangazi corridor (Istanbul → Bursa and Istanbul → Bursa → İzmir) and are entirely independent of Ankara. Konya and Kayseri function as secondary relay hubs (betweenness centrality: 0.190 each), serving as waypoints for the Antalya and Adana routes respectively.

**3. The Istanbul–Bursa corridor is the least cost-efficient edge in the network.**
At **17.2 TL/km**, it is significantly more expensive per kilometre than all other edges, which cluster between 13.8–14.2 TL/km. The cause is the Osmangazi Bridge toll (1,056 TL), which alone accounts for **25.1%** of that edge's total cost — versus only 6–11% on other routes. Despite this premium, it remains the only viable path to western destinations because no shorter alternative exists in the current network. Management should negotiate a volume-based toll discount with the bridge operator, as this single toll inflates the cost of every western delivery.

**4. Toll costs represent a significant and actionable budget line.**
Across the full network cycle, motorway and bridge tolls total **7,802 TL per cycle** (10.8% of operating costs). Annualised at one cycle per day, this represents approximately **2.85 million TL/year** in toll expenditure alone, and the total annual distribution cost reaches approximately **26.5 million TL**. These figures justify investment in toll renegotiation and route optimisation.

**5. The model is a starting point, not a final answer.**
The current model uses static costs. Real-world extensions should incorporate dynamic fuel prices, seasonal demand variation, vehicle load factors, and time-window constraints for delivery scheduling. A more advanced model (e.g., Vehicle Routing Problem with Time Windows — VRPTW) could further reduce total network costs.

---

## 10. References

See [`references/references.md`](references/references.md) for the full bibliography and cost calculation methodology.

Key references:

- Dijkstra, E. W. (1959). A note on two problems in connexion with graphs. *Numerische Mathematik*, 1, 269–271.
- Hagberg, A., Swart, P., & Schult, D. (2008). Exploring network structure, dynamics, and function using NetworkX. *Proceedings of the 7th Python in Science Conference*.
- Hillier, F. S., & Lieberman, G. J. (2020). *Introduction to Operations Research* (11th ed.). McGraw-Hill.
- EPDK. (2026, April). *Akaryakıt fiyatları*. Motorin: 76.49 TL/L.
- KGM. (2026). *Otoyol ve köprü geçiş ücretleri*. Istanbul–Bursa: 1,056 TL; Istanbul–Ankara: 710 TL.
