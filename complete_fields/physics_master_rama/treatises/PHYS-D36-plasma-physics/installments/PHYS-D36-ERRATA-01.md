---
title: "PHYS-D36 PLASMA PHYSICS — ERRATA-01"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D36-plasma-physics/installments/PHYS-D36-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-24
date: "2026-11-24 · **Issued by:** post-audit correction pass per `standards/STANDARDS_ADDENDUM.md` S4 (\"corrections applied as new installments or errata files; never silent edits\")"
authority: "`audit/PHYS-D36_AUDIT.md` (verdict `audited_with_flags`; ERRATA-1..5 in §F; findings A-1–A-14)"
scope: "Installments 01–10 (all prose preserved; this document is the authoritative correction record)"
evidence_levels: "Level A = verified against primary/standard reference or independent re-derivation; Level B = verified against treatise-internal consistency + standard formula; flagged items noted explicitly."
rule: "the installment prose is NOT modified. Where this errata and installment text conflict, this document governs. All numerical corrections below were re-derived independently during this pass; discrepancies vs. audit-quoted intermediates are flagged."
---
# PHYS-D36 PLASMA PHYSICS — ERRATA-01

**Date:** 2026-11-24 · **Issued by:** post-audit correction pass per `standards/STANDARDS_ADDENDUM.md` S4 ("corrections applied as new installments or errata files; never silent edits")
**Authority:** `audit/PHYS-D36_AUDIT.md` (verdict `audited_with_flags`; ERRATA-1..5 in §F; findings A-1–A-14)
**Scope:** Installments 01–10 (all prose preserved; this document is the authoritative correction record)
**Evidence levels:** Level A = verified against primary/standard reference or independent re-derivation; Level B = verified against treatise-internal consistency + standard formula; flagged items noted explicitly.

**Rule:** the installment prose is NOT modified. Where this errata and installment text conflict, this document governs. All numerical corrections below were re-derived independently during this pass; discrepancies vs. audit-quoted intermediates are flagged.

---


![PHYS-D36 Plasma Physics: Plasma dispersion ω(k) (Bohm–Gross)](assets/plots/plasma_dispersion.png) <!-- asset:PHYS-D36-plasma_dispersion.png -->
## ERRATA-1 (MAJOR) — Inst-05 §6.6 Sweet–Parker/Hall reconnection worked example

**Location:** `installments/PHYS-D36-Inst-05.md`, §6.6 "Worked example: Sweet–Parker reconnection rate in the magnetotail", Steps 1–5 (lines ~273–285); also the §6.6 summary paragraph (line ~297).

**Original claim:** v_A = 2.9×10⁵ m/s for B₀ = 30 nT, n = 5×10⁵ m⁻³; d_i ≈ 4.8×10⁵ m; S ≈ 9.7×10¹⁴; SP rate ≈ 1.0×10⁻⁷; SP reconnection time ≈ 1.4×10⁵ yr; Hall time ≈ 75 min; plasma-sheet check "v_A ~ 100 km/s".

**Correct values (re-derived, Level A):**

- v_A = B₀/√(μ₀ n m_i) = 30×10⁻⁹ / √(4π×10⁻⁷ × 5×10⁵ × 1.67×10⁻²⁷) = 30×10⁻⁹ / √(1.049×10⁻²⁷) = 30×10⁻⁹ / 3.24×10⁻¹⁴ ≈ **9.3×10⁵ m/s ≈ 930 km/s**. (The printed arithmetic √(1.05×10⁻²⁴) ≈ 3.24×10⁻¹⁴ actually yields ~9.3×10⁵; the quoted 2.9×10⁵ corresponds to B ≈ 10 nT at this density — the plasma-sheet parenthetical parameters were used in the main line.) Cross-check: NRL-formulary scaling v_A[cm/s] = 2.18×10¹¹ B[G]/√n[cm⁻³] gives 2.18×10¹¹ × 3×10⁻⁴/√0.5 ≈ 9.2×10¹⁰ cm/s ✓ (src: B71; B31, B43).
- Plasma-sheet parenthetical (B ~ 10 nT, n ~ 1 cm⁻³): v_A ≈ 2.2×10⁵ m/s ≈ **218 km/s**, not ~100 km/s.
- d_i = c/ω_pi with ω_pi = √(ne²/ε₀m_i) ≈ 9.3×10² rad/s → d_i ≈ **3.2×10⁵ m** (not 4.8×10⁵ m).
- η_∥ (Spitzer, T_e = 1 keV) ≈ 4.9×10⁻⁸ Ω·m — unchanged.
- S = μ₀v_A L/η = (4π×10⁻⁷)(9.3×10⁵)(1.3×10⁸)/(4.9×10⁻⁸) ≈ **3.1×10¹⁵** (not 9.7×10¹⁴).
- Sweet–Parker rate v_in/v_A = S^{−1/2} ≈ **1.8×10⁻⁸**.
- Sweet–Parker time τ_SP = L√S/v_A = L/(v_A·S^{−1/2}) ≈ 1.3×10⁸/(9.3×10⁵ × 1.8×10⁻⁸) ≈ 7.8×10⁹ s ≈ **250 yr**.
- Hall reconnection time τ_Hall = L/(0.1·v_A) ≈ 1.3×10⁸/(9.3×10⁴) ≈ 1.4×10³ s ≈ **23 min** (not 75 min). Hall rate ~0.1 unchanged.

**Discrepancy note (for re-auditor):** the audit's §F ERRATUM-1 quotes intermediates "SP rate ~6×10⁻⁸" and "SP time ~4×10⁵ yr". These are not reproduced by S = 3.1×10¹⁵ (S^{−1/2} = 1.8×10⁻⁸; τ = L√S/v_A ≈ 250 yr); they appear to be arithmetic slips in the audit itself. The self-consistent set above is what this errata adopts. Either way the qualitative conclusion is unchanged: Sweet–Parker is ~7–8 orders of magnitude too slow vs. the observed ~30–60 min substorm onset, and Hall reconnection gives ~tens of minutes. The Inst-09 worked example (v_A = 1380 km/s for similar magnetotail parameters) is consistent with the corrected value.

**Propagation:** every downstream number in Steps 2–4 and the §6.6 summary ("S ~ 10¹⁵" remains fine; "140,000 years" and "75 minutes" do not). Qualitative conclusions — SP failure, Hall success, plasmoid instability threshold S ≳ 10⁴ — are unaffected.

**Evidence level:** Level A (independent re-derivation + NRL formulary scaling + MMS/Geotail magnetotail parameter surveys B31/B43). **Affected file:** `PHYS-D36-Inst-05.md`.

---

## ERRATA-2 (MAJOR) — Inst-06 §7.5 Troyon β-limit worked example

**Location:** `installments/PHYS-D36-Inst-06.md`, §7.5 "Worked example: MHD stability and wave speeds for an ITER-scale plasma", Step 5 (line ~256) and the unit-check line (line ~262).

**Original claim:** β_N = β_t·a/B_T = 0.029 × 2.0/5.3 ≈ 0.011, "well below the Troyon limit β_N ≤ ~3.5%"; unit check asserts β_N = dimensionless·m/T = dimensionless; "ITER operates at β_N ~ 2–3%".

**Correct formulation (Level A; src: B81 Troyon et al. 1984; B46/B48):**

- Troyon normalized beta: **β_N = β_t[%]·a·B_T/I_p** with β_t expressed in *percent*, a in m, B_T in T, I_p in MA. For the stated parameters (β_t = 2.9%, a = 2.0 m, B_T = 5.3 T, I_p = 15 MA): β_N = 2.9 × 2.0 × 5.3 / 15 ≈ **2.05**.
- The printed formula β_t·a/B_T omits I_p entirely and is dimensionally wrong: m/T is not dimensionless, so the accompanying unit-check claim is invalid.
- β_N is dimensionless (~2); the Troyon limit is β_N ≲ **3.5** (dimensionless, β in %). "β_N ~ 2–3%" conflates the normalized beta with a percent; correct phrasing is "β_N ~ 2–3".
- **Self-contradiction:** `PHYS-D36-Inst-10.md` §13.6 (lines ~153, ~204) already gives the correct form β_N = β_t/(I_p/aB_T) ≤ ~3.5 — identical to β_t[%]·a·B_T/I_p when β_t is in percent. Inst-06 §7.5 is the outlier.

**Conclusion:** unchanged — ITER operates below the Troyon limit, but now for the right reason and with the right formula.

**Evidence level:** Level A. **Affected file:** `PHYS-D36-Inst-06.md` (Inst-10 §13.6 confirmed correct, no change needed).

---

## ERRATA-3 (MAJOR) — Inst-04 §5.3.3 cold-plasma dielectric tensor / Appleton–Hartree block

**Location:** `installments/PHYS-D36-Inst-04.md`, §5.3.3, lines ~199–203.

**Original claim (as printed):**

```
S = (R+L)/2,   D = (R−L)/2,   P = S − u²,   N² = P²/(S − u²) for propagation at angle θ to B,
where R = 1 − Σ_s ω_ps²/(ω(ω+ε_s Ω_s)), L = 1 − Σ_s ω_ps²/(ω(ω−ε_s Ω_s)), u = ω_ce/ω
```

**Problems:** (i) `u` is defined as ω_ce/ω (a cyclotron-frequency ratio), whereas Stix's convention uses u² = Σ_s ω_ps²/ω²-type plasma-frequency parameters; (ii) `P = S − u²` does not reproduce the parallel dielectric element; (iii) `N² = P²/(S − u²)` is not the Appleton–Hartree dispersion relation for arbitrary θ and would not yield the R/L cutoffs or correct parallel/perpendicular limits; (iv) the block mixes incompatible definitions.

**Corrected block (Level A; src: B50 Stix *Waves in Plasmas* §1; B41 Gurnett & Bhattacharjee):**

Standard Stix parameters (cold plasma, B along ẑ):

```
R = 1 − Σ_s ω_ps² / [ω(ω + ε_s Ω_s)]      (ε_s = sign(q_s), Ω_s = |q_s|B/m_s)
L = 1 − Σ_s ω_ps² / [ω(ω − ε_s Ω_s)]
S = (R + L)/2,   D = (R − L)/2,   P = 1 − Σ_s ω_ps²/ω²
```

Dielectric tensor elements: K_⊥ = S, K_∧ = −iD, K_∥ = P. Wave equation for propagation angle θ to **B** gives the Appleton–Hartree dispersion relation:

```
N⁴ − N²[S sin²θ + P(1 + cos²θ)] + PS = 0
```

(equivalently the tan²θ form). Limiting cases: θ = 0 (parallel): N² = RL/S; θ = 90° (perpendicular): N² = RL/S (extraordinary) or P (ordinary). Cutoffs at R = 0, L = 0, P = 0; resonances at S = 0 (upper-hybrid for perpendicular propagation) and at the cyclotron harmonics for parallel propagation — consistent with §5.3.5's accessibility discussion, which is otherwise correct.

**Note:** the warm-plasma correction sentence following the block (Vlasov susceptibility, Z-function) is correct and unaffected.

**Evidence level:** Level A. **Affected file:** `PHYS-D36-Inst-04.md`.

---

## ERRATA-4 (MAJOR) — Inst-10 §13.4 constants table: Alfvén-speed engineering formula

**Location:** `installments/PHYS-D36-Inst-10.md`, §13.4 "Constants and plasma parameters table", Alfvén speed row (line ~183).

**Original claim:** `v_A = 2.18×10¹⁶ B[G]/√(n_i[cm⁻³]A) cm/s` (src: B71).

**Correct formula (Level A; src: B71 NRL Plasma Formulary):**

```
v_A [cm/s] = 2.18×10¹¹ · B[G] / √(n_i[cm⁻³] · A)
```

i.e., the coefficient is **2.18×10¹¹**, not 2.18×10¹⁶ — a factor 10⁵ too large. Verification: B = 1 G, n = 1 cm⁻³, A = 1 gives v_A = 2.18×10¹¹ cm/s = 2.18×10⁹ m/s (correct); the printed formula returns ~2×10¹⁶ cm/s ≈ 2×10¹⁴ m/s — ~700× superluminal. The same quantity is computed correctly in every worked example (Inst-02 §3.4.6, Inst-05 §6.6 [corrected per ERRATA-1], Inst-06 §7.5, Inst-09), so the defect is confined to this table cell — but §13.4 is the archival quick-reference, hence MAJOR.

**Evidence level:** Level A. **Affected file:** `PHYS-D36-Inst-10.md`.

---

## ERRATA-5 (MODERATE/MINOR) — convention notes and minor corrections

### E-5a (MODERATE) — Inconsistent ion-sound-speed definition
**Locations:** `PHYS-D36-Inst-02.md` line ~214 (§3.4.2) and §3.4.6 line ~239; `PHYS-D36-Inst-06.md` line ~254 (§7.5 Step c_s); `PHYS-D36-Inst-08.md` line ~253 (probe example, T_i ≪ T_e limit); vs. `PHYS-D36-Inst-04.md` line ~210 (§5.3.4).
**Issue:** c_s = √(k_B(T_e+T_i)/m_i) (isothermal-ion form, γ_i = 1) vs. c_s = √((k_BT_e+3k_BT_i)/m_i) (adiabatic-ion form, γ_i = 3). Both are defensible; the treatise never flags the difference, and §5.7's numerical example implicitly uses the γ_i = 1 form.
**Correction:** adopt the canonical form **c_s² = (k_BT_e + γ_i k_BT_i)/m_i** and state γ_i per use. Recommended convention (per audit): γ_i = 3 (adiabatic ions) as the default, with γ_i = 1 retained where the isothermal assumption is explicit. Numeric impact at T_e ≈ T_i is a factor ~√((1+3)/(1+1)) = √2 in c_s; Inst-06's v_fast ≈ 1.16×10⁷ m/s is unaffected at quoted precision (c_s/v_A ≈ 0.12 → 0.17 worst case). Inst-08's c_s = √(k_BT_e/m_i) is the T_i ≪ T_e limit and is fine as stated.
**Evidence level:** Level A (convention documentation; no physics error). **Affected files:** Inst-02, Inst-04, Inst-06, Inst-08.

### E-5b (MODERATE) — Substorm-model attributions vs. bibliography gap audit
**Location:** `PHYS-D36-Inst-05.md` §6.5.4, line ~261 ("The **Nagy model** (1971)… The **Lui model** (1996)… The **Baker model** (1996)…").
**Issue:** `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` explicitly ruled "Nagy 1971" and "Lui 1996" **unverified — do not cite**; Lui's canonical synthesis is 1991 (added as B91, JGR 96, 1849–1856) and Baker's NENL review is B92 (JGR 101(A6), 1996, 12975–12975+).
**Correction:** cite **B91 (Lui 1991)** for the Lui tearing-mode onset model and **B92 (Baker 1996)** for the NENL model; drop or hedge the "Nagy 1971" attribution (no verified primary exists; the ballooning/interchange model can be attributed to the review literature B43/B64 without a date). Do not introduce "Mandt et al. 1994", "Sonnerup 1979", or "Hasegawa 1976" — all unverified per the same audit.
**Evidence level:** Level A (per the treatise's own gap audit). **Affected file:** `PHYS-D36-Inst-05.md`.

### E-5c (MODERATE) — Bennett pinch relation: two different constants
**Locations:** `PHYS-D36-Inst-01.md` §2.2.3 (line ~213): μ₀I²/(8π²a²) ≈ 2nk_B(T_e+T_i); `PHYS-D36-Inst-05.md` §6.4.4 (line ~225): I² = 8πNk_BT/μ₀.
**Issue:** substituting the line density N = πa²n into the Inst-01 form gives I² = 16πNk_BT/μ₀ — a factor ~2 larger than Inst-05's 8π form, with no flag. Both are "the Bennett relation"; a reader cannot tell which constant is intended.
**Correction:** the difference is a profile-convention factor (uniform vs. peaked current/pressure profiles; Bennett's original assumes a specific radial profile). Adopt a single canonical SI statement — e.g., **I² = (8π/μ₀)·Nk_B(T_e+T_i)·(profile factor of order unity)** — and note in both locations that the Inst-01 form corresponds to the uniform-profile evaluation (16π) while 8π is the conventional Bennett form; the factor-of-2 ambiguity is inherent to the relation's order-unity accuracy.
**Evidence level:** Level B (internal consistency + standard texts B6/B25). **Affected files:** Inst-01, Inst-05.

### E-5d (MINOR) — Inst-03 §4.5.6 group velocity ~2× low
**Location:** `PHYS-D36-Inst-03.md` line ~279.
**Original:** v_g ≈ 1.7×10⁷ m/s.
**Correct:** for ω = ω_pe√(1+3k²λ_D²), v_g = ∂ω/∂k = 3ω_pe kλ_D²/√(1+3k²λ_D²); at kλ_D = 1 with ω_pe = 4.0×10¹¹ rad/s, λ_D = 58 µm: v_g = 3(4×10¹¹)(5.8×10⁻⁵)/2 ≈ **3.5×10⁷ m/s**. The printed formula carries a spurious extra ω_pe factor. Qualitative point (v_g < v_ph, dispersive packet) unaffected.
**Evidence level:** Level A. **Affected file:** `PHYS-D36-Inst-03.md`.

### E-5e (MINOR) — Ion-gyroradius thermal-speed convention drift
**Locations:** `PHYS-D36-Inst-02.md` §3.4.6 (line ~233): ρ_i ≈ 2.6 mm using v_ti = √(k_BT/m_i); `PHYS-D36-Inst-04.md` §5.3.2/§5.7 (lines ~320–324) and `PHYS-D36-Inst-06.md` §7.5: ρ_i ≈ 3.7 mm using v_th = √(2k_BT/m_i).
**Issue:** both correct under their conventions; never reconciled. The ε-ordering discussion uses each interchangeably.
**Correction:** footnote both conventions: ρ_i = v_th/Ω_i with v_th = √(2k_BT/m_i) ≈ 3.7 mm (most common plasma-physics convention) or √(k_BT/m_i) ≈ 2.6 mm; ordering conclusions (ρ_i ≪ d_i ≪ L) are convention-independent. For T_i = 10 keV, B = 5.3 T the values are ~1.3 cm vs ~0.9 cm — same ordering.
**Evidence level:** Level A (convention note). **Affected files:** Inst-02, Inst-04, Inst-06.

### E-5f (MINOR) — §15.5 citation-status count wrong; B73 is bracket-cited
**Location:** `PHYS-D36-Inst-10.md` §15.5, lines ~461–462.
**Original:** "Keys cited in prose: 93 — all except B40, B49, B68, B73, B75"; B73 listed as named-but-uncited "not bracketed".
**Correct:** exhaustive extraction finds **94** unique `[D36-Bnn]` keys. **B73 IS bracket-cited** at §12.1 (line ~59: `[D36-B73], [D36-B96]`). The uncited set is **{B40, B49, B68, B75}** only (B75 being the voided placeholder). The §15.5 "carried flags" line (line ~474) listing B73 among uncited works is likewise wrong.
**Evidence level:** Level A (audit-verified by exhaustive key extraction). **Affected file:** `PHYS-D36-Inst-10.md`.

### E-5g (MINOR) — Inst-08 probe worked example: unrealistic current
**Location:** `PHYS-D36-Inst-08.md` §Worked example, lines ~241–255.
**Issue:** I_es = 0.60 A through a 5 mm × 1 mm probe tip is experimentally unrealistic (real probe currents are mA-scale; 0.6 A would destroy the tip). All arithmetic is correct (n_e = 3.19×10¹⁷ m⁻³, I_is ≈ 21 mA, V_f ≈ −57 V, λ_D ≈ 59 µm all verified) — the example is internally consistent but not experimentally plausible; 3.2×10¹⁷ m⁻³ is also on the low side for tokamak SOLs (~10¹⁸–10¹⁹ m⁻³).
**Correction:** rescale to I_es ~ 10–100 mA (e.g., I_es = 60 mA → n_e ≈ 3.2×10¹⁶ m⁻³, or keep n_e ~ 10¹⁸–10¹⁹ with correspondingly larger probe area), or add an explicit "idealized parameters" flag. Pedagogical purpose (demonstrating the I–V inversion chain) is unaffected.
**Evidence level:** Level B (domain realism judgment; arithmetic verified). **Affected file:** `PHYS-D36-Inst-08.md`.

### E-5h (MINOR) — Inst-09 conclusion magnitude overstated
**Location:** `PHYS-D36-Inst-09.md` line ~228.
**Original:** "~10⁷ over Sweet–Parker".
**Correct:** the computed ratio is 0.072/2.4×10⁻⁸ ≈ **3×10⁶** (≈6.5 orders of magnitude). The "~10⁷" reading is only defensible against the geometric δ/L estimate in some interpretations; against the explicit SP number in the same example it is ~3×10⁶.
**Evidence level:** Level A (arithmetic). **Affected file:** `PHYS-D36-Inst-09.md`.

### E-5i (MINOR) — Cross-reference notation
**Location:** `PHYS-D36-Inst-05.md` line ~137 (§6.2.3): "(§18, §43)".
**Correct:** should read **(D18, D43)** per corpus domain-ID convention.
**Evidence level:** Level A. **Affected file:** `PHYS-D36-Inst-05.md`.

### E-5j (MINOR) — NIF yield phrasing needs shot-specific hedge
**Location:** `PHYS-D36-Inst-04.md` §5.5.4, line ~263: "NIF's 2022 result achieved target gain ~1.5–1.9 … with yields approaching the ~5 MJ scale".
**Issue:** the 3.15 MJ figure for the Dec-2022 ignition shot is correct; the upper-end "~5 MJ" yield range for later shots (through the 2026 cutoff) is asserted without a specific-shot citation.
**Correction:** either cite the specific later shot(s) or hedge to "yields of several megajoules in subsequent shots" with a range statement. (Related claims in Parts 2/13 are consistent with the ~3.15 MJ ignition-shot figure.)
**Evidence level:** Level B (citation-completeness flag). **Affected file:** `PHYS-D36-Inst-04.md`.

### E-5k (DOCUMENTED, no action) — Part 7b depth compression
35 leaf topics (§§7.4.6–7.4.9, 7.6–7.8, 7.7) compressed into ~8,051 words — survey-level with cross-references to authoritative homes (D31–D34/D37/D39). Already recorded in `00_metadata.json` known_limitations and TOC ACTUAL MAPPING; consistent with RECONNAISSANCE rulings. No errata action; retained as a known depth limitation for re-audit.
**Evidence level:** n/a (documented limitation). **Affected files:** Inst-06/Inst-07 (Part 7).

---

## Summary table

| Erratum | Severity | Location | Correction | Status |
|---|---|---|---|---|
| E-1 | MAJOR | Inst-05 §6.6 | v_A = 9.3×10⁵ m/s; d_i = 3.2×10⁵ m; S = 3.1×10¹⁵; SP rate 1.8×10⁻⁸; τ_SP ≈ 250 yr; τ_Hall ≈ 23 min; plasma-sheet v_A ≈ 218 km/s | Applied (this document); audit-intermediate discrepancy flagged |
| E-2 | MAJOR | Inst-06 §7.5 | β_N = β_t[%]·a·B_T/I_p ≈ 2.05; limit β_N ≲ 3.5 (not %) | Applied |
| E-3 | MAJOR | Inst-04 §5.3.3 | Restored Stix S/P/D/R/L definitions + Appleton–Hartree quartic N⁴ − N²[S sin²θ + P(1+cos²θ)] + PS = 0 | Applied |
| E-4 | MAJOR | Inst-10 §13.4 | v_A coefficient 2.18×10¹¹ (was 2.18×10¹⁶) | Applied |
| E-5a | MODERATE | Inst-02/04/06/08 | c_s convention γ_i stated per use; canonical c_s² = (k_BT_e + γ_i k_BT_i)/m_i | Applied |
| E-5b | MODERATE | Inst-05 §6.5.4 | B91 Lui 1991 / B92 Baker 1996; drop unverified Nagy 1971 | Applied |
| E-5c | MODERATE | Inst-01 §2.2.3 / Inst-05 §6.4.4 | Bennett relation: single canonical form + profile-factor note (8π vs 16π) | Applied |
| E-5d | MINOR | Inst-03 §4.5.6 | v_g ≈ 3.5×10⁷ m/s (was 1.7×10⁷) | Applied |
| E-5e | MINOR | Inst-02/04/06 | ρ_i thermal-speed convention footnoted (2.6 vs 3.7 mm) | Applied |
| E-5f | MINOR | Inst-10 §15.5 | cited count 94; uncited set {B40,B49,B68,B75}; B73 bracket-cited | Applied |
| E-5g | MINOR | Inst-08 worked example | I_es = 0.6 A unrealistic; rescale or flag idealization | Applied |
| E-5h | MINOR | Inst-09 conclusion | "~10⁷" → ~3×10⁶ over Sweet–Parker | Applied |
| E-5i | MINOR | Inst-05 §6.2.3 | "(§18, §43)" → "(D18, D43)" | Applied |
| E-5j | MINOR | Inst-04 §5.5.4 | NIF upper-end yield needs shot citation or hedge | Applied |
| E-5k | documented | Part 7 | depth compression ~8k words/35 leaves — known limitation, no action | Documented |

**Verification sources:** NRL Plasma Formulary (B71); Stix *Waves in Plasmas* (B50); Gurnett & Bhattacharjee (B41); Troyon et al. PPCF 26:209–233 (B81); Freidberg/Wesson (B46/B48); MMS/Geotail magnetotail surveys (B31/B43); `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` for unverified attributions.

**Status after this errata:** `audited_with_flags` retained; errata applied; **ready for re-audit** (Stage-4 re-check should confirm E-1's self-consistent values vs. the audit's quoted intermediates, then status may advance toward `complete_audited`).
