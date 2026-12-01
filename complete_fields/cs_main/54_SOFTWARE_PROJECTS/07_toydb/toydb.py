"""toydb — a minimal in-memory relational database engine.

Tables have named columns; rows are dicts. Supports:
  - CREATE TABLE name(col1, col2, ...)
  - INSERT INTO name VALUES ... (via insert())
  - SELECT with WHERE conditions: list of (column, op, value)
    ops: =, !=, <, <=, >, >=
  - Simple projections via select(columns=[...])

No SQL parser, joins, transactions, or persistence — see README roadmap.
"""

OPS = {
    "=": lambda a, b: a == b,
    "!=": lambda a, b: a != b,
    "<": lambda a, b: a < b,
    "<=": lambda a, b: a <= b,
    ">": lambda a, b: a > b,
    ">=": lambda a, b: a >= b,
}


class ToyDBError(Exception):
    pass


def _match(row, conditions):
    for col, op, val in conditions:
        if col not in row:
            raise ToyDBError(f"unknown column {col!r}")
        if op not in OPS:
            raise ToyDBError(f"unknown operator {op!r}")
        try:
            if not OPS[op](row[col], val):
                return False
        except TypeError:
            return False  # incomparable types simply don't match
    return True


class Table:
    def __init__(self, name, columns):
        self.name = name
        self.columns = list(columns)
        self.rows = []

    def insert(self, row):
        missing = [c for c in self.columns if c not in row]
        extra = [c for c in row if c not in self.columns]
        if missing or extra:
            raise ToyDBError(
                f"row columns mismatch: missing={missing} extra={extra}"
            )
        self.rows.append({c: row[c] for c in self.columns})

    def select(self, where=None, columns=None):
        where = where or []
        cols = columns or self.columns
        bad = [c for c in cols if c not in self.columns]
        if bad:
            raise ToyDBError(f"unknown columns in projection: {bad}")
        return [
            {c: row[c] for c in cols}
            for row in self.rows
            if _match(row, where)
        ]

    def __len__(self):
        return len(self.rows)


class Database:
    def __init__(self):
        self.tables = {}

    def create(self, name, columns):
        if name in self.tables:
            raise ToyDBError(f"table {name!r} already exists")
        if not columns:
            raise ToyDBError("table needs at least one column")
        self.tables[name] = Table(name, columns)
        return self.tables[name]

    def insert(self, name, row):
        if name not in self.tables:
            raise ToyDBError(f"no such table {name!r}")
        self.tables[name].insert(row)

    def select(self, name, where=None, columns=None):
        if name not in self.tables:
            raise ToyDBError(f"no such table {name!r}")
        return self.tables[name].select(where, columns)

    def drop(self, name):
        return self.tables.pop(name, None) is not None
