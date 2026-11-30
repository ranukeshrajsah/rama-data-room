"""Core algorithm reference implementations for the CS corpus.

Educational implementations: clarity over micro-optimization.
All functions are pure (no hidden state) unless noted.
"""

import heapq
import math
import random
from collections import deque


# ---------------- Sorting ----------------

def merge_sort(arr):
    """Stable O(n log n) merge sort. Returns new sorted list."""
    if len(arr) <= 1:
        return list(arr)
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return _merge(left, right)


def _merge(left, right):
    out = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    out.extend(left[i:]); out.extend(right[j:])
    return out


def quicksort(arr):
    """In-place quicksort, median-of-three pivot, O(n log n) expected."""
    arr = list(arr)
    _qs(arr, 0, len(arr) - 1)
    return arr


def _qs(arr, lo, hi):
    if lo >= hi:
        return
    p = _partition(arr, lo, hi)
    _qs(arr, lo, p - 1)
    _qs(arr, p + 1, hi)


def _partition(arr, lo, hi):
    """Lomuto partition with median-of-three pivot placed at hi."""
    mid = (lo + hi) // 2
    if arr[mid] < arr[lo]:
        arr[lo], arr[mid] = arr[mid], arr[lo]
    if arr[hi] < arr[lo]:
        arr[lo], arr[hi] = arr[hi], arr[lo]
    if arr[hi] < arr[mid]:
        arr[mid], arr[hi] = arr[hi], arr[mid]
    # now arr[lo] <= arr[mid] <= arr[hi]; median is arr[mid]
    arr[mid], arr[hi] = arr[hi], arr[mid]
    pivot = arr[hi]
    i = lo
    for j in range(lo, hi):
        if arr[j] < pivot:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1
    arr[i], arr[hi] = arr[hi], arr[i]
    return i


def heapsort(arr):
    """In-place heapsort, O(n log n) worst case, O(1) extra space."""
    a = list(arr)
    n = len(a)
    for start in range(n // 2 - 1, -1, -1):
        _sift_down(a, start, n)
    for end in range(n - 1, 0, -1):
        a[0], a[end] = a[end], a[0]
        _sift_down(a, 0, end)
    return a


def _sift_down(a, root, n):
    while True:
        child = 2 * root + 1
        if child >= n:
            return
        if child + 1 < n and a[child + 1] > a[child]:
            child += 1
        if a[root] >= a[child]:
            return
        a[root], a[child] = a[child], a[root]
        root = child


def binary_search(arr, target):
    """Return index of target in sorted arr, or -1."""
    lo, hi = 0, len(arr) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def quickselect(arr, k):
    """Return k-th smallest element (0-indexed) in expected O(n)."""
    a = list(arr)
    return _qselect(a, 0, len(a) - 1, k)


def _qselect(a, lo, hi, k):
    if lo == hi:
        return a[lo]
    p = _partition(a, lo, hi)
    if k == p:
        return a[p]
    if k < p:
        return _qselect(a, lo, p - 1, k)
    return _qselect(a, p + 1, hi, k)


# ---------------- Graph algorithms ----------------

def bfs(adj, source):
    """BFS distances from source. adj: dict node -> list of neighbors."""
    dist = {source: 0}
    q = deque([source])
    while q:
        u = q.popleft()
        for v in adj.get(u, []):
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist


def dfs(adj, source):
    """Iterative DFS returning discovery order."""
    visited, order, stack = set(), [], [source]
    while stack:
        u = stack.pop()
        if u in visited:
            continue
        visited.add(u)
        order.append(u)
        for v in adj.get(u, []):
            if v not in visited:
                stack.append(v)
    return order


def dijkstra(adj, source):
    """Shortest paths with nonnegative weights.
    adj: dict node -> list of (neighbor, weight). Returns dist dict."""
    dist = {source: 0}
    pq = [(0, source)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist.get(u, math.inf):
            continue
        for v, w in adj.get(u, []):
            nd = d + w
            if nd < dist.get(v, math.inf):
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    return dist


def kruskal(n, edges):
    """MST via Kruskal. edges: list of (u, v, w). Returns (total_weight, mst_edges)."""
    parent = list(range(n))
    rank = [0] * n

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(x, y):
        rx, ry = find(x), find(y)
        if rx == ry:
            return False
        if rank[rx] < rank[ry]:
            rx, ry = ry, rx
        parent[ry] = rx
        if rank[rx] == rank[ry]:
            rank[rx] += 1
        return True

    mst, total = [], 0
    for u, v, w in sorted(edges, key=lambda e: e[2]):
        if union(u, v):
            mst.append((u, v, w))
            total += w
            if len(mst) == n - 1:
                break
    return total, mst


def prim(n, adj, source=0):
    """MST via Prim. adj: dict node -> list of (neighbor, weight)."""
    in_mst = [False] * n
    key = [math.inf] * n
    parent = [-1] * n
    key[source] = 0
    pq = [(0, source)]
    total = 0
    count = 0
    while pq and count < n:
        d, u = heapq.heappop(pq)
        if in_mst[u]:
            continue
        in_mst[u] = True
        total += d
        count += 1
        for v, w in adj.get(u, []):
            if not in_mst[v] and w < key[v]:
                key[v] = w
                parent[v] = u
                heapq.heappush(pq, (w, v))
    return total, parent


# ---------------- String algorithms ----------------

def kmp_search(text, pattern):
    """Knuth-Morris-Pratt: return list of start indices of pattern in text."""
    m = len(pattern)
    if m == 0:
        return []
    if m > len(text):
        return []
    pi = [0] * m
    k = 0
    for i in range(1, m):
        while k and pattern[i] != pattern[k]:
            k = pi[k - 1]
        if pattern[i] == pattern[k]:
            k += 1
        pi[i] = k
    matches = []
    q = 0
    for i, ch in enumerate(text):
        while q and ch != pattern[q]:
            q = pi[q - 1]
        if ch == pattern[q]:
            q += 1
        if q == m:
            matches.append(i - m + 1)
            q = pi[q - 1]
    return matches


def rabin_karp(text, pattern, base=257, mod=10**9 + 7):
    """Rabin-Karp rolling hash search. Returns list of match positions."""
    n, m = len(text), len(pattern)
    if m > n or m == 0:
        return []
    h = pow(base, m - 1, mod)
    ph = 0
    th = 0
    for i in range(m):
        ph = (ph * base + ord(pattern[i])) % mod
        th = (th * base + ord(text[i])) % mod
    matches = []
    for i in range(n - m + 1):
        if th == ph and text[i:i + m] == pattern:
            matches.append(i)
        if i < n - m:
            th = (th - ord(text[i]) * h) % mod
            th = (th * base + ord(text[i + m])) % mod
    return matches


def edit_distance(a, b):
    """Levenshtein distance, O(len(a)*len(b)) time, O(min) space."""
    if len(a) < len(b):
        a, b = b, a
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i] + [0] * len(b)
        for j, cb in enumerate(b, 1):
            cur[j] = min(prev[j] + 1, cur[j - 1] + 1,
                         prev[j - 1] + (ca != cb))
        prev = cur
    return prev[-1]


def lcs_length(a, b):
    """Longest common subsequence length, O(mn) time, O(min) space."""
    if len(a) < len(b):
        a, b = b, a
    prev = [0] * (len(b) + 1)
    for ca in a:
        cur = [0]
        for j, cb in enumerate(b, 1):
            cur.append(prev[j - 1] + 1 if ca == cb else max(prev[j], cur[-1]))
        prev = cur
    return prev[-1]


# ---------------- Data structures ----------------

class MinHeap:
    """Array-based binary min-heap."""

    def __init__(self):
        self.a = []

    def __len__(self):
        return len(self.a)

    def push(self, x):
        self.a.append(x)
        i = len(self.a) - 1
        while i > 0:
            p = (i - 1) // 2
            if self.a[p] <= self.a[i]:
                break
            self.a[p], self.a[i] = self.a[i], self.a[p]
            i = p

    def pop(self):
        if not self.a:
            raise IndexError("pop from empty heap")
        top = self.a[0]
        last = self.a.pop()
        if self.a:
            self.a[0] = last
            i = 0
            n = len(self.a)
            while True:
                l, r = 2 * i + 1, 2 * i + 2
                s = i
                if l < n and self.a[l] < self.a[s]:
                    s = l
                if r < n and self.a[r] < self.a[s]:
                    s = r
                if s == i:
                    break
                self.a[s], self.a[i] = self.a[i], self.a[s]
                i = s
        return top

    def peek(self):
        return self.a[0] if self.a else None


class DisjointSet:
    """Union-find with path compression and union by rank."""

    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, x, y):
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False
        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx
        if self.rank[rx] == self.rank[ry]:
            self.rank[rx] += 1
        return True


class BloomFilter:
    """Simple Bloom filter with double hashing."""

    def __init__(self, m, k, seed=0):
        self.m = m
        self.k = k
        self.bits = bytearray(m // 8 + 1)
        self.seed = seed
        rng = random.Random(seed)
        self.h1 = rng.randrange(1, m)
        self.h2 = rng.randrange(1, m) or 1

    @staticmethod
    def _mix(x):
        """splitmix64-style bit mixer for good avalanche."""
        x = (x + 0x9E3779B97F4A7C15) & 0xFFFFFFFFFFFFFFFF
        x = ((x ^ (x >> 30)) * 0xBF58476D1CE4E5B9) & 0xFFFFFFFFFFFFFFFF
        x = ((x ^ (x >> 27)) * 0x94D049BB133111EB) & 0xFFFFFFFFFFFFFFFF
        return x ^ (x >> 31)

    def _hashes(self, item):
        x = self._mix(hash(item) & 0xFFFFFFFFFFFFFFFF)
        h1 = x % self.m
        h2 = (self._mix(x ^ 0xDEADBEEFCAFEBABE) % (self.m - 1)) + 1
        return [(h1 + i * h2) % self.m for i in range(self.k)]

    def add(self, item):
        for i in self._hashes(item):
            self.bits[i >> 3] |= 1 << (i & 7)

    def __contains__(self, item):
        return all(self.bits[i >> 3] & (1 << (i & 7)) for i in self._hashes(item))


# ---------------- Numerical ----------------

def bisection(f, a, b, tol=1e-10, max_iter=200):
    """Find root of f on [a,b] assuming f(a)*f(b) < 0."""
    fa, fb = f(a), f(b)
    if fa == 0:
        return a
    if fb == 0:
        return b
    if fa * fb > 0:
        raise ValueError("f(a) and f(b) must have opposite signs")
    for _ in range(max_iter):
        mid = (a + b) / 2
        fm = f(mid)
        if fm == 0 or (b - a) / 2 < tol:
            return mid
        if fa * fm < 0:
            b, fb = mid, fm
        else:
            a, fa = mid, fm
    return (a + b) / 2


def newton_raphson(f, df, x0, tol=1e-10, max_iter=100):
    """Newton-Raphson root finding. f, df are callables."""
    x = x0
    for _ in range(max_iter):
        fx = f(x)
        if abs(fx) < tol:
            return x
        dfx = df(x)
        if dfx == 0:
            raise ZeroDivisionError("zero derivative")
        x_new = x - fx / dfx
        if abs(x_new - x) < tol:
            return x_new
        x = x_new
    return x


def ifft(a, tol=1e-9):
    """Inverse FFT via conjugation: ifft(a) = conj(fft(conj(a))) / n."""
    n = len(a)
    conj = [complex(x).conjugate() for x in a]
    out = fft(conj)
    res = [x.conjugate() / n for x in out]
    return [complex(round(z.real, 9), round(z.imag, 9)) if abs(z.imag) < tol else z
            for z in res]


# ---------------- Graph: ordering & components ----------------

def topological_sort(adj):
    """Kahn's algorithm for topological ordering.

    adj: dict mapping node -> iterable of successors (nodes may appear
    only as successors; they are included automatically).
    Returns a list of nodes in topological order.
    Raises ValueError if the graph contains a directed cycle.
    """
    indeg = {}
    for u in adj:
        indeg.setdefault(u, 0)
        for v in adj[u]:
            indeg[v] = indeg.get(v, 0) + 1
            indeg.setdefault(u, indeg.get(u, 0))
    # ensure every successor that is also a key keeps its own count
    for u in adj:
        indeg.setdefault(u, 0)
    q = deque([u for u, d in indeg.items() if d == 0])
    order = []
    while q:
        u = q.popleft()
        order.append(u)
        for v in adj.get(u, ()):
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    if len(order) != len(indeg):
        raise ValueError("graph contains a directed cycle")
    return order


def strongly_connected_components(adj):
    """Tarjan's algorithm. Returns list of SCCs (each a list of nodes)."""
    index_of = {}
    low = {}
    on_stack = set()
    stack = []
    counter = [0]
    comps = []

    def strongconnect(v):
        # iterative version to avoid recursion-depth limits
        work = [(v, iter(adj.get(v, ())))]
        index_of[v] = low[v] = counter[0]
        counter[0] += 1
        stack.append(v)
        on_stack.add(v)
        while work:
            node, it = work[-1]
            advanced = False
            for w in it:
                if w not in index_of:
                    index_of[w] = low[w] = counter[0]
                    counter[0] += 1
                    stack.append(w)
                    on_stack.add(w)
                    work.append((w, iter(adj.get(w, ()))))
                    advanced = True
                    break
                elif w in on_stack:
                    low[node] = min(low[node], index_of[w])
            if advanced:
                continue
            work.pop()
            if work:
                parent = work[-1][0]
                low[parent] = min(low[parent], low[node])
            if low[node] == index_of[node]:
                comp = []
                while True:
                    w = stack.pop()
                    on_stack.discard(w)
                    comp.append(w)
                    if w == node:
                        break
                comps.append(comp)

    for v in adj:
        if v not in index_of:
            strongconnect(v)
    return comps


# ---------------- String: multi-pattern matching ----------------

class AhoCorasick:
    """Aho-Corasick multi-pattern string matcher.

    Build once with a list of patterns, then call search(text) to get
    all (end_index, pattern_index) matches in O(|text| + matches).
    """

    def __init__(self, patterns):
        self.patterns = list(patterns)
        self.goto = [{}]      # node -> {char: node}
        self.fail = [0]
        self.out = [[]]       # node -> [pattern indices ending here]
        for i, p in enumerate(self.patterns):
            node = 0
            for ch in p:
                nxt = self.goto[node].get(ch)
                if nxt is None:
                    nxt = len(self.goto)
                    self.goto[node][ch] = nxt
                    self.goto.append({})
                    self.fail.append(0)
                    self.out.append([])
                node = nxt
            self.out[node].append(i)
        # BFS construction of failure links
        q = deque()
        for ch, nxt in self.goto[0].items():
            q.append(nxt)
        while q:
            r = q.popleft()
            for ch, u in self.goto[r].items():
                q.append(u)
                f = self.fail[r]
                while f and ch not in self.goto[f]:
                    f = self.fail[f]
                self.fail[u] = self.goto[f].get(ch, 0)
                self.out[u].extend(self.out[self.fail[u]])

    def search(self, text):
        """Return list of (end_index, pattern_index) for every match."""
        node = 0
        results = []
        for i, ch in enumerate(text):
            while node and ch not in self.goto[node]:
                node = self.fail[node]
            node = self.goto[node].get(ch, 0)
            for pi in self.out[node]:
                results.append((i, pi))
        return results


# ---------------- Numerical: transforms ----------------

def fft(a):
    """Iterative radix-2 Cooley-Tukey FFT.

    a: sequence of complex/real numbers; len(a) must be a power of two.
    Returns list of complex DFT coefficients X_k = sum_n a_n * w^(kn),
    w = exp(-2*pi*i/N).
    """
    n = len(a)
    if n == 0 or (n & (n - 1)):
        raise ValueError("length must be a non-zero power of two")
    a = [complex(x) for x in a]
    # bit-reversal permutation
    j = 0
    for i in range(1, n):
        bit = n >> 1
        while j & bit:
            j ^= bit
            bit >>= 1
        j |= bit
        if i < j:
            a[i], a[j] = a[j], a[i]
    length = 2
    while length <= n:
        ang = -2 * math.pi / length
        wlen = complex(math.cos(ang), math.sin(ang))
        half = length // 2
        for i in range(0, n, length):
            w = 1 + 0j
            for k in range(i, i + half):
                u = a[k]
                v = a[k + half] * w
                a[k] = u + v
                a[k + half] = u - v
                w *= wlen
        length <<= 1
    return a


def fft_convolve(a, b):
    """Convolve two real sequences via FFT (zero-padded to next pow2)."""
    n = len(a) + len(b) - 1
    size = 1
    while size < n:
        size <<= 1
    fa = fft(list(a) + [0] * (size - len(a)))
    fb = fft(list(b) + [0] * (size - len(b)))
    prod = [fa[i] * fb[i] for i in range(size)]
    inv = ifft(prod)
    out = [round(z.real) for z in inv[:n]]
    # fix tiny negative roundoff on exact-integer inputs
    return [0 if abs(x) < 1e-6 else x for x in out]


# ---------------- Compression: Huffman coding ----------------

def huffman_codes(freqs):
    """Build optimal prefix-free codes for a symbol-frequency dict.

    Returns dict symbol -> code string ('0'/'1'). Single-symbol inputs get
    the code '0'. Codes minimize expected code length sum(w_i * len_i).
    """
    items = list(freqs.items())
    if not items:
        return {}
    if len(items) == 1:
        return {items[0][0]: "0"}
    import itertools
    counter = itertools.count()
    # heap entries: (weight, tiebreak, [(symbol, code), ...])
    heap = [(w, next(counter), [(s, "")]) for s, w in items]
    heapq.heapify(heap)
    while len(heap) > 1:
        w1, _, l1 = heapq.heappop(heap)
        w2, _, l2 = heapq.heappop(heap)
        # prepend: the bit assigned at this (shallower) merge is more
        # significant than bits assigned by deeper merges already in the
        # code strings, so it must go on the left.
        merged = ([(s, "0" + c) for s, c in l1] +
                  [(s, "1" + c) for s, c in l2])
        heapq.heappush(heap, (w1 + w2, next(counter), merged))
    return {s: c for s, c in heap[0][2]}


# ---------------- Geometry ----------------

def convex_hull(points):
    """Andrew's monotone chain convex hull.

    points: iterable of (x, y) tuples. Returns hull vertices in
    counter-clockwise order without repeating the first vertex.
    Collinear boundary points are excluded (use <= vs < to change).
    """
    pts = sorted(set(points))
    if len(pts) <= 2:
        return pts

    def cross(o, a, b):
        return ((a[0] - o[0]) * (b[1] - o[1]) -
                (a[1] - o[1]) * (b[0] - o[0]))

    lower = []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    upper = []
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


# ---------------- Machine learning adjacent ----------------

def k_means(points, k, max_iter=100, seed=0):
    """Lloyd's k-means clustering.

    points: iterable of equal-length coordinate tuples.
    Returns (centroids, labels): centroids is a list of tuples, labels[i]
    is the cluster index of points[i]. Random init via `seed`.
    """
    pts = [tuple(float(c) for c in p) for p in points]
    n = len(pts)
    if n == 0:
        return [], []
    if k <= 0:
        raise ValueError("k must be positive")
    k = min(k, n)
    dim = len(pts[0])
    rng = random.Random(seed)
    centroids = [list(c) for c in rng.sample(pts, k)]
    labels = [0] * n
    for _ in range(max_iter):
        changed = False
        for i, p in enumerate(pts):
            best, best_d = 0, float("inf")
            for c, cent in enumerate(centroids):
                d = sum((p[j] - cent[j]) ** 2 for j in range(dim))
                if d < best_d:
                    best, best_d = c, d
            if best != labels[i]:
                labels[i] = best
                changed = True
        sums = [[0.0] * dim for _ in range(k)]
        counts = [0] * k
        for p, lab in zip(pts, labels):
            counts[lab] += 1
            for j in range(dim):
                sums[lab][j] += p[j]
        new_centroids = []
        for c in range(k):
            if counts[c]:
                new_centroids.append([v / counts[c] for v in sums[c]])
            else:  # empty cluster: keep previous centroid
                new_centroids.append(list(centroids[c]))
        if not changed and new_centroids == centroids:
            break
        centroids = new_centroids
    return [tuple(c) for c in centroids], labels
