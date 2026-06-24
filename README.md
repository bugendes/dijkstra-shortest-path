# Dijkstra's Shortest Path

The classic single-source shortest path algorithm for graphs with non-negative edge weights. Uses a priority queue to greedily expand the nearest unvisited vertex.

## How It Works

1. Initialize: `dist[source] = 0`, all others = ∞. Push source to a min-heap.
2. Pop the vertex `u` with smallest distance.
3. For each neighbor `v` of `u`: if `dist[u] + weight(u,v) < dist[v]`, update `dist[v]` and push to heap.
4. Repeat until the heap is empty.

The greedy choice is correct because edge weights are non-negative — once a vertex is popped, its distance is final (no shorter path can be found later through a more distant vertex).

**Why not negative weights?** If a negative edge exists, a vertex popped from the heap might later be reachable via a shorter path through that negative edge. Use Bellman-Ford for graphs with negative weights.

## Complexity

| Implementation | Time | Space |
|---------------|------|-------|
| Binary heap   | O((V + E) log V) | O(V) |
| Fibonacci heap | O(V log V + E) | O(V) |
| Simple array  | O(V²) | O(V) |

## Applications

**GPS / Navigation:** Google Maps, Waze, and OpenStreetMap routing all use Dijkstra (or A* with heuristics) on road graphs.

**Network Protocols:** OSPF (Open Shortest Path First) uses Dijkstra's algorithm in every router to compute routing tables.

**Social Networks:** Finding degrees of separation, influence propagation paths, and community detection.

**Airline Routing:** Finding cheapest flights with multiple stops — each airport is a vertex, each flight is a weighted edge.

**Game AI:** NPC movement on weighted terrain — different surfaces have different movement costs.
