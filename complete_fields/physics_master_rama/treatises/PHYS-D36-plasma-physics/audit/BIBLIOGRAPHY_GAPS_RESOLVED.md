---
title: "PHYS-D36 — BIBLIOGRAPHY GAP RESOLUTION AUDIT"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D36-plasma-physics/audit/BIBLIOGRAPHY_GAPS_RESOLVED.md
document_type: treatise
last_reviewed: 2026-11-24
date: "2026-11-24 · **Scope:** `plan/BIBLIOGRAPHY.md` · **Inputs:** `00_metadata.json` known_limitations; SESSION CONTINUITY RECORDs of `installments/PHYS-D36-Inst-01.md` through `PHYS-D36-Inst-05.md`."
---
# PHYS-D36 — BIBLIOGRAPHY GAP RESOLUTION AUDIT

**Date:** 2026-11-24 · **Scope:** `plan/BIBLIOGRAPHY.md` · **Inputs:** `00_metadata.json` known_limitations; SESSION CONTINUITY RECORDs of `installments/PHYS-D36-Inst-01.md` through `PHYS-D36-Inst-05.md`.

## Method

Named-but-uncited works were collected by (i) reading the continuity records' "citation keys used" notes and forward-coverage lists, and (ii) grepping all five installment files for proper names attached to specific laws/models/theorems that lacked a dedicated bibliography entry. Each candidate was verified via web search against publisher records (IOPscience, APS, AGU/Wiley DOI pages, ADS, publisher sites). No entry was fabricated; unverifiable items are marked below.

## Gaps identified and resolution

| Gap item (as named in installments) | Resolution |
|---|---|
| Troyon β-limit (§5.5.2, Inst-04) — cited only to textbooks/review | **Added B81** — Troyon et al., *Plasma Phys. Control. Fusion* 26 (1984), 209–233. Verified. |
| H-mode discovery (Inst-02 §2.4.7; cited to B48+B74) | **Added B82** — Wagner et al., *Phys. Rev. Lett.* 49 (1982), 1408–1412. Verified (8 Nov 1982). |
| Sweet–Parker reconnection ("Sweet–Parker 1957" in §6.5.2) — only Sweet 1958 (B16) and Petschek (B17) existed; Parker's half of the rate uncited | **Added B83** — Parker, *J. Geophys. Res.* 62 (1957), 509–520. Verified. |
| Mariner 2 solar-wind confirmation (Inst-01 §2.3.2, Inst-05 §6.5.3) | **Added B84** — Neugebauer & Snyder, *Science* 138 (1962), 1095–1097. Verified. |
| Van Allen belts (Inst-01 §2.3.1, cited to B41 textbook) | **Added B85** — Van Allen & Frank, *Nature* 183 (1959), 430–434. Verified. |
| Tokamak program / T-3 era (cited only to B76 review of fusion history) | **Added B86** — Artsimovich, *Nuclear Fusion* 12 (1972), 215–252. Verified. |
| Plasmoid instability ("Shibata & Tanuma 2001; Loureiro et al. 2007" in §6.5.2) | **Added B87** — Loureiro, Schekochihin & Cowley, *Phys. Plasmas* 14 (2007), 100703. NOTE: the correct Loureiro plasmoid paper is in *Physics of Plasmas* (not PRL as a secondary citation might suggest); Samtaney et al., *PRL* 103 (2009), 105004 is the companion numerical paper (not added — flag for Part 7 if needed). |
| Turbulent reconnection ("Lazarian & Vishniac 1999; Kowal et al.") | **Added B88, B89** — ApJ 517 (1999) 700–718 and ApJ 700 (2009) 63–85. Verified. |
| Plasmoid-induced / fractal reconnection ("Shibata & Tanuma 2001") | **Added B90** — *Earth, Planets and Space* 53 (2001), 473–482. Verified. |
| Substorm models Nagy/Lui/Baker (§6.5.4, attributed "Nagy 1971; Lui 1996; Baker 1996") | **Added B91 (Lui synthesis, JGR 96, 1991, 1849–1856)** and **B92 (Baker NENL model review, JGR 101(A6), 1996, 12975–13010)**. Verified. See skipped items below for the Nagy and Lui-1996 specifics. |
| Auroral Alfvén-wave acceleration ("Hasegawa 1976; Lysak & Song 2003") | **Added B93** — Lysak & Song, *JGR* 108 (A4) (2003). Hasegawa 1976 specific paper could not be verified — see skipped. |
| Neoclassical transport / Pfirsch–Schlüter (§5.4.2, Inst-04) | **Added B94** — Pfirsch & Schlüter MPI Report PI/PA/7/62, München (1962). Verified as report (the 1961 Nucl. Fusion citation sometimes seen is the conference-report version; the MPI report is the canonical archival source). |
| Wendelstein 7-X (Inst-02 §2.5.1, cited only to textbooks + B78) | **Added B95** — Klinger et al., *Nuclear Fusion* 59 (2019), 112004. Verified. |
| IPB98(y,2) confinement scaling (§5.5.3, cited to B23+B74) | **Added B96** — ITER Physics Basis Chapter 2, *Nuclear Fusion* 39 (1999), 2175–2249. Verified; this is the canonical published source of IPB98(y,2). |
| B74 "A review of H-mode energy confinement scaling" (vague; venue flagged "(verify)" at Stage 4) | Partially resolved: **Added B97** (Greenwald et al., *Nucl. Fusion* 28 (1988), 2199–2207 — "A new look at density limits in tokamaks," the Greenwald-limit paper) and **B98** (Maggi et al., PPCF 63 (2021), ITPA H-mode database). B74's exact claimed title remains unverified as written — see below. |
| Stage-1/metadata known_limitations: "Bibliography entries 71–80 need venue verification at Stage 4" | NOT resolved by this task (Stage-4 work by design). Flagged again; entries 71–80 left untouched per continuity rules (Tier-4, historical/institutional claims only). |

## Skipped items — unverified, do not cite

- **"Nagy model (1971)"** substorm onset via ballooning/interchange of the current sheet: the specific Nagy et al. JGR paper could not be located/verified via search. Lui's 1991 synthesis (B91) and the review literature in B43/B64 cover the model space; treat the "Nagy 1971" attribution as **unverified — do not cite** until a primary is found.
- **"Lui model (1996)"** tearing-mode substorm onset: Lui's canonical substorm paper is the 1991 synthesis (B91). A 1996 Lui et al. tearing-instability substorm paper was not verified. **Unverified — do not cite**; B91 is the safe Lui attribution.
- **"Baker model (1996)"** near-Earth neutral line: resolved — Baker et al. JGR 101(A6) 1996 (B92) is the NENL-model review; Baker & McPherron's Rev. Geophys. 1997 synthesis was seen in citations but its exact bibliographic record was not independently confirmed in this pass (B92 suffices).
- **Hasegawa 1976 auroral Alfvén-wave acceleration**: multiple papers exist by Hasegawa on Alfvén-wave–particle interactions, but the specific 1976 auroral-acceleration citation in §6.5.5 could not be pinned to a verified venue. Lysak & Song (B93) is verified and covers the same physics. **Hasegawa 1976 specific — unverified; do not cite.**
- **Sonnerup 1979** "Magnetic field reconnection" chapter: secondary citations give inconsistent volume numbering (Solar System Plasma Processes, North-Holland 1979 / LNP 132). Not verified to a stable venue — **unverified — do not cite**; B16/B17/B83 and B91/B92 carry the needed claims.
- **Mandt, Sonnerup & Pontius 1994 GRL** (Hall-reconnection/MFT origin): strongly suggested by secondary literature but not verified in this pass — **unverified — do not cite** pending check; flag for Part 7 reconnection section.
- **B74 as written** ("Greenwald et al., 'A review of H-mode energy confinement scaling,' Nuclear Fusion / ITPA scaling reports"): no single paper matching this title/venue was verified. Greenwald's verified work is the density-limit paper (B97); H-mode confinement scaling is covered by IPB98(y,2) (B96) and the ITPA database (B98). Recommend Stage-4 either repoint B74 or drop it in favor of B96/B98.
- **Budker original ICF memoranda (1970–1972)**: already covered by B80 (Tier-4 archival); no public bibliographic record to verify — left as B80 with existing Stage-4 flag.
- **Shiva/Nova, PLT, JT-60U, TFTR D-T, ZETA/Z machine, GAMMA 10, TAE C-2U, Helion, Zap**: claims are cited to textbooks/reviews already in the bibliography (B25, B45–B48, B63, B65, B66, B79); no additional named paper was unambiguously required. If Part 8–10 introduce new named results, re-run this audit.

## Remaining gaps (forward-looking)

1. Entries B71–B80 (NRL Formulary; ITER Technical Basis; Sauter top-down; B74; Artsimovich 1962; IAEA proceedings; Spitzer stellarator history; ZETA reports; Budker/LLNL archives) — venue details still pending Stage-4 bibliography compilation, per `00_metadata.json` known_limitations. B74 in particular needs a decision (see skipped list).
2. Part 7+ topics announced in continuity records may name further works (NTM/La Haye, ELM/Unterberg, runaway electrons/Connor-Hastie-Hastie, ITG/TEM gyrokinetic reviews, W7-X Nature 2022 neoclassical-transport result, Samtaney et al. 2009 PRL plasmoid simulations, Mandt et al. 1994 Hall-reconnection MFT paper). These are not yet in any installment — re-audit when Parts 7–10 are written.
3. B93 (Lysak & Song) lacks a verified page range — fill at Stage 4.
4. B98 (Maggi et al. ITPA database) article number/page range not captured — fill at Stage 4.

## Files modified

- `plan/BIBLIOGRAPHY.md` — appended "Stage-3.1 additions" section with entries 81–98 (keys continue the file's numbering; citations will map as [D36-B81]–[D36-B98]).
- `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` — this file.

No installment files or `00_metadata.json` were modified.
