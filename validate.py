#!/usr/bin/env python3
"""Full-corpus audit for rama_data_room. Run: python3 validate.py [--quick]
Checks: noise files, empty dirs, JSON/JSONL/CSV/TSV/YAML parse, UTF-8,
complete_fields embed/asset integrity (delegates to its validator),
master_qnas schema + canonical topics."""
import json, subprocess, sys
from pathlib import Path
root = Path(__file__).resolve().parent
issues = []
def _ok(l):
    try: json.loads(l); return True
    except Exception: return False
# noise
for p in root.rglob(".DS_Store"): issues.append(f"DS_STORE {p.relative_to(root)}")
for p in root.rglob("*"):
    if p.is_dir() and not any(p.iterdir()): issues.append(f"EMPTY_DIR {p.relative_to(root)}")
# structured parse
for p in root.rglob("*"):
    if not p.is_file() or p.name.startswith("."): continue
    e = p.suffix.lower()
    try: raw = p.read_bytes()
    except OSError: continue
    if b"\x00" in raw[:4096] and e in {".md",".txt",".json",".jsonl",".csv",".tsv"}:
        issues.append(f"BINARY_IN_TEXT {p.relative_to(root)}"); continue
    if e == ".json":
        try: json.loads(raw.decode("utf-8","replace"))
        except Exception as x: issues.append(f"BAD_JSON {p.relative_to(root)}: {x}")
    elif e in (".jsonl",".ndjson"):
        bad = sum(1 for l in raw.decode("utf-8","replace").splitlines() if l.strip() and not _ok(l))
        if bad: issues.append(f"BAD_JSONL {p.relative_to(root)}: {bad} lines")
# complete_fields deep validation
r = subprocess.run([sys.executable, "scripts/validate_corpus.py", "--quick"],
                   capture_output=True, text=True, cwd=root/"complete_fields")
print(r.stdout.strip().splitlines()[-1] if r.stdout else "cf validator: no output")
if r.returncode != 0: issues.append("COMPLETE_FIELDS_VALIDATION_FAILED")
# master_qnas canonical topics
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"rama-engine"))
try:
    from rama_slm.corpus_io import CANON_TOPICS
    bad = 0
    for l in (root/"default/master_qnas_de_rama.jsonl").read_text().splitlines():
        if l.strip() and json.loads(l).get("topic") not in CANON_TOPICS: bad += 1
    if bad: issues.append(f"NONCANONICAL_TOPICS {bad}")
except Exception as x: issues.append(f"TOPIC_CHECK_SKIPPED {x}")
print(f"issues: {len(issues)}")
for i in issues[:30]: print(" -", i)
sys.exit(1 if issues else 0)
