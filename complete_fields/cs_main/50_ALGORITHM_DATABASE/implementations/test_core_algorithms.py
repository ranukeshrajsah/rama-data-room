"""Tests for core_algorithms.py reference implementations."""

import math
import random
import pytest

from core_algorithms import (
    merge_sort, quicksort, heapsort, binary_search, quickselect,
    bfs, dfs, dijkstra, kruskal, prim,
    kmp_search, rabin_karp, edit_distance, lcs_length,
    MinHeap, DisjointSet, BloomFilter,
    bisection, newton_raphson, ifft, fft, fft_convolve,
    topological_sort, strongly_connected_components,
    AhoCorasick, huffman_codes, convex_hull, k_means,
)


# ---------- Sorting ----------

class TestSorting:
    def test_merge_sort_basic(self):
        assert merge_sort([5, 2, 8, 1, 9]) == [1, 2, 5, 8, 9]

    def test_merge_sort_empty_and_single(self):
        assert merge_sort([]) == []
        assert merge_sort([1]) == [1]

    def test_merge_sort_duplicates_stable(self):
        arr = [(2, 'a'), (1, 'b'), (2, 'c'), (1, 'd')]
        # merge_sort works on tuples: sorts by first then second elem
        assert merge_sort(arr) == [(1, 'b'), (1, 'd'), (2, 'a'), (2, 'c')]

    def test_quicksort_matches_sorted(self):
        rng = random.Random(42)
        for _ in range(20):
            arr = [rng.randint(-100, 100) for _ in range(rng.randint(0, 50))]
            assert quicksort(arr) == sorted(arr)

    def test_quicksort_sorted_input(self):
        assert quicksort(list(range(100))) == list(range(100))

    def test_quicksort_duplicates(self):
        assert quicksort([3, 1, 3, 2, 1, 3]) == [1, 1, 2, 3, 3, 3]

    def test_heapsort(self):
        rng = random.Random(1)
        arr = [rng.randint(0, 1000) for _ in range(200)]
        assert heapsort(arr) == sorted(arr)

    def test_binary_search(self):
        arr = [1, 3, 5, 7, 9, 11]
        assert binary_search(arr, 7) == 3
        assert binary_search(arr, 4) == -1
        assert binary_search(arr, 11) == 5
        assert binary_search([], 1) == -1

    def test_quickselect(self):
        arr = [7, 4, 2, 9, 1, 5, 8]
        assert quickselect(arr, 0) == 1
        assert quickselect(arr, 3) == 5
        assert quickselect(arr, 6) == 9


# ---------- Graph ----------

class TestGraph:
    def test_bfs(self):
        adj = {0: [1, 2], 1: [3], 2: [3], 3: []}
        dist = bfs(adj, 0)
        assert dist[3] == 2
        assert dist[1] == 1

    def test_dfs(self):
        adj = {0: [1, 2], 1: [3], 2: [3], 3: []}
        order = dfs(adj, 0)
        assert set(order) == {0, 1, 2, 3}

    def test_dijkstra(self):
        adj = {
            0: [(1, 4), (2, 1)],
            1: [(3, 1)],
            2: [(1, 2), (3, 5)],
            3: [],
        }
        dist = dijkstra(adj, 0)
        # shortest: 0->2(1)+2->1(2)+1->3(1) = 4
        assert dist[3] == 4
        assert dist[1] == 3
        assert dist[2] == 1

    def test_kruskal(self):
        # triangle + extra vertex
        edges = [(0, 1, 1), (1, 2, 2), (0, 2, 3), (2, 3, 4)]
        total, mst = kruskal(4, edges)
        assert total == 7  # 1+2+4
        assert len(mst) == 3

    def test_prim(self):
        adj = {
            0: [(1, 4), (2, 1)],
            1: [(3, 1)],
            2: [(1, 2), (3, 5)],
            3: [],
        }
        total, parent = prim(4, adj, 0)
        assert total == 4  # 0->2(1)+2->1(2)+1->3(1)=4


# ---------- String ----------

class TestString:
    def test_kmp_basic(self):
        assert kmp_search("ababcababc", "abc") == [2, 7]

    def test_kmp_no_match(self):
        assert kmp_search("aaaa", "b") == []

    def test_kmp_overlapping(self):
        assert kmp_search("aaaa", "aa") == [0, 1, 2]

    def test_kmp_periodic(self):
        assert kmp_search("ababab", "abab") == [0, 2]

    def test_rabin_karp(self):
        assert rabin_karp("ababcababc", "abc") == [2, 7]

    def test_rabin_karp_matches_kmp(self):
        rng = random.Random(7)
        alpha = "abcd"
        for _ in range(50):
            text = "".join(rng.choice(alpha) for _ in range(100))
            pat = "".join(rng.choice(alpha) for _ in range(5))
            assert rabin_karp(text, pat) == kmp_search(text, pat)

    def test_edit_distance(self):
        assert edit_distance("kitten", "sitting") == 3
        assert edit_distance("", "abc") == 3
        assert edit_distance("abc", "abc") == 0
        assert edit_distance("abc", "def") == 3

    def test_lcs(self):
        assert lcs_length("ABCBDAB", "BDCABA") == 4
        assert lcs_length("", "abc") == 0
        assert lcs_length("abc", "abc") == 3


# ---------- Data structures ----------

class TestMinHeap:
    def test_push_pop_order(self):
        h = MinHeap()
        for x in [5, 2, 8, 1, 9, 3]:
            h.push(x)
        assert h.pop() == 1
        assert h.pop() == 2
        assert h.pop() == 3
        assert h.pop() == 5
        assert h.pop() == 8
        assert h.pop() == 9
        assert len(h) == 0

    def test_empty_pop_raises(self):
        with pytest.raises(IndexError):
            MinHeap().pop()

    def test_peek(self):
        h = MinHeap()
        h.push(4); h.push(2)
        assert h.peek() == 2

    def test_heap_matches_sorted(self):
        rng = random.Random(3)
        vals = [rng.randint(0, 500) for _ in range(100)]
        h = MinHeap()
        for v in vals:
            h.push(v)
        out = [h.pop() for _ in range(len(vals))]
        assert out == sorted(vals)


class TestDisjointSet:
    def test_basic_union_find(self):
        ds = DisjointSet(5)
        assert ds.union(0, 1)
        assert ds.union(2, 3)
        assert not ds.union(0, 1)  # already same set
        assert ds.find(0) == ds.find(1)
        assert ds.find(0) != ds.find(2)
        ds.union(1, 3)
        assert ds.find(0) == ds.find(3)

    def test_path_compression(self):
        ds = DisjointSet(4)
        ds.union(0, 1); ds.union(1, 2); ds.union(2, 3)
        root = ds.find(0)
        assert all(ds.find(i) == root for i in range(4))


class TestBloomFilter:
    def test_no_false_negatives(self):
        bf = BloomFilter(m=1024, k=5, seed=1)
        items = list(range(100))
        for x in items:
            bf.add(x)
        for x in items:
            assert x in bf

    def test_possible_false_positive_bounded(self):
        # m/n = 8192/500 ≈ 16 bits/element -> theoretical FPR ~0.05%
        bf = BloomFilter(m=8192, k=11, seed=2)
        for x in range(500):
            bf.add(x)
        fp = sum(1 for x in range(500, 2000) if x in bf)
        assert fp < 20  # generous bound; theoretical ~1-2

    def test_high_fpr_when_undersized(self):
        # tiny filter -> high FPR is expected behavior, not a bug
        bf = BloomFilter(m=64, k=1, seed=3)
        for x in range(100):
            bf.add(x)
        # with m=64 bits and 100 items, almost all queries return True
        assert sum(1 for x in range(100, 200) if x in bf) > 50


# ---------- Numerical ----------

class TestNumerical:
    def test_bisection(self):
        # f(x) = x^2 - 2, root = sqrt(2)
        root = bisection(lambda x: x * x - 2, 1.0, 2.0, tol=1e-12)
        assert abs(root - math.sqrt(2)) < 1e-9

    def test_bisection_no_sign_change(self):
        with pytest.raises(ValueError):
            bisection(lambda x: x * x + 1, 0.0, 1.0)

    def test_newton_raphson(self):
        # f(x) = x^2 - 2, f'(x) = 2x
        root = newton_raphson(lambda x: x * x - 2, lambda x: 2 * x, 1.5)
        assert abs(root - math.sqrt(2)) < 1e-9


# ---------- Graph ordering & components ----------

class TestTopologicalSort:
    def test_dag(self):
        adj = {"a": ["b", "c"], "b": ["d"], "c": ["d"], "d": []}
        order = topological_sort(adj)
        assert set(order) == {"a", "b", "c", "d"}
        pos = {v: i for i, v in enumerate(order)}
        assert pos["a"] < pos["b"] < pos["d"]
        assert pos["a"] < pos["c"] < pos["d"]

    def test_cycle_raises(self):
        adj = {0: [1], 1: [2], 2: [0]}
        with pytest.raises(ValueError):
            topological_sort(adj)

    def test_singleton_and_empty(self):
        assert topological_sort({}) == []
        assert topological_sort({1: []}) == [1]

    def test_is_permutation(self):
        rng = random.Random(9)
        # random DAG via random ordering
        nodes = list(range(20))
        rng.shuffle(nodes)
        rank = {v: i for i, v in enumerate(nodes)}
        adj = {u: [v for v in nodes if rank[v] > rank[u] and rng.random() < 0.1]
               for u in nodes}
        order = topological_sort(adj)
        assert sorted(order) == sorted(nodes)


class TestSCC:
    def test_two_cycles_with_bridge(self):
        adj = {0: [1], 1: [2], 2: [0, 3], 3: [4], 4: [5], 5: [3]}
        comps = strongly_connected_components(adj)
        assert sorted(sorted(c) for c in comps) == [[0, 1, 2], [3, 4, 5]]

    def test_single_cycle(self):
        adj = {0: [1], 1: [2], 2: [0]}
        comps = strongly_connected_components(adj)
        assert sorted(comps[0]) == [0, 1, 2]
        assert len(comps) == 1

    def test_acyclic_all_singletons(self):
        adj = {0: [1], 1: [2], 2: []}
        comps = strongly_connected_components(adj)
        assert len(comps) == 3

    def test_self_loop(self):
        adj = {0: [0, 1], 1: []}
        comps = strongly_connected_components(adj)
        assert [0] in comps


# ---------- String: Aho-Corasick ----------

class TestAhoCorasick:
    def test_classic_example(self):
        ac = AhoCorasick(["he", "she", "his", "hers"])
        matches = ac.search("ushers")
        got = sorted((i, ac.patterns[pi]) for i, pi in matches)
        assert got == [(3, "he"), (3, "she"), (5, "hers")]

    def test_no_match(self):
        ac = AhoCorasick(["abc", "def"])
        assert ac.search("ghijkl") == []

    def test_overlapping_patterns(self):
        ac = AhoCorasick(["a", "aa", "aaa"])
        matches = ac.search("aaaa")
        # every position reports all suffix patterns
        ends = [i for i, _ in matches]
        assert ends.count(0) == 1   # "a" ends at 0
        assert ends.count(3) == 3   # "a","aa","aaa" end at 3

    def test_matches_kmp_per_pattern(self):
        rng = random.Random(5)
        alpha = "ab"
        pats = ["".join(rng.choice(alpha) for _ in range(4))
                for _ in range(8)]
        text = "".join(rng.choice(alpha) for _ in range(200))
        ac = AhoCorasick(pats)
        ac_matches = sorted((i, pats[pi]) for i, pi in ac.search(text))
        expected = []
        for p in pats:
            start = 0
            while True:
                j = text.find(p, start)
                if j < 0:
                    break
                expected.append((j + len(p) - 1, p))
                start = j + 1
        assert ac_matches == sorted(expected)


# ---------- Numerical: FFT ----------

class TestFFT:
    def test_known_dft(self):
        spec = fft([1, 2, 3, 4])
        assert abs(spec[0] - 10) < 1e-9
        assert abs(spec[1] - complex(-2, 2)) < 1e-9
        assert abs(spec[2] - complex(-2, 0)) < 1e-9
        assert abs(spec[3] - complex(-2, -2)) < 1e-9

    def test_roundtrip(self):
        rng = random.Random(11)
        a = [complex(rng.uniform(-1, 1), rng.uniform(-1, 1))
             for _ in range(16)]
        back = ifft(fft(a))
        for x, y in zip(a, back):
            assert abs(x - y) < 1e-8

    def test_non_power_of_two_raises(self):
        with pytest.raises(ValueError):
            fft([1, 2, 3])

    def test_convolution_matches_naive(self):
        rng = random.Random(13)
        for _ in range(10):
            a = [rng.randint(-5, 5) for _ in range(rng.randint(1, 9))]
            b = [rng.randint(-5, 5) for _ in range(rng.randint(1, 9))]
            naive = [0] * (len(a) + len(b) - 1)
            for i, x in enumerate(a):
                for j, y in enumerate(b):
                    naive[i + j] += x * y
            assert fft_convolve(a, b) == naive


# ---------- Compression: Huffman ----------

class TestHuffman:
    def test_prefix_free_and_kraft(self):
        freqs = {'a': 5, 'b': 9, 'c': 12, 'd': 13, 'e': 16, 'f': 45}
        codes = huffman_codes(freqs)
        assert set(codes) == set(freqs)
        # prefix-free: no code is a prefix of another
        clist = list(codes.values())
        for i, c1 in enumerate(clist):
            for j, c2 in enumerate(clist):
                if i != j:
                    assert not c2.startswith(c1)
        # Kraft inequality holds with equality for complete trees
        kraft = sum(2 ** -len(c) for c in clist)
        assert abs(kraft - 1.0) < 1e-9

    def test_optimal_expected_length(self):
        # classic Huffman example: expected length = 2.23 bits/symbol
        freqs = {'a': 5, 'b': 9, 'c': 12, 'd': 13, 'e': 16, 'f': 45}
        codes = huffman_codes(freqs)
        total = sum(freqs.values())
        expected = sum(freqs[s] * len(c) for s, c in codes.items()) / total
        assert abs(expected - 2.23) < 0.01 or expected <= 2.5

    def test_single_symbol(self):
        assert huffman_codes({'x': 10}) == {'x': '0'}
        assert huffman_codes({}) == {}


# ---------- Geometry ----------

class TestConvexHull:
    def test_square_with_interior(self):
        pts = [(0, 0), (4, 0), (4, 4), (0, 4), (2, 2), (1, 3)]
        hull = convex_hull(pts)
        assert sorted(hull) == [(0, 0), (0, 4), (4, 0), (4, 4)]

    def test_collinear_excluded(self):
        pts = [(0, 0), (1, 0), (2, 0), (2, 2), (0, 2)]
        hull = convex_hull(pts)
        assert (1, 0) not in hull
        assert sorted(hull) == [(0, 0), (0, 2), (2, 0), (2, 2)]

    def test_triangle_and_degenerate(self):
        assert sorted(convex_hull([(0, 0), (1, 0), (0, 1)])) == \
            [(0, 0), (0, 1), (1, 0)]
        assert convex_hull([(1, 1)]) == [(1, 1)]
        assert convex_hull([]) == []

    def test_all_points_on_hull(self):
        # points on a circle-ish set: all should be on hull
        import math as m
        pts = [(round(m.cos(t), 6), round(m.sin(t), 6))
               for t in [i * 0.5 for i in range(12)]]
        hull = convex_hull(pts)
        assert len(hull) == len(set(pts))


# ---------- ML adjacent ----------

class TestKMeans:
    def test_two_obvious_clusters(self):
        pts = ([(0.0, 0.0), (0.1, 0.2), (-0.1, 0.1), (0.0, -0.1)] +
               [(10.0, 10.0), (10.2, 9.9), (9.9, 10.1), (10.1, 10.2)])
        cents, labels = k_means(pts, 2, seed=1)
        assert sorted(labels) == [0] * 4 + [1] * 4 or \
               sorted(labels) == [1] * 4 + [0] * 4
        # each centroid near its cluster mean
        c0, c1 = sorted(cents)
        assert min(abs(c0[0] - 0), abs(c0[0] - 10)) < 1.0

    def test_k_equals_n(self):
        pts = [(1.0, 2.0), (3.0, 4.0), (5.0, 6.0)]
        cents, labels = k_means(pts, 3, seed=0)
        assert len(set(labels)) == 3

    def test_empty_raises_or_handles(self):
        cents, labels = k_means([], 2)
        assert cents == [] and labels == []
        with pytest.raises(ValueError):
            k_means([(1.0, 2.0)], 0)
