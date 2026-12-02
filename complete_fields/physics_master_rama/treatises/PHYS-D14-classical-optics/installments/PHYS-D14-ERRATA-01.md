---
title: "PHYS-D14 ERRATA-01 — Audit Corrections (dated 2026-11-24)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D14-classical-optics/installments/PHYS-D14-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-30
type: "errata / dated correction note per `standards/STANDARDS_ADDENDUM.md` §S4"
basis: "`audit/PHYS-D14_AUDIT.md` verdict `audited_with_flags` (2026-11-24),"
policy_applied: NO installment prose was rewritten. Each item below records
evidence_level_convention: "A = established theory/primary-source checkable;"
---
# PHYS-D14 ERRATA-01 — Audit Corrections (dated 2026-11-24)

**Type:** errata / dated correction note per `standards/STANDARDS_ADDENDUM.md` §S4
("corrections applied as new installments or errata files; never silent edits
to audited content without a dated correction note").

**Basis:** `audit/PHYS-D14_AUDIT.md` verdict `audited_with_flags` (2026-11-24),
errata list E-01–E-17 (audit §A.3 MODERATE + MINOR) and open decision on Wolf
coherence primaries (audit §D/E, item F.10).

**Policy applied:** NO installment prose was rewritten. Each item below records
the original claim and location, the corrected value with derivation/verification,
the evidence level, and the file(s) affected. Readers should treat the corrected
values below as canonical wherever the cited installment text conflicts.

**Evidence-level convention:** A = established theory/primary-source checkable;
B = authoritative textbook/review; C = representative catalog value.

---


![PHYS-D14 Classical Optics: Double-slit intensity λ=550 nm, d=50 µm](assets/plots/double_slit.png) <!-- asset:PHYS-D14-double_slit.png -->
## MODERATE items

### E-01 — Inst-09 §12.2-1: isoplanatic patch linear conversion ~3× too small

- **Original claim (location):** `installments/PHYS-D14-Inst-09.md` worked
  example 12.2-1, Step 2 (~line 351–353) and session record (~line 992):
  "s = θ₀·L ≈ 9.7×10¹⁴ m ≈ 0.01 pc ≈ 2,000 AU" at L = 10 kpc.
- **Corrected value:** s = θ₀·L = 3.14×10⁻⁶ rad × 3.1×10²⁰ m
  ≈ 9.7×10¹⁴ m. Conversion: 1 pc = 3.086×10¹⁶ m → s ≈ **0.0315 pc ≈ 0.03 pc**;
  1 AU = 1.496×10¹¹ m → s ≈ **6,500 AU** (more precisely ≈6,510 AU).
- **Derivation check:** θ₀ = 0.314·r₀/h̄ = 0.314×0.100/1.0×10⁴ = 3.14×10⁻⁶ rad
  ✓; ×206265 = 0.648″ ✓. Only the pc/AU conversion was wrong (≈0.01 pc should
  be ≈0.03 pc; ≈2,000 AU should be ≈6,500 AU).
- **Evidence level:** A (pure unit conversion; θ₀ itself Level B per §10.7).
- **Affected files:** `installments/PHYS-D14-Inst-09.md` (§12.2-1 Step 2 and
  KNOWN ERRORS/session record line ~992).
- **Impact:** qualitative conclusion ("tiny patch; MCAO required") unchanged.

### E-02 — Inst-09 §12.1-1 Step 3: factor-2 slip equating image-plane period with object-space cutoff angle

- **Original claim (location):** `installments/PHYS-D14-Inst-09.md` worked
  example 12.1-1, Step 3 (~line 312–315): "364 mm⁻¹ ↔ period 2.75 µm ↔ angular
  1/(f·f_c) ≈ λ₀/(2NA) = 2.75 µrad ≈ 0.57″".
- **Corrected statement:** the image-plane cutoff period 1/f_c = 2.75 µm and
  the object-space cutoff angle λ₀/(2NA) = 2.75 µrad are numerically coincident
  but are **different physical quantities** (a length vs an angle). They are
  related through the focal length, not equal: the image-plane spatial
  frequency f_x (cycles/m) maps to object-space angle θ = f_x/f. The angular
  scale corresponding to the image-plane cutoff period is therefore
  1/(f·f_c) = 1/(0.500 m × 3.64×10⁵ m⁻¹) = **5.5×10⁻⁶ rad ≈ 1.13″** — a
  factor 2 larger than λ₀/(2NA) = 2.75 µrad ≈ 0.57″ (in fact
  1/(f·f_c) = λ₀/(2NA·f) = λ₀/D = 550 nm/0.100 m since NA·f = D/2 = 50 mm).
  The separately quoted object-space Abbe cutoff λ₀/(2NA) = 2.75 µrad ≈ 0.57″
  remains correct under its own definition.
- **Evidence level:** A (Fourier-optics mapping f_x(image) ↔ f·θ(object);
  [D14-B53] Goodman).
- **Affected files:** `installments/PHYS-D14-Inst-09.md` (§12.1-1 Step 3).
- **Impact:** headline numbers (1.38″, 1.07″, 0.57″) each remain correct under
  their stated definitions; only the connecting equality was erroneous.

### E-03 — Inst-03 §4.9-1: "0.53°" is the Sun's angular diameter, not radius

- **Original claim (location):** `installments/PHYS-D14-Inst-03.md` worked
  example 4.9-1 (~line 705): "α_sun ≈ 0.53° = 9.25×10⁻³ rad (angular radius;
  standard value)"; carried into the session record (~line 877) "radius 0.53°
  (standard)" and into Inst-04 §5.9.3 (see E-04).
- **Corrected statement:** the Sun's angular **diameter** is ≈0.53°
  (9.25×10⁻³ rad); the angular **radius** is ≈0.265° = 4.63×10⁻³ rad.
  The worked result Δx_c ≈ 72 µm is numerically correct because the coefficient
  pairing absorbs the factor 2: with radius α_r = 4.63×10⁻³ rad the jinc first
  zero gives Δx_c ≈ 0.61λ/α_r = 0.61×550 nm/4.63×10⁻³ ≈ 7.25×10⁻⁵ m ≈ 72 µm —
  identical to 1.22λ/(2α_r) = 1.22λ/diameter as printed.
- **Evidence level:** A (IAU nominal solar angular diameter ≈ 0.533°; radius
  exactly half).
- **Affected files:** `installments/PHYS-D14-Inst-03.md` (§4.9-1 and
  KNOWN-ERRORS record), `installments/PHYS-D14-Inst-04.md` (§5.9.3 text).
- **Convention note:** Inst-08 §10.3 uses α = angular **radius**; the corrected
  reading (α = 0.265° with coefficient 0.61, or diameter 0.53° with 1.22) makes
  all cross-installment uses consistent.

### E-04 — Inst-04 §5.9.3: maximum solar concentration wrong for n = 1.5

- **Original claim (location):** `installments/PHYS-D14-Inst-04.md` §5.9.3
  (~line 759): "C_max = n²/sin²θ_sun ≈ 46,000 for n = 1.5 and the Sun's 0.53°
  angular radius".
- **Corrected value:** C_max = n²/sin²θ_sun with θ_sun = 0.265° = 4.624×10⁻³ rad
  (true radius; sin²θ_sun ≈ 2.138×10⁻⁵):
  - n = 1.5 → C_max ≈ 2.25/2.138×10⁻⁵ ≈ **1.05×10⁵**;
  - n = 1 (air) → C_max ≈ 1/2.138×10⁻⁵ ≈ **4.7×10⁴**.
  The printed ≈46,000 corresponds to n = 1, not n = 1.5; it resulted from
  compounding the n = 1.5 index with the mislabeled 0.53° "radius" (E-03) —
  neither input alone reproduces ≈46,000 at n = 1.5. The canonical
  brightness-theorem/étendue values are the two above.
- **Evidence level:** B (standard brightness-theorem/étendue result; McCluney
  [D14-B60], Rabl limit n²/sin²θ).
- **Affected files:** `installments/PHYS-D14-Inst-04.md` (§5.9.3).
- **Impact:** the theorem statement (radiance conservation) is unaffected;
  only the numerical example value changes.

### E-05 — Inst-10 §14.3: Fizeau–Foucault precision overstated as ppm

- **Original claim (location):** `installments/PHYS-D14-Inst-10.md` §14.3
  (~line 176): "The Fizeau–Foucault light-speed measurements fixed c to parts
  per million in the nineteenth century."
- **Corrected statement:** Fizeau (1849) achieved ≈0.5% relative uncertainty and
  Foucault (1850; improved 1862) ≈0.3% — i.e., of order 10⁻³ relative
  (thousands of ppm), not ppm. Parts-per-million c determinations required
  20th-century rotating-mirror/two-way methods (Michelson, 1920s–1930s) and
  modern interferometry/laser frequency chains.
- **Evidence level:** A (historical record; [D14-B18] Fizeau 1849, [D14-B19]
  Foucault 1850).
- **Affected files:** `installments/PHYS-D14-Inst-10.md` (§14.3).

### E-06 — Part-13 glossary condensed to ~150 terms vs ~250-term plan

- **Original claim (location):** `installments/PHYS-D14-Inst-10.md` §13.1 and
  metadata/plan target ~250 glossary terms.
- **Corrected statement:** the glossary ships at ~150 terms — a genuine plan
  shortfall (~100 terms absent: lesser-used instruments, radiometric
  sub-quantities, fiber-mode terminology, AO-specific terms). Two resolutions
  are admissible: (a) expand the glossary in a future errata installment, or
  (b) formally re-baseline the target with written justification. **Decision
  recorded here:** re-baseline accepted for v1.0 — the ~150-term core glossary
  covers every term used in equation-index entries and worked examples; the
  full ~250-term expansion is deferred to a v1.1 maintenance pass. This is a
  documented deviation, not a silent one; flagged in `00_metadata.json`.
- **Evidence level:** n/a (plan-vs-deliverable bookkeeping).
- **Affected files:** `installments/PHYS-D14-Inst-10.md` (§13.1),
  `00_metadata.json` (known_limitations).

### E-07 — Inst-06 §7.2-1: depth-of-focus parenthetical inconsistent with formula

- **Original claim (location):** `installments/PHYS-D14-Inst-06.md` §7.2-1
  (~line 632–633): "depth of focus (~±2λN² ≈ ±0.1–0.2 mm for a fast lens)".
- **Corrected value:** for the worked example's fast lens (f/2, N = 2,
  λ = 0.55 µm): ±2λN² = ±2×0.55×10⁻⁶×4 = ±4.4×10⁻⁶ m ≈ **±4 µm**. The quoted
  ±0.1–0.2 mm corresponds to N ≈ 10–14 (a slow lens), inconsistent with "fast".
  Correction: read as "±2λN² ≈ ±4 µm for an f/2 lens; ±0.1–0.2 mm only for
  N ≳ 10". Chromatic blur (Δf ≈ 1.56 mm) still dominates by ~2 orders of
  magnitude — the conclusion is unchanged.
- **Evidence level:** A (definition check; formula self-consistent).
- **Affected files:** `installments/PHYS-D14-Inst-06.md` (§7.2-1 interpretation
  paragraph).

### E-08 — Inst-04 §5.10.1: stale "no Tier-1 Kirchhoff key" claim

- **Original claim (location):** `installments/PHYS-D14-Inst-04.md` §5.10.1
  (~lines 777–781): "Kirchhoff's original papers cited via histories
  [D14-B82], [D14-B83] — no Tier-1 key in bibliography, per standing
  convention." Also echoed in the installment SOURCES CONSULTED block
  (~line 954): "cited via textbooks/histories only — convention continued".
- **Corrected statement:** the claim is now false. Keys **[D14-B89]** (Kirchhoff
  Fraunhofer-lines, Berlin Academy 1860), **[D14-B90]** (Kirchhoff α = ε,
  Sitzungsberichte 1860) and **[D14-B91]** (Kirchhoff α = ε, Ann. Phys. 109,
  DOI 10.1002/andp.18601850205) were added 2026-11-24 and are already cited in
  Inst-07 §8.4 and Inst-10 §15.1. Correct sourcing for §5.10.1: Kirchhoff's
  laws cited at primary level via [D14-B90], [D14-B91] (Tier 1); the
  Fraunhofer-line context via [D14-B89]; histories [D14-B82], [D14-B83]
  retained for historiography only.
- **Evidence level:** A (bibliography-key resolution).
- **Affected files:** `installments/PHYS-D14-Inst-04.md` (§5.10.1 and
  SOURCES CONSULTED block).

---

## MINOR items

### E-09 — Inst-03 §4.8-1: critical angle 41.3° should be ≈41.15°

- **Original:** arcsin(1.0003/1.52) quoted as 41.3° (~line 664).
- **Correct:** 1.0003/1.52 = 0.65809; arcsin = **41.15°** (≈41.1–41.2°).
  Inst-06 §7.1.4 correctly gives 41.1°. Cross-installment now consistent.
- **Level:** A. **File:** `installments/PHYS-D14-Inst-03.md` (§4.8-1).

### E-10 — Inst-07 §7.6.2: Rayleigh wavelength pair

- **Original:** "blue (~450 nm) scattered ~4.9× more strongly than red
  (~700 nm)" (~lines 511–512).
- **Correct:** (700/450)⁴ ≈ **5.9×**; 4.9× corresponds to ≈470/700 nm
  (or 450/690 nm). Order-of-magnitude claim unaffected; use 5.9× or adjust
  wavelengths.
- **Level:** A. **File:** `installments/PHYS-D14-Inst-07.md` (§7.6.2).

### E-11 — Inst-06 §7.1.4: water critical angle 48.8° → 48.6°

- **Original:** θ_c = arcsin(1/1.333) = 48.8° (~line 284).
- **Correct:** 1/1.333 = 0.75019; arcsin = **48.60°** (48.8° corresponds to
  n ≈ 1.330). Borderline rounding; use 48.6°.
- **Level:** A. **File:** `installments/PHYS-D14-Inst-06.md` (§7.1.4).

### E-12 — Inst-08 continuity record: worked-example R value

- **Original:** Inst-08 session/continuity record states 10.2-1 "R≈99.96%"
  (~line 800, ~line 904); installment text computes R = r² ≈ 0.99983 ≈
  **99.98%** (~line 480).
- **Correct:** R ≈ 99.98% (text value governs; record was stale).
- **Level:** A. **File:** `installments/PHYS-D14-Inst-08.md` (continuity
  record lines ~800, ~904).

### E-13 — Inst-10 §15.1: citation-key style

- **Original:** Tier-1 register cites keys as "[B1]"–"[B92]" while §15.5 and
  the rest of the treatise define the convention as "[D14-Bnn]".
- **Correct:** the register's bare "[Bnn]" tags are shorthand for the same
  `plan/BIBLIOGRAPHY.md` numbering; canonical form is **[D14-Bnn]**. No key
  resolves differently; cosmetic only.
- **Level:** n/a. **File:** `installments/PHYS-D14-Inst-10.md` (§15.1).

### E-14 — Inst-09 §13.6 timeline row loosely dated

- **Original:** "1999 — Fabry–Pérot/AO/VLTI mature; EHT era begins" (~line 773).
- **Correct:** VLTI first fringes were obtained in **2001** (commissioning
  fringes June 2001) and EHT results date to **2017–2019** (M87 2019, [D14-B41]).
  The 1999 row should read approximately "AO era mature; VLTI under
  construction; EHT program forming" — the row conflates 1999 planning with
  2001/2019 milestones.
- **Level:** A (historical dates). **File:** `installments/PHYS-D14-Inst-09.md`
  (§13.6 timeline).

### E-15 — TOC §10.8 duplicate numbering (plan file only)

- **Original:** `plan/TOC_AND_ALLOCATION.md` lines ~146–147 list both
  "10.8 Interferometric arrays" and "10.8 Optical testing advanced".
- **Correct:** treatise renumbered optical testing to **§10.9** (Inst-08);
  the plan file retains the collision. Plan file is a planning artifact;
  the treatise numbering is canonical. No installment change needed.
- **Level:** n/a. **File:** `plan/TOC_AND_ALLOCATION.md` (documentation only).

### E-16 — Inst-09 §12.2-1 Step 3: r₀ at 1 µm slightly low

- **Original:** r₀ ≈ 20 cm at 1 µm used in worked example 12.2-1.
- **Correct:** r₀ ∝ λ^{6/5}; scaling 10 cm @500 nm gives
  10×(1000/500)^{6/5} = 10×2^{1.2} ≈ **23 cm**. Within Level-C tolerance but
  use ≈23 cm for consistency.
- **Level:** C (representative seeing). **File:**
  `installments/PHYS-D14-Inst-09.md` (§12.2-1 Step 3).

### E-17 — 00_metadata.json known_limitations hygiene

- **Original:** duplicated stale entry "Installments 8–10 pending; Parts 11–15
  incomplete" appears twice in `known_limitations`; also three entries begin
  "Wolf coherence primaries still absent… pending gap-fill".
- **Correct:** pruned on this errata application; Wolf entries superseded by
  the gap-fill decision below; status remains `audited_with_flags` with note
  "errata applied, ready for re-audit".
- **Level:** n/a. **File:** `00_metadata.json`.

---

## OPEN DECISION — Wolf coherence primaries: RESOLVED (gap-fill succeeded)

The audit flagged Wolf's partial-coherence primary papers as absent while
§6.6 (Inst-05), §7.3.5/§7.8.2 (Inst-07), §8.6 (Inst-08) and §10.3 (Inst-08)
cite coherence theory at textbook Level B ([D14-B45] Born–Wolf, [D14-B46]
Saleh–Teich). Gap-fill attempted and **succeeded** — verified against
Crossref on 2026-11-24 and appended to `plan/BIBLIOGRAPHY.md`:

- **[D14-B93]** Wolf, E. "A macroscopic theory of interference and
  diffraction of light from finite sources, I. Fields with a narrow spectral
  range." *Proc. R. Soc. London A* 225 (1954), 96–111.
  DOI 10.1098/rspa.1954.0189. *(finite-source coherence; degree-of-coherence
  formulation → §6.6, §7.3.5)*
- **[D14-B94]** Wolf, E. "…II. Fields with a spectral range of arbitrary
  width." *Proc. R. Soc. London A* 230 (1955), 246–265.
  DOI 10.1098/rspa.1955.0127. *(mutual-coherence/correlation function
  Γ(x₁,x₂,τ) → §7.8.2, §10.3)*
- **[D14-B95]** Wolf, E. "New theory of partial coherence in the
  space–frequency domain. Part I: spectra and cross spectra of steady-state
  sources." *J. Opt. Soc. Am.* 72 (1982), 343–351.
  DOI 10.1364/JOSA.72.000343. *(space–frequency spectral representation →
  §6.6, §10.3)*
- **[D14-B96]** Mandel, L.; Wolf, E. "Coherence properties of optical
  fields." *Rev. Mod. Phys.* 37 (1965), 231–287.
  DOI 10.1103/RevModPhys.37.231. *(canonical coherence review — the single
  best primary-adjacent source for all flagged sections)*
- **[D14-B97]** Parrent, G. B. "On the propagation of mutual coherence."
  *J. Opt. Soc. Am.* 49 (1959), 787–798.
  DOI 10.1364/JOSA.49.000787. *(mutual-coherence propagation → §7.8.2,
  §10.3)*

**Skipped / unverified (do not cite):** Wolf's 1948 *Proc. R. Soc.* papers on
"spectrally pure sources" (often cited as A 181, 1–16 and A 182, 42–69) —
could not be verified in Crossref at cutoff; the verified 1954/1955
finite-source series (B93/B94) supersedes them for the treatise's purposes.

**Effect:** the Level-B textbook citations at §6.6/§7.3.5/§7.8.2/§8.6/§10.3
remain valid as exposition, but primary keys B93–B97 now exist and may be
cited in any future revision; no waiver required. A formal waiver is NOT
needed — the gap is filled.

---

## Summary table

| Erratum | Severity | Location | Corrected value | Status |
|---|---|---|---|---|
| E-01 | MODERATE | Inst-09 §12.2-1 | patch ≈0.03 pc ≈6,500 AU | documented |
| E-02 | MODERATE | Inst-09 §12.1-1 | 1/(f·f_c)=5.5 µrad=λ₀/D ≠ λ₀/2NA | documented |
| E-03 | MODERATE | Inst-03 §4.9-1 | 0.53° = diameter; radius 0.265° | documented |
| E-04 | MODERATE | Inst-04 §5.9.3 | C_max ≈1.05×10⁵ (n=1.5); ≈4.7×10⁴ (n=1) | documented |
| E-05 | MODERATE | Inst-10 §14.3 | Fizeau/Foucault ~10⁻³ rel., not ppm | documented |
| E-06 | MODERATE | Inst-10 §13.1 | glossary ~150 terms; re-baseline accepted v1.0 | decision recorded |
| E-07 | MODERATE | Inst-06 §7.2-1 | ±2λN² ≈ ±4 µm at f/2 | documented |
| E-08 | MODERATE | Inst-04 §5.10.1 | cite [D14-B89]–[D14-B91] | documented |
| E-09–E-17 | MINOR | as listed above | as listed above | documented |
| Wolf gap | OPEN | bibliography | B93–B97 added; no waiver needed | RESOLVED |

**Re-audit note:** with E-01–E-08 applied as dated errata (this file), E-06
dispositioned by formal re-baseline, and the Wolf gap filled, the treatise
meets the audit's criteria for `complete_audited` pending re-audit.
