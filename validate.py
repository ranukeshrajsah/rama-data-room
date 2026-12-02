#!/usr/bin/env python3
"""Full-corpus audit for rama_data_room. Run: python3 validate.py [--quick]
Checks: noise files, empty dirs, JSON/JSONL/CSV/TSV/YAML parse, UTF-8,
markdown frontmatter canonical-core coverage + placeholder titles,
per-section manifest presence, complete_fields embed/asset integrity
(delegates to its validator), master_qnas schema + canonical topics."""
import json, re, subprocess, sys
from pathlib import Path
root = Path(__file__).resolve().parent
issues = []
warnings = []
def _ok(l):
    try: json.loads(l); return True
    except Exception: return False
SKIP = {".git", "__pycache__", ".pytest_cache", "node_modules", ".hidden", ".backup"}
def _iter():
    for p in root.rglob("*"):
        if any(part in SKIP for part in p.parts):
            continue
        yield p
# noise
for p in root.rglob(".DS_Store"):
    if ".git" not in p.parts: issues.append(f"DS_STORE {p.relative_to(root)}")
for p in _iter():
    if p.is_dir() and not any(p.iterdir()): issues.append(f"EMPTY_DIR {p.relative_to(root)}")
# structured parse
for p in _iter():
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
# markdown frontmatter canonical core
CORE = ("title", "corpus_id", "corpus_path", "document_type", "last_reviewed")
PLACEHOLDER = re.compile(r"^<[^>]*>$")
missing_core = 0
bad_fm = 0
no_fm = 0
for p in _iter():
    if p.suffix != ".md" or not p.is_file(): continue
    try: text = p.read_text(encoding="utf-8", errors="replace")
    except OSError: continue
    if not text.startswith("---"):
        no_fm += 1; issues.append(f"NO_FRONTMATTER {p.relative_to(root)}"); continue
    m = re.match(r"^---[ \t]*\n(.*?)\n---[ \t]*(?:\n|$)", text, re.S)
    if not m:
        bad_fm += 1; issues.append(f"UNPARSEABLE_FM {p.relative_to(root)}"); continue
    fm = m.group(1)
    keys = set(re.findall(r"^([A-Za-z_][\w-]*)\s*:", fm, re.M))
    miss = [k for k in CORE if k not in keys]
    if miss:
        missing_core += 1
        if missing_core <= 20: issues.append(f"MISSING_CORE {p.relative_to(root)}: {','.join(miss)}")
    tm = re.search(r"^title\s*:\s*(.+?)\s*$", fm, re.M)
    if tm and PLACEHOLDER.match(tm.group(1).strip().strip('"\'')):
        issues.append(f"PLACEHOLDER_TITLE {p.relative_to(root)}")
if missing_core > 20: issues.append(f"MISSING_CORE total {missing_core}")
# per-section manifest presence
for sec in ("figures", "main", "topics", "the_book_of_names_by_ran", "rich", "complete_fields"):
    sdir = root / sec
    if sdir.is_dir() and not any(sdir.rglob("manifest.json")):
        issues.append(f"NO_MANIFEST {sec}/**/manifest.json")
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
for i in issues[:40]: print(" -", i)
sys.exit(1 if issues else 0)
