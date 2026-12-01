import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from toydb import Database, ToyDBError


class TestSchema(unittest.TestCase):
    def setUp(self):
        self.db = Database()
        self.db.create("users", ["id", "name", "age"])
        self.db.create("pets", ["owner_id", "pet"])

    def test_insert_and_select_all(self):
        self.db.insert("users", {"id": 1, "name": "ada", "age": 36})
        self.db.insert("users", {"id": 2, "name": "bob", "age": 41})
        rows = self.db.select("users")
        self.assertEqual(len(rows), 2)
        self.assertEqual(rows[0]["name"], "ada")

    def test_where_equality(self):
        self.db.insert("users", {"id": 1, "name": "ada", "age": 36})
        self.db.insert("users", {"id": 2, "name": "bob", "age": 41})
        rows = self.db.select("users", where=[("age", ">", 38)])
        self.assertEqual([r["name"] for r in rows], ["bob"])

    def test_where_multi_condition(self):
        self.db.insert("users", {"id": 1, "name": "ada", "age": 36})
        self.db.insert("users", {"id": 2, "name": "bob", "age": 41})
        rows = self.db.select(
            "users", where=[("age", ">=", 36), ("name", "!=", "bob")]
        )
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["id"], 1)

    def test_projection(self):
        self.db.insert("users", {"id": 1, "name": "ada", "age": 36})
        rows = self.db.select("users", columns=["name"])
        self.assertEqual(rows, [{"name": "ada"}])

    def test_column_mismatch(self):
        with self.assertRaises(ToyDBError):
            self.db.insert("users", {"id": 1, "name": "ada"})
        with self.assertRaises(ToyDBError):
            self.db.insert("users", {"id": 1, "name": "a", "age": 1, "x": 2})

    def test_bad_table_and_column(self):
        with self.assertRaises(ToyDBError):
            self.db.select("nope")
        self.db.insert("users", {"id": 1, "name": "ada", "age": 36})
        with self.assertRaises(ToyDBError):
            self.db.select("users", where=[("zzz", "=", 1)])
        with self.assertRaises(ToyDBError):
            self.db.select("users", columns=["zzz"])
        with self.assertRaises(ToyDBError):
            self.db.select("users", where=[("age", "~", 1)])

    def test_type_mismatch_no_match(self):
        self.db.insert("users", {"id": 1, "name": "ada", "age": 36})
        rows = self.db.select("users", where=[("age", ">", "old")])
        self.assertEqual(rows, [])

    def test_create_duplicate(self):
        with self.assertRaises(ToyDBError):
            self.db.create("users", ["x"])

    def test_drop(self):
        self.assertTrue(self.db.drop("pets"))
        self.assertFalse(self.db.drop("pets"))
        with self.assertRaises(ToyDBError):
            self.db.select("pets")


if __name__ == "__main__":
    unittest.main()
