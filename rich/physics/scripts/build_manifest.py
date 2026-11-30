#!/usr/bin/env python3
"""Build manifest.json and index.tsv for the physics test corpus.

Scans the corpus tree, assigns each file a stable file-level record_id,
extracts [[cite:...]] anchors and PHYS-* record references, and writes:
  manifest.json  — full index with features_tested metadata
  index.tsv      — flat table (path, record_id, kind, record_type_hint, refs_count)

Run from corpus root:  python3 scripts/build_manifest.py
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CITE_RE = re.compile(r"\[\[cite:([A-Z0-9-]+)\]\]")
RID_RE = re.compile(r"\bPHYS-[A-Z0-9]+(?:-[A-Z0-9]+)*\b")

# file-level metadata: path -> (kind, title, features)
META = {
    "README.md": ("doc", "Corpus README — conventions and ingestion guide", ["documentation"]),
    "manifest.json": ("manifest", "Corpus manifest / index", ["index"]),
    "index.tsv": ("index", "Flat index table", ["index", "tabular"]),
    "articles/newtonian_mechanics.md": ("article", "Newtonian mechanics notes", ["markdown", "headings", "blockquote_callouts", "latex_inline", "latex_display", "tables", "citation_anchors", "epistemic_markers"]),
    "articles/thermodynamics.md": ("article", "Thermodynamics notes", ["markdown", "headings", "blockquote_callouts", "latex_inline", "latex_display", "tables", "citation_anchors", "epistemic_markers"]),
    "articles/electromagnetism.md": ("article", "Electromagnetism notes", ["markdown", "headings", "blockquote_callouts", "latex_inline", "latex_display", "citation_anchors", "epistemic_markers"]),
    "articles/quantum_mechanics.md": ("article", "Quantum mechanics notes", ["markdown", "headings", "blockquote_callouts", "latex_inline", "latex_display", "bra_ket", "citation_anchors", "epistemic_markers"]),
    "articles/streaming_stress.md": ("article", "Streaming stress fixture", ["streaming", "nested_lists", "code_fences", "latex_edge_cases", "tables", "unclosed_delimiters", "currency_vs_math", "citation_battery"]),
    "articles/statistical_mechanics.md": ("article", "Statistical mechanics notes", ["markdown", "headings", "blockquote_callouts", "latex_inline", "latex_display", "tables", "citation_anchors", "epistemic_markers", "ising", "ensembles"]),
    "articles/special_relativity.md": ("article", "Special & general relativity notes", ["markdown", "headings", "blockquote_callouts", "latex_inline", "latex_display", "tensor", "citation_anchors", "epistemic_markers", "gps"]),
    "articles/optics_waves.md": ("article", "Optics & wave phenomena notes", ["markdown", "headings", "blockquote_callouts", "latex_inline", "latex_display", "citation_anchors", "epistemic_markers", "interference", "lasers"]),
    "articles/astrophysics.md": ("article", "Astrophysics & cosmology notes", ["markdown", "headings", "blockquote_callouts", "latex_inline", "latex_display", "tables", "citation_anchors", "epistemic_markers", "hubble_tension", "dark_matter"]),
    "articles/condensed_matter.md": ("article", "Condensed matter notes", ["markdown", "headings", "blockquote_callouts", "latex_inline", "latex_display", "tables", "citation_anchors", "epistemic_markers", "bcs", "topology"]),
    "articles/fluid_dynamics.md": ("article", "Fluid dynamics notes", ["markdown", "headings", "blockquote_callouts", "latex_inline", "latex_display", "tables", "citation_anchors", "epistemic_markers", "navier_stokes", "reynolds"]),
    "articles/nuclear_physics.md": ("article", "Nuclear & particle physics notes", ["markdown", "headings", "blockquote_callouts", "latex_inline", "latex_display", "tables", "citation_anchors", "epistemic_markers", "binding_energy", "standard_model"]),
    "articles/measurement_uncertainty.md": ("article", "Measurement & uncertainty notes", ["markdown", "headings", "blockquote_callouts", "latex_inline", "latex_display", "tables", "citation_anchors", "epistemic_markers", "GUM", "error_propagation"]),
    "datasets/physical_constants.jsonl": ("dataset", "CODATA physical constants (JSONL)", ["jsonl", "schema", "constants", "sorting", "filtering"]),
    "datasets/physical_constants.tsv": ("dataset", "Physical constants mirror (TSV)", ["tsv", "schema", "constants", "export"]),
    "datasets/material_properties.tsv": ("dataset", "Material properties table", ["tsv", "schema", "materials", "sorting"]),
    "datasets/projectile_trajectories.jsonl": ("dataset", "Projectile benchmark rows", ["jsonl", "kinematics", "benchmarks"]),
    "datasets/harmonic_oscillator.tsv": ("dataset", "Oscillator parameter sweep", ["tsv", "oscillators", "regimes"]),
    "datasets/circuit_measurements.tsv": ("dataset", "RC bench measurement log (200 rows)", ["tsv", "measurements", "time_series"]),
    "datasets/energy_level_transitions.json": ("dataset", "Energy-level transition graph", ["json", "graph", "nodes_edges", "transitions"]),
    "datasets/force_freebody_graph.json": ("dataset", "Free-body force graph", ["json", "graph", "nodes_edges", "forces"]),
    "datasets/series/PHYS-DS-SERIES-DHO-001.json": ("chart_series", "Damped oscillator series", ["json", "chart", "line_plot", "decay"]),
    "datasets/series/PHYS-DS-SERIES-PROJ-001.json": ("chart_series", "Projectile drag trajectory series", ["json", "chart", "scatter", "trajectory"]),
    "datasets/series/PHYS-DS-SERIES-BB-001.json": ("chart_series", "Blackbody spectrum multi-series", ["json", "chart", "line_plot", "grouped_series"]),
    "datasets/series/PHYS-DS-SERIES-RC-001.json": ("chart_series", "RC step response series", ["json", "chart", "line_plot", "transient"]),
    "datasets/series/PHYS-DS-SERIES-QHO-001.json": ("chart_series", "QHO discrete level series", ["json", "chart", "bar_chart", "discrete"]),
    "datasets/series/PHYS-DS-SERIES-MB-001.json": ("chart_series", "Maxwell-Boltzmann speed distribution", ["json", "chart", "line_plot", "distribution"]),
    "datasets/series/PHYS-DS-SERIES-KEPLER-001.json": ("chart_series", "Kepler orbit parametric series", ["json", "chart", "scatter", "orbit"]),
    "datasets/series/PHYS-DS-SERIES-HR-001.json": ("chart_series", "HR diagram scatter series", ["json", "chart", "scatter", "grouped_series"]),
    "datasets/series/PHYS-DS-SERIES-ISING-001.json": ("chart_series", "Ising magnetization curve", ["json", "chart", "line_plot", "phase_transition"]),
    "datasets/series/PHYS-DS-SERIES-NOISE-001.json": ("chart_series", "Instrument noise PSD", ["json", "chart", "line_plot", "log_log"]),
    "datasets/decay_chains.jsonl": ("dataset", "Radioactive decay chains/modes", ["jsonl", "nuclear", "half_life"]),
    "datasets/stellar_properties.tsv": ("dataset", "Stellar properties table", ["tsv", "astrophysics", "stars", "sorting"]),
    "datasets/emission_lines.jsonl": ("dataset", "Atomic spectral lines", ["jsonl", "spectroscopy", "elements"]),
    "datasets/uncertainty_budget.jsonl": ("dataset", "Measurement uncertainty records", ["jsonl", "uncertainty", "GUM", "hubble_tension"]),
    "datasets/planetary_bodies.tsv": ("dataset", "Solar system bodies table", ["tsv", "planets", "orbital_elements", "sorting"]),
    "datasets/nuclear_binding_energy.tsv": ("dataset", "Nuclear binding energy table", ["tsv", "nuclear", "mass_excess", "AME"]),
    "datasets/exoplanet_candidates.jsonl": ("dataset", "Exoplanet transit candidates", ["jsonl", "exoplanets", "transit", "low_snr"]),
    "datasets/series/PHYS-DS-SERIES-CMB-001.json": ("chart_series", "CMB blackbody + foreground", ["json", "chart", "line_plot", "cmb"]),
    "datasets/series/PHYS-DS-SERIES-SPEC-001.json": ("chart_series", "Solar absorption line spectrum", ["json", "chart", "line_plot", "spectroscopy"]),
    "datasets/series/PHYS-DS-SERIES-GROWTH-001.json": ("chart_series", "Logistic growth curve", ["json", "chart", "line_plot", "sigmoid"]),
    "datasets/series/PHYS-DS-SERIES-DECAY-001.json": ("chart_series", "Satellite altitude decay", ["json", "chart", "line_plot", "decay"]),
    "assets/images.jsonl": ("asset_index", "Asset metadata records", ["jsonl", "image_metadata", "ocr", "alt_text"]),
    "assets/plots/damped_oscillator.png": ("asset", "DHO plot PNG", ["image", "png", "plot", "zoom"]),
    "assets/plots/projectile_drag.png": ("asset", "Projectile drag plot PNG", ["image", "png", "plot", "trajectory"]),
    "assets/plots/blackbody_spectrum.png": ("asset", "Blackbody plot PNG", ["image", "png", "plot", "spectrum"]),
    "assets/plots/rc_step_response.png": ("asset", "RC step plot PNG", ["image", "png", "plot", "transient"]),
    "assets/plots/qho_levels.png": ("asset", "QHO levels bar chart PNG", ["image", "png", "plot", "bar_chart"]),
    "assets/plots/free_body_diagram.png": ("asset", "Free-body diagram PNG", ["image", "png", "diagram", "forces"]),
    "assets/plots/lab_readout_scope.png": ("asset", "Synthetic scope readout PNG", ["image", "png", "instrument", "ocr"]),
    "assets/diagrams/rc_circuit.svg": ("asset", "RC circuit schematic SVG", ["image", "svg", "schematic", "vector"]),
    "assets/diagrams/energy_levels.svg": ("asset", "Energy level diagram SVG", ["image", "svg", "diagram", "transitions"]),
    "assets/diagrams/wave_superposition.svg": ("asset", "Wave superposition SVG", ["image", "svg", "diagram", "waves"]),
    "assets/diagrams/apparatus_flow.svg": ("asset", "Apparatus signal flow SVG", ["image", "svg", "diagram", "signal_flow"]),
    "assets/diagrams/band_structure.svg": ("asset", "Band structure diagram SVG", ["image", "svg", "diagram", "semiconductor"]),
    "assets/diagrams/lens_system.svg": ("asset", "Lens ray diagram SVG", ["image", "svg", "diagram", "optics"]),
    "assets/diagrams/orbit_diagram.svg": ("asset", "Planetary orbit diagram SVG", ["image", "svg", "diagram", "orbit"]),
    "assets/plots/maxwell_speed.png": ("asset", "Maxwell speed plot PNG", ["image", "png", "plot", "distribution"]),
    "assets/plots/kepler_orbit.png": ("asset", "Kepler orbit plot PNG", ["image", "png", "plot", "orbit"]),
    "assets/plots/hr_diagram.png": ("asset", "HR diagram scatter PNG", ["image", "png", "plot", "scatter"]),
    "assets/plots/ising_transition.png": ("asset", "Ising transition plot PNG", ["image", "png", "plot", "phase_transition"]),
    "assets/plots/noise_psd.png": ("asset", "Noise PSD plot PNG", ["image", "png", "plot", "noise"]),
    "assets/plots/pendulum_phase.png": ("asset", "Pendulum phase portrait PNG", ["image", "png", "plot", "phase_portrait"]),
    "assets/plots/cmb_spectrum.png": ("asset", "CMB spectrum plot PNG", ["image", "png", "plot", "cmb"]),
    "assets/plots/absorption_lines.png": ("asset", "Absorption lines plot PNG", ["image", "png", "plot", "spectroscopy"]),
    "assets/plots/logistic_growth.png": ("asset", "Logistic growth plot PNG", ["image", "png", "plot", "sigmoid"]),
    "assets/plots/orbital_decay.png": ("asset", "Orbital decay plot PNG", ["image", "png", "plot", "decay"]),
    "assets/diagrams/binding_energy_curve.svg": ("asset", "Binding energy curve SVG", ["image", "svg", "diagram", "nuclear"]),
    "assets/diagrams/solar_system.svg": ("asset", "Solar system orbits SVG", ["image", "svg", "diagram", "planets"]),
    "assets/diagrams/waveguide_modes.svg": ("asset", "Waveguide modes SVG", ["image", "svg", "diagram", "photonics"]),
    "transcripts/lab_session_2026-11-20.jsonl": ("transcript", "Lab session transcript (JSONL)", ["transcript", "jsonl", "timestamps", "speakers", "confidence", "asr_errors"]),
    "transcripts/lab_session_2026-11-20.tsv": ("transcript", "Lab session transcript (TSV)", ["transcript", "tsv", "timestamps", "speakers", "confidence"]),
    "transcripts/lab_session_2026-11-20.srt": ("transcript", "Lab session transcript (SRT)", ["transcript", "srt", "subtitles", "timestamps"]),
    "transcripts/lab_session_2026-11-20.vtt": ("transcript", "Lab session transcript (VTT)", ["transcript", "vtt", "webvtt", "timestamps"]),
    "transcripts/summary_targets.json": ("extraction_target", "Transcript summary/action-item ground truth", ["extraction", "summary", "action_items", "ground_truth"]),
    "transcripts/astro_seminar_2026-11-22.jsonl": ("transcript", "Astro seminar transcript (JSONL)", ["transcript", "jsonl", "timestamps", "speakers", "confidence", "asr_errors", "cosmology"]),
    "transcripts/astro_seminar_2026-11-22.tsv": ("transcript", "Astro seminar transcript (TSV)", ["transcript", "tsv", "timestamps", "speakers", "confidence"]),
    "transcripts/astro_seminar_2026-11-22.srt": ("transcript", "Astro seminar transcript (SRT)", ["transcript", "srt", "subtitles", "timestamps"]),
    "transcripts/astro_seminar_2026-11-22.vtt": ("transcript", "Astro seminar transcript (VTT)", ["transcript", "vtt", "webvtt", "timestamps"]),
    "transcripts/summary_targets_astro.json": ("extraction_target", "Astro transcript summary ground truth", ["extraction", "summary", "action_items", "ground_truth", "hubble_tension"]),
    "transcripts/nuclear_lecture_2026-11-23.jsonl": ("transcript", "Nuclear lecture transcript (JSONL)", ["transcript", "jsonl", "timestamps", "single_speaker", "disfluencies", "self_corrections"]),
    "transcripts/nuclear_lecture_2026-11-23.tsv": ("transcript", "Nuclear lecture transcript (TSV)", ["transcript", "tsv", "timestamps", "confidence"]),
    "transcripts/nuclear_lecture_2026-11-23.srt": ("transcript", "Nuclear lecture transcript (SRT)", ["transcript", "srt", "subtitles", "timestamps"]),
    "transcripts/nuclear_lecture_2026-11-23.vtt": ("transcript", "Nuclear lecture transcript (VTT)", ["transcript", "vtt", "webvtt", "timestamps"]),
    "transcripts/summary_targets_nuclear.json": ("extraction_target", "Nuclear lecture summary ground truth", ["extraction", "summary", "homework", "ground_truth", "nuclear"]),
    "web/lab_page_raw.html": ("web_fixture", "Raw lab page HTML with boilerplate", ["html", "boilerplate", "nav", "ads", "footnotes", "entities"]),
    "web/lab_page_clean.md": ("web_fixture", "Clean extracted lab page", ["markdown", "extracted_text", "reader_mode"]),
    "web/extraction_targets.json": ("extraction_target", "Web page extraction ground truth", ["extraction", "entities", "quantities", "ground_truth"]),
    "web/arxiv_abstract_raw.html": ("web_fixture", "Raw arXiv abstract page HTML", ["html", "arxiv", "abstract", "metadata", "references", "boilerplate"]),
    "web/arxiv_abstract_clean.md": ("web_fixture", "Clean extracted arXiv page", ["markdown", "extracted_text", "abstract"]),
    "web/extraction_targets_arxiv.json": ("extraction_target", "arXiv page extraction ground truth", ["extraction", "entities", "quantities", "ground_truth", "arxiv"]),
    "web/wiki_double_slit_raw.html": ("web_fixture", "Raw Wikipedia-style article HTML", ["html", "wikipedia", "infobox", "toc", "references", "boilerplate"]),
    "web/wiki_double_slit_clean.md": ("web_fixture", "Clean extracted Wikipedia article", ["markdown", "extracted_text", "article"]),
    "web/extraction_targets_wiki.json": ("extraction_target", "Wikipedia page extraction ground truth", ["extraction", "entities", "quantities", "ground_truth", "wikipedia"]),
    "code/projectile_sim.py": ("code", "Projectile sim (numpy-free)", ["python", "simulation", "runnable"]),
    "code/pendulum_sim.py": ("code", "Pendulum RK4 sim", ["python", "simulation", "rk4", "runnable"]),
    "code/wave_equation_1d.py": ("code", "1-D wave equation solver", ["python", "numpy", "simulation", "pde", "runnable"]),
    "code/kepler_orbits.py": ("code", "Kepler orbit solver", ["python", "simulation", "kepler", "runnable"]),
    "code/ising_2d.py": ("code", "2-D Ising Monte Carlo", ["python", "numpy", "simulation", "stat_mech", "runnable"]),
    "code/blackbody_fit.py": ("code", "Blackbody temperature fit", ["python", "numpy", "fitting", "planck", "runnable"]),
    "code/nuclear_binding.py": ("code", "Semi-empirical mass formula", ["python", "nuclear", "binding_energy", "runnable"]),
    "code/logistic_map.py": ("code", "Logistic map chaos demo", ["python", "chaos", "bifurcation", "runnable"]),
    "code/heat_equation_1d.py": ("code", "1-D heat equation solver", ["python", "numpy", "pde", "diffusion", "runnable"]),
    "scripts/build_corpus_assets.py": ("tool", "Corpus asset/data generator", ["python", "generator", "deterministic"]),
    "scripts/build_manifest.py": ("tool", "Manifest/index generator", ["python", "generator"]),
    "schemas/record.schema.json": ("schema", "Generic record schema", ["json_schema"]),
    "schemas/dataset.schema.json": ("schema", "Dataset record schema", ["json_schema"]),
    "schemas/asset.schema.json": ("schema", "Asset metadata schema", ["json_schema"]),
    "schemas/transcript.schema.json": ("schema", "Transcript segment schema", ["json_schema"]),
    "schemas/manifest.schema.json": ("schema", "Manifest schema", ["json_schema"]),
}

TEXT_EXT = {".md", ".json", ".jsonl", ".tsv", ".srt", ".vtt", ".html", ".py"}

entries = []
for path in sorted(ROOT.rglob("*")):
    if not path.is_file():
        continue
    rel = path.relative_to(ROOT).as_posix()
    if rel in ("manifest.json", "index.tsv"):
        kind, title, features = META.get(rel, ("index", rel, []))
    else:
        kind, title, features = META.get(rel, ("file", rel, []))
    refs = set()
    text = ""
    if path.suffix in TEXT_EXT:
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            text = ""
        refs.update(CITE_RE.findall(text))
        refs.update(RID_RE.findall(text))
    # file-level record id: PHYS-FILE-<slug>
    slug = re.sub(r"[^A-Za-z0-9]+", "-", rel).strip("-").upper()[:48]
    fid = f"PHYS-FILE-{slug}"
    entries.append({
        "path": rel,
        "record_id": fid,
        "kind": kind,
        "title": title,
        "features_tested": features,
        "record_refs": sorted(refs),
        "schema": "schemas/manifest.schema.json" if rel == "manifest.json" else None,
    })

manifest = {
    "corpus": "rama-physics-test-corpus",
    "version": "1.0.0",
    "generated": "2026-11-28",
    "description": "Comprehensive deterministic fixture corpus for testing Rama AI token streaming, structured extraction, rich rendering (LaTeX, tables, charts, images, transcripts, graphs), across all supported formats.",
    "marker_conventions": {
        "epistemic_callouts": "> **[VERIFIED LAW]** | > **[DERIVED]** | > **[APPROXIMATION]** | > **[CONTESTED]** | > **[OPEN QUESTION]**",
        "citation_anchor": "[[cite:RECORD_ID]] inline; resolved against datasets/* record_ids and PHYS-ART-* article ids",
        "record_metadata_block": "HTML-comment-style '> **record_id:**' header fields in articles",
    },
    "citation_anchor_syntax": "[[cite:<record_id>]]",
    "files": entries,
}
(ROOT / "manifest.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

with (ROOT / "index.tsv").open("w", encoding="utf-8") as f:
    f.write("path\trecord_id\tkind\ttitle\tfeatures\trefs_count\n")
    for e in entries:
        f.write("\t".join([
            e["path"], e["record_id"], e["kind"], e["title"].replace("\t", " "),
            ";".join(e["features_tested"]), str(len(e["record_refs"])),
        ]) + "\n")

print(f"manifest.json + index.tsv written: {len(entries)} files")
