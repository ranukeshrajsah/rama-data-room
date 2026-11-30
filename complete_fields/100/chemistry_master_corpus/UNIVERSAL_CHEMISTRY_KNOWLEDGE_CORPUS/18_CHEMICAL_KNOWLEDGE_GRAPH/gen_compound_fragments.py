#!/usr/bin/env python3
"""G-A fragment generator: compound nodes + CONTAINS/DESCRIBED_IN edges."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARCH = ROOT / "03_COMPOUND_ARCHIVE"
OUT = ROOT / "18_CHEMICAL_KNOWLEDGE_GRAPH"

FILES = [
    ("compounds_inorganic_a.md", "CMP-"),
    ("compounds_inorganic_b.md", "CMP-"),
    ("compounds_organic_bio_a.md", "CMP-O"),
    ("compounds_organic_bio_b.md", "CMP-O"),
]

# symbol -> atomic number
SYMBOLS = """H 1 He 2 Li 3 Be 4 B 5 C 6 N 7 O 8 F 9 Ne 10 Na 11 Mg 12 Al 13 Si 14
P 15 S 16 Cl 17 Ar 18 K 19 Ca 20 Sc 21 Ti 22 V 23 Cr 24 Mn 25 Fe 26 Co 27
Ni 28 Cu 29 Zn 30 Ga 31 Ge 32 As 33 Se 34 Br 35 Kr 36 Rb 37 Sr 38 Y 39
Zr 40 Nb 41 Mo 42 Tc 43 Ru 44 Rh 45 Pd 46 Ag 47 Cd 48 In 49 Sn 50 Sb 51
Te 52 I 53 Xe 54 Cs 55 Ba 56 La 57 Ce 58 Pr 59 Nd 60 Pm 61 Sm 62 Eu 63
Gd 64 Tb 65 Dy 66 Ho 67 Er 68 Tm 69 Yb 70 Lu 71 Hf 72 Ta 73 W 74 Re 75
Os 76 Ir 77 Pt 78 Au 79 Hg 80 Tl 81 Pb 82 Bi 83 Po 84 At 85 Rn 86 Fr 87
Ra 88 Ac 89 Th 90 Pa 91 U 92 Np 93 Pu 94 Am 95 Cm 96 Bk 97 Cf 98 Es 99
Fm 100 Md 101 No 102 Lr 103 Rf 104 Db 105 Sg 106 Bh 107 Hs 108 Mt 109
Ds 110 Rg 111 Cn 112 Nh 113 Fl 114 Mc 115 Lv 116 Ts 117 Og 118"""
Z_OF = {}
_toks = SYMBOLS.split()
for i in range(0, len(_toks), 2):
    Z_OF[_toks[i]] = int(_toks[i + 1])

SUBS = str.maketrans("₀₁₂₃₄₅₆₇₈₉⁰¹²³⁴⁵⁶⁷⁸⁹", "01234567890123456789")
SUPERS = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")

REC_RE = re.compile(r"^###\s+(CMP-[\w-]+)\s+[—–-]\s+(.+)$")
# segment: leading field number "1." / "1 " then content (value may start
# with a digit, e.g. "6 98.079"). Continuation fragments (e.g. the "H2O" in
# "SO2·H2O") don't start with digits+separator and are appended to prev field.
SEG_RE = re.compile(r"^\s*(\d{1,2})(?:\.\s+|\s+)(\S.*)$")
FIELD_NUM_RE = re.compile(r"^\s*(\d{1,2})\s*[.\s]")
DOMAIN_RE = re.compile(r"D\d{3}")


def clean(s):
    return s.replace("`", "").replace("\t", " ").strip()


def parse_records(path):
    """Return list of (cmp_id, name, fields dict)."""
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    recs = []
    cur = None  # (id, name, fields, last_field)
    for line in lines:
        m = REC_RE.match(line)
        if m:
            if cur:
                recs.append(cur)
            cur = [m.group(1), clean(m.group(2)), {}, None]
            continue
        if cur is None:
            continue
        if line.startswith("## ") or line.startswith("# "):
            recs.append(cur)
            cur = None
            continue
        # skip blank lines; body may be one giant line or several
        if not line.strip():
            continue
        # split on '·' — but '·' can appear inside values (e.g. SO2·H2O);
        # segments not starting with a field number are appended back.
        parts = line.split("·")
        for part in parts:
            fm = SEG_RE.match(part)
            if fm:
                num = int(fm.group(1))
                val = fm.group(2) or ""
                cur[2][num] = val.strip()
                cur[3] = num
            elif cur[3] is not None and part.strip():
                # continuation of previous field value
                cur[2][cur[3]] = (cur[2][cur[3]] + "·" + part.strip()).strip()
    if cur:
        recs.append(cur)
    return [(r[0], r[1], r[2]) for r in recs]


def norm_formula(s):
    return s.translate(SUBS).translate(SUPERS)


def elements_from_field11(val):
    """Field 11 is like 'H,S,O' or 'C, H, O' possibly with notes."""
    out = []
    for tok in re.split(r"[,;]", val):
        tok = tok.strip()
        m = re.match(r"^([A-Z][a-z]?)\b", tok)
        if m and m.group(1) in Z_OF:
            out.append(m.group(1))
    return out


def elements_from_formula(formula):
    """Best-effort parse of a molecular formula; returns symbol list."""
    if not formula:
        return []
    f = norm_formula(formula)
    f = re.sub(r"`", "", f)
    # take first whitespace/comma-separated token that looks formula-ish
    cand = re.split(r"\s|,|;", f)[0]
    cand = cand.strip("()[]{}<>.,")
    found = []

    def scan(s):
        i = 0
        while i < len(s):
            ch = s[i]
            if ch in "([{":
                depth_end = s.find({"(": ")", "[": "]", "{": "}"}[ch], i)
                if depth_end == -1:
                    return
                # multiplier after close paren
                j = depth_end + 1
                num = ""
                while j < len(s) and s[j].isdigit():
                    num += s[j]
                    j += 1
                sub = s[i + 1:depth_end]
                sub_syms = scan_count(sub)
                mult = int(num) if num else 1
                for sym, _ in sub_syms:
                    found.append(sym)
                i = j
            elif ch.isupper():
                sym = ch
                if i + 1 < len(s) and s[i + 1].islower():
                    sym += s[i + 1]
                    i += 1
                if sym in Z_OF:
                    found.append(sym)
                else:
                    # unknown — skip silently, caller notes unparsables
                    pass
                i += 1
            else:
                i += 1

    def scan_count(s):
        res = []
        i = 0
        while i < len(s):
            ch = s[i]
            if ch in "([{":
                close = {"(": ")", "[": "]", "{": "}"}[ch]
                depth_end = s.find(close, i)
                if depth_end == -1:
                    break
                j = depth_end + 1
                num = ""
                while j < len(s) and s[j].isdigit():
                    num += s[j]
                    j += 1
                sub = scan_count(s[i + 1:depth_end])
                mult = int(num) if num else 1
                for sym, cnt in sub:
                    res.append((sym, cnt * mult))
                i = j
            elif ch.isupper():
                sym = ch
                if i + 1 < len(s) and s[i + 1].islower():
                    sym += s[i + 1]
                    i += 1
                # count digits after
                j = i + 1
                num = ""
                while j < len(s) and s[j].isdigit():
                    num += s[j]
                    j += 1
                if sym in Z_OF:
                    res.append((sym, int(num) if num else 1))
                i = j
            else:
                i += 1
        return res

    scan(cand)
    # dedupe preserving order
    seen = set()
    out = []
    for s_ in found:
        if s_ not in seen:
            seen.add(s_)
            out.append(s_)
    return out


def main():
    nodes, edges = [], []
    problems = []
    seen_ids = set()
    for fname, prefix in FILES:
        path = ARCH / fname
        recs = parse_records(path)
        print(f"{fname}: {len(recs)} records")
        for cid, hdr_name, fields in recs:
            for req in (2, 5, 11, 35):
                if req not in fields:
                    problems.append(f"{cid}: missing field {req} "
                                    f"(have {sorted(fields)})")
            bad = [k for k in fields if not (1 <= k <= 35)]
            if bad:
                problems.append(f"{cid}: out-of-range field nums {bad}")
            if cid in seen_ids:
                problems.append(f"dup id {cid}")
            seen_ids.add(cid)
            name = clean(fields.get(2) or hdr_name)
            formula = clean(fields.get(5, ""))
            f11 = fields.get(11, "")
            xref = fields.get(35, "")
            doms = DOMAIN_RE.findall(xref)
            dom = doms[0] if doms else "-"

            syms = elements_from_field11(f11)
            src = "field11"
            if not syms:
                syms = elements_from_formula(formula)
                src = "formula"
            if not syms:
                problems.append(f"{cid} ({name}): no elements parsed "
                                f"(f11={f11!r}, f5={formula!r})")

            # node label: "Name (FORMULA)" with ASCII formula
            flabel = norm_formula(formula).translate(SUBS)
            # drop molar-mass tails / alternative-formula lists in labels
            flabel = re.split(r"[:;]", flabel)[0]
            flabel = re.sub(r"\s+", " ", flabel).strip(".,;")
            label = f"{name} ({flabel})" if flabel else name
            label = label.replace("\t", " ")

            nodes.append([cid, "CMP", label, dom,
                          f"03_COMPOUND_ARCHIVE/{fname}", "archive"])

            for sym in syms:
                z = Z_OF.get(sym)
                if z is None:
                    problems.append(f"{cid}: unknown symbol {sym!r}")
                    continue
                edges.append([cid, "CONTAINS", f"ELM-{z:06d}",
                              "established", dom])
            if dom != "-":
                edges.append([cid, "DESCRIBED_IN", dom,
                              "unverified", dom])

    # write
    with open(OUT / "nodes_frag_compounds.tsv", "w", encoding="utf-8") as fh:
        fh.write("id\ttype\tlabel\tdomain_ref\tfile_ref\tstatus\n")
        for r in nodes:
            fh.write("\t".join(r) + "\n")
    with open(OUT / "edges_frag_compounds.tsv", "w", encoding="utf-8") as fh:
        fh.write("src_id\trel_type\tdst_id\tevidence_status\tdomain_ref\n")
        for r in edges:
            fh.write("\t".join(r) + "\n")

    print(f"nodes={len(nodes)} edges={len(edges)}")
    print(f"problems={len(problems)}")
    for p in problems[:60]:
        print("  !", p)


if __name__ == "__main__":
    main()
