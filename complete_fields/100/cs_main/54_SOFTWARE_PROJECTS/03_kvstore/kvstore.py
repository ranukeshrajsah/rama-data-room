"""kvstore — a tiny key-value store with optional JSON-file persistence.

API: set/get/delete/keys/items. Persistence is a whole-file JSON snapshot
written atomically (tmp + os.replace) after each mutation — fine for small
stores, not a WAL. Values must be JSON-serializable when a path is given.
"""

import json
import os


class KVStore:
    def __init__(self, path=None):
        self._data = {}
        self.path = path
        self._load()

    # --- mutations -----------------------------------------------------
    def set(self, key, value):
        self._data[key] = value
        self._flush()

    def delete(self, key):
        existed = key in self._data
        self._data.pop(key, None)
        if existed:
            self._flush()
        return existed

    def clear(self):
        self._data.clear()
        self._flush()

    # --- reads ---------------------------------------------------------
    def get(self, key, default=None):
        return self._data.get(key, default)

    def __contains__(self, key):
        return key in self._data

    def __len__(self):
        return len(self._data)

    def keys(self):
        return sorted(self._data)

    def items(self):
        return dict(self._data)

    # --- persistence ---------------------------------------------------
    def _flush(self):
        if not self.path:
            return
        tmp = self.path + ".tmp"
        with open(tmp, "w", encoding="utf-8") as fh:
            json.dump(self._data, fh, sort_keys=True)
        os.replace(tmp, self.path)

    def _load(self):
        if self.path and os.path.exists(self.path):
            with open(self.path, encoding="utf-8") as fh:
                self._data = json.load(fh)

    def reload(self):
        self._data = {}
        self._load()
        return self
