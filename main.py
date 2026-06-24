#!/usr/bin/env python3
"""Dijkstra's algorithm demo."""

from dijkstra import dijkstra, WeightedGraph
from dijkstra.dijkstra import shortest_path


def main():
    print("=== Dijkstra's Shortest Path Demo ===
")

    g = WeightedGraph()
    edges = [("A","B",4), ("A","C",1), ("C","B",2), ("B","D",1), ("C","D",5)]
    for u, v, w in edges:
        g.add_edge(u, v, w)

    dist, prev = dijkstra(g, "A")
    print("Distances from A:")
    for v, d in sorted(dist.items()):
        print(f"  {v}: {d}")

    path = shortest_path(g, "A", "D")
    print(f"
Shortest path A->D: {path}")


if __name__ == "__main__":
    main()
