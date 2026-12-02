---
title: "PHYS-D20 — ERRATA 01 (2026-11-24)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D20-quantum-mechanics/installments/PHYS-D20-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-30
location: "`installments/PHYS-D20-Inst-09.md`, Worked Example 7.4 (~line 79)."
erroneous_text: "\"The transition \\(l=0\\to1\\) has energy \\(E_1-E_0=2B=6.42\\times10^{-22}\\) J = 4.0×10⁻³ eV, corresponding to a wavelength \\(\\lambda=hc/E=6.63\\times10^{-34}(3\\times10^8)/(6.42\\times10^{-22})=3.1\\times10^{-4}\\) m = 0.31 mm — submillimeter radiation.\""
correction: "With \\(B=2.13\\times10^{-22}\\) J (correct as printed), the \\(l=0\\to1\\) transition energy is"
verification: "Recomputed from first principles; agrees with CODATA HCl rotational constant \\(B_e\\approx10.6\\ \\mathrm{cm^{-1}}\\) (≈318 GHz; \\(2B_e/c\\approx636\\) GHz line)."
---
# PHYS-D20 — ERRATA 01 (2026-11-24)

*Protocol S4: corrections to installment prose are recorded here as dated errata; the original installment text is preserved unmodified. Each entry gives: location, erroneous text, corrected value, verification.*

## E-01.1 — Inst-09, Worked Example 7.4 (HCl rotational constant): transition energy and wavelength (MAJOR)

**Location:** `installments/PHYS-D20-Inst-09.md`, Worked Example 7.4 (~line 79).

**Erroneous text:** "The transition \(l=0\to1\) has energy \(E_1-E_0=2B=6.42\times10^{-22}\) J = 4.0×10⁻³ eV, corresponding to a wavelength \(\lambda=hc/E=6.63\times10^{-34}(3\times10^8)/(6.42\times10^{-22})=3.1\times10^{-4}\) m = 0.31 mm — submillimeter radiation."

**Correction:** With \(B=2.13\times10^{-22}\) J (correct as printed), the \(l=0\to1\) transition energy is
\[
E_1-E_0=2B=4.26\times10^{-22}\ \mathrm{J}=2.66\times10^{-3}\ \mathrm{eV},
\]
and the wavelength is
\[
\lambda=\frac{hc}{E_1-E_0}=\frac{6.63\times10^{-34}\times3\times10^{8}}{4.26\times10^{-22}}
=4.67\times10^{-4}\ \mathrm{m}\approx0.47\ \mathrm{mm},
\]
corresponding to a frequency \(\nu=(E_1-E_0)/h=642\) GHz — matching the observed HCl \(J=0\to1\) rotational line (~625–640 GHz, far-infrared/submillimeter). The printed "6.42×10⁻²² J", "4.0×10⁻³ eV", "3.1×10⁻⁴ m", and "0.31 mm" are incorrect; the earlier quantities \(\mu=1.62\times10^{-27}\) kg, \(I=2.61\times10^{-47}\) kg·m², \(B=2.13\times10^{-22}\) J, and \(\nu=B/h=321\) GHz are correct (note: \(\nu=B/h\) is the rotational constant expressed as a frequency; the \(0\to1\) transition frequency is \(2B/h=642\) GHz).

**Verification:** Recomputed from first principles; agrees with CODATA HCl rotational constant \(B_e\approx10.6\ \mathrm{cm^{-1}}\) (≈318 GHz; \(2B_e/c\approx636\) GHz line).

## E-01.2 — Inst-13, §9.2: garbled inline mass-ratio expression (MODERATE)

**Location:** `installments/PHYS-D20-Inst-13.md`, §9.2 (~line 63).

**Erroneous text:** "with the nuclei treated as fixed because \(m_{\mathrm{nuclei}}\gg m_e\nnu\ntimes 10^3\)."

**Correction:** intended text — "with the nuclei treated as fixed because \(m_{\mathrm{nuclei}}/m_e\sim10^3\)–\(10^5\)." (Nuclear masses exceed the electron mass by three to five orders of magnitude; the Born–Oppenheimer parameter is \(\kappa=(m_e/M)^{1/4}\sim0.05\)–\(0.1\).)

**Verification:** Standard Born–Oppenheimer mass-ratio estimate.

## E-01.3 — Minor items (MINOR)

- **Inst-10, Worked Example 7.8:** "1.4%" and "1.3%" appear in successive sentences; the correct figure is 1.3% (ratio 10/π²−1=0.0133). Final value stands.
- **Inst-09 §13.5-style unit check** (Worked Example 7.5): one unit-check line contains an ellipsis ("...") where an intermediate step was elided; the conclusion is correct.
- **Inst-09 and Inst-12 headers:** "PRIMARY SOURCES" line lacks a trailing colon present in other installments (cosmetic).
- **Inst-15, Worked Example 10.2:** the worked example first computes the AB phase with a Gaussian-unit \(1/c\) factor (5.07 rad) and then corrects to SI (eΦ/ħ≈1.5 rad) within the same example. The final SI result is correct; the inline correction is retained as transparent self-correction but is stylistically awkward — readers should use the SI result.
- **Inst-23 bibliography:** edition-level ISBNs for Cohen-Tannoudji Vol. I and Shankar 2nd ed. should be verified against the publisher's catalog before external citation; all listed works are real.

*End of ERRATA-01. All corrections verified by recomputation. Original installments unmodified per S4.*
