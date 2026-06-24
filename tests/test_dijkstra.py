"""Tests for Dijkstra's algorithm."""

import pytest
from dijkstra import dijkstra, WeightedGraph
from dijkstra.dijkstra import shortest_path


class TestDijkstra:
    def test_simple(self):
        g = WeightedGraph()
        g.add_edge("A", "B", 1)
        g.add_edge("B", "C", 2)
        g.add_edge("A", "C", 4)
        dist, _ = dijkstra(g, "A")
        assert dist["A"] == 0
        assert dist["B"] == 1
        assert dist["C"] == 3  # A->B->C

    def test_shortest_path(self):
        g = WeightedGraph()
        g.add_edge("A", "B", 1)
        g.add_edge("B", "C", 1)
        g.add_edge("A", "C", 5)
        path = shortest_path(g, "A", "C")
        assert path == ["A", "B", "C"]

    def test_unreachable(self):
        g = WeightedGraph()
        g.add_vertex("A"); g.add_vertex("B")
        dist, _ = dijkstra(g, "A")
        assert "B" not in dist

    def test_complex(self):
        g = WeightedGraph()
        g.add_edge(0, 1, 4); g.add_edge(0, 2, 1)
        g.add_edge(2, 1, 2); g.add_edge(1, 3, 1)
        g.add_edge(2, 3, 5)
        dist, _ = dijkstra(g, 0)
        assert dist[3] == 4  # 0->2->1->3
