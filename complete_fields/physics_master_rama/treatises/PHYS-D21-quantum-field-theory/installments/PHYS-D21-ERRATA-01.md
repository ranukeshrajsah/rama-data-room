---
title: "PHYSICS DOMAIN 21 — QUANTUM FIELD THEORY — ERRATA 01"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D21-quantum-field-theory/installments/PHYS-D21-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D21
errata_number: 01
date: 2026-11-24
trigger: Independent audit per standards/AUDIT_PROMPT.md
---
# PHYSICS DOMAIN 21 — QUANTUM FIELD THEORY — ERRATA 01

```
DOCUMENT ID:            PHYS-D21
ERRATA NUMBER:          01
DATE:                   2026-11-24
TRIGGER:                Independent audit per standards/AUDIT_PROMPT.md
                         (audit/PHYS-D21_AUDIT.md, findings A-1, A-2,
                         A-3, D-1)
PROTOCOL:               S4 — corrections issued as dated errata;
                         installment prose is NOT silently rewritten
STATUS:                 ACTIVE — supersedes the flagged passages
                         listed below
```

This errata installment records corrections to the PHYS-D21 treatise identified by the independent audit. Readers should apply these corrections in place of the flagged text. Installment files remain unmodified per S4 protocol.

---


![PHYS-D21 Quantum Field Theory: Harmonic oscillator wavefunctions ψ₀,ψ₁,ψ₂](assets/plots/sho_psi.png) <!-- asset:PHYS-D21-sho_psi.png -->
## ERRATA-01.1 — Unruh temperature numerical value (MAJOR; audit finding A-1)

**Locations:** PHYS-D21-Inst-07.md §6.8.1; PHYS-D21-Inst-10.md §10.8.1.

**Incorrect text:** "an accelerated observer sees a thermal bath at $T = \hbar a/(2\pi k_B c) \approx 40\,\mu\text{K}\times(a/10^{20}\,\text{m/s}^2)$".

**Correction:** The formula $T = \hbar a/(2\pi k_B c) \approx 4.05\times10^{-21}\,\text{K}\times(a/1\,\text{m/s}^2)$ is correct; the numerical evaluation was wrong by ~10⁴. For $a = 10^{20}$ m/s², $T \approx 0.4$ K. Equivalently, $T \approx 40\,\mu$K corresponds to $a \approx 10^{16}$ m/s². The Hawking temperature quoted in the same passages ($T_H \approx 6.2\times10^{-8}$ K for $M = M_\odot$) is correct and unchanged.

**Verification:** Direct evaluation of $\hbar/(2\pi k_B c) = 4.05\times10^{-21}$ K·s²/m.

## ERRATA-01.2 — R-ratio quark-threshold description (MINOR; audit finding A-2)

**Location:** PHYS-D21-Inst-08.md, added paragraph in §8.2.1.

**Incorrect text:** "below the charm threshold R ≈ 2 (u, d only), jumps to ≈ 4 at the charm threshold, ≈ 10/3 with three colors and fractional charges".

**Correction:** At leading order $R = 3\sum_f Q_f^2$ (color factor 3 included): $R \approx 5/3$ for u,d only; $R \approx 2$ for u,d,s; $R \approx 10/3$ adding c; $R \approx 11/3$ adding b; $R \approx 5$ with all six flavors. The threshold jumps are confirmed by data; the "≈ 4 at charm" phrasing conflates the charm and bottom contributions.

**Verification:** PDG [D21-B67] R-ratio compilation.

## ERRATA-01.3 — Minimal-model central charge formula (MINOR; audit finding A-3)

**Location:** PHYS-D21-Inst-05.md §5.8.3.

**Incorrect text:** "$c = 1 - 6(p-p')^2/[p(p'-p)\cdots]$ — concretely $c = 1 - 6(p-q)^2/(pq)$ for coprime p > q ≥ 2".

**Correction:** Delete the garbled first expression. The correct formula is $c = 1 - 6(p-q)^2/(pq)$ for the unitary minimal model $M(p,q)$ with coprime $p > q \ge 2$.

**Verification:** Belavin–Polyakov–Zamolodchikov [D21-B56]; Di Francesco [D21-B83].

## ERRATA-01.4 — Malformed pseudo-citations (MINOR; audit finding D-1)

**Locations and corrections:**
- Inst-07 §6.7.1: "[D21-B39-adjacent; lattice QCD collaborations B91]" → Wilson's lattice gauge theory is cited via [D21-B91] (lattice QCD collaborations); no dedicated bibliography entry exists (documented gap, Inst-12).
- Inst-07 §6.7.2 and Inst-09 §9.6.1: "[D21-B42-adjacent computation → D42]" / "[D21-B42-adjacent D42]" → computational implementation is domain D42; bibliography support via [D21-B91] and [D21-B55].
- Inst-07 §6.8.1: "[D21-B74-adjacent → D46]" → curved-spacetime QFT is supported by [D21-B74] (Weinberg QTF III); quantum-gravity interface deferred to D46.
- Inst-08 §8.8.2 (×2): "[D21-B41-adjacent D41]" → experimental methods/statistics are domain D41; bibliography support via [D21-B67] (PDG).
- Inst-02: "Schweber-adjacent histories [D21-B87]" → reads correctly as Schweber [D21-B87].
- Inst-10 §11.8: "(D45-adjacent)" → accelerator physics cross-reference; not a citation.

All intended references resolve to existing bibliography keys B1–B95 or documented domain cross-references; no new keys are required.

---

## SESSION CONTINUITY RECORD — ERRATA

```
ERRATA:                PHYS-D21-ERRATA-01
DATE:                  2026-11-24
STATUS:                COMPLETE — all audit findings dispositioned
FINDINGS ADDRESSED:    A-1 Unruh temperature (MAJOR — corrected);
                       A-2 R-ratio description (MINOR — corrected);
                       A-3 minimal-model c formula (MINOR —
                       corrected); D-1 malformed pseudo-citations
                       (MINOR — normalized)
FINDINGS WAIVED:       C-1 word-count shortfall (~63k vs 80k
                       target; within ~50k–100k band, all TOC
                       parts covered — documented waiver);
                       E-1/E-2/E-3 depth compressions (survey-level
                       per TOC deferrals; functional archive)
BIBLIOGRAPHY:          10 documented gaps unchanged (Inst-12);
                       no new keys invented
NEXT ACTION:           Write audit/PHYS-D21_REAUDIT.md; update
                       00_metadata.json audit history; set status
                       complete_audited.
```
