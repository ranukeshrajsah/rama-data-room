#!/usr/bin/env python3
"""Recompute physics_master_rama asset data. Run from complete_fields/:
    python3 physics_master_rama/generated/code/recompute.py
"""
import sys, json, math
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "scripts"))
import build_real_assets as b
for dnum, spec in b.SPECS.items():
    for key, fname, kws, formula in spec:
        kw = b.COMPUTATIONS[key]()
        print(f"D{dnum:02d} {fname}: {kw['title'][:70]}")
print("done")
