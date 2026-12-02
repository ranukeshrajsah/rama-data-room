---
title: "Special & General Relativity — Corpus Notes"
corpus_id: rich
corpus_path: rich/physics/articles/special_relativity.md
document_type: document
last_reviewed: 2026-11-30
---
# Special & General Relativity — Corpus Notes

> **record_id:** PHYS-ART-REL-001
> **record_type:** physics.article
> **topic:** relativity
> **subtopic:** special_and_general
> **tags:** lorentz, spacetime, gravitation, gps, tensor
> **confidence:** 0.98
> **source_ref:** corpus-internal synthesis; constants per [[cite:PHYS-DS-CONST-001]]

## 1. Postulates and the Lorentz transformation

> **[VERIFIED LAW]** Einstein's two postulates (1905): (1) the laws of physics are identical in all inertial frames; (2) the speed of light in vacuum $c$ is frame-independent. Everything else follows by algebra.

For a boost along $x$ with velocity $v$:

$$\gamma = \frac{1}{\sqrt{1 - v^2/c^2}}, \qquad x' = \gamma(x - vt), \quad t' = \gamma\left(t - \frac{vx}{c^2}\right)$$

$$y' = y, \qquad z' = z$$

These mix space and time — the operational content of "spacetime." At $v \ll c$, $\gamma \to 1$ and Newtonian mechanics is recovered as the low-velocity limit.

## 2. Time dilation, length contraction, and the twin paradox

A clock moving at speed $v$ ticks slower by $\gamma$; a ruler oriented along motion contracts by $1/\gamma$. These are *measured* effects, not illusions — confirmed by muon lifetime experiments (cosmic-ray muons reach sea level only because $\gamma \approx 15$ stretches their 2.2 µs lifetime) and by GPS satellite corrections.

> **[VERIFIED LAW]** The twin paradox resolves via the traveling twin's acceleration (non-inertial segment): proper time is path-length in spacetime, $d\tau^2 = dt^2 - dx^2/c^2 - dy^2/c^2 - dz^2/c^2$, and accelerated paths are shorter.

GPS requires both SR (satellite clock runs fast by ~7 µs/day due to orbital speed) and GR (weaker gravity runs fast by ~45 µs/day); net ~38 µs/day ≈ 10 km/day positioning error if uncorrected — an everyday engineering verification of both theories.

## 3. Mass-energy and four-momentum

$$E^2 = (pc)^2 + (mc^2)^2, \qquad \vec{p} = \gamma m \vec{v}, \qquad E = \gamma m c^2$$

At rest: $E = mc^2$. For photons ($m=0$): $E = pc = h\nu$, linking relativity to quantum mechanics.

> **[APPROXIMATION]** $E = mc^2$ applies to *rest* mass-energy; for moving bodies use $E = \gamma mc^2$. The "mass converts to energy" popularization is misleading — energy and momentum are conserved, mass is one contribution to $E$.

## 4. General relativity — the geometric view

> **[VERIFIED LAW]** Einstein field equations:

$$G_{\mu\nu} + \Lambda g_{\mu\nu} = \frac{8\pi G}{c^4} T_{\mu\nu}$$

Matter tells spacetime how to curve ($T_{\mu\nu}$ source term); spacetime tells matter how to move (geodesic equation). Gravitational waves are ripples in $g_{\mu\nu}$ propagating at $c$ — first detected 2015 (GW150914), Nobel 2017.

> **[DERIVED]** In the weak-field, slow-motion limit GR reduces to Newtonian gravity plus corrections: perihelion precession of Mercury (43″/century, confirmed), gravitational redshift, and light deflection (Eddington 1919, modern tests ~10⁻⁴ precision via VLBI).

> **[OPEN QUESTION]** Quantum gravity: the EFE are classical; at the Planck scale $\ell_P = \sqrt{\hbar G/c^3} \approx 1.6\times10^{-35}$ m they must break down. No consensus replacement exists — see [[cite:PHYS-ART-QM-001]].

> **[CONTESTED]** The cosmological constant $\Lambda$: observed acceleration of the universe requires $\Lambda > 0$, but its measured value ($\sim 10^{-52}\ \mathrm{m^{-2}}$) disagrees with naive QFT vacuum estimates by ~120 orders of magnitude — arguably physics' worst prediction, or evidence our understanding of vacuum is incomplete.

## 5. Corpus reference anchors

| Anchor | Record | Topic | Tags |
|---|---|---|---|
| [[cite:PHYS-DS-CONST-001]] | PHYS-DS-CONST-001 | physical_constants | c (exact) |
| [[cite:PHYS-DS-CONST-009]] | PHYS-DS-CONST-009 | physical_constants | G (least precise) |
| [[cite:PHYS-DS-SERIES-KEPLER-001]] | PHYS-DS-SERIES-KEPLER-001 | charts | orbit fixture |
| [[cite:PHYS-DS-GRAPH-FBD-001]] | PHYS-DS-GRAPH-FBD-001 | graphs | classical limit contrast |
| [[cite:PHYS-ART-ASTRO-001]] | PHYS-ART-ASTRO-001 | astrophysics | cosmology applications |
