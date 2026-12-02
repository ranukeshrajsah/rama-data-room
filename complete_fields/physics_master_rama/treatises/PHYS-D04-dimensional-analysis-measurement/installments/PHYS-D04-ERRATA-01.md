---
title: "PHYS-D04 — ERRATA 01 (dated 2026-11-24)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D04-dimensional-analysis-measurement/installments/PHYS-D04-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-30
locations: "Inst-01 §2.9 (\"The international metrological system\"); Inst-08 §13.10 (\"Institutional directory and JCGM index\")."
problem: "Inst-01 §2.9 garbles the roster — \"CCU (Ionizing Radiation)\" is wrong (CCU is the Consultative Committee for *Units*; ionizing radiation is CCEMRW), and \"Electromagnetism — CCEMW\" is a phantom duplicate of CCEM. Inst-08 §13.10 lists only nine committees and omits **CCTF (time and frequency)**."
reader_guidance: "treat Inst-01 §2.9's parenthetical list and Inst-08 §13.10's directory as superseded by this entry. Institutional claims elsewhere in the treatise (MRA, KCDB, JCGM documents, BIPM role) are unaffected."
---
# PHYS-D04 — ERRATA 01 (dated 2026-11-24)

*Issued under STANDARDS_ADDENDUM §S4 following the independent audit (`audit/PHYS-D04_AUDIT.md`). Per protocol, original installment prose is NOT silently rewritten; corrections are stated here with exact locations and replacement text. Severity follows the audit: MAJOR / MODERATE / MINOR.*

---

## ERR-01 (MAJOR) — CIPM Consultative Committee roster corrected

**Locations:** Inst-01 §2.9 ("The international metrological system"); Inst-08 §13.10 ("Institutional directory and JCGM index").

**Problem:** Inst-01 §2.9 garbles the roster — "CCU (Ionizing Radiation)" is wrong (CCU is the Consultative Committee for *Units*; ionizing radiation is CCEMRW), and "Electromagnetism — CCEMW" is a phantom duplicate of CCEM. Inst-08 §13.10 lists only nine committees and omits **CCTF (time and frequency)**.

**Correct roster — the ten CIPM Consultative Committees:**
CCAUV (acoustics, ultrasound and vibration) · CCM (mass and related quantities) · CCL (length) · CCPR (photometry and radiometry) · CCT (thermometry) · CCQM (amount of substance) · CCEM (electricity and magnetism) · CCEMRW (ionizing radiation) · CCTF (time and frequency) · CCU (units).

**Reader guidance:** treat Inst-01 §2.9's parenthetical list and Inst-08 §13.10's directory as superseded by this entry. Institutional claims elsewhere in the treatise (MRA, KCDB, JCGM documents, BIPM role) are unaffected.

---


![PHYS-D04 Dimensional Analysis and Physical Measurement: Sphere drag crisis C_D(Re)](assets/plots/dimensional_scaling.png) <!-- asset:PHYS-D04-dimensional_scaling.png -->
## ERR-02 (MAJOR) — Part 13 equation index renumbering declared

**Location:** Inst-08 §13.2 ("Equation index").

**Problem:** §13.2 labels its archive list "E1–E33" but assigns meanings that collide with the E-series established in Parts 4–11 (e.g., index-E19 = buoyancy vs catalog-E19 = least-squares normal equations; index-E10 = Buckingham count vs catalog-E10 = Kibble balance identity; index-E16 = Josephson voltage vs catalog-E30).

**Correction:** §13.2 must be read as an *archive index with its own numbering* — it does NOT continue the Parts 4–11 E-series despite its header claim. Where a citation elsewhere in the treatise uses "E<n>", the authoritative meaning is the per-installment catalog in Inst-04 §5.9 (E1–E23), Inst-05 (E24–E33), Inst-06 (E34–E44), and Inst-07 (E45–E54). The §13.2 shorthand "E34–E54" and its compressed descriptions are descriptive only. A future edition should relabel the index entries (e.g., A1–A33) to remove the collision.

---

## ERR-03 (MAJOR) — §13.2 index formula E4 corrected

**Location:** Inst-08 §13.2, entry "E4 — Kibble balance mass equation".

**Problem:** printed as `m = (n₁n₂f₁f₂/v)·(h/4g)` — a factor-2 error relative to the derived relation.

**Correct relation** (E10 in Part 5 catalog; E34 in Part 8 catalog; derived Inst-03 §4.4, Inst-05 §6.7):

$$m = \frac{n_1 n_2 f_1 f_2\, h}{2\, g\, v}$$

Derivation reminder: U = n₁f₁/K_J = n₁f₁h/(2e), I = n₂ef₂, so UI = n₁n₂f₁f₂h/2; equating to mechanical power mgv gives the result. The archive entry is superseded.

---

## ERR-04 (MAJOR) — Inst-07 §10.2 Monte-Carlo worked example recomputed

**Location:** Inst-07 §10.2, "Worked example — MCM vs LPU on a nonlinear measurement model"; same error repeated in Figure 6 caption.

**Problem:** the stated MCM statistics do not reproduce. Independent recomputation (model y = ln x, x ~ N(1.25, 0.10²), M = 2×10⁶ draws, domain x > 0) gives:

| Statistic | Printed | Recomputed |
|---|---|---|
| Point estimate ŷ = ln(1.25) | 0.2231 | 0.2231 ✓ |
| LPU u(y) = u(x)/x̄ | 0.0800 | 0.0800 ✓ |
| LPU interval ŷ ± 2u | [0.0631, 0.3831] | [0.0631, 0.3831] ✓ |
| Mean of ln x | ≈ 0.2227 | **≈ 0.2200** |
| sd of ln x | ≈ 0.0792 | **≈ 0.0806** (exceeds LPU u) |
| MCM 95% percentiles | ≈ [0.0649, 0.3850] | **≈ [0.0527, 0.3690]** |
| Skew direction | "right-skewed" | **left-skewed** (ln is concave; low-x tail stretches) |
| Φ(−12.5) truncation probability | ≈ 4×10⁻³⁶ | ≈ 3×10⁻³⁶ (immaterial either way) |

**Corrected reading:** the Jensen gap is larger than printed (E[ln x] ≈ ln(x̄) − 0.0031, about 4% of u), the propagated sd slightly *exceeds* the LPU value, and the 95% interval shifts downward and widens on the lower side — [0.0527, 0.3690] vs LPU's symmetric [0.0631, 0.3831]. The qualitative conclusions are unchanged and arguably strengthened: the mean of the propagated distribution ≠ f(mean of inputs), percentile intervals are asymmetric, and both effects grow with u(x)/x̄. Figure 6's printed percentiles [0.065, 0.385] should read ≈ [0.053, 0.369].

---

## ERR-05 (MAJOR) — Inst-05 §6.2 resistance-budget arithmetic corrected

**Location:** Inst-05 §6.2 worked example (y = V/I; V = 0.500 000 V, u(V) = 10 µV; I = 100.000 mA, u(I) = 1 µA).

**Problem:** the "consistent units" line prints `10 × 10⁻⁵ = 1.0×10⁻³ Ω`; arithmetically 10×10⁻⁵ = 10⁻⁴, and the section's own first line (10 × 10 µV = 100 µΩ) agrees with 10⁻⁴.

**Corrected budget:**
- c_V·u(V) = (1/I)·u(V) = 10 A⁻¹ × 1.0×10⁻⁵ V = **1.0×10⁻⁴ Ω** (= 100 µΩ)
- c_I·u(I) = (V/I²)·u(I) = 50 Ω·A⁻¹ × 1.0×10⁻⁶ A = **5.0×10⁻⁵ Ω**
- u_c² = (1.0×10⁻⁴)² + (5.0×10⁻⁵)² = 1.25×10⁻⁸ Ω² → **u_c ≈ 1.12×10⁻⁴ Ω** (not 1.001×10⁻³ Ω)

The point estimate y = 5.00000 Ω and the lesson (unit checks carry through sensitivity coefficients) are unaffected; the numerical uncertainty is ~9× smaller than printed.

---

## ERR-06 (MODERATE) — Inst-06 §8.5 density-difference contribution reconciled

**Location:** Inst-06 §8.5 worked mass budget, rows for ρ_x − ρ_r and the paragraph after the table.

**Problem:** the text computes c_{Δρ} ≈ 0.018 mg per (kg/m³), states u(Δρ) = 100 kg/m³, then reports contributions ≈0.0018 mg / ≈0.004 mg — internally inconsistent by ~10³ (0.018 × 100 = 1.8 mg, not 0.0018 mg).

**Resolution:** the tabulated small contributions are self-consistent only if u(Δρ) ≈ 0.1–1 kg/m³ — i.e., densities characterized to ~10–100 ppm, which is realistic for hydrostatically/weighing-characterized mass artifacts (ρ_x, ρ_r known to ~1 ppm). Read the input column "u = 100 kg/m³" as applying to *each* density's absolute value while the *difference* uncertainty is ~0.1–1 kg/m³ after correlated-method cancellation, or treat the example as Level-B illustrative with the stated coefficients rather than the stated u. Under u_c = 0.024 mg the dominant terms (reference 0.020 mg, buoyancy 0.0119 mg) are unaffected; the printed u_c = 0.024 mg stands if the density-difference contribution is ≤ ~0.005 mg, i.e., u(Δρ) ≲ 0.3 kg/m³. Flag retained: exact coefficients depend on the lab's correction model (Level B as tagged).

---

## ERR-07 (MODERATE) — Inst-05 §7.2 shot-noise figure at I = 1 mA corrected

**Location:** Inst-05 §7.2, worked-example closing paragraph.

**Problem:** "at I = 1 mA shot noise would dominate by ~4× (5.66 µV vs 0.129 µV)" — the shot-noise voltage at 1 mA is √(2e·10⁻³·10³)·10³ Ω = **0.566 µV**, not 5.66 µV.

**Correction:** at I = 1 mA, V_n,shot ≈ 0.566 µV vs Johnson 0.129 µV — shot noise dominates by ~4.4×, as stated; only the absolute figure was wrong (factor 10). The 10 µA-case figures (0.129 µV, 0.0566 µV, 0.141 µV quadrature) are verified correct.

---

## ERR-08 (MODERATE) — Inst-06 §8.1 ampere realization pathway corrected

**Location:** Inst-06 §8.1, paragraph on "Volt, ohm, ampere (electrical)."

**Problem:** "The ampere … is realized through the watt-balance/Kibble chain and through single-electron pumps" conflates realizations.

**Correction:** the ampere is realized through the **Josephson voltage + quantum Hall resistance impedance chain** (V = nf/K_J and R = R_K/i give I = V/R at the quantum level) and, prospectively, **single-electron pumps** (I = nef). The Kibble balance is a *mass* realization that consumes the electrical quantum standards; it is not an ampere realization route. Post-2019 the ampere's definition via e is exact, but its practical dissemination runs through the electrical quantum standards — exactly as the text's own paragraph describes for V and Ω.

---

## ERR-09 (MODERATE) — Inst-01 §2.7 ITS-90 adoption date corrected

**Location:** Inst-01 §2.7, final sentence.

**Problem:** "1995: CCT fixed the International Temperature Scale T90."

**Correction:** ITS-90 was adopted by the Consultative Committee for Thermometry (CCT) in **1990** (published 1991); it superseded IPTS-68 and remains the practical dissemination scale alongside the 2019 kelvin definition.

---

## ERR-10 (MINOR) — Inst-02 §3.3 candela row: K_cd is exact

**Location:** Inst-02 §3.3 base-units table, candela row.

**Problem:** "photometric K_cd ≈ 683 lm/W" — the ≈ suggests approximation.

**Correction:** K_cd = 683 lm·W⁻¹ is **exact by definition** (monochromatic radiation at 540 THz). The defining relation Δν_m-90 = 540×10¹² Hz and K_cd = 683 lm·W⁻¹ are both exact; the approximation belongs only to realization chains.

---

## ERR-11 (MODERATE) — Inst-04 §5.2 coherence-check "worked example" completed

**Location:** Inst-04 §5.2, "Worked example — coherence check."

**Problem:** the passage trails off mid-sentence and never answers its own question.

**Intended check, completed:** the combination kg·m·s⁻²·A has exponent vector (1,1,−2,1,0,0,0) — identical to that of N·A (newton × ampere). It is therefore a coherent derived-unit expression: it names force-current product without numerical prefactor. As a consistency check on the system: J = N·m = kg·m²·s⁻² ✓; 1 W·h = 3600 J exactly (coherent power-of-ten scaling); 1 hp = 745.699 871 582 270 22 W is a *non-coherent* convenience unit surviving under the SI Brochure's non-SI-units clause. The printed aside "N·A = W·V⁻¹" should be read only as an exponent-vector identity; no further content is implied.

---

## ERR-12 (MODERATE) — Inst-01 Parts 1–2 citation-key mapping recorded

**Location:** Inst-01, Parts 1–2 (all sections).

**Problem:** Parts 1–2 cite sources author-date style without [D04-Bnn] keys and carry only ~3 explicit Level tags, unlike Parts 3–15.

**Mapping for the reader:** Inst-01's sources correspond to bibliography keys as follows — Fourier 1822 → [D04-B01]; Legendre 1805 → [D04-B03]; Gauss 1823 → [D04-B02]; Maxwell "Dimensions" → [D04-B04]; Maxwell 1868 → [D04-B05]; Rayleigh 1877 → [D04-B06]; Reynolds 1883 → [D04-B07]; Buckingham 1914/1917 → [D04-B08]; Darwin 1922 → [D04-B09]; Bridgman 1922 → [D04-B10]; Tolman 1937 → [D04-B11]; Sedov 1959 → [D04-B12]; Langhaar 1951 → [D04-B13]; Hunt 1999 → [D04-B14]; Freeman 2007 → [D04-B15]; Chauvenet 1891 → [D04-B17]; Delambre & Méchain → [D04-B18]; SI Brochure → [D04-B19]; Stock 2017 → [D04-B39]; Quinn 2019 → [D04-B40]; Mohr/CODATA 2018 → [D04-B38]; Robinson & Schlamminger → [D04-B35]; Newell 2014 → [D04-B36]; Andreas 2011 → [D04-B37]; Ludlow 2015 → [D04-B41]; Steiner 2017 → [D04-B42]; Alder 2004 → [D04-B45]. Evidence level: historical claims Level A (primary/authoritative sources); interpretive claims (Delambre–Méchain concealment narrative, IPK drift interpretation) Level B–C as tagged in later installments.

---

## ERR-13 (MINOR) — citation-key padding and Φ(−12.5)

- Citations appear in mixed padding ([D04-B4] vs canonical [D04-B04]); all resolve to the same keys — cosmetic.
- Inst-07 §10.2's "Φ(−12.5) ≈ 4×10⁻³⁶": true value ≈ 3×10⁻³⁶ (and underflows naive double-precision erf); immaterial to the argument.

---

## ERR-14 (bibliographic) — outside-bibliography flags dispositioned

New bibliography entries appended (B47–B54) so formerly un-cited claims now resolve: Barenblatt (intermediate asymptotics), NASA MIB Phase I report (Mars Climate Orbiter), ILAC-G8 (decision rules), ASME V&V 20 (model validation), Hooge 1976 (1/f), LIGO squeezing 2011 (quantum enhancement), Fermilab muon g−2 PRL 131 (2023) (constants tension), JCGM 104/500 (GUM companions). **Residual flags carried** (cannot be resolved by internal editing): Quinn Metrologia 56 (2019) 040001 exact page; CODATA 2022 adjustment currency for the §13.4 measured constants (values are CODATA 2018 by design); IAU 2015 resolution numbering for the parsec/AU convention (cited generically); CCT/CCPR working-group figure details; DCC governing-document identification; CIPM roster subject to annual drift.

---

*End of Errata 01. These corrections supersede the cited passages; all other installment content stands as audited.*
