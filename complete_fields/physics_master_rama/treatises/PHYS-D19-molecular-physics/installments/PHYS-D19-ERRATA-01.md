---
title: "PHYS-D19 — ERRATA INSTALLMENT 01"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D19-molecular-physics/installments/PHYS-D19-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: "PHYS-D19-ERRATA-01 · **Date:** 2026-11-24 · **Status:** corrections applied per STANDARDS_ADDENDUM §S4 (dated correction notes; no silent edits to audited installments)"
source: "`audit/PHYS-D19_AUDIT.md` (verdict `audited_with_flags`, 2026-11-24), errata list ERR-01…ERR-09."
companion_file: "`installments/PHYS-D19-GLOSSARY-ADD-01.md` (ERR-06 glossary supplement)."
---
# PHYS-D19 — ERRATA INSTALLMENT 01

**Document ID:** PHYS-D19-ERRATA-01 · **Date:** 2026-11-24 · **Status:** corrections applied per STANDARDS_ADDENDUM §S4 (dated correction notes; no silent edits to audited installments)
**Source:** `audit/PHYS-D19_AUDIT.md` (verdict `audited_with_flags`, 2026-11-24), errata list ERR-01…ERR-09.
**Companion file:** `installments/PHYS-D19-GLOSSARY-ADD-01.md` (ERR-06 glossary supplement).

Each entry gives: **original claim / location → corrected statement → verification or derivation → evidence level → affected file.** Installment text is *not* edited in place; this file is the authoritative correction record. Readers should treat the corrected statements below as superseding the cited passages.

---


![PHYS-D19 Molecular Physics: Morse potential V(r)=D(1−e^(−a(r−r₀)))² + levels](assets/plots/morse.png) <!-- asset:PHYS-D19-morse.png -->
## ERR-01 (MAJOR) — Benzene Hückel π eigenvalues

- **Location:** `PHYS-D19-Inst-04.md` §5.4.3 ("Hückel secular determinant and Slater rules").
- **Original claim:** "benzene's six π levels at α ± β, ±√3β (doubly degenerate) with a closed shell of 6 π electrons."
- **Correction:** The Hückel spectrum of benzene (six-membered ring, α on diagonal, β on each C–C bond) is

  **ε_k = α + 2β cos(2πk/6), k = 0,…,5**, giving levels:
  - **α + 2β** (nondegenerate, bonding)
  - **α + β** (doubly degenerate, bonding)
  - **α − β** (doubly degenerate, antibonding)
  - **α − 2β** (nondegenerate, antibonding)

  (With the usual convention β < 0, the two lowest levels α+2β and α+β are the occupied bonding MOs; six π electrons fill them as a closed shell — the qualitative conclusion survives.) The printed values α±β, ±√3β do not correspond to benzene; ±√3β-type splittings belong to other ring sizes (e.g., cyclopropenyl/cyclobutadiene-type spectra), not C₆H₆.
- **Verification:** Direct diagonalization of the 6×6 cyclic Hückel matrix H_ij = αδ_ij + β(δ_{i,j±1}); eigenvalues α+2β, α+β (×2), α−β (×2), α−2β. Standard result, reproduced in every π-electron textbook.
- **Evidence level:** Level A (re-derived independently; also matches audit recomputation).
- **Affected file:** `PHYS-D19-Inst-04.md` §5.4.3; equation-catalog row "det|H_μν − εS_μν| = 0" is unaffected.

## ERR-02 (MODERATE) — NH₃ maser transition mislabeled J = K = 1

- **Location:** `PHYS-D19-Inst-06.md` §7.3.5 (worked example) and the §7.3 Figure 7.1 description; also echoed in Inst-06 SESSION CONTINUITY RECORD.
- **Original claim:** "the J = K = 1 inversion transition used by the ammonia maser" at 23.87 GHz.
- **Correction:** The ammonia maser operates on the **J = K = 3** inversion doublet of the (v₂ = 1) umbrella level at **23.870 GHz** (λ ≈ 1.256 cm). The J = K = 1 inversion line lies at ~23.69 GHz (Δν̃ ≈ 0.79 cm⁻¹ × c ≈ 23.7 GHz) — the worked-example arithmetic (0.79 cm⁻¹ → 23.7 GHz) is correct, but the quantum numbers attached to the maser line are wrong. The Δν̃ ≈ 0.79 cm⁻¹ figure should be understood as the order-of-magnitude illustrative splitting; the J = K = 3 maser transition's actual splitting is ≈ 0.796 cm⁻¹.
- **Verification:** Townes et al. 1955/1958 molecular-beam maser work [D19-B22] uses the (J,K) = (3,3) inversion transition at 23.870 GHz — the canonical ammonia-maser frequency; J = K = 1 is a nearby but distinct inversion line.
- **Evidence level:** Level A.
- **Affected files:** `PHYS-D19-Inst-06.md` §7.3.5 and Fig 7.1 caption (Fig 7.1's "ν ≈ 23.87 GHz" remains correct; only the J,K label needs correction).

## ERR-03 (MODERATE) — para-H₂ symmetry labels

- **Location:** `PHYS-D19-Inst-04.md` §5.2.3 (nuclear-spin-statistics parenthetical).
- **Original claim:** "para-H₂ has I = 0, symmetric spin, and even J for the antisymmetric electronic ground state."
- **Correction:** Both labels are wrong; the conclusions (para → even J, ortho → odd J, 3:1 ratio) are correct. The consistent symmetry chain is:
  - The X¹Σg⁺ electronic ground state of H₂ is **symmetric** (gerade, +) under nuclear exchange — not antisymmetric.
  - The I = 0 nuclear-spin singlet (para-H₂) is **antisymmetric** under nuclear-spin exchange (the I = 1 triplet, ortho-H₂, is symmetric).
  - The vibrational ground state is symmetric (+); the rotational wavefunction carries parity (−1)^J, i.e., **even J is symmetric, odd J antisymmetric** under exchange.
  - Total wavefunction must be **antisymmetric** for two spin-½ fermions: (electronic +)(vibrational +)(rotational parity)×(nuclear spin) = −1 ⇒ even J pairs with the antisymmetric I = 0 singlet (para), odd J with the symmetric I = 1 triplet (ortho). Statistical weights 1 (para) vs 3 (ortho) give the 3:1 high-T ratio.
- **Evidence level:** Level A (standard result; also consistent with Inst-03 §4.2.1).
- **Affected file:** `PHYS-D19-Inst-04.md` §5.2.3.

## ERR-04 (MODERATE) — Einstein-A working prefactor

- **Location:** `PHYS-D19-Inst-04.md` §5.6.1 ("In wavenumber units (cm⁻¹) the working formula is A_{ul}[s⁻¹] = 2.0261×10⁻⁶ ν̃³[cm⁻¹] · |μ_{ul}|²[D²]/(2J_l+1)…").
- **Original claim:** prefactor **2.0261×10⁻⁶**.
- **Correction:** Independent SI derivation gives

  A_{ul} = ω³ S/(3πε₀ℏc³), with ω = 2πcν̃ and S = |μ_{ul}|² the M-summed line strength (Hönl–London factor included).

  Substituting ν̃ in cm⁻¹ and S in Debye² (1 D = 3.33564×10⁻³⁰ C·m):

  **A_{ul}[s⁻¹] ≈ 3.14×10⁻⁷ · ν̃³[cm⁻¹] · S[D²]**

  i.e., the printed prefactor 2.0261×10⁻⁶ is **~6.5× too large** (ratio ≈ 6.46). The formula's degeneracy convention must also be stated explicitly: if |μ_{ul}|² denotes the *permanent* transition dipole squared, the rotational line-strength factor (e.g., J/(2J+1) for a ¹Σ linear rotor) must be applied separately; the /(2J_l+1) denominator as printed is ambiguous and should be replaced by the line-strength convention above. Note also that the SI formula printed just above it ("A = (16π³ν̃³/(3ε₀hc³))|μ|²/(2J+1)") is missing the 1/(4πε₀) Coulomb factor and should be read as the Gaussian-cgs form; the corrected working formula above is the consistent SI statement.
- **Verification:** Numerical check for CO J = 1→0 (ν̃ = 3.845 cm⁻¹, μ = 0.110 D, S = μ²/3): corrected prefactor gives A ≈ 7.2×10⁻⁸ s⁻¹ — matching the literature value (~7.4×10⁻⁸ s⁻¹) and the treatise's own "10⁻⁷–10⁻⁸ s⁻¹" statement in §5.6.3/Inst-03. The printed prefactor would give ~4.6×10⁻⁷ s⁻¹, inconsistent with both.
- **Evidence level:** Level A (derived from first principles in SI and verified against a known transition).
- **Affected file:** `PHYS-D19-Inst-04.md` §5.6.1; equation catalog E15 ("A = 64π⁴ν̃³|μ_fi|²/[3hc³(2J″+1)]") is the cgs form and remains dimensionally consistent — no change needed, but the convention note above applies.

## ERR-05 (MODERATE) — H + H₂ measured thermal rate

- **Location:** `PHYS-D19-Inst-04.md` §5.7.4 (worked TST example).
- **Original claim:** "to be compared with the measured thermal rate ~10⁻¹²–10⁻¹⁰ cm³/s at 300 K."
- **Verification (performed against literature; D39 corpus checked — it cites H+H₂ only qualitatively as an exact-quantum benchmark, no rate value):** The converged literature value is far lower. Exact quantum scattering on the Mielke–Peterson–Schwenke–Garrett H₃ PES (PRL 91, 063201 (2003), theory and shock-tube experiment agreeing over 167–2112 K) and the subsequent OPC study (Lique, Honvault & Faure, J. Chem. Phys. 137, 154303 (2012), agreeing with the Schulz & LeRoy 1965 flow-tube data at 300–444 K) place the 300 K thermal rate at **order 10⁻¹³–10⁻¹⁴ cm³ molecule⁻¹ s⁻¹** (tunneling-dominated, strongly T-dependent; ≈2×10⁻¹² cm³/s near 1000 K). The printed range 10⁻¹²–10⁻¹⁰ is **high by ~1–2 orders of magnitude** at 300 K.
- **Correction:** Replace the comparison figure with: "the measured thermal rate at 300 K is ~10⁻¹³–10⁻¹⁴ cm³ molecule⁻¹ s⁻¹, rising steeply with T (≈10⁻¹² near 500–1000 K); the classical-TST estimate (~10⁻¹⁵–10⁻¹⁸) sits below experiment because it omits tunneling, which dominates at 300 K — consistent with the known crossover temperature T_c = ℏω‡/k_B ≈ 345 K for this reaction." The pedagogical conclusion (TST is an estimate of form, not precision) is unchanged.
- **Evidence level:** Level B→A (converged exact-quantum + experiment agreement; flagged Level C in the original text, corrected value supported by primary literature).
- **Affected file:** `PHYS-D19-Inst-04.md` §5.7.4. Suggested new bibliography keys for a future bibliography errata pass: Mielke et al., PRL 91, 063201 (2003); Lique et al., JCP 137, 154303 (2012).

## ERR-06 (MODERATE) — Part 13 glossary coverage

- **Location:** `PHYS-D19-Inst-10.md` §§13.1–13.2 (~60 defined terms vs plan ~300).
- **Disposition:** Per audit guidance ("expand … or formally document"), **both** actions taken: (i) a glossary-expansion supplement `installments/PHYS-D19-GLOSSARY-ADD-01.md` adds ~120 further defined terms in five thematic groups, bringing total coverage to ~180 terms; (ii) the residual shortfall vs the plan's ~300 is **formally documented and accepted**: the plan's leaf-count tree is a topic inventory, not a glossary-length spec (already noted in plan/TOC_AND_ALLOCATION.md "ACTUAL MAPPING"); the delivered glossary now covers all recurring vocabulary of Parts 1–15 plus the supplement. This acceptance is recorded here as the dated decision; no further glossary installments are planned unless a re-audit objects.
- **Evidence level:** n/a (coverage decision).
- **Affected files:** `installments/PHYS-D19-GLOSSARY-ADD-01.md` (new); `PHYS-D19-Inst-10.md` §13.2 (superseded/extended by the supplement).

## ERR-07 (MINOR) — HCl isotope ω_e/ν₀ mixing

- **Location:** `PHYS-D19-Inst-02.md` §3.6.1 (worked example).
- **Original claim:** "ν̃(DCl)/ν̃(HCl) ≈ √(μ_HCl/μ_DCl) ≈ 0.717, so DCl's fundamental lies near 2091 cm⁻¹ — close to the observed 2090.9 cm⁻¹."
- **Correction:** The ratio check is internally inconsistent as written: 0.717 × ω_e(HCl) = 0.717 × 2990.9 = **2146 cm⁻¹**, not 2091. The observed DCl fundamental ν₀(DCl) = 2090.9 cm⁻¹ is a *fundamental* (ν₀ = ω_e − 2ω_ex_e), whereas the text multiplies the *harmonic* ω_e. The like-for-like check is either (a) ν₀(DCl)/ν₀(HCl) ≈ √(μ_HCl/μ_DCl) using fundamentals on both sides (0.717 × 2886 ≈ 2069 cm⁻¹ vs observed 2090.9 — residual ~1% reflecting anharmonicity/isotope-dependence of ω_ex_e), or (b) ω_e(DCl) ≈ 0.717 × ω_e(HCl) ≈ 2146 cm⁻¹ (the correct harmonic-frequency prediction). Both statements are consistent once e/0 quantities are not mixed.
- **Evidence level:** Level A (arithmetic; constants from CCCBDB/Herzberg [D19-B42], [D19-B77]).
- **Affected file:** `PHYS-D19-Inst-02.md` §3.6.1. The terminology distinction ω_e vs ν_0 is already catalogued in Part 3; this is an application slip, not a conceptual error.

## ERR-08 (MINOR) — [D19-B41] Kekulé Berichte page range (CONFIRMED)

- **Location:** `plan/BIBLIOGRAPHY.md` entry 41 (historical-anchor note); flagged OPEN in `PHYS-D19-Inst-10.md` §15.3(viii) and §15.2 ledger.
- **Original claim:** Kekulé (1865) *Berichte der deutschen chemischen Gesellschaft* 3, **1334–1434**.
- **Correction (confirmed against B93, which is verified correct):** the German version "Ueber die Constitution der aromatischen Verbindungen," Ber. Dtsch. Chem. Ges. 3 (1870), spans **~1305–1307**; the French original is Bull. Soc. Chim. France (3e série) 3 (1865), **98–110** ([D19-B93], DOI 10.1002/jlac.18661370202 for the Annalen development). "1334–1434" is inconsistent with both the paper's length and the verified B93 citation. **Amend B41's page range to 1305–1307 and cross-reference B93.** Per §S4 the bibliography file is not edited silently; this note is the dated correction. The §15.3(viii) residual-gap item and the §15.2 ledger row "[D19-B41] Kekulé Berichte page range … OPEN" are hereby **CLOSED** by this errata.
- **Evidence level:** Level A (archival citation verification).
- **Affected file:** `plan/BIBLIOGRAPHY.md` entry 41 (correction recorded here); `PHYS-D19-Inst-10.md` §15.2/§15.3 (status update).

## ERR-09 (MINOR) — Stale installment headers and thin symbol index

- **Location:** Installment metadata headers `PHYS-D19-Inst-01.md` … `PHYS-D19-Inst-09.md` ("COMPLETION STATUS: IN PROGRESS", stale bibliography counts "86/94 entries" vs final 112); `PHYS-D19-Inst-10.md` §13.4 symbol index (~28 grouped entries for ~150+ symbols).
- **Disposition:** (i) The headers are superseded by `00_metadata.json` (status `audited_with_flags`); they will be refreshed at the next revision pass — **deferred, accepted as cosmetic** (audit severity MINOR). (ii) The symbol index is **accepted as-is for this revision**: the equation index (E1–E40) plus §13.4 grouped entries cover the symbols used in worked examples; a fuller symbol index is logged as optional future work. No content corrections required.
- **Evidence level:** n/a (editorial).
- **Affected files:** `PHYS-D19-Inst-01.md` … `-09.md` headers (deferred refresh); `PHYS-D19-Inst-10.md` §13.4 (accepted).

---

## Residual-gap ledger update

The eight residual gaps recorded in `PHYS-D19-Inst-10.md` §15.3 (items i–viii) stand **unchanged** except item (viii), which is closed by ERR-08 above. All other installments are unaffected by this errata.

## Verification summary

| Erratum | Severity | Disposition |
|---|---|---|
| ERR-01 Hückel benzene eigenvalues | MAJOR | Corrected (this file) |
| ERR-02 NH₃ maser J=K label | MODERATE | Corrected |
| ERR-03 para-H₂ symmetry labels | MODERATE | Corrected |
| ERR-04 Einstein-A prefactor | MODERATE | Corrected (re-derived, 3.14e-7) |
| ERR-05 H+H₂ thermal rate | MODERATE | Verified vs literature; corrected (~10⁻¹³–10⁻¹⁴ at 300 K) |
| ERR-06 glossary depth | MODERATE | Supplement issued + shortfall formally documented |
| ERR-07 HCl ω_e/ν₀ | MINOR | Corrected |
| ERR-08 B41 page range | MINOR | Confirmed; 1305–1307; gap item closed |
| ERR-09 headers/symbol index | MINOR | Deferred/accepted (cosmetic) |

**Status after this installment:** all CRITICAL/MAJOR and all MODERATE errata resolved or formally dispositioned; treatise is **ready for re-audit** per §S4. Metadata status remains `audited_with_flags` pending the re-audit verdict.

---

## SESSION CONTINUITY RECORD

```
INSTALLMENT:     PHYS-D19-ERRATA-01 (post-audit correction record)
DATE:            2026-11-24
STATUS:          COMPLETE — ERR-01..ERR-09 dispositioned; glossary supplement
                 PHYS-D19-GLOSSARY-ADD-01 issued; B41 gap closed; residual gaps
                 i–vii unchanged.
COVERAGE:        N/A (corrections record, not new content)
WORKED EXAMPLES: ERR-04 prefactor re-derived (3.14e-7); ERR-05 rate verified
                 vs Mielke 2003 PRL + Lique 2012 JCP; ERR-07 isotope arithmetic
EVIDENCE LEVELS: A for ERR-01..04, 07, 08; B→A for ERR-05; n/a for 06, 09
CITATIONS USED:  D19-B22, B27, B31, B42, B46, B77, B79, B93 (existing keys);
                 external verification: Mielke et al. PRL 91:063201 (2003),
                 Lique et al. JCP 137:154303 (2012), Schulz & LeRoy JCP 42:3869
                 (1965) — flagged for bibliography errata pass
CARRIED FLAGS:   residual gaps §15.3 i–vii; stale Inst-01–09 headers (deferred);
                 thin symbol index (accepted)
NEXT STAGE:      independent re-audit per STANDARDS_ADDENDUM §S4
```
