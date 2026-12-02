---
title: "Astrophysics & Cosmology — Corpus Notes"
corpus_id: rich
corpus_path: rich/physics/articles/astrophysics.md
document_type: document
last_reviewed: 2026-11-30
---
# Astrophysics & Cosmology — Corpus Notes

> **record_id:** PHYS-ART-ASTRO-001
> **record_type:** physics.article
> **topic:** astrophysics
> **subtopic:** stellar_cosmology
> **tags:** kepler, hr-diagram, blackbody-stars, dark-matter, hubble-tension
> **confidence:** 0.93
> **source_ref:** corpus-internal synthesis; constants per [[cite:PHYS-DS-CONST-009]], [[cite:PHYS-DS-CONST-001]]

## 1. Kepler's laws and orbital mechanics

> **[VERIFIED LAW]** Kepler's three laws (1609–1619) are exact for two-body orbits in Newtonian gravity: (1) orbits are ellipses with the central mass at a focus; (2) equal areas in equal times; (3) $T^2 \propto a^3$ with $T^2/a^3 = 4\pi^2/GM$.

The third law in solar-system units: $T^2(\mathrm{yr}) = a^3(\mathrm{AU})$ for solar-mass primaries. For exoplanets around other stars, $M = 4\pi^2 a^3 / G T^2$ — the basis of radial-velocity and transit mass estimates.

Orbit fixture: [[cite:PHYS-DS-SERIES-KEPLER-001]] ($e = 0.6$); diagram `assets/diagrams/orbit_diagram.svg`.

## 2. Stellar structure and the HR diagram

Stars are self-gravitating fusion reactors in hydrostatic equilibrium:

$$\frac{dP}{dr} = -\frac{GM(r)\rho(r)}{r^2}, \qquad \frac{dM}{dr} = 4\pi r^2 \rho$$

Energy transport by radiation (diffusion), convection (bulk motion), or conduction depending on opacity and temperature gradient.

> **[VERIFIED LAW]** The mass–luminosity relation $L \propto M^{3.5}$ (empirical, main sequence) explains why massive stars are brilliant but short-lived: $t_{\mathrm{MS}} \propto M/L \propto M^{-2.5}$.

HR diagram data: [[cite:PHYS-DS-STAR-001]]–[[cite:PHYS-DS-STAR-010]], [[cite:PHYS-DS-SERIES-HR-001]], `assets/plots/hr_diagram.png`.

## 3. Blackbody radiation from stars

Stellar spectra approximate blackbodies with effective temperature $T_{\mathrm{eff}}$ defined by $L = 4\pi R^2 \sigma T_{\mathrm{eff}}^4$ (Stefan–Boltzmann law). Wien's law gives color temperature: hotter stars peak bluer.

> **[APPROXIMATION]** Real stellar spectra have absorption lines (Fraunhofer lines — see [[cite:PHYS-DS-LINE-001]]–[[cite:PHYS-DS-LINE-008]]) that make "color temperature" differ from $T_{\mathrm{eff}}$ by hundreds of K; the blackbody fit is a first approximation, not exact.

## 4. Distances and the cosmic distance ladder

Parallax ($d = 1/p$ for $p$ in arcsec, $d$ in pc), standard candles (Cepheids, Type Ia supernovae), and standard rulers (BAO) each have systematic floors. Gaia DR3 gives parallaxes to ~1.3 kpc at microarcsecond precision; beyond that, systematics dominate.

## 5. Cosmology and the Hubble tension

The FLRW metric $ds^2 = -c^2dt^2 + a(t)^2[dr^2/(1-Kr^2) + r^2 d\Omega^2]$ with scale factor $a(t)$; Hubble's law $v = H_0 d$ is the low-redshift limit.

> **[CONTESTED]** The **Hubble tension** is the field's most consequential open discrepancy: SH0ES Cepheid+SNIa ladder gives $H_0 \approx 73$ km/s/Mpc [[cite:PHYS-DS-UNC-006]] while Planck CMB + ΛCDM gives $H_0 \approx 67.4$ km/s/Mpc [[cite:PHYS-DS-UNC-007]] — a ~5σ disagreement that is *not* explained by known systematics. Proposals range from early dark energy to new physics; none is confirmed. This is a model case of high epistemic uncertainty in a mature field.

> **[CONTESTED]** **Dark matter**: galaxy rotation curves and CMB anisotropies require ~27% of the universe's energy density in non-baryonic matter, but no direct-detection experiment has confirmed a particle candidate. Alternatives (MOND, modified gravity) fit some data but fail others (Bullet Cluster, CMB). Status: strong evidence for *something* beyond the Standard Model, weak evidence for any specific candidate.

> **[OPEN QUESTION]** Dark energy's nature ($w = -1$ cosmological constant vs dynamical field) and the cosmological coincidence problem ($\Omega_\Lambda \sim \Omega_m$ today) remain unsolved.

## 6. Corpus reference anchors

| Anchor | Record | Topic | Tags |
|---|---|---|---|
| [[cite:PHYS-DS-CONST-009]] | PHYS-DS-CONST-009 | physical_constants | G |
| [[cite:PHYS-DS-CONST-001]] | PHYS-DS-CONST-001 | physical_constants | c |
| [[cite:PHYS-DS-STAR-001]]–[[cite:PHYS-DS-STAR-010]] | PHYS-DS-STAR-* | astrophysics | stellar properties |
| [[cite:PHYS-DS-LINE-001]]–[[cite:PHYS-DS-LINE-008]] | PHYS-DS-LINE-* | atomic_physics | spectral lines |
| [[cite:PHYS-DS-UNC-006]] | PHYS-DS-UNC-006 | measurement | H0 SH0ES |
| [[cite:PHYS-DS-UNC-007]] | PHYS-DS-UNC-007 | measurement | H0 Planck |
| [[cite:PHYS-DS-SERIES-HR-001]] | PHYS-DS-SERIES-HR-001 | charts | HR scatter |
| [[cite:PHYS-DS-SERIES-KEPLER-001]] | PHYS-DS-SERIES-KEPLER-001 | charts | orbit |
| [[cite:PHYS-DS-SERIES-MB-001]] | PHYS-DS-SERIES-MB-001 | charts | stellar atmospheres |
| [[cite:PHYS-ART-REL-001]] | PHYS-ART-REL-001 | relativity | GR foundations |
| [[cite:PHYS-ART-THERMO-001]] | PHYS-ART-THERMO-001 | thermodynamics | blackbody |
