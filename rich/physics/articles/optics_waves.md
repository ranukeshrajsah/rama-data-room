---
title: "Optics & Wave Phenomena — Corpus Notes"
corpus_id: rich
corpus_path: rich/physics/articles/optics_waves.md
document_type: document
last_reviewed: 2026-11-30
---
# Optics & Wave Phenomena — Corpus Notes

> **record_id:** PHYS-ART-OPTICS-001
> **record_type:** physics.article
> **topic:** optics
> **subtopic:** waves_interference_lasers
> **tags:** interference, diffraction, laser, fiber, polarization
> **confidence:** 0.97
> **source_ref:** corpus-internal synthesis; constants per [[cite:PHYS-DS-CONST-001]]

## 1. Wave superposition and interference

For two coherent sources, the superposition principle gives total field $\vec{E} = \vec{E}_1 + \vec{E}_2$; intensity $I \propto |\vec{E}|^2$ produces interference fringes.

$$I = I_1 + I_2 + 2\sqrt{I_1 I_2}\cos\delta, \qquad \delta = \frac{2\pi}{\lambda}\Delta r$$

Constructive interference at $\delta = 2\pi m$; destructive at $\delta = (2m+1)\pi$.

> **[VERIFIED LAW]** Young's double-slit experiment (1801) demonstrated wave interference; modern versions with single photons show the same fringe pattern building up statistically — the wave-particle duality made visible.

The two-slit intensity pattern:

$$I(\theta) = I_0 \left(\frac{\sin\beta}{\beta}\right)^2 \cos^2\alpha, \qquad \beta = \frac{\pi a \sin\theta}{\lambda}, \quad \alpha = \frac{\pi d \sin\theta}{\lambda}$$

where $a$ = slit width, $d$ = slit separation — the product of single-slit diffraction envelope and double-slit interference term.

## 2. Diffraction limits

> **[VERIFIED LAW]** Rayleigh criterion: two point sources are just resolved when the central maximum of one falls on the first minimum of the other, $\theta_{\min} = 1.22\lambda/D$ for a circular aperture.

The diffraction limit is *not* an engineering failure but a wave-optics consequence — beating it requires near-field, super-resolution, or non-classical (squeezed) light techniques.

> **[APPROXIMATION]** Geometric optics ($\lambda \to 0$ limit) fails when aperture $D \lesssim 100\lambda$. For visible light ($\lambda \approx 500$ nm) this means $D \lesssim 50$ µm — microscope objectives, camera apertures, and fiber cores are all in the wave-optics regime.

## 3. Thin-lens equation and imaging

$$\frac{1}{f} = \frac{1}{d_o} + \frac{1}{d_i}, \qquad m = -\frac{d_i}{d_o}$$

Real-is-positive sign convention; virtual images have $d_i < 0$. Magnification $|m| = 1$ at $d_o = 2f$.

> **[APPROXIMATION]** Thin-lens formula assumes paraxial rays ($\sin\theta \approx \theta$). At $f/\!\#$ < ~2, spherical aberration and coma dominate; aspheric or multi-element designs correct this — the reason phone-camera lenses have 5–7 elements.

## 4. Lasers and coherence

> **[DERIVED]** Laser threshold requires population inversion $N_2 > N_1$ (for a two-level-ish system, effectively three+ levels to avoid bottlenecking) plus a cavity with gain exceeding losses: round-trip gain $g \cdot R_1 R_2 e^{-\alpha L} > 1$.

> **[VERIFIED LAW]** Laser light is distinguished by spatial coherence (collimated, low divergence $\theta \sim \lambda/w_0$) and temporal coherence (long coherence length $\ell_c = c/\Delta\nu$). These are what make interferometry, holography, and optical communications possible.

## 5. Fiber optics and total internal reflection

Critical angle: $\theta_c = \arcsin(n_2/n_1)$ for $n_1 > n_2$. In step-index fiber, guided modes satisfy the eigenvalue condition approximately $V = k_0 a \sqrt{n_1^2 - n_2^2} < 2.405$ for single-mode operation.

> **[APPROXIMATION]** Single-mode condition assumes weak guidance ($\Delta = (n_1 - n_2)/n_1 \ll 1$) and step-index profile; real fibers have graded index and bend-loss corrections.

## 6. Polarization and birefringence

Linear polarizer transmits $I = I_0 \cos^2\theta$ (Malus's law). Birefringent crystals split light into ordinary and extraordinary rays with different refractive indices $n_o \neq n_e$ — the basis of waveplates, LCDs, and polarization microscopy.

> **[CONTESTED]** Whether "wave" vs "particle" is the right ontology for light is interpretational (see [[cite:PHYS-ART-QM-001]]); operationally, Maxwell's equations + QED reproduce all observations.

## 7. Corpus reference anchors

| Anchor | Record | Topic | Tags |
|---|---|---|---|
| [[cite:PHYS-DS-CONST-001]] | PHYS-DS-CONST-001 | physical_constants | c |
| [[cite:PHYS-DS-LINE-002]] | PHYS-DS-LINE-002 | atomic_physics | H-alpha 656.3 nm |
| [[cite:PHYS-DS-LINE-004]] | PHYS-DS-LINE-004 | atomic_physics | Na D-line 589 nm |
| [[cite:PHYS-DS-SERIES-BB-001]] | PHYS-DS-SERIES-BB-001 | charts | blackbody (thermal source) |
| [[cite:PHYS-ASSET-META-012]] | assets/diagrams/lens_system.svg | optics | ray diagram |
