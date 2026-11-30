#!/usr/bin/env python3
"""Recompute all generated asset data for astronomy_astrophysics_main.

Run from complete_fields/:
    python3 astronomy_astrophysics_main/generated/code/recompute.py

Requires: numpy. Writes series JSON to astronomy_astrophysics_main/generated/series/.
"""
import json, math, sys
from pathlib import Path

CF = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(CF / "scripts"))
import build_domain_assets as g

DOM = "astronomy_astrophysics_main"
OUT = Path(__file__).resolve().parents[1] / "series"
OUT.mkdir(parents=True, exist_ok=True)

for key, fname, kws in g.SPECS[DOM]:
    kw = g.COMPUTATIONS[key]()
    series = []
    for label, xs, ys in kw["series"]:
        series.append({"series": label, "points": [[float(x), float(y)] for x, y in zip(xs, ys)]})
    rec = {
        "record_id": f"PHYS-{DOM[:12].upper().replace('_','-')}-{Path(fname).stem.upper()}",
        "record_type": "chart.series", "series_name": kw["title"],
        "x_label": kw["xlabel"], "y_label": kw["ylabel"], "series": series,
        "source_formula_or_dataset": kw.get("notes", ""),
    }
    (OUT / (Path(fname).stem + ".json")).write_text(json.dumps(rec, indent=1))
    print(f"wrote {Path(fname).stem}.json  ({kw['title'][:60]})")

print("done:", len(g.SPECS[DOM]), "series")
