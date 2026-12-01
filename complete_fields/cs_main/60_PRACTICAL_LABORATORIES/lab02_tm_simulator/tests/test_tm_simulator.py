import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from tm_simulator import simulate, TM_AA, TM_INCREMENT, BLANK


def test_tm_aa_accept():
    r = simulate(TM_AA, "aa")
    assert r["result"] == "accept"


def test_tm_aa_reject():
    assert simulate(TM_AA, "ab")["result"] == "reject"
    assert simulate(TM_AA, "a")["result"] == "reject"
    assert simulate(TM_AA, "aaa")["result"] == "reject"


def test_tm_increment():
    r = simulate(TM_INCREMENT, "1110")
    assert r["result"] == "accept"
    assert r["tape"] == "XXX1"


def test_tm_trace_and_steps():
    r = simulate(TM_AA, "aa", trace=True)
    assert r["result"] == "accept"
    assert r["steps"] >= 0


def test_tm_loop_limit():
    # TM that never accepts/rejects: transition to itself
    tm = {
        "start": "q0", "accept": "qA", "reject": "qR",
        "transitions": {"q0": {BLANK: (BLANK, "S", "q0")}},
    }
    r = simulate(tm, "", max_steps=50)
    assert r["result"] == "loop"
    assert r["steps"] == 50


def test_tm_no_transition_rejects():
    tm = {
        "start": "q0", "accept": "qA", "reject": "qR",
        "transitions": {"q0": {BLANK: (BLANK, "S", "q1")}, "q1": {}},
    }
    r = simulate(tm, "")
    assert r["result"] == "reject"
    assert r.get("reason") == "no transition"
