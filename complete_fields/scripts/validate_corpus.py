#!/usr/bin/env python3
"""Validate the complete_fields corpus.

Checks:
  1. every ![]() embed in md resolves inside its source boundary
  2. every images.jsonl asset_path exists; linked_md_files resolve
  3. record_id uniqueness report (per-asset IDs may repeat across copies —
     reported as info, hard-dup different-asset IDs are errors)
  4. PNG integrity (PIL), SVG XML parse
  5. generated series/targets JSON parse
  6. embed cap <= 2 per file

Run from complete_fields/:  python3 scripts/validate_corpus.py [--quick]
"""
from __future__ import annotations
import json, re, sys
from pathlib import Path
import xml.etree.ElementTree as ET

CF = Path(__file__).resolve().parent.parent
QUICK = "--quick" in sys.argv
DOMAINS = [p for p in CF.iterdir() if p.is_dir() and not p.name.startswith((".", "scripts"))]

errors, warnings, stats = [], [], {"embeds": 0, "files_checked": 0}

# --- pass 1: markdown embeds ---
for md in CF.rglob("*.md"):
    if any(part in {".git", "__pycache__", ".pytest_cache"} for part in md.parts):
        continue
    stats["files_checked"] += 1
    try:
        text = md.read_text(encoding="utf-8", errors="replace")
    except OSError:
        continue
    n_embeds = text.count("<!-- asset:")
    if n_embeds > 2:
        warnings.append(f"{md.relative_to(CF)}: {n_embeds} asset embeds (>2 cap)")
    base = md.parent.resolve()
    for m in re.finditer(r"!\[[^\]]*\]\(([^)\s]+)\)\s*<!-- asset:", text):
        ref = m.group(1).split("#")[0]
        if ref.startswith(("http", "data:")):
            continue
        stats["embeds"] += 1
        t = (base / ref).resolve()
        if not t.is_file():
            errors.append(f"BROKEN embed {md.relative_to(CF)} -> {ref}")
        elif base not in t.parents:
            errors.append(f"EMBED ESCAPES BOUNDARY {md.relative_to(CF)} -> {ref}")

# --- pass 2: images.jsonl ---
id_to_assets = {}
for ij in CF.rglob("assets/images.jsonl"):
    adir = ij.parent.parent  # <dir>/assets/images.jsonl -> <dir>
    for ln, line in enumerate(ij.read_text(errors="replace").splitlines(), 1):
        if not line.strip():
            continue
        try:
            r = json.loads(line)
        except json.JSONDecodeError as e:
            errors.append(f"{ij.relative_to(CF)}:{ln} bad JSON: {e}")
            continue
        rid = r.get("record_id", "?")
        ap = r.get("asset_path", "")
        # asset_path is relative to the md-containing dir (adir), not assets/
        target = adir / ap
        if not target.is_file():
            # also try relative to the assets dir itself
            if not (ij.parent / ap).is_file():
                errors.append(f"{ij.relative_to(CF)}:{ln} missing asset {ap}")
        for lm in r.get("linked_md_files", []):
            # linked_md_files base varies: domain root (9 domains) or
            # treatise dir (physics_master_rama). Accept any ancestor base.
            ok = any((a / lm).exists() for a in ij.parents if a != CF and CF in a.parents)
            if not ok:
                errors.append(f"{ij.relative_to(CF)}:{ln} dead linked_md {lm}")
        try:
            import hashlib
            ch = hashlib.sha256(target.read_bytes()).hexdigest()[:16]
        except OSError:
            ch = str(target.resolve())
        id_to_assets.setdefault(rid, set()).add(ch)

# --- pass 3: record_id collision check (same id -> different assets = error) ---
collisions = {k: v for k, v in id_to_assets.items() if len(v) > 1}
for rid, paths in collisions.items():
    errors.append(f"record_id {rid} maps to {len(paths)} DIFFERENT assets")

# --- pass 4: asset integrity ---
pngs = list(CF.rglob("assets/*.png"))
svgs = list(CF.rglob("assets/*.svg")) + list(CF.rglob("generated/diagrams/*.svg"))
if QUICK:
    pngs = pngs[:50]
from PIL import Image
bad_png = 0
for p in pngs:
    try:
        Image.open(p).verify()
    except Exception as e:
        bad_png += 1
        errors.append(f"PNG corrupt {p.relative_to(CF)}: {e}")
bad_svg = 0
for p in svgs:
    try:
        ET.parse(p)
    except Exception as e:
        bad_svg += 1
        errors.append(f"SVG malformed {p.relative_to(CF)}: {e}")

# --- pass 5: generated JSON ---
for p in CF.rglob("generated/**/*.json"):
    try:
        json.loads(p.read_text())
    except Exception as e:
        errors.append(f"JSON fail {p.relative_to(CF)}: {e}")

print(f"checked {stats['files_checked']} md files, {stats['embeds']} embeds, "
      f"{len(pngs)} pngs, {len(svgs)} svgs, {len(id_to_assets)} record_ids")
if errors:
    print(f"\nERRORS ({len(errors)}):")
    for e in errors[:30]:
        print(" -", e)
    if len(errors) > 30:
        print(f" ... and {len(errors)-30} more")
else:
    print("ALL CHECKS PASSED")
if warnings:
    print(f"\nWARNINGS ({len(warnings)}):")
    for w in warnings[:15]:
        print(" -", w)
sys.exit(1 if errors else 0)
