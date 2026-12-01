"""scheduler — a discrete-event single-CPU scheduling simulator.

Jobs are dicts: {"id": str, "arrival": float, "service": float}.
Policies: "fcfs", "sjf" (non-preemptive shortest-job-first),
"rr" (round-robin, requires quantum).

Returns {job_id: {id, arrival, service, start, finish, wait, turnaround}}
plus an "avg" dict. Times are floats; comparisons use a small epsilon.
"""

import itertools

EPS = 1e-9
INF = float("inf")


def _pick(ready, policy):
    if policy == "sjf":
        job = min(ready, key=lambda j: (j["remaining"], j["arrival"], j["id"]))
        ready.remove(job)
        return job
    # fcfs / rr: FIFO
    return ready.pop(0)


def simulate(jobs, policy="fcfs", quantum=None):
    if policy not in ("fcfs", "sjf", "rr"):
        raise ValueError(f"unknown policy {policy!r}")
    if policy == "rr" and (quantum is None or quantum <= 0):
        raise ValueError("round-robin requires quantum > 0")

    jobs = [
        dict(j, remaining=float(j["service"]), start=None, finish=None)
        for j in jobs
    ]
    arrivals = sorted(jobs, key=lambda j: (j["arrival"], j["id"]))
    n = len(jobs)
    ready = []
    running = None
    quantum_left = 0.0
    ai = 0
    t = 0.0
    results = {}

    while len(results) < n:
        # admit arrivals at current time
        while ai < n and arrivals[ai]["arrival"] <= t + EPS:
            ready.append(arrivals[ai])
            ai += 1

        if running is None:
            if not ready:
                # jump forward to next arrival
                t = arrivals[ai]["arrival"]
                continue
            running = _pick(ready, policy)
            if running["start"] is None:
                running["start"] = t
            quantum_left = quantum if policy == "rr" else INF

        # next decision point: job end / quantum expiry vs next arrival
        next_arr = arrivals[ai]["arrival"] if ai < n else INF
        run_until = t + min(quantum_left, running["remaining"])
        nxt = min(run_until, next_arr)

        running["remaining"] -= nxt - t
        if policy == "rr":
            quantum_left -= nxt - t
        t = nxt

        # admit arrivals that happened at t (after advancing running time)
        while ai < n and arrivals[ai]["arrival"] <= t + EPS:
            ready.append(arrivals[ai])
            ai += 1

        hit_end = nxt >= run_until - EPS
        if not hit_end:
            continue  # only arrivals happened; job keeps running

        if policy == "rr" and running["remaining"] > EPS and quantum_left <= EPS:
            # quantum expired: requeue at back of ready list
            ready.append(running)
            running = None
            quantum_left = 0.0
        elif policy != "rr" or running["remaining"] <= EPS:
            running["finish"] = t
            running["wait"] = running["start"] - running["arrival"]
            running["turnaround"] = running["finish"] - running["arrival"]
            results[running["id"]] = running
            running = None
            quantum_left = 0.0

    return {
        "jobs": results,
        "avg": {
            "wait": sum(j["wait"] for j in results.values()) / n if n else 0.0,
            "turnaround": sum(j["turnaround"] for j in results.values()) / n if n else 0.0,
            "makespan": max(j["finish"] for j in results.values()) if n else 0.0,
        },
    }
