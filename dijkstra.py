#!/usr/bin/env python3
"""Dijkstra shortest path with binary heap."""
import heapq
from collections import defaultdict

def dijkstra(graph, src):
    dist = {src: 0}; prev = {src: None}
    heap = [(0, src)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist.get(u, 1e18): continue
        for v, w in graph[u]:
            nd = d + w
            if nd < dist.get(v, 1e18):
                dist[v] = nd; prev[v] = u
                heapq.heappush(heap, (nd, v))
    return dist, prev

def shortest_path(graph, src, dst):
    dist, prev = dijkstra(graph, src)
    path, node = [], dst
    while node is not None: path.append(node); node = prev.get(node)
    return path[::-1], dist.get(dst, 1e18)

if __name__ == "__main__":
    g = defaultdict(list)
    for u,v,w in [("A","B",4),("A","C",2),("B","C",1),("B","D",5),
                   ("C","D",8),("C","E",10),("D","E",2),("D","F",6),("E","F",3)]:
        g[u].append((v,w)); g[v].append((u,w))
    for s,d in [("A","F"),("A","D"),("B","E")]:
        p,c = shortest_path(g,s,d)
        print(f"  {s}->{d}: {'->'.join(p)} (cost={c})")\n