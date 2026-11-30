"""pathfinder — reference graph algorithms: Dijkstra, A*, BFS, DFS.

Graph: adjacency dict {node: {neighbor: weight}}. All weights non-negative
for Dijkstra/A*. Returns (distance_dict, path_list_or_None).
"""

import heapq
from collections import deque


def dijkstra(graph, start):
    """Single-source shortest paths. Returns dist dict {node: cost}."""
    dist = {start: 0}
    pq = [(0, start)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist.get(u, float("inf")):
            continue
        for v, w in graph.get(u, {}).items():
            nd = d + w
            if nd < dist.get(v, float("inf")):
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    return dist


def shortest_path(graph, start, goal):
    """Dijkstra with parent tracking; returns node list or None."""
    dist = {start: 0}
    prev = {}
    pq = [(0, start)]
    while pq:
        d, u = heapq.heappop(pq)
        if u == goal:
            break
        if d > dist.get(u, float("inf")):
            continue
        for v, w in graph.get(u, {}).items():
            nd = d + w
            if nd < dist.get(v, float("inf")):
                dist[v] = nd
                prev[v] = u
                heapq.heappush(pq, (nd, v))
    if goal not in dist:
        return None
    path = [goal]
    while path[-1] != start:
        path.append(prev[path[-1]])
    return path[::-1]


def astar(graph, start, goal, heuristic):
    """A* search. heuristic(node)->estimated cost to goal (must be
    admissible for optimality). Returns path list or None."""
    dist = {start: 0}
    prev = {}
    pq = [(heuristic(start), 0, start)]
    while pq:
        _, d, u = heapq.heappop(pq)
        if u == goal:
            break
        if d > dist.get(u, float("inf")):
            continue
        for v, w in graph.get(u, {}).items():
            nd = d + w
            if nd < dist.get(v, float("inf")):
                dist[v] = nd
                prev[v] = u
                heapq.heappush(pq, (nd + heuristic(v), nd, v))
    if goal not in dist:
        return None
    path = [goal]
    while path[-1] != start:
        path.append(prev[path[-1]])
    return path[::-1]


def bfs(graph, start):
    """Breadth-first traversal order (unweighted)."""
    seen, order = {start}, []
    q = deque([start])
    while q:
        u = q.popleft()
        order.append(u)
        for v in graph.get(u, {}):
            if v not in seen:
                seen.add(v)
                q.append(v)
    return order


def dfs(graph, start):
    """Depth-first traversal order (unweighted)."""
    seen, order = set(), []

    def visit(u):
        seen.add(u)
        order.append(u)
        for v in graph.get(u, {}):
            if v not in seen:
                visit(v)

    visit(start)
    return order


if __name__ == "__main__":
    g = {
        "A": {"B": 1, "C": 4},
        "B": {"A": 1, "C": 2, "D": 5},
        "C": {"A": 4, "B": 2, "D": 1},
        "D": {"B": 5, "C": 1},
    }
    print("dijkstra:", dijkstra(g, "A"))
    print("path A->D:", shortest_path(g, "A", "D"))
    print("bfs:", bfs(g, "A"))
    print("dfs:", dfs(g, "A"))
