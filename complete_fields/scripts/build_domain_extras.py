#!/usr/bin/env python3
"""Generate per-domain structured extras for complete_fields:

  <domain>/generated/series/<asset>.json   — chart-ready numeric series
  <domain>/generated/diagrams/overview.svg — real-data SVG of first asset
  <domain>/generated/code/recompute.py     — runnable script reproducing data
  <domain>/generated/targets/assets_index.json — retrieval ground truth

Run from complete_fields/:  python3 scripts/build_domain_extras.py [DOMAIN ...]
"""
from __future__ import annotations
import json, math, sys
from pathlib import Path

CF = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(CF / "scripts"))
import build_domain_assets as g  # noqa: E402


def series_json(rid, name, kw, dom):
    pts = []
    for label, xs, ys in kw["series"]:
        pts.append({"series": label,
                    "points": [[round(float(x), 6), round(float(y), 6)]
                               for x, y in zip(xs, ys) if math.isfinite(x) and math.isfinite(y)]})
    return {
        "record_id": rid, "record_type": "chart.series",
        "series_name": name, "x_label": kw["xlabel"], "y_label": kw["ylabel"],
        "series": pts, "topic": dom, "tags": ["generated", "chart_series"],
        "confidence": 1.0, "source_ref": "scripts/build_domain_extras.py",
        "source_formula_or_dataset": kw.get("notes", ""),
    }


def svg_overview(kw, w=800, h=420):
    """Render first series of a computation as a real-data SVG plot."""
    label, xs, ys = kw["series"][0]
    xmin, xmax, ymin, ymax = kw["xmin"], kw["xmax"], kw["ymin"], kw["ymax"]
    m = {"l": 78, "r": 30, "t": 58, "b": 62}
    pw, ph = w - m["l"] - m["r"], h - m["t"] - m["b"]

    def X(x): return m["l"] + (x - xmin) / (xmax - xmin) * pw
    def Y(y): return m["t"] + ph - (y - ymin) / (ymax - ymin) * ph

    body = [f'<rect width="{w}" height="{h}" fill="#0d1117"/>',
            f'<text x="{w/2}" y="24" font-family="Helvetica" font-size="18" fill="#e6e9f0" text-anchor="middle">{kw["title"]}</text>',
            f'<rect x="{m["l"]}" y="{m["t"]}" width="{pw}" height="{ph}" fill="none" stroke="#5a6478" stroke-width="1.5"/>',
            f'<line x1="{m["l"]}" y1="{m["t"]+ph}" x2="{m["l"]+pw}" y2="{m["t"]+ph}" stroke="#5a6478" stroke-width="1.5"/>',
            f'<line x1="{m["l"]}" y1="{m["t"]}" x2="{m["l"]}" y2="{m["t"]+ph}" stroke="#5a6478" stroke-width="1.5"/>',
            f'<text x="{w/2}" y="{h-22}" font-family="Helvetica" font-size="13" fill="#8a93a8" text-anchor="middle">{kw["xlabel"]}</text>',
            f'<text x="18" y="{m["t"]+ph/2}" font-family="Helvetica" font-size="13" fill="#8a93a8" text-anchor="middle" transform="rotate(-90 18 {m["t"]+ph/2})">{kw["ylabel"]}</text>']
    step = max(1, len(xs) // 400)
    pts = " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in zip(xs[::step], ys[::step])
                   if math.isfinite(x) and math.isfinite(y))
    cols = ["#4a9eff", "#ff7a59", "#3ddc97", "#c084fc", "#fbbf24"]
    for si, (lab, sx, sy) in enumerate(kw["series"]):
        st = max(1, len(sx) // 400)
        p = " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in zip(sx[::st], sy[::st])
                     if math.isfinite(x) and math.isfinite(y))
        body.append(f'<polyline points="{p}" fill="none" stroke="{cols[si%5]}" stroke-width="2"/>')
        body.append(f'<text x="{w-160}" y="{60+si*20}" font-family="Helvetica" font-size="11" fill="{cols[si%5]}">{lab}</text>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">\n'
            + "\n".join(body) + "\n</svg>\n")


def code_file(dom):
    keys = [k for k, *_ in g.SPECS[dom]]
    return f'''#!/usr/bin/env python3
"""Recompute all generated asset data for {dom}.

Run from complete_fields/:
    python3 {dom}/generated/code/recompute.py

Requires: numpy. Writes series JSON to {dom}/generated/series/.
"""
import json, math, sys
from pathlib import Path

CF = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(CF / "scripts"))
import build_domain_assets as g

DOM = "{dom}"
OUT = Path(__file__).resolve().parents[1] / "series"
OUT.mkdir(parents=True, exist_ok=True)

for key, fname, kws in g.SPECS[DOM]:
    kw = g.COMPUTATIONS[key]()
    series = []
    for label, xs, ys in kw["series"]:
        series.append({{"series": label, "points": [[float(x), float(y)] for x, y in zip(xs, ys)]}})
    rec = {{
        "record_id": f"PHYS-{{DOM[:12].upper().replace('_','-')}}-{{Path(fname).stem.upper()}}",
        "record_type": "chart.series", "series_name": kw["title"],
        "x_label": kw["xlabel"], "y_label": kw["ylabel"], "series": series,
        "source_formula_or_dataset": kw.get("notes", ""),
    }}
    (OUT / (Path(fname).stem + ".json")).write_text(json.dumps(rec, indent=1))
    print(f"wrote {{Path(fname).stem}}.json  ({{kw['title'][:60]}})")

print("done:", len(g.SPECS[DOM]), "series")
'''


def build_targets(dom, ddir):
    """Aggregate all images.jsonl records for a domain into one index."""
    by_id = {}
    for ij in ddir.rglob("assets/images.jsonl"):
        for l in ij.read_text().splitlines():
            r = json.loads(l)
            rid = r["record_id"]
            if rid not in by_id:
                by_id[rid] = dict(r)
                by_id[rid]["linked_md_files"] = list(r.get("linked_md_files", []))
            else:
                for lm in r.get("linked_md_files", []):
                    if lm not in by_id[rid]["linked_md_files"]:
                        by_id[rid]["linked_md_files"].append(lm)
    return {
        "record_id": f"PHYS-{dom[:12].upper().replace('_','-')}-ASSET-INDEX",
        "record_type": "corpus.asset_index", "domain": dom,
        "asset_count": len(by_id),
        "assets": sorted(by_id.values(), key=lambda r: r["record_id"]),
    }


def main():
    domains = sys.argv[1:] or list(g.SPECS)
    for dom in domains:
        ddir = CF / dom
        if not ddir.is_dir():
            continue
        gen = ddir / "generated"
        (gen / "series").mkdir(parents=True, exist_ok=True)
        (gen / "diagrams").mkdir(parents=True, exist_ok=True)
        (gen / "code").mkdir(parents=True, exist_ok=True)
        (gen / "targets").mkdir(parents=True, exist_ok=True)

        n_series = 0
        first_kw = None
        for key, fname, kws in g.SPECS[dom]:
            kw = g.COMPUTATIONS[key]()
            rid = f"PHYS-{dom[:12].upper().replace('_','-')}-{Path(fname).stem.upper()}"
            sj = series_json(rid, kw["title"], kw, dom)
            (gen / "series" / (Path(fname).stem + ".json")).write_text(
                json.dumps(sj, ensure_ascii=False, indent=1), encoding="utf-8")
            n_series += 1
            if first_kw is None:
                first_kw = kw
        if first_kw is not None:
            (gen / "diagrams" / "overview.svg").write_text(
                svg_overview(first_kw), encoding="utf-8")
        (gen / "code" / "recompute.py").write_text(code_file(dom), encoding="utf-8")
        tgt = build_targets(dom, ddir)
        (gen / "targets" / "assets_index.json").write_text(
            json.dumps(tgt, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{dom}: {n_series} series, 1 svg, code, index({tgt['asset_count']} assets)")


if __name__ == "__main__":
    main()
