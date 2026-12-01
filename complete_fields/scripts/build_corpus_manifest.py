#!/usr/bin/env python3
"""Build complete_fields/manifest.json + index.tsv.

Scans all domains: file counts by extension, markdown embeds, asset files,
images.jsonl records, generated extras. Deterministic (no timestamps).

Run from complete_fields/:  python3 scripts/build_corpus_manifest.py
"""
from __future__ import annotations
import json, re
from collections import Counter
from pathlib import Path

CF = Path(__file__).resolve().parent.parent
EXCLUDE_PARTS = {".git", "__pycache__", ".pytest_cache", "node_modules", ".hidden"}


def discover_domains() -> list[str]:
    """All corpus domain dirs: real content dirs only (skip tooling + numbered stubs)."""
    return sorted(
        p.name for p in CF.iterdir()
        if p.is_dir() and p.name != "scripts"
        and not p.name.startswith(".") and not p.name.isdigit()
    )


def iter_files(root: Path):
    for p in root.rglob("*"):
        if p.is_file() and not any(part in EXCLUDE_PARTS for part in p.parts):
            yield p


def domain_stats(dom: str):
    d = CF / dom
    files = list(iter_files(d))
    exts = Counter(p.suffix.lower() or "(none)" for p in files)
    md = [p for p in files if p.suffix == ".md"]
    embeds = asset_pngs = asset_svgs = meta_records = 0
    linked = set()
    for p in md:
        try:
            t = p.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        embeds += t.count("<!-- asset:")
    for p in files:
        if p.suffix == ".png" and "assets" in p.parts:
            asset_pngs += 1
        if p.suffix == ".svg" and "assets" in p.parts:
            asset_svgs += 1
        if p.name == "images.jsonl":
            for l in p.read_text(errors="replace").splitlines():
                if l.strip():
                    meta_records += 1
                    try:
                        linked.update(json.loads(l).get("linked_md_files", []))
                    except json.JSONDecodeError:
                        pass
    series = len(list(d.glob("generated/series/*.json")))
    return {
        "domain": dom,
        "files_total": len(files),
        "markdown_files": len(md),
        "extensions": dict(exts.most_common()),
        "markdown_files_with_assets": len(linked),
        "asset_embeds": embeds,
        "asset_pngs": asset_pngs,
        "asset_svgs": asset_svgs,
        "asset_metadata_records": meta_records,
        "chart_series_files": series,
        "has_generated_extras": (d / "generated").is_dir(),
    }


def main():
    stats = [domain_stats(d) for d in discover_domains() if (CF / d).is_dir()]
    manifest = {
        "record_id": "PHYS-CF-MANIFEST-001",
        "record_type": "corpus.manifest",
        "corpus": "complete_fields",
        "domains": stats,
        "totals": {
            "domains": len(stats),
            "files": sum(s["files_total"] for s in stats),
            "markdown": sum(s["markdown_files"] for s in stats),
            "asset_pngs": sum(s["asset_pngs"] for s in stats),
            "asset_svgs": sum(s["asset_svgs"] for s in stats),
            "asset_embeds": sum(s["asset_embeds"] for s in stats),
            "chart_series": sum(s["chart_series_files"] for s in stats),
        },
        "ingest_exclude": "INGEST_EXCLUDE.txt",
        "generators": [
            "scripts/build_domain_assets.py",
            "scripts/build_domain_extras.py",
            "scripts/build_corpus_manifest.py",
            "complete_fields/../rich/physics/scripts/build_corpus_assets.py",
        ],
        "conventions": {
            "asset_location": "<dir-containing-md>/assets/ (extractor source boundary)",
            "embed_syntax": "![caption](assets/file.png) <!-- asset:KEY -->",
            "metadata": "assets/images.jsonl per directory",
            "extras": "<domain>/generated/{series,diagrams,code,targets}",
        },
    }
    (CF / "manifest.json").write_text(json.dumps(manifest, indent=1), encoding="utf-8")
    with open(CF / "index.tsv", "w") as f:
        f.write("domain\tfiles\tmarkdown\tpngs\tsvgs\tembeds\tseries\tmetadata_records\n")
        for s in stats:
            f.write(f"{s['domain']}\t{s['files_total']}\t{s['markdown_files']}\t"
                    f"{s['asset_pngs']}\t{s['asset_svgs']}\t{s['asset_embeds']}\t"
                    f"{s['chart_series_files']}\t{s['asset_metadata_records']}\n")
    print(f"manifest.json + index.tsv written: {len(stats)} domains, "
          f"{manifest['totals']['files']} files")


if __name__ == "__main__":
    main()
