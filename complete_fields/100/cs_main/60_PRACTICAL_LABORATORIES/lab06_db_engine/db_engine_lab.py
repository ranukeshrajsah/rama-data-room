"""Lab 6: build a tiny database engine.

Tables with named columns; insert with validation; SELECT with WHERE
conditions (col, op, value) and projection. In-memory only — see lab README
for persistence/B-tree extensions.
"""

OPS = {
    "=": lambda a, b: a == b, "!=": lambda a, b: a != b,
    "<": lambda a, b: a < b, "<=": lambda a, b: a <= b,
    ">": lambda a, b: a > b, ">=": lambda a, b: a >= b,
}


class DBError(Exception):
    pass


def _match(row, conds):
    for col, op, val in conds:
        if col not in row:
            raise DBError(f"unknown column {col!r}")
        if op not in OPS:
            raise DBError(f"unknown op {op!r}")
        try:
            if not OPS[op](row[col], val):
                return False
        except TypeError:
            return False
    return True


class Table:
    def __init__(self, name, columns):
        self.name, self.columns, self.rows = name, list(columns), []

    def insert(self, row):
        if set(row) != set(self.columns):
            raise DBError("column mismatch")
        self.rows.append(dict(row))

    def select(self, where=None, columns=None):
        cols = columns or self.columns
        if any(c not in self.columns for c in cols):
            raise DBError("bad projection")
        return [{c: r[c] for c in cols} for r in self.rows
                if _match(r, where or [])]


class Database:
    def __init__(self):
        self.tables = {}

    def create(self, name, columns):
        if name in self.tables:
            raise DBError("exists")
        self.tables[name] = Table(name, columns)

    def insert(self, name, row):
        self.tables[name].insert(row)

    def select(self, name, where=None, columns=None):
        return self.tables[name].select(where, columns)


if __name__ == "__main__":
    db = Database()
    db.create("students", ["id", "name", "gpa"])
    db.insert("students", {"id": 1, "name": "ada", "gpa": 3.9})
    db.insert("students", {"id": 2, "name": "bob", "gpa": 2.8})
    db.insert("students", {"id": 3, "name": "cid", "gpa": 3.5})
    rows = db.select("students", where=[("gpa", ">=", 3.5)], columns=["name", "gpa"])
    print(rows)
    assert [r["name"] for r in rows] == ["ada", "cid"]
    print("DB engine lab checks passed.")
