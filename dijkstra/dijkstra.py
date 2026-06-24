"""Dijkstra's algorithm for single-source shortest paths.

Finds the shortest path from a source to all reachable vertices in a
graph with non-negative edge weights.

Uses a binary heap (priority queue) for efficiency.

Time: O((V + E) log V) with binary heap
      O(V²) with simple array (better for dense graphs)

Limitation: Does NOT work with negative edge weights (use Bellman-Ford).

Used in: GPS routing, network protocols (OSPF), social networks.
"""

from __future__ import annotations

import heapq
from typing import Dict, Generic, Hashable, List, Optional, Tuple, TypeVar

T = TypeVar("T")


class WeightedGraph(Generic[T]):
    """Adjacency-list weighted graph."""

    def __init__(self) -> None:
        self._adj: Dict[T, List[Tuple[float, T]]] = {}

    def add_vertex(self, v: T) -> None:
        if v not in self._adj:
            self._adj[v] = []

    def add_edge(self, u: T, v: T, weight: float, bidirectional: bool = True) -> None:
        self.add_vertex(u)
        self.add_vertex(v)
        self._adj[u].append((weight, v))
        if bidirectional:
            self._adj[v].append((weight, u))

    def vertices(self) -> List[T]:
        return list(self._adj.keys())

    def neighbors(self, v: T) -> List[Tuple[float, T]]:
        return self._adj.get(v, [])

    @property
    def num_vertices(self) -> int:
        return len(self._adj)


def dijkstra(graph: WeightedGraph[T], source: T) -> Tuple[Dict[T, float], Dict[T, Optional[T]]]:
    """Run Dijkstra's algorithm from source.

    Returns:
        (dist, prev) where:
        - dist[v] = shortest distance from source to v
        - prev[v] = previous vertex on shortest path to v (None for source)
    """
    dist: Dict[T, float] = {source: 0}
    prev: Dict[T, Optional[T]] = {source: None}
    visited = set()
    heap: List[Tuple[float, T]] = [(0, source)]

    while heap:
        d, u = heapq.heappop(heap)
        if u in visited:
            continue
        visited.add(u)

        for weight, v in graph.neighbors(u):
            if v in visited:
                continue
            new_dist = d + weight
            if new_dist < dist.get(v, float("inf")):
                dist[v] = new_dist
                prev[v] = u
                heapq.heappush(heap, (new_dist, v))

    return dist, prev


def shortest_path(graph: WeightedGraph[T], source: T, target: T) -> Optional[List[T]]:
    """Find the shortest path from source to target."""
    dist, prev = dijkstra(graph, source)
    if target not in dist:
        return None
    path = [target]
    while prev.get(path[-1]) is not None:
        path.append(prev[path[-1]])
    path.reverse()
    return path
