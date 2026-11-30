import sys
import os
import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from db_engine_lab import Database, DBError


def make_db():
    db = Database()
    db.create("students", ["id", "name", "gpa"])
    db.insert("students", {"id": 1, "name": "ada", "gpa": 3.9})
    db.insert("students", {"id": 2, "name": "bob", "gpa": 2.8})
    db.insert("students", {"id": 3, "name": "cid", "gpa": 3.5})
    return db


def test_insert_and_select_all():
    db = make_db()
    rows = db.select("students")
    assert len(rows) == 3
    assert rows[0] == {"id": 1, "name": "ada", "gpa": 3.9}


def test_where_and_projection():
    db = make_db()
    rows = db.select(
        "students",
        where=[("gpa", ">=", 3.5)],
        columns=["name", "gpa"],
    )
    assert [r["name"] for r in rows] == ["ada", "cid"]
    assert all(set(r) == {"name", "gpa"} for r in rows)


def test_all_operators():
    db = make_db()
    for op, expected in [
        ("=", 1), ("!=", 2), ("<", 1), ("<=", 2), (">", 1), (">=", 2),
    ]:
        rows = db.select("students", where=[("id", op, 2)])
        assert len(rows) == expected, op


def test_multiple_conditions():
    db = make_db()
    rows = db.select(
        "students", where=[("gpa", ">", 3.0), ("id", "<", 3)]
    )
    assert [r["name"] for r in rows] == ["ada"]


def test_errors():
    db = make_db()
    with pytest.raises(DBError):
        db.create("students", ["x"])          # duplicate table
    with pytest.raises(DBError):
        db.insert("students", {"id": 4})     # column mismatch
    with pytest.raises(DBError):
        db.select("students", where=[("nope", "=", 1)])  # unknown column
    with pytest.raises(DBError):
        db.select("students", where=[("id", "~", 1)])    # unknown op
    with pytest.raises(DBError):
        db.select("students", columns=["nope"])          # bad projection
