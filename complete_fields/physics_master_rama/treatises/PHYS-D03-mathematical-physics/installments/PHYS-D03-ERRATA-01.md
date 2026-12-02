---
title: "PHYS-D03 — ERRATA 01 (2026-11-24)"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D03-mathematical-physics/installments/PHYS-D03-ERRATA-01.md
document_type: treatise
last_reviewed: 2026-11-30
location: "Inst-06 §6.2, displayed formula and following sentence."
error: "The formula reads `G(x,ξ) = (1/4π){1/|x−ξ| − (|ξ|/a)/|x−ξ*|}` with \"the image has strength −|ξ|/a\". The ratio is inverted."
correction: "For source at ξ inside sphere |x| = a, image at ξ* = (a²/|ξ|²)ξ with strength −(a/|ξ|) (i.e., image charge −qa/d, d = |ξ|):"
---
# PHYS-D03 — ERRATA 01 (2026-11-24)

Corrections issued per S4 protocol following `audit/PHYS-D03_AUDIT.md`. Installment prose is NOT silently rewritten; these dated notes are the authoritative corrections. Where a correction affects a displayed formula, the corrected text below is authoritative.

## E-01 — Inst-06 §6.2: Kelvin-image Green's function for the grounded sphere (MAJOR)

**Location:** Inst-06 §6.2, displayed formula and following sentence.

**Error:** The formula reads `G(x,ξ) = (1/4π){1/|x−ξ| − (|ξ|/a)/|x−ξ*|}` with "the image has strength −|ξ|/a". The ratio is inverted.

**Correction:** For source at ξ inside sphere |x| = a, image at ξ* = (a²/|ξ|²)ξ with strength −(a/|ξ|) (i.e., image charge −qa/d, d = |ξ|):

G(x, ξ) = (1/4π){ 1/|x−ξ| − (a/|ξ|)/|x − ξ*| }.

Boundary check (unchanged, and it confirms the correction): on |x| = a, |x−ξ| = (|ξ|/a)|x−ξ*|, hence 1/|x−ξ| = (a/|ξ|)/|x−ξ*| and G = 0 on ∂B_a. The worked example 6.2 in the same section already uses the correct image charge −q·a/d = −5.0×10⁻¹⁰ C; only the displayed formula and the strength phrase were wrong.


![PHYS-D03 Mathematical Physics: Nearly-free electron bands E(k) — 1D lattice](assets/plots/bands_e_k.png) <!-- asset:PHYS-D03-bands_e_k.png -->
## E-02 — Inst-06 §6.6 and Figure 6.1: 1D retarded wave Green's function (MAJOR)

**Location:** Inst-06 §6.6 ("in 1D it is (c/2)·1_{|x|<ct}") and Figure 6.1 panel (c) ("top-hat of height c/2").

**Error:** amplitude c/2 is the kernel for the rescaled operator c⁻²∂_t² − ∂_x², inconsistent with the stated operator (∂_t² − c²Δ)G = δ used for the 3D and 2D entries in the same paragraph.

**Correction:** In 1D, for (∂_t² − c²∂_x²)G = δ(x,t):

G_ret(x,t) = (1/(2c))·θ(ct − |x|)   (t > 0),

a top-hat of height 1/(2c) supported inside the forward light cone — consistent with the 3D result δ(t−r/c)/(4πc²r) and with Duhamel superposition for u_tt = c²u_xx + f.

## E-03 — Inst-02 §2.15: von Neumann hidden-variable claim (MODERATE)

**Location:** Inst-02 §2.15, "Abandoned approaches" item (iii).

**Correction:** Replace the claim that "von Neumann's 1932 work showed that hidden-variable theories compatible with quantum statistics cannot reproduce quantum mechanics — a mathematical result that ended a research program" with: von Neumann's 1932 no-hidden-variables argument was later shown (Bell 1964) to rest on an assumption not implied by the quantum formalism, and Bohm's 1952 pilot-wave model provides a hidden-variable theory reproducing quantum statistics; the episode is now a standard case study in the difference between a proof and a proof-sketch, not a settled impossibility theorem.

## E-04 — Inst-16 §19.4: heat-kernel boundary term sign (MINOR)

**Location:** Inst-16 §19.4, heat-kernel expansion `Tr(e^{tΔ}) ~ (4πt)^{−n/2}[Vol + (√π/2)t·Area(∂Ω) + …]`.

**Correction:** Qualify that the boundary coefficient's sign depends on boundary conditions — negative for Dirichlet (the case relevant to drums), positive for Neumann: `Tr ~ (4πt)^{−n/2}[Vol(Ω) ∓ (√π/2)t·Area(∂Ω) + O(t²)]` (minus for Dirichlet, plus for Neumann).

## E-05 — Inst-07 Worked example 7.2: residue arithmetic slip (MINOR)

**Location:** Inst-07 §7.3, Worked example 7.2.

**Correction:** "the residue at s = 0 gives the static deflection A = 10/300 = 1/30 m" should read A = 10/400 = 0.025 m = 1/40 m (the denominator (s+10)²+300 evaluated at s = 0 is 400). The stated consistency check x(∞) = F₀/k = 0.025 m and the final x(t) formula were already correct.

## E-06 — Inst-07 Worked example 7.3: numerator slip (MINOR)

**Location:** Inst-07 §7.4, Worked example 7.3.

**Correction:** 343×2.4048 = 824.85, not 825.2; f_{0,1} = 656.4 Hz (the value 656.7 Hz in Inst-07 should read ≈656.4 Hz). Inst-14 Problem 16.1 already gives the correct value.

## E-07 — Editorial notes (MINOR, no math change)

- Inst-06 §6.4: the Helmholtz fundamental-solution units paragraph retains an intermediate false start and self-correction; the final dimensional statement ([G] = L⁻¹ for (∇²+k²)G = −δ) is correct. Future installments should not publish intermediate incorrect derivations.
- Inst-07 Worked example 7.1: retains a Parseval exponent-slip plus inline correction; final verified values (0.1772 vs 0.1773) are correct.
- Inst-05 §5.2: parabolic row of the signature table is heuristic; treat "signature (n,0,1)" as shorthand for "rank-n second-order part with one null direction" rather than a literal quadratic-form signature.

## Bibliography gap-fill (per audit §D)

Added to `plan/BIBLIOGRAPHY.md` as entries 61–64: Painlevé monograph (Fokas–Its–Kapaev–Novokshenov), Arnold catastrophe theory, Bensoussan–Lions–Papanicolaou homogenization, Mariño resurgence. The metrology-comparison gap is **waived**: DLMF [B51] already anchors special-function reference values; §17.6 is adequate for a methods treatise.
