import random
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sorting_ds_lab import quicksort, mergesort, binary_search, top_k


def test_quicksort_matches_sorted():
    random.seed(0)
    for _ in range(20):
        a = [random.randint(-100, 100) for _ in range(60)]
        assert quicksort(a) == sorted(a)
    assert quicksort([]) == []
    assert quicksort([1]) == [1]
    assert quicksort([3, 1, 2, 1]) == [1, 1, 2, 3]


def test_mergesort_matches_sorted():
    random.seed(1)
    for _ in range(20):
        a = [random.randint(-100, 100) for _ in range(60)]
        assert mergesort(a) == sorted(a)
    assert mergesort([]) == []
    assert mergesort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]


def test_binary_search():
    a = sorted(random.Random(2).sample(range(1000), 50))
    for x in a:
        assert a[binary_search(a, x)] == x
    assert binary_search(a, -5) == -1
    assert binary_search([], 1) == -1


def test_top_k():
    random.seed(3)
    a = [random.randint(0, 1000) for _ in range(100)]
    assert top_k(a, 5) == sorted(a)[:5]
    assert top_k(a, 0) == []
    assert top_k([7], 3) == [7]
