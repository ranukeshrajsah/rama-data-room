#!/usr/bin/env python3
"""
build_indexes.py — Parser / validator / index generator for the knowledge
corpus at the repository root (the_book_of_names_by_ran).

WHAT IT DOES
------------
1. Recursively scans the corpus root for *.md files whose YAML frontmatter
   declares ``record_type: knowledge.topic``.  The ``record_type`` check is
   done on the raw frontmatter text first so that files with malformed YAML
   are still discovered.
2. Parses frontmatter with ``yaml.safe_load`` (requires PyYAML — check with
   ``python3 -c "import yaml"``).  If PyYAML is unavailable the script exits
   with a clear message.  If a file's frontmatter is malformed YAML, the
   record is still indexed via a minimal top-level scalar fallback parser,
   and the parse failure is reported as a validation error.
3. Validates each record:
     - missing required keys: record_id, record_type, title, domain, topic
     - record_id uniqueness across the corpus
     - declared word_count / section_count / subsection_count vs. measured
       counts recomputed from the Markdown body after the frontmatter:
         * words        = len(body.split())
         * sections     = count of ``## N. ...`` headings (numbered h2)
         * subsections  = count of ``### ...`` headings (all h3)
       (raw h2 totals are also recorded in the per-file summary.)
     - malformed frontmatter
     - empty required list fields: tags, related_topics, key_takeaways
4. Generates:
     - indexes/topics.jsonl            one JSON object per topic
     - indexes/topic_relationships.jsonl  one object per related_topics entry
     - indexes/manifest.json           generation metadata + validation report
5. Prints a concise validation report to stdout.

USAGE
-----
    python3 tools/build_indexes.py [--root DIR] [--out-dir DIR]

Run from anywhere; paths default to the script's parent directory.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

try:
    import yaml
except ImportError:  # pragma: no cover
    sys.stderr.write(
        "ERROR: PyYAML is required but not installed.\n"
        "Install it with:  python3 -m pip install pyyaml\n"
    )
    sys.exit(2)

REQUIRED_KEYS = ("record_id", "record_type", "title", "domain", "topic")
REQUIRED_LIST_FIELDS = ("tags", "related_topics", "key_takeaways")
EXPECTED_RECORD_TYPE = "knowledge.topic"

# Matches frontmatter boundary lines: a line containing only '---'.
FM_DELIM_RE = re.compile(r"^---\s*$")
H2_NUMBERED_RE = re.compile(r"^##\s+\d", re.MULTILINE)
H2_ANY_RE = re.compile(r"^##\s", re.MULTILINE)
H3_ANY_RE = re.compile(r"^###\s", re.MULTILINE)
# Top-level scalar fallback: 'key: value' at column 0.
TOP_LEVEL_SCALAR_RE = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*):\s*(.*)$")


def split_frontmatter(text: str):
    """Return (frontmatter_text, body_text) or (None, text) if none found."""
    lines = text.split("\n")
    if not lines or not FM_DELIM_RE.match(lines[0]):
        return None, text
    for i in range(1, len(lines)):
        if FM_DELIM_RE.match(lines[i]):
            fm = "\n".join(lines[1:i])
            body = "\n".join(lines[i + 1:])
            return fm, body
    return None, text  # unclosed frontmatter -> treat as no frontmatter


def fallback_scalar_parse(fm_text: str) -> dict:
    """Minimal top-level parser used when yaml.safe_load fails.

    Captures unindented 'key: value' scalar pairs and simple block sequences
    ('key:' followed by indented '- item' lines).  Block scalars (>, |) and
    nested mappings are stored as None.
    """
    result = {}
    current_list_key = None
    for line in fm_text.split("\n"):
        if not line.strip():
            continue
        if line[0] in (" ", "\t"):
            # Indented line: only meaningful as a '- item' under a list key.
            if current_list_key is not None:
                stripped = line.strip()
                if stripped.startswith("- "):
                    result[current_list_key].append(stripped[2:].strip())
                    continue
                # Nested content ends the simple list.
                current_list_key = None
            continue
        m = TOP_LEVEL_SCALAR_RE.match(line)
        if not m:
            current_list_key = None
            continue
        key, raw = m.group(1), m.group(2).strip()
        current_list_key = None
        if raw in ("", ">", "|", ">-", "|-", ">+", "|+"):
            # Possibly a block sequence if the next indented lines are '- x'.
            result[key] = [] if raw == "" else None
            if raw == "":
                current_list_key = key
            continue
        if raw.startswith("[") or raw.startswith("{"):
            try:
                result[key] = yaml.safe_load(raw)
            except yaml.YAMLError:
                result[key] = raw
            continue
        try:
            result[key] = yaml.safe_load(raw)
        except yaml.YAMLError:
            result[key] = raw
    return result


def as_list(value) -> list:
    if value is None:
        return []
    if isinstance(value, list):
        return value
    return [value]


def measure_body(body: str) -> dict:
    return {
        "word_count": len(body.split()),
        "h2_count": len(H2_ANY_RE.findall(body)),
        "h2_numbered_count": len(H2_NUMBERED_RE.findall(body)),
        "h3_count": len(H3_ANY_RE.findall(body)),
    }


def main() -> int:
    here = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=Path,
        default=here.parent,
        help="Corpus root to scan (default: parent of tools/)",
    )
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=here.parent / "indexes",
        help="Output directory for generated indexes (default: <root>/indexes)",
    )
    args = parser.parse_args()

    root = args.root.resolve()
    out_dir = args.out_dir.resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    # ---- 1. Discover candidate .md files ----------------------------------
    md_files = sorted(p for p in root.rglob("*.md") if p.is_file())

    validation_errors = []  # list of {file, record_id, error}
    records = []            # successfully identified knowledge.topic records
    file_summaries = []

    def add_error(path: Path, record_id, msg: str):
        validation_errors.append(
            {
                "file": str(path.relative_to(root)),
                "record_id": record_id,
                "error": msg,
            }
        )

    for path in md_files:
        rel = str(path.relative_to(root))
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            add_error(path, None, "file is not valid UTF-8; skipped")
            file_summaries.append(
                {"file": rel, "status": "skipped", "reason": "not UTF-8"}
            )
            continue

        fm_text, body = split_frontmatter(text)
        summary = {"file": rel, "status": "ok"}

        if fm_text is None or EXPECTED_RECORD_TYPE not in fm_text:
            # Not a knowledge.topic record — ignore silently, but count it.
            summary["status"] = "not_a_topic"
            file_summaries.append(summary)
            continue

        # ---- 2. Parse frontmatter -----------------------------------------
        fm = None
        yaml_error = None
        try:
            fm = yaml.safe_load(fm_text)
            if not isinstance(fm, dict):
                yaml_error = f"frontmatter did not parse to a mapping (got {type(fm).__name__})"
                fm = None
        except yaml.YAMLError as exc:
            yaml_error = f"malformed frontmatter: {exc.__class__.__name__}: {exc}"

        if fm is None:
            fm = fallback_scalar_parse(fm_text)
            summary["frontmatter_fallback"] = True
            add_error(path, fm.get("record_id"), yaml_error)

        # ---- 3. Validate ---------------------------------------------------
        measured = measure_body(body)
        record_id = fm.get("record_id")
        file_errors = []

        for key in REQUIRED_KEYS:
            if fm.get(key) in (None, ""):
                file_errors.append(f"missing required key: {key}")

        if fm.get("record_type") not in (None, "") and fm.get("record_type") != EXPECTED_RECORD_TYPE:
            file_errors.append(
                f"record_type mismatch: expected {EXPECTED_RECORD_TYPE!r}, got {fm.get('record_type')!r}"
            )

        for field in REQUIRED_LIST_FIELDS:
            val = fm.get(field)
            if not as_list(val):
                file_errors.append(f"empty required list field: {field}")

        # Declared vs measured counts
        declared_word = fm.get("word_count")
        if isinstance(declared_word, (int, float)) and int(declared_word) != measured["word_count"]:
            file_errors.append(
                f"word_count mismatch: declared {declared_word}, measured {measured['word_count']}"
            )

        declared_sections = fm.get("section_count")
        if isinstance(declared_sections, (int, float)) and int(declared_sections) != measured["h2_numbered_count"]:
            file_errors.append(
                f"section_count mismatch: declared {declared_sections}, "
                f"measured {measured['h2_numbered_count']} numbered h2 headings "
                f"({measured['h2_count']} total h2)"
            )

        declared_subsections = fm.get("subsection_count")
        if isinstance(declared_subsections, (int, float)) and int(declared_subsections) != measured["h3_count"]:
            file_errors.append(
                f"subsection_count mismatch: declared {declared_subsections}, "
                f"measured {measured['h3_count']} h3 headings"
            )

        for err in file_errors:
            add_error(path, record_id, err)

        summary.update(
            {
                "record_id": record_id,
                "title": fm.get("title"),
                "declared": {
                    "word_count": declared_word,
                    "section_count": declared_sections,
                    "subsection_count": declared_subsections,
                },
                "measured": measured,
                "errors": file_errors,
            }
        )
        file_summaries.append(summary)

        if record_id:
            records.append(
                {
                    "record": fm,
                    "body_measured": measured,
                    "file": rel,
                    "path": path,
                }
            )

    # ---- record_id uniqueness --------------------------------------------
    seen = {}
    for entry in records:
        rid = entry["record"].get("record_id")
        if rid in seen:
            add_error(entry["path"], rid, f"duplicate record_id (also in {seen[rid]})")
        else:
            seen[rid] = entry["file"]

    # ---- 4a. topics.jsonl --------------------------------------------------
    topics_path = out_dir / "topics.jsonl"
    with topics_path.open("w", encoding="utf-8") as fh:
        for entry in records:
            fm = entry["record"]
            measured = entry["body_measured"]
            row = {
                "record_id": fm.get("record_id"),
                "title": fm.get("title"),
                "domain": fm.get("domain"),
                "topic": fm.get("topic"),
                "subtopic": fm.get("subtopic"),
                "subject_type": fm.get("subject_type"),
                "file_path": entry["file"],
                "word_count": measured["word_count"],
                "difficulty": fm.get("difficulty"),
                "tags": as_list(fm.get("tags")),
                "related_topics": [str(t) for t in as_list(fm.get("related_topics"))],
                "quality_score": fm.get("quality_score"),
            }
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")

    # ---- 4b. topic_relationships.jsonl ------------------------------------
    rel_path = out_dir / "topic_relationships.jsonl"
    seen_rel = set()
    rel_count = 0
    with rel_path.open("w", encoding="utf-8") as fh:
        for entry in records:
            fm = entry["record"]
            rid = fm.get("record_id")
            for target in as_list(fm.get("related_topics")):
                key = (rid, str(target))
                if key in seen_rel:
                    continue
                seen_rel.add(key)
                fh.write(
                    json.dumps(
                        {
                            "source_record_id": rid,
                            "target_topic": str(target),
                            "relationship": "related_topic",
                        },
                        ensure_ascii=False,
                    )
                    + "\n"
                )
                rel_count += 1

    # ---- 4c. manifest.json -------------------------------------------------
    manifest = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "root": str(root),
        "topic_count": len(records),
        "files_scanned": len(md_files),
        "relationship_count": rel_count,
        "validation_error_count": len(validation_errors),
        "validation_errors": validation_errors,
        "files": file_summaries,
    }
    (out_dir / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    # ---- 5. stdout report ---------------------------------------------------
    topic_files = [s for s in file_summaries if s.get("record_id")]
    print("=" * 60)
    print("KNOWLEDGE CORPUS INDEX BUILD")
    print("=" * 60)
    print(f"Corpus root      : {root}")
    print(f"Markdown files   : {len(md_files)} scanned")
    print(f"Topics indexed   : {len(records)}")
    print(f"Relationships    : {rel_count}")
    print(f"Validation errors: {len(validation_errors)}")
    print("-" * 60)
    for s in file_summaries:
        if s["status"] == "not_a_topic":
            print(f"  [skip] {s['file']} (not a knowledge.topic record)")
            continue
        rid = s.get("record_id") or "<no record_id>"
        m = s.get("measured", {})
        print(
            f"  [{rid}] {s['file']} — words={m.get('word_count')} "
            f"h2={m.get('h2_count')} (num {m.get('h2_numbered_count')}) "
            f"h3={m.get('h3_count')} errors={len(s.get('errors', []))}"
        )
        for e in s.get("errors", []):
            print(f"      ! {e}")
    if validation_errors:
        print("-" * 60)
        print("VALIDATION ERRORS:")
        for e in validation_errors:
            print(f"  {e['file']} [{e.get('record_id') or '-'}]: {e['error']}")
    print("-" * 60)
    print(f"Wrote: {topics_path}")
    print(f"Wrote: {rel_path}")
    print(f"Wrote: {out_dir / 'manifest.json'}")
    print("=" * 60)
    return 0


if __name__ == "__main__":
    sys.exit(main())
