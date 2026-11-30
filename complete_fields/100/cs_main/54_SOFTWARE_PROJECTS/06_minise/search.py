"""minise — a toy in-memory full-text search engine.

Inverted index: term -> {doc_id: term_frequency}. Query supports AND / OR
of space-separated terms; results ranked by summed term frequency.
No stemming, phrase queries, or persistence (see roadmap).
"""

import re
from collections import defaultdict

_TOKEN_RE = re.compile(r"[a-z0-9]+")


def tokenize(text):
    return _TOKEN_RE.findall(text.lower())


class SearchEngine:
    def __init__(self):
        self.docs = {}                      # doc_id -> text
        self.index = defaultdict(dict)      # term -> {doc_id: tf}

    # --- indexing ------------------------------------------------------
    def add(self, doc_id, text):
        self.docs[doc_id] = text
        for tok in tokenize(text):
            posting = self.index[tok]
            posting[doc_id] = posting.get(doc_id, 0) + 1

    def add_many(self, docs):
        for doc_id, text in docs.items():
            self.add(doc_id, text)

    def remove(self, doc_id):
        text = self.docs.pop(doc_id, None)
        if text is None:
            return False
        for tok in set(tokenize(text)):
            self.index[tok].pop(doc_id, None)
            if not self.index[tok]:
                del self.index[tok]
        return True

    # --- querying ------------------------------------------------------
    def _term_docs(self, term):
        return set(self.index.get(term, {}))

    def search(self, query, op="AND"):
        terms = tokenize(query)
        if not terms:
            return []
        sets = [self._term_docs(t) for t in terms]
        if op.upper() == "AND":
            ids = set.intersection(*sets)
        elif op.upper() == "OR":
            ids = set.union(*sets)
        else:
            raise ValueError("op must be 'AND' or 'OR'")
        scores = {
            d: sum(self.index[t].get(d, 0) for t in terms) for d in ids
        }
        return sorted(ids, key=lambda d: (-scores[d], d))

    def __len__(self):
        return len(self.docs)

    def vocab_size(self):
        return len(self.index)
