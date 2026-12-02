---
title: "PHYS-D26 ERRATA 01 — dated corrections to audited installments"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D26-condensed-matter/installments/PHYS-D26-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-24
date: "2026-11-24 · **Trigger:** `audit/PHYS-D26_AUDIT.md` findings F-1–F-4 (F-5/F-6 are waivers/deferrals, not text corrections). Per S4 protocol, original installment prose is NOT silently rewritten; corrections are recorded here."
---
# PHYS-D26 ERRATA 01 — dated corrections to audited installments

**Date:** 2026-11-24 · **Trigger:** `audit/PHYS-D26_AUDIT.md` findings F-1–F-4 (F-5/F-6 are waivers/deferrals, not text corrections). Per S4 protocol, original installment prose is NOT silently rewritten; corrections are recorded here.

## E-1 (MAJOR — audit F-1): Inst-09 §10.1 worked example, Step 2 — BCS T_c conversion error

**Location:** `installments/PHYS-D26-Inst-09.md`, worked example "estimating the critical temperature of a BCS superconductor from the Debye frequency", Step 2.

**Error:** The text states $k_BT_c = 3.9\times10^{-3}$ eV "⇒ $T_c \approx 4.5$ K". The conversion is wrong: $T_c = 3.9\times10^{-3}\ \mathrm{eV} / (8.617\times10^{-5}\ \mathrm{eV/K}) \approx 45.4$ K (≈ 46 K).

**Corrected statement:** With $N(0)V = \lambda = 0.5$, the weak-coupling BCS formula gives $k_BT_c \approx 3.9\times10^{-3}$ eV, i.e., $T_c \approx 46$ K. This result is *not* consistent with the McMillan estimate (≈ 3.6 K) for the same parameters — the discrepancy is instructive: (i) the BCS exponent uses $1/(N(0)V)$ with $V$ the pairing interaction, which is not identical to the Eliashberg $\lambda$; (ii) at $\lambda = 0.5$ the system is outside the strict weak-coupling regime, and the "BCS limit" heuristic $T_c \lesssim \omega_D/10 \approx 30$ K quoted in Step 3 is indeed violated — demonstrating why strong-coupling Eliashberg theory and the Coulomb pseudopotential $\mu^*$ are needed for quantitative work. The worked example should be read as: McMillan ≈ 3.6 K (reliable), naive BCS ≈ 46 K (overestimate outside weak coupling), illustrating the limits of each formula.

**Verification source:** recomputation with $k_B = 8.617\times10^{-5}$ eV/K; McMillan formula as printed in the installment.


![PHYS-D26 Condensed Matter Physics: Nearly-free electron bands E(k) — 1D lattice](assets/plots/bands.png) <!-- asset:PHYS-D26-bands.png -->

![PHYS-D26 Condensed Matter Physics: Nearly-free electron bands](assets/diagrams/band_structure.svg) <!-- asset:PHYS-D26-band_structure.svg -->
## E-2 (MINOR — audit F-2): Inst-10 §14.1 Nobel count

**Location:** `installments/PHYS-D26-Inst-10.md`, §14.1.

**Error:** "six Nobel Prizes in the last 50 years" followed by a list of seven (1985 QHE [D26-B131], 1987 high-$T_c$ [D26-B138], 1998 FQHE [D26-B132], 2000 heterostructures [D26-B140], 2007 GMR [D26-B139], 2010 graphene [D26-B133], 2016 topology [D26-B134]).

**Correction:** "seven Nobel Prizes in the last 40 years" (1985–2016).

## E-3 (MINOR — audit F-3): Inst-07 Figure 7.1 caption

**Location:** `installments/PHYS-D26-Inst-07.md`, figure caption for the antiferromagnet magnon dispersion.

**Clarification:** For a bipartite antiferromagnet with only nearest-neighbor Heisenberg exchange, the two magnon branches are degenerate throughout the Brillouin zone (not only at the zone boundary); the degeneracy is lifted only by further-neighbor or anisotropic exchanges. The caption's "degenerate at the magnetic zone boundary" should be read as "degenerate (for NN bipartite AFM)".

## E-4 (MINOR — audit F-4): Inst-05 §5.4.1 penetration-depth formula

**Location:** `installments/PHYS-D26-Inst-05.md`, §5.4.1.

**Clarification:** The printed $\lambda = \sqrt{m/(\mu_0 n e^2)}$ is the London penetration depth for carriers of charge $e$ and density $n$. For a superconductor the condensate carries charge $2e$ at pair density $n_s = n/2$, giving $\lambda_L = \sqrt{m^*/(\mu_0 (2e)^2 n_s)}$; numerically equivalent forms appear throughout the literature depending on the convention for $n$. The formula as printed is the schematic London form and should be read with the superconducting carrier convention.

## Waived / deferred findings

- **F-5 (word count 65,565 < 80,000 target):** WAIVED with justification — within the 50k–100k completion band; depth shortfall concentrated in Inst-04/Inst-06 (all subsections present). Recorded in metadata.
- **F-6 (glossary ~100 vs ~300 terms):** DEFERRED — expansion of the glossary to full ~300 terms is a candidate for a future supplement; the existing glossary covers the highest-frequency terms.
- **Bibliography gaps** (Varma et al., Parisi, Benalcazar–Bernevig–Hughes, non-Hermitian primary source, Kamihara et al., 2023 FQAH, QSL experimental papers): remain open; to be resolved at bibliography-verification stage or next revision. None are fabricated citations.
