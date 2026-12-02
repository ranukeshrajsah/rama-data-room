#!/usr/bin/env python3
"""Build manifest.json + index.tsv for top-level corpus sections.

Usage: python3 scripts/build_section_manifest.py [section ...]
Default sections: figures main topics (sections that lacked manifests).
Parses YAML frontmatter for record_id/title/document_type when present.
"""
from __future__ import annotations
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
try:
    import yaml
except ImportError:
    yaml = None

SECTIONS = sys.argv[1:] or ["figures", "main", "topics"]


def fm_of(text: str) -> dict:
    if not text.startswith("---"):
        return {}
    m = re.match(r"^---[ \t]*\n(.*?)\n---[ \t]*(?:\n|$)", text, re.S)
    if not m:
        return {}
    if yaml:
        try:
            d = yaml.safe_load(m.group(1))
            return d if isinstance(d, dict) else {}
        except Exception:
            return {}
    return {}


def build(section: str) -> dict:
    d = ROOT / section
    rows = []
    for p in sorted(d.rglob("*")):
        if not p.is_file() or p.name.startswith("."):
            continue
        rel = p.relative_to(d).as_posix()
        rec = {"path": rel, "bytes": p.stat().st_size}
        if p.suffix == ".md":
            try:
                text = p.read_text(encoding="utf-8", errors="replace")
            except OSError:
                text = ""
            fm = fm_of(text)
            rec["record_id"] = fm.get("record_id") or fm.get("id")
            rec["title"] = fm.get("title")
            rec["document_type"] = fm.get("document_type")
            rec["corpus_id"] = fm.get("corpus_id")
            rec["word_count"] = len(text.split())
        rows.append(rec)
    manifest = {
        "record_id": f"RAMA-{section.upper().replace('-', '_')}-MANIFEST-001",
        "record_type": "corpus.manifest",
        "corpus": section,
        "section_root": section,
        "files": len(rows),
        "entries": rows,
    }
    (d / "manifest.json").write_text(json.dumps(manifest, indent=1) + "\n", encoding="utf-8")
    with open(d / "index.tsv", "w", encoding="utf-8") as f:
        f.write("path\trecord_id\ttitle\tdocument_type\tcorpus_id\tbytes\n")
        for r in rows:
            f.write("\t".join(str(r.get(k) or "") for k in
                    ("path", "record_id", "title", "document_type", "corpus_id", "bytes")) + "\n")
    return {"section": section, "files": len(rows)}


if __name__ == "__main__":
    for s in SECTIONS:
        print(build(s))
