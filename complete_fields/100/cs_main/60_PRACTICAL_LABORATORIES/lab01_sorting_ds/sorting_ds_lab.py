"""Lab 1: sorting & data structures — quicksort, mergesort, binary search,
min-heap usage. Run: python3 sorting_ds_lab.py  (also pytest-friendly)."""

import heapq
import random


def quicksort(a):
    if len(a) <= 1:
        return a
    pivot = a[len(a) // 2]
    left = [x for x in a if x < pivot]
    mid = [x for x in a if x == pivot]
    right = [x for x in a if x > pivot]
    return quicksort(left) + mid + quicksort(right)


def mergesort(a):
    if len(a) <= 1:
        return a
    mid = len(a) // 2
    left = mergesort(a[:mid])
    right = mergesort(a[mid:])
    out, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            out.append(left[i]); i += 1
        else:
            out.append(right[j]); j += 1
    return out + left[i:] + right[j:]


def binary_search(a, x):
    lo, hi = 0, len(a) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if a[mid] == x:
            return mid
        if a[mid] < x:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def top_k(a, k):
    """k smallest elements via min-heap of size k (O(n log k))."""
    heap = []
    for x in a:
        if len(heap) < k:
            heapq.heappush(heap, -x)  # max-heap via negation
        elif heap and -heap[0] > x:
            heapq.heapreplace(heap, -x)
    return sorted(-v for v in heap)


if __name__ == "__main__":
    random.seed(7)
    data = [random.randint(0, 1000) for _ in range(50)]
    assert quicksort(data) == sorted(data)
    assert mergesort(data) == sorted(data)
    s = sorted(data)
    assert binary_search(s, s[10]) == 10
    assert binary_search(s, -1) == -1
    assert top_k(data, 5) == sorted(data)[:5]
    print("All checks passed. Sample:", quicksort(data)[:10])
