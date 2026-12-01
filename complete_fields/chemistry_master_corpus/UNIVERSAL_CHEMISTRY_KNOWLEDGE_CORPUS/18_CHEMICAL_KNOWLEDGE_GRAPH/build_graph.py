#!/usr/bin/env python3
"""Chemical Knowledge Graph — TSV validator / fragment merge-checker.

Usage:
    python3 build_graph.py                      # validate nodes.tsv + edges.tsv
    python3 build_graph.py frag_nodes.tsv frag_edges.tsv [...]
        # validate seed files plus additional subagent-contributed fragments;
        # fragment edge endpoints may reference seed nodes OR other fragment
        # nodes. On success the coordinator concatenates fragments into the
        # master TSVs (deduplicating identical rows).

Checks (per GRAPH_README.md):
  * unique node ids across all node tables
  * known node types (DOMAIN/THEME, ELM, ISO, MOL, CMP, STR, FG, BOND, RXN,
    MECH, CAT, SOLV, PROP, SPEC, EQN, FORM, INST, METHOD, THEORY, PROC,
    SAFE, PAPER, DATA)
  * every edge endpoint resolves to a node (seed or fragment)
  * rel_type drawn from the documented vocabulary (unknown types warn only,
    so agents may propose new relations)
  * evidence_status in {established, unverified}
  * domain_ref matches D001-D100 or '-'
"""

import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

NODE_TYPES = {
    "DOMAIN", "THEME",  # THEME accepted as alias for DOMAIN
    "ELM", "ISO", "MOL", "CMP", "STR", "FG", "BOND",
    "RXN", "MECH", "CAT", "SOLV", "PROP", "SPEC",
    "EQN", "FORM", "INST", "METHOD", "THEORY", "PROC",
    "SAFE", "PAPER", "DATA",
    # Corpus-extension types registered in 00_MASTER_CONTROL/CONVENTIONS.md
    "DISC", "ENZ", "PATH",
}

REL_TYPES = {
    "CONTAINS", "COMPOSED_OF", "REACTS_WITH", "CONSUMES", "PRODUCES",
    "CATALYZED_BY", "GOVERNED_BY", "MECHANISM_OF", "IMPLEMENTS",
    "USES_METHOD", "MEASURED_BY", "HAS_PROPERTY", "DESCRIBED_IN",
    "APPLIES_TO", "SUBCLASS_OF", "INSTANCE_OF", "RELATED_TO",
    "EVIDENCE_FOR", "VERIFIED_BY", "CHARACTERIZES",
}

EVIDENCE = {"established", "unverified"}
DOMAIN_RE = re.compile(r"^D\d{3}$")
NODE_ID_RE = re.compile(
    r"^(D\d{3}|(ELM|ISO|MOL|CMP|STR|FG|BOND|RXN|MECH|CAT|SOLV|PROP|SPEC|"
    r"EQN|FORM|INST|METHOD|THEORY|PROC|SAFE|PAPER|DATA|DISC|ENZ|PATH)-[A-Z]?\d{3,6})$"
)

NODE_COLS = ["id", "type", "label", "domain_ref", "file_ref", "status"]
EDGE_COLS = ["src_id", "rel_type", "dst_id", "evidence_status", "domain_ref"]


def read_tsv(path):
    with open(path, newline="", encoding="utf-8") as fh:
        rows = list(csv.reader(fh, delimiter="\t"))
    if not rows:
        return [], []
    header, data = rows[0], rows[1:]
    return header, [r for r in data if any(c.strip() for c in r)]


def check_header(path, header, expected):
    if header != expected:
        return [f"{path.name}: bad header {header!r}, expected {expected!r}"]
    return []


def validate_node_row(path, i, row, errors):
    if len(row) != len(NODE_COLS):
        errors.append(f"{path.name}:{i}: expected {len(NODE_COLS)} cols, got {len(row)}")
        return None
    nid, ntype, label, dref, fref, status = (c.strip() for c in row)
    if not NODE_ID_RE.match(nid):
        errors.append(f"{path.name}:{i}: malformed node id {nid!r}")
    if ntype == "THEME":
        ntype = "DOMAIN"  # canonicalise alias
    if ntype not in NODE_TYPES:
        errors.append(f"{path.name}:{i}: unknown node type {ntype!r} for {nid}")
    if dref != "-" and not DOMAIN_RE.match(dref):
        errors.append(f"{path.name}:{i}: bad domain_ref {dref!r} for {nid}")
    if not label:
        errors.append(f"{path.name}:{i}: empty label for {nid}")
    return {"id": nid, "type": ntype, "row": i}


def validate_edge_row(path, i, row, known_ids, warnings, errors):
    if len(row) != len(EDGE_COLS):
        errors.append(f"{path.name}:{i}: expected {len(EDGE_COLS)} cols, got {len(row)}")
        return
    src, rel, dst, ev, dref = (c.strip() for c in row)
    for end, tag in ((src, "src_id"), (dst, "dst_id")):
        if end not in known_ids:
            errors.append(f"{path.name}:{i}: dangling {tag} {end!r} (no such node)")
    if rel not in REL_TYPES:
        warnings.append(f"{path.name}:{i}: unknown rel_type {rel!r} ({src} -> {dst})")
    if ev not in EVIDENCE:
        errors.append(f"{path.name}:{i}: bad evidence_status {ev!r}")
    if dref != "-" and not DOMAIN_RE.match(dref):
        errors.append(f"{path.name}:{i}: bad domain_ref {dref!r}")


def main(argv):
    fragments = argv[1:]
    node_files = [HERE / "nodes.tsv"] + [
        Path(f) for f in fragments if "nodes" in Path(f).name.lower()
    ]
    edge_files = [HERE / "edges.tsv"] + [
        Path(f) for f in fragments if "edges" in Path(f).name.lower()
    ]
    # Fragments may be named arbitrarily; treat unknown names as node files
    # if their header matches NODE_COLS, else edge files.
    for f in fragments:
        p = Path(f)
        if p in node_files or p in edge_files:
            continue
        try:
            header, _ = read_tsv(p)
        except OSError:
            continue
        (node_files if header == NODE_COLS else edge_files).append(p)

    errors, warnings = [], []
    known_ids = {}

    for nf in node_files:
        header, rows = read_tsv(nf)
        errors += check_header(nf, header, NODE_COLS)
        for i, row in enumerate(rows, start=2):
            rec = validate_node_row(nf, i, row, errors)
            if rec is None:
                continue
            if rec["id"] in known_ids:
                errors.append(
                    f"{nf.name}:{i}: duplicate node id {rec['id']} "
                    f"(also in {known_ids[rec['id']]})"
                )
            else:
                known_ids[rec["id"]] = f"{nf.name}:{rec['row']}"

    for ef in edge_files:
        header, rows = read_tsv(ef)
        errors += check_header(ef, header, EDGE_COLS)
        for i, row in enumerate(rows, start=2):
            validate_edge_row(ef, i, row, known_ids, warnings, errors)

    n_nodes = len(known_ids)
    n_edges = sum(
        1 for ef in edge_files for r in read_tsv(ef)[1] if any(c.strip() for c in r)
    )

    for w in warnings:
        print(f"WARN  {w}")
    for e in errors:
        print(f"ERROR {e}")
    print(
        f"{n_nodes} nodes, {n_edges} edges checked "
        f"({len(node_files)} node file(s), {len(edge_files)} edge file(s))"
    )
    if errors:
        print(f"FAILED: {len(errors)} error(s), {len(warnings)} warning(s)")
        return 1
    print(f"OK ({len(warnings)} warning(s))")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
