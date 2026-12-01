#!/usr/bin/env python3
"""Merge seed + fragment TSVs into master nodes.tsv / edges.tsv.

Rules (per corpus conventions):
  * Archive/fragment node IDs are canonical. Seed rows whose id collides
    with a fragment id are dropped (seed semantics differ).
  * Seed edges touching a dropped node id are dropped.
  * Identical rows are deduplicated; first occurrence wins.

Run from the graph directory:
    python3 merge_fragments.py
Then validate:
    python3 build_graph.py
"""
import glob
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
NODE_COLS = ["id", "type", "label", "domain_ref", "file_ref", "status"]
EDGE_COLS = ["src_id", "rel_type", "dst_id", "evidence_status", "domain_ref"]


def read(path):
    lines = [l.rstrip("\n") for l in open(path, encoding="utf-8") if l.strip()]
    return lines[0].split("\t"), [l.split("\t") for l in lines[1:]]


def main():
    frag_node_files = sorted(glob.glob(str(HERE / "nodes_frag_*.tsv")))
    frag_edge_files = sorted(glob.glob(str(HERE / "edges_frag_*.tsv")))

    frag_ids = set()
    frag_nodes = []  # (row, source)
    for f in frag_node_files:
        hdr, rows = read(f)
        assert hdr == NODE_COLS, f"{f}: bad header {hdr}"
        for r in rows:
            frag_ids.add(r[0])
            frag_nodes.append(r)

    # --- nodes ---
    hdr, seed_rows = read(HERE / "nodes.tsv")
    assert hdr == NODE_COLS
    kept_seed, dropped = [], []
    for r in seed_rows:
        (dropped if r[0] in frag_ids else kept_seed).append(r)
    seen, merged_nodes = set(), []
    for r in kept_seed + frag_nodes:
        key = "\t".join(r)
        if key not in seen:
            seen.add(key)
            merged_nodes.append(r)

    # --- edges ---
    hdr_e, seed_edges = read(HERE / "edges.tsv")
    assert hdr_e == EDGE_COLS
    frag_edges = []
    for f in frag_edge_files:
        h, rows = read(f)
        assert h == EDGE_COLS, f"{f}: bad header {h}"
        frag_edges.extend(rows)

    dead = {r[0] for r in dropped}
    kept_seed_edges = [r for r in seed_edges if r[0] not in dead and r[2] not in dead]
    seen_e, merged_edges = set(), []
    for r in kept_seed_edges + frag_edges:
        key = "\t".join(r)
        if key not in seen_e:
            seen_e.add(key)
            merged_edges.append(r)

    def write(path, cols, rows):
        with open(path, "w", encoding="utf-8") as fh:
            fh.write("\t".join(cols) + "\n")
            for r in rows:
                fh.write("\t".join(r) + "\n")

    write(HERE / "nodes.tsv", NODE_COLS, merged_nodes)
    write(HERE / "edges.tsv", EDGE_COLS, merged_edges)

    print(f"seed nodes dropped (id collision): {len(dropped)}")
    print(f"merged nodes: {len(merged_nodes)}  (seed kept {len(kept_seed)}, frag {len(frag_nodes)})")
    print(f"seed edges dropped (dead endpoint): {len(seed_edges) - len(kept_seed_edges)}")
    print(f"merged edges: {len(merged_edges)}")


if __name__ == "__main__":
    main()
