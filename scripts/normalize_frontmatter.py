#!/usr/bin/env python3
"""Normalize YAML frontmatter across the whole rama_data_room corpus.

Goal: every .md file carries a small canonical core so the corpus is uniformly
machine-readable, without disturbing existing per-domain metadata dialects.

Canonical core (added when missing, never removed):
  title         - document title (also fixes placeholder titles like "<title>")
  corpus_id     - collection slug (animals, plants, medicine, figures, ...)
  corpus_path   - path relative to rama_data_room root (stable location pointer)
  document_type - index|index_stub|meta|methodology|profile|treatise|chapter|document
  last_reviewed - YYYY-MM-DD

Handled input variants:
  --- yaml fm            -> add missing core keys inside the block
  \\--- yaml fm          -> unescape delimiters, then treat as yaml fm
  ```yaml fenced block   -> convert fence into --- fm, merge core keys
  **Key:** value lines   -> parsed as extra metadata for generated fm
  DOCUMENT ID: box       -> parsed as extra metadata for generated fm
  bare '# Title'         -> fm generated from title + inferred metadata

Idempotent: a second run reports zero changes.

Run:  python3 scripts/normalize_frontmatter.py [--dry-run] [--root DIR]
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    yaml = None

ROOT = Path(__file__).resolve().parents[1]
DRY = "--dry-run" in sys.argv
for i, a in enumerate(sys.argv):
    if a == "--root" and i + 1 < len(sys.argv):
        ROOT = Path(sys.argv[i + 1]).resolve()

SKIP_DIRS = {".git", "__pycache__", ".pytest_cache", "node_modules", ".hidden", ".backup"}
DEFAULT_REVIEWED = "2026-11-30"

# complete_fields collection dir -> corpus_id slug
COLLECTION_IDS = {
    "rama_animals_100": "animals",
    "rama_plants_100": "plants",
    "medicine_master_corpus": "medicine",
    "ai_information_sciences_full": "ai_information_sciences",
    "astronomy_astrophysics_main": "astronomy_astrophysics",
    "chemistry_master_corpus": "chemistry",
    "cs_main": "computer_science",
    "earth_science": "earth_science",
    "economics_master_corpus": "economics",
    "evolutionary_biology_full": "evolutionary_biology",
    "microbiology_full": "microbiology",
    "physics_master_rama": "physics",
    "psychology_full": "psychology",
    "quantitative_finance": "quantitative_finance",
    "statistics_probability_full": "statistics_probability",
    "figures": "figures",
    "main": "main",
    "topics": "topics",
    "the_book_of_names_by_ran": "book_of_names",
    "rich": "rich",
    "knowledge_source": "knowledge_source",
    "knowledge_store": "knowledge_store",
    "default": "default",
}

CORE_KEYS = ("title", "corpus_id", "corpus_path", "document_type", "last_reviewed")
PLACEHOLDER_TITLE = re.compile(r"^<[^>]*>$")


def slugify(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")


def corpus_id_for(rel: Path) -> str:
    top = rel.parts[0] if rel.parts else ""
    if top == "complete_fields" and len(rel.parts) > 1:
        return COLLECTION_IDS.get(rel.parts[1], slugify(rel.parts[1]))
    return COLLECTION_IDS.get(top, slugify(top))


def yaml_scalar(v: str) -> str:
    """Emit a YAML-safe scalar (quote when needed)."""
    if v == "" :
        return '""'
    if re.fullmatch(r"[A-Za-z0-9_./ -]+", v) and not v.startswith(("-", "?", ":", "@", "`")) \
            and ": " not in v and " #" not in v and v.strip() == v:
        return v
    import json
    return json.dumps(v, ensure_ascii=False)


def first_heading(text: str) -> str:
    for line in text.splitlines():
        m = re.match(r"^#{1,6}\s+(.+?)\s*#*\s*$", line)
        if m:
            h = m.group(1).strip()
            h = re.sub(r"\*\*|__|`", "", h).strip()
            if h:
                return h
    return ""


def extract_title(text: str, path: Path) -> str:
    h = first_heading(text)
    if h:
        return h
    stem = path.stem.replace("_", " ").replace("-", " ")
    return stem[:1].upper() + stem[1:] if stem else path.name


def infer_document_type(rel: Path, text: str) -> str:
    name = rel.name.lower()
    head = text[:3000]
    if "part of the rama platform" in head.lower():
        return "index_stub"
    if name in ("readme.md", "index.md") or "index" in name:
        return "index"
    if re.match(r"(master_|blueprint|progress|corpus_log|qa_report|_progress|audit)", name) \
            or name.endswith("_audit.md") or "reaudit" in name:
        return "meta"
    if "template" in name or "style_guide" in name:
        return "methodology"
    parts = {p.lower() for p in rel.parts}
    if "species" in parts or "species_profiles" in parts:
        return "profile"
    if "treatises" in parts or "installments" in parts or "treatise" in name:
        return "treatise"
    if re.match(r"(ch\d+|part\d+|inst-\d+|installment)", name):
        return "chapter"
    if re.match(r"(meta-|stat-|ev-|anat-|phys-|drug-|tech-|orph-|hist-|geo-|econ-|chem-)", name):
        return "reference"
    return "document"


def find_dates(text: str) -> list[str]:
    dates = []
    for m in re.finditer(
        r"(?:last_reviewed|last_updated|last_revised|last verified|date created|created|updated|date)\s*\*{0,2}\s*[:=]\s*\*{0,2}\s*[\"']?(\d{4}-\d{2}-\d{2})",
        text[:4000], re.I):
        dates.append(m.group(1))
    return dates


def parse_fm_block(block: str):
    """Return dict of top-level keys if block parses as a YAML mapping."""
    if yaml is None:
        keys = re.findall(r"^([A-Za-z_][\w-]*)\s*:", block, re.M)
        return {k: None for k in keys}
    try:
        data = yaml.safe_load(block)
    except Exception:
        return None
    if isinstance(data, dict):
        return data
    return None


def detect_fm(text: str):
    """Return (kind, fm_text, body_start_offset) or None.

    kind: 'yaml' | 'escaped' | 'fence'
    """
    if text.startswith("\ufeff"):
        text = text[1:]
    if text.startswith("---"):
        m = re.match(r"^---[ \t]*\n(.*?)\n---[ \t]*(?:\n|$)", text, re.S)
        if m and parse_fm_block(m.group(1)) is not None:
            return "yaml", m.group(1), m.end()
        return None
    if text.startswith("\\---"):
        m = re.match(r"^\\---[ \t]*\n(.*?)\n\\---[ \t]*(?:\n|$)", text, re.S)
        if m and parse_fm_block(m.group(1)) is not None:
            return "escaped", m.group(1), m.end()
        return None
    if text.startswith("```"):
        m = re.match(r"^```(?:yaml|yml)?[ \t]*\n(.*?)\n```[ \t]*(?:\n|$)", text, re.S)
        if m and parse_fm_block(m.group(1)) is not None:
            return "fence", m.group(1), m.end()
        return None
    return None


def core_values(rel: Path, text: str):
    cpath = str(rel).replace("\\", "/")
    dates = find_dates(text)
    return {
        "title": extract_title(text, rel),
        "corpus_id": corpus_id_for(rel),
        "corpus_path": cpath,
        "document_type": infer_document_type(rel, text),
        "last_reviewed": max(dates) if dates else DEFAULT_REVIEWED,
    }


def emit_fm(core: dict, extras: list[tuple[str, str]] | None = None) -> str:
    lines = ["---"]
    for k in CORE_KEYS:
        v = core[k]
        if k == "title" and PLACEHOLDER_TITLE.match(str(v)):
            continue
        lines.append(f"{k}: {yaml_scalar(str(v))}")
    for k, v in (extras or []):
        if k in CORE_KEYS or k in {"", " ", "record_type"}:
            continue
        lines.append(f"{k}: {yaml_scalar(v)}")
    lines.append("---")
    return "\n".join(lines) + "\n"


def parse_bold_meta(head: str) -> list[tuple[str, str]]:
    """**Key:** value pairs in the header region."""
    out = []
    for line in head.splitlines()[:60]:
        m = re.match(r"^\*\*([^*:{]{2,40}):\*\*\s*(.+?)\s*$", line)
        if m:
            key = slugify(m.group(1))
            val = m.group(2).strip().strip("*").strip()
            if val:
                out.append((key, val[:500]))
        elif out and line.strip().startswith("#"):
            break
    return out


ASCII_KV = re.compile(r"^([A-Z][A-Z0-9_ /&()'-]{2,40}):\s{1,}(.+?)\s*$")


def parse_ascii_box(head: str) -> list[tuple[str, str]]:
    """DOCUMENT ID style box: consecutive UPPER_KEY:   value lines."""
    out = []
    in_box = False
    for line in head.splitlines()[:80]:
        if line.startswith("```"):
            in_box = not in_box
            continue
        m = ASCII_KV.match(line)
        if m and not line.startswith(("#", "|")):
            key = slugify(m.group(1))
            val = m.group(2).strip()
            # stop if we hit obvious body text
            if len(val) > 300:
                break
            out.append((key, val))
            continue
        if out:
            break
    # drop keys that are clearly body sentences
    return [(k, v) for k, v in out if len(v) < 200]


def merge_core_into_fm(fm_text: str, core: dict) -> tuple[str, bool]:
    """Return (new_fm_text, changed). Adds missing core keys; fixes bad title."""
    data = parse_fm_block(fm_text)
    if data is None:
        return fm_text, False
    lines = fm_text.splitlines()
    present = {m.group(1) for l in lines for m in [re.match(r"^([A-Za-z_][\w-]*)\s*:", l)] if m}
    additions = []
    fixed_title = False
    for k in CORE_KEYS:
        if k not in present:
            additions.append(f"{k}: {yaml_scalar(str(core[k]))}")
        elif k == "title":
            tv = data.get("title")
            if isinstance(tv, str) and PLACEHOLDER_TITLE.match(tv.strip()):
                # replace the title line
                for i, l in enumerate(lines):
                    if re.match(r"^title\s*:", l):
                        lines[i] = f"title: {yaml_scalar(core['title'])}"
                        fixed_title = True
                        break
    if not additions and not fixed_title:
        return fm_text, False
    # insert additions before closing --- is handled by caller; here append at end of fm
    new_fm = "\n".join(lines + additions)
    return new_fm, True


BROKEN_FM_RE = {
    "yaml": re.compile(r"^---[ \t]*\n(.*?)\n---[ \t]*(?:\n|$)", re.S),
    "escaped": re.compile(r"^\\---[ \t]*\n(.*?)\n\\---[ \t]*(?:\n|$)", re.S),
}
KV_LINE = re.compile(r"^([A-Za-z_][\w-]*)\s*:\s*(.*?)\s*$")


def salvage_fm_keys(fm_text: str) -> list[tuple[str, str]]:
    """Line-based salvage of top-level key: value pairs from a broken fm block."""
    out = []
    for line in fm_text.splitlines():
        if line.startswith((" ", "\t", "-")):
            continue
        m = KV_LINE.match(line)
        if not m:
            continue
        key, val = m.group(1), m.group(2).strip()
        val = val.strip('"').strip("'")
        if len(val) > 400:
            val = val[:400]
        out.append((key, val))
    return out


def process_file(path: Path, rel: Path) -> str:
    """Return 'changed' | 'ok' | 'error:...' """
    try:
        raw = path.read_bytes()
    except OSError as e:
        return f"error: unreadable {e}"
    text = raw.decode("utf-8", errors="replace")
    det = detect_fm(text)
    core = core_values(rel, text)

    # broken frontmatter: --- delimiters exist but block is not a YAML dict
    if det is None and (text.startswith("---") or text.startswith("\\---")):
        kind = "escaped" if text.startswith("\\---") else "yaml"
        m = BROKEN_FM_RE[kind].match(text)
        if m:
            fm_text, body = m.group(1), text[m.end():]
            fm_lines = [l for l in fm_text.splitlines() if l.strip()]
            kvish = sum(1 for l in fm_lines
                        if KV_LINE.match(l) or l.startswith((" ", "\t", "-")))
            looks_like_fm = (0 < len(fm_lines) <= 80
                             and kvish / max(len(fm_lines), 1) > 0.6)
            if looks_like_fm and parse_fm_block(fm_text) is None:
                salvaged = salvage_fm_keys(fm_text)
                extras = [(k, v) for k, v in salvaged if k not in CORE_KEYS]
                # prefer the document's own title over the H1-derived one
                for k, v in salvaged:
                    if k == "title" and v and not PLACEHOLDER_TITLE.match(v):
                        core["title"] = v
                        break
                fm = emit_fm(core, extras) + body
                if DRY:
                    return "changed"
                path.write_text(fm, encoding="utf-8")
                return "changed"

    if det is not None:
        kind, fm_text, body_off = det
        new_fm, changed = merge_core_into_fm(fm_text, core)
        if not changed:
            return "ok"
        if DRY:
            return "changed"
        # rebuild: fm block ends at the closing '---' line; body follows it
        if kind == "yaml":
            m = re.match(r"^---[ \t]*\n(.*?)\n---[ \t]*(?:\n|$)", text, re.S)
            body = text[m.end():]
            new_text = "---\n" + new_fm + "\n---\n" + body
        elif kind == "escaped":
            m = re.match(r"^\\---[ \t]*\n(.*?)\n\\---[ \t]*(?:\n|$)", text, re.S)
            body = text[m.end():]
            new_text = "---\n" + new_fm + "\n---\n" + body
        else:  # fence
            m = re.match(r"^```(?:yaml|yml)?[ \t]*\n(.*?)\n```[ \t]*(?:\n|$)", text, re.S)
            body = text[m.end():]
            new_text = "---\n" + new_fm + "\n---\n" + body
        path.write_text(new_text, encoding="utf-8")
        return "changed"

    # no frontmatter -> generate
    head = text[:4000]
    extras = parse_ascii_box(head) or parse_bold_meta(head)
    if yaml is not None and text.lstrip().startswith("```"):
        pass  # fence handled above only at pos 0
    fm = emit_fm(core, extras)
    body = text
    # strip a single leading horizontal rule that directly precedes content
    body_stripped = re.sub(r"^\s*---[ \t]*\n(?=\s*\n)", "", body, count=1)
    if body_stripped != body and body_stripped.lstrip().startswith("#"):
        body = body_stripped
    if DRY:
        return "changed"
    path.write_text(fm + body, encoding="utf-8")
    return "changed"


def main() -> int:
    files = sorted(
        p for p in ROOT.rglob("*.md")
        if p.is_file() and not any(part in SKIP_DIRS for part in p.parts)
    )
    stats = {"changed": 0, "ok": 0, "errors": []}
    for p in files:
        rel = p.relative_to(ROOT)
        r = process_file(p, rel)
        if r == "changed":
            stats["changed"] += 1
        elif r == "ok":
            stats["ok"] += 1
        else:
            stats["errors"].append(f"{rel}: {r}")
    print(f"scanned {len(files)} md files: {stats['changed']} changed, {stats['ok']} already-ok, {len(stats['errors'])} errors")
    for e in stats["errors"][:20]:
        print("  ", e)
    return 1 if stats["errors"] else 0


if __name__ == "__main__":
    sys.exit(main())
