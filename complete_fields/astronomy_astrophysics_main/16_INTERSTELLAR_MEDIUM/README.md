---
title: "Department 16 — Interstellar & Intergalactic Medium"
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/16_INTERSTELLAR_MEDIUM/README.md
document_type: index
last_reviewed: 2026-11-30
---
# Department 16 — Interstellar & Intergalactic Medium

18 treatises covering the interstellar medium (ISM), its phases,
composition, dynamics, and the gas flows that connect galaxies to the
larger universe. Domain IDs: AA-16-265 through AA-16-282.

## ISM Overview and Phases

| File | Domain | Description | Status |
|------|--------|-------------|--------|
| `265_interstellar_medium.md` | AA-16-265 | ISM overview: phases (CNM, WNM, WIM, HIM, molecular), pressure equilibrium, tracers | DRAFT |
| `266_interstellar_gas.md` | AA-16-266 | Atomic, molecular, and ionized gas: 21-cm line, H2, CO, ionization balance, Strömgren sphere | DRAFT |
| `267_interstellar_dust.md` | AA-16-267 | Dust composition, extinction, scattering, alignment, MRN distribution, PAHs | DRAFT |

## Nebulae and Cloud Structure

| File | Domain | Description | Status |
|------|--------|-------------|--------|
| `268_molecular_clouds.md` | AA-16-268 | Molecular cloud structure, filaments, cores, turbulence, chemistry | DRAFT |
| `269_giant_molecular_clouds.md` | AA-16-269 | GMC demographics, Galactic distribution, star formation, lifecycle | DRAFT |
| `270_h_ii_regions.md` | AA-16-270 | H II regions: Strömgren theory, ionization fronts, morphology, feedback | DRAFT |
| `271_reflection_nebulae.md` | AA-16-271 | Reflection nebulae: dust scattering, Pleiades, light echoes | DRAFT |
| `272_planetary_nebulae.md` | AA-16-272 | Planetary nebulae: AGB→PN→WD, morphology, chemical enrichment | DRAFT |
| `273_emission_nebulae.md` | AA-16-273 | Emission nebulae as a class: photoionization, shocks, line diagnostics | DRAFT |

## Chemistry

| File | Domain | Description | Status |
|------|--------|-------------|--------|
| `274_interstellar_chemistry.md` | AA-16-274 | Molecular inventory, chemical zones, COMs, PAHs, deuteration | DRAFT |
| `275_astrochemical_reactions.md` | AA-16-275 | Reaction kinetics: ion-molecule, grain-surface, ice, photochemistry | DRAFT |
| `276_cosmic_dust_formation.md` | AA-16-276 | Dust formation in AGB winds, supernovae, ISM growth, dust budget | DRAFT |

## Fields, Cosmic Rays, and Flows

| File | Domain | Description | Status |
|------|--------|-------------|--------|
| `277_interstellar_magnetic_fields.md` | AA-16-277 | Galactic magnetic field: Zeeman, Faraday, polarization, dynamo | DRAFT |
| `278_cosmic_rays_in_the_ism.md` | AA-16-278 | Cosmic rays: spectrum, propagation, ionization, pion decay | DRAFT |
| `279_intergalactic_medium.md` | AA-16-279 | IGM: Lyα forest, Gunn-Peterson, cosmic web, reionization | DRAFT |
| `280_circumgalactic_medium.md` | AA-16-280 | CGM: halo gas, HVCs, Magellanic Stream, metal absorption | DRAFT |
| `281_warm_hot_intergalactic_medium.md` | AA-16-281 | WHIM: missing baryons, O VI/O VII/O VIII, SZ effect | DRAFT |
| `282_gas_accretion_galactic_outflows.md` | AA-16-282 | Gas accretion modes, galactic winds, baryon cycle, feedback | DRAFT |

## Reading order

1. Start with `265_interstellar_medium.md` for the ISM overview.
2. Then `266_interstellar_gas.md`, `267_interstellar_dust.md` for
   composition.
3. `268`–`273` for nebulae and cloud structure.
4. `274`–`276` for chemistry and dust formation.
5. `277`–`278` for fields and cosmic rays.
6. `279`–`282` for the IGM, CGM, WHIM, and gas flows.

All files follow the corpus metadata standard (see
`../01_CORPUS_ARCHITECTURE/STANDARDS.md`).

## Depth-expansion pass (2026-11-24)

The eight shortest treatises — `274`, `275`, `277`, `278`, `279`,
`280`, `281`, and `282` — were expanded to ≥5,000 words each
(range ~5,000–5,300 after expansion; they previously ran
~2,200–4,000 words). Each received appended "Depth-Expansion
Notes" sections covering additional phases, chemistry,
observations, and open problems; no existing content was
rewritten. The remaining treatises (`265`–`273`, `276`) are still
~4,300–4,900 words and may warrant a similar pass. Status remains
DRAFT pending audit per `50_PROGRESS_REGISTRY/REGISTRY.md`.

## Depth-expansion sweep 2 (2026-11-24)

Re-checked every treatise against the ≥4,000-word threshold. All
17 treatises already met it (range 4,010–5,250 words by `wc -w`),
so no files required expansion except `276_cosmic_dust_formation.md`,
which sat at the threshold boundary (4,010 words; ~3,900 prose words
after markup stripping). It received an appended §17 "Depth-
Expansion Notes" covering the detailed condensation sequence
(corundum → spinel → forsterite/enstatite → iron; graphite/SiC for
C/O > 1), AGB dredge-up and the C/O bifurcation, supernova dust
formation vs. reverse-shock destruction, in-situ ISM grain growth,
observational diagnostics (IR excess, ALMA/JWST continuum, presolar
grains, depletion patterns), and open problems (dust budget,
high-redshift dust, PAH formation). Final count: 4,795 words.
Final word counts (wc -w): 265: 4,895; 266: 4,800; 267: 4,819;
268: 4,601; 269: 4,468; 270: 4,487; 271: 4,390; 272: 4,339;
273: 4,307; 274: 5,250; 275: 5,115; 276: 4,795; 277: 5,118;
278: 5,056; 279: 5,060; 280: 5,024; 281: 5,038; 282: 5,027 —
all ≥4,000; department total ~85,800 words.
