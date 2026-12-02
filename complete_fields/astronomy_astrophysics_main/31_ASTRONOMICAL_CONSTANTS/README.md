---
domain_id: AA-31-000
title: Astronomical Constants — Directory Index
version: 0.1
status: DRAFT
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-constants
evidence_labels: [EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, CONTESTED]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/31_ASTRONOMICAL_CONSTANTS/README.md
document_type: index
last_reviewed: 2026-11-24
---

# 31_ASTRONOMICAL_CONSTANTS — Index

Verified archive of the physical, astronomical, and cosmological constants
used throughout this corpus. All values are real CODATA 2018/2022, IAU
(2012/2015), JPL DE440, Planck 2018, or PDG values — nothing invented.





## Files

| File | Description | Status |
|------|-------------|--------|
| `constants.csv` | Master table: ~80 constants with symbol, value, uncertainty, units, definition_type (EXACT_DEFINED/MEASURED), reference, measurement method, year verified. | DRAFT |
| `CONSTANTS.md` | Treatise: definitions, measurement history, best values with uncertainties, exact-vs-measured analysis, measurement-method survey (§16), uncertainty-propagation worked examples (§17), and use in astronomy. ~5,100 words. | DRAFT |

## Contents overview (constants.csv)

- **Exact SI-defined** — c, h, ħ, k_B, e, N_A, σ_SB, R, eV, b_Wien, g₀,
  AU, parsec, light-year, Julian year, IAU nominal solar parameters.
- **Measured fundamental** — G, α, α_s(M_Z), ε₀, μ₀.
- **Atomic/nuclear/particle** — m_e, m_p, m_n, u, rest energies, mass ratios,
  R∞, E_h, Ry, a₀, Compton wavelengths, μ_B, μ_N, proton radius, neutron
  lifetime.
- **Solar/stellar** — GM_☉, M_☉, R_☉, L_☉, T_eff,☉, M_V,☉.
- **Planetary** — GM and mass for Mercury→Neptune + Moon; Earth equatorial
  and mean radius; mean radii for Moon, Mars, Jupiter, Saturn.
- **Cosmological/CMB** — H₀ (Planck 67.36±0.54 and SH0ES 73.04±1.04 — the
  Hubble tension), Ω_m/Ω_Λ/Ω_b/Ω_c, σ₈, n_s, t₀, T_CMB, ρ_c,0.

## Usage notes

- Cite `constants.csv` for machine-readable values; `CONSTANTS.md` for
  context, history, and caveats.
- `definition_type = EXACT_DEFINED` means zero uncertainty (SI-defined or
  conventional/nominal); `MEASURED` carries a 1σ uncertainty in the stated
  units.
- For orbital dynamics prefer GM over mass (G is only known to ~2×10⁻⁵).
- See `CONSTANTS.md` §10 for known tensions (Hubble constant, neutron
  lifetime, α-variation) and §12 for full bibliography.
