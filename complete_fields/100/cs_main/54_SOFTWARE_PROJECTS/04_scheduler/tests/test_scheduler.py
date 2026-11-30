import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from scheduler import simulate


def job(jid, arrival, service):
    return {"id": jid, "arrival": arrival, "service": service}


class TestFCFS(unittest.TestCase):
    def test_basic(self):
        res = simulate([job("A", 0, 3), job("B", 1, 2)], "fcfs")
        a, b = res["jobs"]["A"], res["jobs"]["B"]
        self.assertEqual((a["start"], a["finish"]), (0, 3))
        self.assertEqual((b["start"], b["finish"]), (3, 5))
        self.assertAlmostEqual(res["avg"]["wait"], 1.0)
        self.assertAlmostEqual(res["avg"]["turnaround"], 3.5)

    def test_same_arrival_fifo(self):
        res = simulate([job("B", 0, 1), job("A", 0, 1)], "fcfs")
        # ties broken by id for determinism
        self.assertEqual(res["jobs"]["A"]["start"], 0)
        self.assertEqual(res["jobs"]["B"]["start"], 1)


class TestSJF(unittest.TestCase):
    def test_prefers_shorter(self):
        res = simulate([job("long", 0, 5), job("short", 0, 1)], "sjf")
        s, l = res["jobs"]["short"], res["jobs"]["long"]
        self.assertEqual((s["start"], s["finish"]), (0, 1))
        self.assertEqual((l["start"], l["finish"]), (1, 6))

    def test_waits_for_arrivals(self):
        # non-preemptive: running job is not interrupted
        res = simulate([job("A", 0, 4), job("B", 1, 1)], "sjf")
        self.assertEqual(res["jobs"]["A"]["finish"], 4)
        self.assertEqual(res["jobs"]["B"]["start"], 4)


class TestRoundRobin(unittest.TestCase):
    def test_quantum_rotation(self):
        res = simulate([job("A", 0, 3), job("B", 0, 2)], "rr", quantum=1.0)
        a, b = res["jobs"]["A"], res["jobs"]["B"]
        # order: A(1) B(1) A(1) B(1) A(1) B done -> finishes 5 and 4
        self.assertEqual(a["finish"], 5)
        self.assertEqual(b["finish"], 4)

    def test_requires_quantum(self):
        with self.assertRaises(ValueError):
            simulate([job("A", 0, 1)], "rr")


class TestEdgeCases(unittest.TestCase):
    def test_empty(self):
        res = simulate([], "fcfs")
        self.assertEqual(res["jobs"], {})
        self.assertEqual(res["avg"]["makespan"], 0.0)

    def test_single(self):
        res = simulate([job("A", 5, 2)], "fcfs")
        self.assertEqual(res["jobs"]["A"]["start"], 5)
        self.assertEqual(res["jobs"]["A"]["finish"], 7)
        self.assertAlmostEqual(res["jobs"]["A"]["wait"], 0.0)

    def test_unknown_policy(self):
        with self.assertRaises(ValueError):
            simulate([job("A", 0, 1)], "bogus")

    def test_all_jobs_complete(self):
        jobs = [job(f"J{i}", i * 0.5, 1 + i * 0.1) for i in range(10)]
        for policy, kw in [("fcfs", {}), ("sjf", {}), ("rr", {"quantum": 0.5})]:
            res = simulate(jobs, policy, **kw)
            self.assertEqual(len(res["jobs"]), 10)
            for j in res["jobs"].values():
                self.assertLessEqual(j["start"], j["finish"])
                self.assertGreaterEqual(j["start"], j["arrival"])


if __name__ == "__main__":
    unittest.main()
