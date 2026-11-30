"""Lab 2: Turing machine simulator.

A TM is (states, alphabet, tape alphabet incl. blank, transitions, start,
accept, reject). Config: dict state-> { (symbol): (write, move, next_state) }.
Moves: 'L'/'R'/'S' (stay). Run with step limit; returns 'accept'/'reject'/
'loop' plus trace.
"""

BLANK = "_"


def simulate(tm, input_string, max_steps=10000, trace=False):
    tape = list(input_string) + [BLANK]
    head = 0
    state = tm["start"]
    steps = 0
    log = []
    while steps < max_steps:
        sym = tape[head] if head < len(tape) else BLANK
        if state == tm["accept"]:
            return {"result": "accept", "steps": steps, "tape": "".join(tape).rstrip(BLANK)}
        if state == tm["reject"]:
            return {"result": "reject", "steps": steps}
        trans = tm["transitions"].get(state, {}).get(sym)
        if trans is None:
            return {"result": "reject", "steps": steps, "reason": "no transition"}
        write, move, nxt = trans
        tape[head] = write
        if move == "L":
            head = max(0, head - 1)
        elif move == "R":
            head += 1
            if head == len(tape):
                tape.append(BLANK)
        state = nxt
        steps += 1
        if trace:
            log.append((state, head, sym))
    return {"result": "loop", "steps": max_steps}


# Example TM: recognizes "aa" (move right twice then accept)
TM_AA = {
    "start": "q0", "accept": "qA", "reject": "qR",
    "transitions": {
        "q0": {"a": ("a", "R", "q1"), BLANK: (BLANK, "S", "qR")},
        "q1": {"a": ("a", "R", "q2"), BLANK: (BLANK, "S", "qR")},
        "q2": {BLANK: (BLANK, "S", "qA")},
    },
}

# Example TM: unary increment — tape "111" -> "112"-like via symbol bump
# Simpler: mark all 1s as X moving right, then write 0.
TM_INCREMENT = {
    "start": "q0", "accept": "qA", "reject": "qR",
    "transitions": {
        "q0": {
            "1": ("X", "R", "q0"),
            "0": ("1", "R", "q1"),
            "2": ("0", "R", "q2"),
            BLANK: ("0", "S", "qA"),
        },
        "q1": {BLANK: (BLANK, "S", "qA"), "2": ("2", "S", "qA")},
        "q2": {BLANK: (BLANK, "S", "qA")},
    },
}


if __name__ == "__main__":
    r1 = simulate(TM_AA, "aa")
    r2 = simulate(TM_AA, "ab")
    r3 = simulate(TM_AA, "a")
    assert r1["result"] == "accept", r1
    assert r2["result"] == "reject", r2
    assert r3["result"] == "reject", r3
    r4 = simulate(TM_INCREMENT, "1110")
    assert r4["result"] == "accept" and r4["tape"] == "XXX1", r4
    print("TM checks passed:", r1["result"], r2["result"], r3["result"], r4["tape"])
