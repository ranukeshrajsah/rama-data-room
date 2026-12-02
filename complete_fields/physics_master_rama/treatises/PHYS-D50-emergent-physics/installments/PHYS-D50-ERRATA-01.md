---
title: "PHYSICS DOMAIN 50 — EMERGENT PHYSICS AND COMPLEX SYSTEMS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D50-emergent-physics/installments/PHYS-D50-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D50
department: "X — Advanced Frontiers and Emerging Physics"
domain_number: 50
version: "1.1 (errata series, ERRATA-01)"
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
protocol: "standards/STANDARDS_ADDENDUM.md S4 — corrections are"
---
# PHYSICS DOMAIN 50 — EMERGENT PHYSICS AND COMPLEX SYSTEMS

```
DOCUMENT ID:            PHYS-D50
DEPARTMENT:             X — Advanced Frontiers and Emerging Physics
DOMAIN NUMBER:          50
DOCUMENT TYPE:          Treatise — ERRATA INSTALLMENT (dated corrections)
VERSION:                1.1 (errata series, ERRATA-01)
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
PROTOCOL:               standards/STANDARDS_ADDENDUM.md S4 — corrections are
                        dated notes, never silent edits to audited prose
SOURCE AUDIT:           audit/PHYS-D50_AUDIT.md (E1–E12, verdict
                        AUDITED_WITH_FLAGS)
BIBLIOGRAPHY RECORD:    audit/BIBLIOGRAPHY_GAPS_RESOLVED.md (second pass,
                        B137–B152)
COMPLETION STATUS:      ERRATA APPLIED — ready for re-audit
```

**Purpose.** This file applies the audit's recommended corrections (ERRATA
E1–E12) as dated, verifiable notes. **No installment prose has been rewritten**;
each entry records the original claim, its location, the correct value with
derivation/verification, the evidence level, and the affected file. Readers
should treat the corrected values below as authoritative over the printed
installment text.

---


![PHYS-D50 Emergent Physics and Complex Systems: 2-D bond percolation p=0.55 — spanning cluster (green)](assets/plots/percolation.png) <!-- asset:PHYS-D50-percolation.png -->
## ERRATA-01 — dated corrections (2026-11-24)

### E1 — 3D percolation exponent γ (Inst-03 §4.3.2; echoed Inst-03 summary)

- **Original claim:** Inst-03 §4.3.2 lists 3D percolation exponents
  "β ≈ 0.405, γ ≈ 1.96, ν ≈ 0.875, τ ≈ 2.18" (Level B; [D50-B39]); the same
  tuple is repeated in Inst-03's Part-15 summary line ("approximate
  (β≈0.405, γ≈1.96, ν≈0.875, τ≈2.18)").
- **Location:** `installments/PHYS-D50-Inst-03.md` §4.3.2 (approx. line 342)
  and the closing summary (approx. line 453).
- **Correction:** γ ≈ **1.80** (accepted range 1.80–1.82). The printed 1.96 is
  inconsistent with the hyperscaling relation 2β + γ = dν that the same
  section states: with β ≈ 0.405–0.42 and ν ≈ 0.875–0.88 in d = 3,
  γ = 3ν − 2β ≈ 2.625 − 0.81 ≈ **1.81**; literature compilations
  (Stauffer–Aharony class) give γ ≈ 1.80, β ≈ 0.405–0.42, ν ≈ 0.875–0.88,
  τ ≈ 2.18. β, ν, τ as printed are acceptable; only γ is wrong.
- **Cross-check:** Inst-11 §13.9.3 Table 13.9.3 already prints γ ≈ 1.80 —
  the treatise is now internally consistent with this erratum.
- **Evidence level:** Level B (numerical percolation exponents; no exact 3D
  solution).
- **Affected file:** `installments/PHYS-D50-Inst-03.md` (read with this
  correction); `plan/BIBLIOGRAPHY.md` unchanged ([D50-B39] supports it).

### E2 — Directed-percolation β exponent, 1+1 dimensions (Inst-09 §10.1.2)

- **Original claim:** Inst-09 §10.1.2 gives "directed percolation (DP) …
  exponents (β ≈ 0.58, ν_∥ ≈ 1.73 in 1+1 dimensions)"; echoed in Inst-09's
  summary ("DP exponents β≈0.58, ν_∥≈1.73 (1+1d)").
- **Location:** `installments/PHYS-D50-Inst-09.md` §10.1.2 (approx. line 182)
  and summary (approx. line 423).
- **Correction:** for **(1+1)-dimensional** DP the correct values are
  **β ≈ 0.2765** (≈0.276486) and **ν_∥ ≈ 1.7338** (the printed ν_∥ ≈ 1.73 is
  already correct). The printed β ≈ 0.58 is the **(2+1)-dimensional** DP value
  — a mixed-dimension pairing. State dimension explicitly: β ≈ 0.2765,
  ν_∥ ≈ 1.73 for 1+1D; β ≈ 0.58 belongs to 2+1D.
- **Evidence level:** Level B (high-precision numerical exponent
  compilations).
- **Affected file:** `installments/PHYS-D50-Inst-09.md` (read with this
  correction).

### E3 — Flocking transition is NOT an absorbing-state transition (Inst-10 §11.2.3)

- **Original claim:** Inst-10 §11.2.3 states absorbing-state transitions are
  "the unifying concept for epidemic extinction, percolation thresholds,
  flocking transitions, and directed percolation," and parenthetically claims
  the flocking transition "is an absorbing-state transition (the disordered
  phase is absorbing in the Toner–Tu sense)."
- **Location:** `installments/PHYS-D50-Inst-10.md` §11.2.3 (approx. line 128).
- **Correction:** the Vicsek/Toner–Tu flocking transition has **no absorbing
  state** — the disordered phase remains dynamically active (particles keep
  moving and colliding; no configuration is trapped). It is a
  nonequilibrium phase transition with spontaneous breaking of rotational
  symmetry (continuous vs weakly first-order depending on update protocol —
  the order of the Vicsek transition is itself debated). Remove "flocking
  transitions" from the absorbing-state list and delete the "absorbing in
  the Toner–Tu sense" parenthetical; the correct unifying statement is that
  flocking is a *driven, non-equilibrium symmetry-breaking* transition
  distinct in class from DP/absorbing-state transitions, though it shares
  the order-parameter/critical-scaling vocabulary.
- **Evidence level:** Level A for the absence of an absorbing state
  (definition-level); Level C for transition order.
- **Affected file:** `installments/PHYS-D50-Inst-10.md` (read with this
  correction). Related Inst-11 §11.2 summary language inherits the fix.

### E4 — Watts–Strogatz clustering coefficient: inconsistent conventions (Inst-02 §2.5.1; Inst-03 WS paragraph; Inst-05 §5.3.3)

- **Original claims:**
  1. Inst-02 §2.5.1 worked example: "K = 6 (each node connected to 3 nearest
     neighbors on each side, degree 12)" — self-contradictory (3 per side ⇒
     degree 6 under the WS convention degree = 2K). It prints
     C(0) = 3(K−2)/[4(K−1)] = 3(4)/[4(5)] = 0.60, which corresponds to
     **degree 6**, not the stated degree 12.
  2. Inst-03 (WS paragraph, approx. line 294) prints
     "C(0) = 3(K−2)/[4(K−1)]" while defining K as neighbors **per side**
     (degree 2K) — the formula is only correct when K denotes the **total
     degree**; under the stated per-side convention it is wrong.
  3. Inst-05 §5.3.3 prints a third formula, C(0) = 3(K−1)/(K+1), which
     exceeds 1 for any K > 1 — impossible for a clustering coefficient.
- **Locations:** `installments/PHYS-D50-Inst-02.md` §2.5.1 (approx. line 57);
  `installments/PHYS-D50-Inst-03.md` WS paragraph (approx. line 294);
  `installments/PHYS-D50-Inst-05.md` §5.3.3 (approx. line 153).
- **Correction (degree-consistent):** let d = degree = 2K_side. Direct count
  on the ring lattice (each node joined to K_side nearest neighbors on each
  side) gives

  **C(0) = 3(d − 2) / [4(d − 1)] = 3(K_side − 1) / [2(2K_side − 1)]**

  - Degree 12 (K_side = 6): C(0) = 30/44 = 15/22 ≈ **0.682** (not 0.60).
  - Degree 6 (K_side = 3): C(0) = 12/20 = **0.60** — the printed 0.60 is the
    degree-6 value; the worked example's parameterization must be made
    consistent (either degree 6 throughout, or degree 12 with C(0) ≈ 0.68).
  - The correct formula to print is 3(d−2)/[4(d−1)] in degree d, or
    3(K−1)/[2(2K−1)] in per-side K — **not** 3(K−1)/(K+1) (§5.3.3, delete)
    and not 3(K−2)/[4(K−1)] under a per-side K convention.
  - L(0) ≈ N/(2K) ≈ 83 in the example is consistent with degree 12; keep it
    only under the degree-12 parameterization.
- **Evidence level:** Level A (exact combinatorial result).
- **Affected files:** Inst-02, Inst-03, Inst-05 (all read with this
  correction).

### E5 — Turing unstable-band edge (Inst-04 §4.5.1, Worked Example 4.1)

- **Original claim:** with h(k²) = 10k⁴ − 8.5k² + 0.18, the installment
  claims the unstable band extends to "k_max² ≈ 1.21" and "wavelength ≳ 5.7
  length units"; the displayed band-edge formula actually evaluates the
  *lower* edge; the σ₊ display
  "[−(−5.175)+√(5.175²+4·1.626)]/2" is malformed.
- **Location:** `installments/PHYS-D50-Inst-04.md` §4.5.1 (approx. line 65)
  and Figure 4.1 caption / summary line (approx. line 204).
- **Correction:** solving 10k⁴ − 8.5k² + 0.18 = 0 gives
  k² = [8.5 ± √(8.5² − 4·10·0.18)]/20 = [8.5 ± √65.05]/20, i.e.
  **k² ∈ (0.0217, 0.828)** — lower edge ≈ 0.0217, **upper edge k_max² ≈ 0.828**
  (not 1.21). Shortest amplified wavelength λ_min = 2π/√0.828 ≈ **6.9** length
  units (not ≈5.7); longest ≈ 2π/√0.0217 ≈ 42.7. Core results stand:
  Turing conditions, k_c² = 0.425, λ_c ≈ 9.64, σ_max ≈ 0.30, stable root
  σ₋ ≈ −5.5. The dispersion roots are correctly σ₊ ≈ 0.30, σ₋ ≈ −5.5; only
  the printed intermediate algebra was garbled.
- **Evidence level:** Level A (algebra on the stated worked example).
- **Affected file:** `installments/PHYS-D50-Inst-04.md` (read with this
  correction).

### E6 — Unfinished voter-model consensus-time placeholder (Inst-03 §4.4.3)

- **Original claim:** Inst-03 §4.4.3 contains the literal unfinished text
  "on a complete graph of N voters, mean consensus time ~ N ln N / something…"
- **Location:** `installments/PHYS-D50-Inst-03.md` §4.4.3 (approx. line 372).
- **Correction (supplied result):** via the voter-model/coalescing-random-walk
  duality already stated in the same paragraph, consensus times scale as:
  - **Complete graph:** Θ(N) — the opinion density is an unbiased martingale
    with O(1/N) per-step variance over an O(1) density range, giving
    absorption in O(N) updates (for the symmetric two-state model the mean
    consensus time is linear in N; exact prefactor depends on update
    convention, e.g., ≈ N·[−p ln p − (1−p) ln(1−p)]-type expressions for
    biased initial fractions).
  - **1D ring:** Θ(N²) — domain walls perform annihilating random walks;
    the printed "~ N²" is correct.
  - **2D lattice:** Θ(N log N) with logarithmic corrections (diffusive
    clustering of coalescing walks).
  - **d ≥ 3 / well-mixed:** Θ(N) (mean-field).
  The placeholder sentence should read: "on a complete graph of N voters,
  mean consensus time is Θ(N) — linear, not N ln N."
- **Evidence level:** Level A (exact/rigorous results for voter model;
  Liggett's program).
- **Affected file:** `installments/PHYS-D50-Inst-03.md` (read with this
  correction).

### E7 — SFI proceedings title/year (Inst-01 §2.4.1; carried in Inst-04/05 headers)

- **Original claim:** Inst-01 §2.4.1 lists "(*Evolution of Complexity*,
  1985; *The Santa Fe Institute Papers in the Emerging Sciences of
  Complexity*, 1988)."
- **Location:** `installments/PHYS-D50-Inst-01.md` §2.4.1 (approx. line 248);
  errata-forward notes in Inst-04/Inst-05 headers.
- **Correction:** the 1985 SFI workshop volume was published in 1988 under
  the title ***Emerging Syntheses in the Sciences of Complex Systems***
  (SFI Studies on the Sciences of Complexity, Addison-Wesley, 1988 = **B123**).
  Neither printed title is correct: "Evolution of Complexity" is not the
  volume title, and "The Santa Fe Institute Papers in the Emerging Sciences
  of Complexity" is misremembered. The correct citation is B123 alone.
- **Evidence level:** Level A (bibliographic record).
- **Affected file:** `installments/PHYS-D50-Inst-01.md` (read with this
  correction); bibliography B123 already carries the erratum note.

### E8 — Bibliography gap-fill header (plan/BIBLIOGRAPHY.md)

- **Original claim:** section header read "Gap-fill additions (B96–B134)"
  while the section contained B135–B136.
- **Correction applied:** header now reads "Gap-fill additions (B96–B152;
  verified 2026-11-24 audit + errata pass)"; B137–B152 appended for the §15.4
  un-keyed works (see `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` second pass).
- **Evidence level:** n/a (editorial).
- **Affected file:** `plan/BIBLIOGRAPHY.md` (fixed in place; plan files are
  not installment prose).

### E9 — ESS second-order condition notation (Inst-05 §5.7.5)

- **Original claim:** Inst-05 §5.7.5 prints the ESS condition as "f(x̂) ≥
  f(x) for all x, with strict inequality unless x = x̂, and if equality holds
  then f(x̂, y) > f(x, y)" — the second clause is garbled.
- **Location:** `installments/PHYS-D50-Inst-05.md` §5.7.5 (approx. line 309).
- **Correction (Maynard Smith ESS definition):** strategy x̂ is an ESS iff,
  for every alternative strategy y ≠ x̂: (i) f(x̂, x̂) > f(y, x̂) — x̂ earns
  strictly more against itself than y does against x̂; or (ii) in the
  tie case f(x̂, x̂) = f(y, x̂), the second-order condition
  **f(x̂, y) > f(y, y)** holds — x̂ does better against the mutant y than y
  does against itself, so y cannot invade. The printed "f(x̂, y) > f(x, y)"
  should be read as f(x̂, y) > f(y, y).
- **Evidence level:** Level A (standard definition; [D50-B18], [D50-B59],
  [D50-B60]).
- **Affected file:** `installments/PHYS-D50-Inst-05.md` (read with this
  correction).

### E10 — Equation-index numbering convention (accepted deviation)

- **Audit item:** equations are catalogued by §5.x section references rather
  than "Eq. D50-m.k" numbers (Inst-11 §13.2 documents this).
- **Disposition:** **ACCEPTED** as a documented deviation — renumbering
  hundreds of inline equations would introduce more error than it removes.
  Optional future work: append an Eq. D50-m.k ↔ §5.x mapping table.
- **Evidence level:** n/a (editorial).

### E11 — §15.4 un-keyed works → keys B137–B152 (RESOLVED)

- **Audit item:** Inst-11 §15.4 listed 14 works named in installments but
  lacking bibliography keys.
- **Resolution:** all 14 items verified via publication records and keyed in
  `plan/BIBLIOGRAPHY.md` as **B137–B152** (16 keys; multi-work items share
  cluster keys at B147 quantum-many-body and B151 quantum-games, per
  precedent of combined entries such as B41). Review citations supplied for
  the four flagged gaps: Krylov/operator growth → Parker et al., PRX 9:041017
  (2019) [B147]; ML-augmented ABMs → Ale Ebrahim Dehkordi et al., JASSS
  26(1):9 (2023) [B148]; digital twins → Grieves white paper (2014) [B149];
  wave-pinning → Mori, Jilkine & Edelstein-Keshet, Biophys. J. 94:3684
  (2008) [B152].
- **Verification corrections discovered during keying** (documented in
  `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md`): Dorigo ACO year is 1996 not 1997;
  the ETH precursor is J. M. Deutsch (not David Deutsch); §15.4's
  "Huse, Oganesyan & Chandran, PRB 88:014206" misattributes authorship —
  corrected to Huse, Nandkishore & Oganesyan, PRB 90:174202 (2014).
- **Evidence level:** bibliographic (all entries verified against publisher/
  index records).
- **Affected files:** `plan/BIBLIOGRAPHY.md` (keys appended);
  `installments/PHYS-D50-Inst-11.md` §15.4 remains as historical record —
  treat items 1–14 + wave-pinning as resolved by B137–B152.

### E12 — Accepted deviations (no action required)

- Cumulative word count 86,604 vs 75,000 target (+15.5%) — ACCEPTED
  (documented in TOC allocation and Inst-11 header).
- Glossary ~110 terms vs ~300 specified — ACCEPTED as functional-complete;
  expansion recommended as future installment, not blocking.
- Scientist table ~70 vs ~80 metadata names — ACCEPTED (self-documented in
  Inst-11 §13.7 note).
- Inst-11 allocation overrun — same root cause as word count; ACCEPTED.

---

## Re-audit checklist for the next audit pass

1. Verify E1–E7 corrections against the cited literature (all Level A–B).
2. Confirm B137–B152 entries resolve and match `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md`.
3. Confirm no installment prose was silently edited (S4) — this file +
   `plan/BIBLIOGRAPHY.md` + `00_metadata.json` are the only changed files.
4. Status upgrade path: with E1–E11 applied, the treatise is ready for
   re-audit toward clean `audited`.

## SESSION CONTINUITY RECORD (errata installment)

- ERRATA-01 created 2026-11-24 applying audit E1–E12 from
  `audit/PHYS-D50_AUDIT.md`.
- `plan/BIBLIOGRAPHY.md` extended B136 → B152; header corrected.
- `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` second pass appended.
- `00_metadata.json` status remains `audited_with_flags`, annotated
  "errata applied, ready for re-audit."
- No installment prose modified (S4 compliance).
