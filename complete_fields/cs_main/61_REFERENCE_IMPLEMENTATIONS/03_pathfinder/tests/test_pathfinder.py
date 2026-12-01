import math
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from pathfinder import dijkstra, shortest_path, astar, bfs, dfs

G = {
    "A": {"B": 1, "C": 4},
    "B": {"A": 1, "C": 2, "D": 5},
    "C": {"A": 4, "B": 2, "D": 1},
    "D": {"B": 5, "C": 1},
}


class TestDijkstra(unittest.TestCase):
    def test_distances(self):
        d = dijkstra(G, "A")
        self.assertEqual(d["A"], 0)
        self.assertEqual(d["B"], 1)
        self.assertEqual(d["C"], 3)   # A-B-C = 1+2
        self.assertEqual(d["D"], 4)   # A-B-C-D = 1+2+1

    def test_unreachable(self):
        g = {"A": {"B": 1}, "B": {}}
        d = dijkstra(g, "A")
        self.assertNotIn("C", d)


class TestShortestPath(unittest.TestCase):
    def test_path(self):
        self.assertEqual(shortest_path(G, "A", "D"), ["A", "B", "C", "D"])

    def test_same_node(self):
        self.assertEqual(shortest_path(G, "A", "A"), ["A"])

    def test_unreachable_goal(self):
        g = {"A": {"B": 1}, "B": {}, "C": {}}
        self.assertIsNone(shortest_path(g, "A", "C"))


class TestAStar(unittest.TestCase):
    def test_with_perfect_heuristic(self):
        # heuristic = true remaining distance to D
        true_dist = {"A": 4, "B": 3, "C": 1, "D": 0}
        path = astar(G, "A", "D", lambda n: true_dist[n])
        self.assertEqual(path, ["A", "B", "C", "D"])

    def test_zero_heuristic_equals_dijkstra(self):
        path = astar(G, "A", "D", lambda n: 0)
        self.assertEqual(path, ["A", "B", "C", "D"])


class TestTraversals(unittest.TestCase):
    def test_bfs_order(self):
        order = bfs(G, "A")
        self.assertEqual(order[0], "A")
        self.assertEqual(set(order), {"A", "B", "C", "D"})
        self.assertLess(order.index("B"), order.index("D"))

    def test_dfs_visits_all(self):
        self.assertEqual(set(dfs(G, "A")), {"A", "B", "C", "D"})

    def test_disconnected(self):
        g = {"A": {"B": 1}, "B": {}, "X": {"Y": 1}, "Y": {}}
        self.assertEqual(set(bfs(g, "A")), {"A", "B"})
        self.assertEqual(set(dfs(g, "X")), {"X", "Y"})


if __name__ == "__main__":
    unittest.main()
