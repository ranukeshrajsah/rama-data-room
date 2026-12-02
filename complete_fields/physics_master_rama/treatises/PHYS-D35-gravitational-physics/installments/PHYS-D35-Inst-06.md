---
title: "PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D35-gravitational-physics/installments/PHYS-D35-Inst-06.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D35
department: "VII — Astrophysics and Cosmology"
domain_number: 35
---
# PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES

```
DOCUMENT ID:            PHYS-D35
DEPARTMENT:             VII — Astrophysics and Cosmology
DOMAIN NUMBER:          35
DOMAIN TITLE            Gravitational Physics and Gravitational Waves
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      100,000
ACTUAL WORD COUNT:      3,194 (this installment per `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installment 6 of 40 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–3 §§1.1–3.3.1; Newtonian potential theory,
                        Legendre polynomials and spherical harmonics at
                        working level; equivalence principles (§3.2);
                        Poisson equation (§3.3.1)
PRIMARY SUBJECTS:       Newtonian multipole expansion (STF tensors, mass and
                        current moments); shell theorems and boundary
                        conditions; tidal tensor and geodesic deviation;
                        geoid, gravity anomalies, satellite gravimetry;
                        post-Newtonian expansion parameter
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D16, PHYS-D17, PHYS-D31,
                        PHYS-D32, PHYS-D37, PHYS-D42, PHYS-D44, PHYS-D48
MATHEMATICAL REQUIREMENTS: Multivariable calculus; STF tensor notation
                        (introductory); potential theory; index notation
                        introduced formally in Part 4 §4.1
EXPERIMENTAL REQUIREMENTS: Conceptual descriptions of Eötvös torsion
                        balances, solid-Earth tide measurements, GRACE/GOCE
                        satellite gravimetry; satellite orbit determination
PRIMARY SOURCES:        Poisson & Will (B59); Weinberg (B61); Landau &
                        Lifshitz (B62); MTW (B58); Thorne review (B64)
SECONDARY SOURCES:      Will (B60); Maggiore Vol. 1 (B56); Harris (B65)
KNOWN LIMITATIONS:      Installments 7–40 pending; Parts 3–15 incomplete;
                        GRACE/GOCE lack dedicated bibliography keys — treated
                        at Level C; STF formalism here is introductory,
                        rigorous tensor treatment deferred to Part 4 §4.1/4.4
NEXT INSTALLMENT:       PHYS-D35-Inst-07.md (Part 3 §3.5–3.8 continued:
                        PN parameter deepening; metric perturbation h_μν,
                        trace-reversed variables, harmonic/TT gauges,
                        gravitational-wave polarizations; §3.7 strain and
                        frequency bands; §3.8 IMR phases and memory)
```

**Installment:** 06 · **Parts covered:** Part 3 §3.3.2–3.3.3 (multipole expansion, shell theorems, superposition, boundary conditions) + Part 3 §3.4 (tidal tensor, geodesic deviation, geoid, gravity anomalies, satellite gravimetry) + Part 3 §3.5.1 (post-Newtonian parameter, introductory) · **Evidence classification:** as Installments 1–5 — **A** measured/observed; **B** strongly supported theory; **C** accepted inference/indirect or textbook-level; **D** model-dependent or partial-evidence; **E** speculative. Stage-2-flagged bibliography entries B54, B55, B77, B94, B96 remain deliberately uncited.

---

# PART 3 — FUNDAMENTAL CONCEPTS AND TERMINOLOGY (continued)

## 3.3.2 Multipole expansion of the Newtonian potential

Section 3.3.1 left the potential of an arbitrary source as an integral. The first great simplification comes from expanding the kernel $1/|\mathbf{r}-\mathbf{r}'|$ when the field point lies *outside* the source distribution. For $r > r'$ the standard multipole theorem gives

$$\frac{1}{|\mathbf{r}-\mathbf{r}'|} = \sum_{\ell=0}^{\infty} \frac{r'^{\,\ell}}{r^{\ell+1}} P_\ell(\cos\gamma),$$

where $P_\ell$ are Legendre polynomials, $	heta$ is the angle between $\mathbf{r}$ and $\mathbf{r}'$, and the series converges for $r > r'$ [Level B; B59, B61]. Inserting this into the potential integral separates the field into a sum over *moments* of the source:

$$\Phi(\mathbf{r}) = -G\sum_{\ell=0}^{\infty} \frac{1}{r^{\ell+1}} \int \rho(\mathbf{r}')\, r'^{\,\ell} P_\ell(\cos\gamma)\, d^3r'.$$

The $\ell=0$ term is the monopole $-GM/r$; the $\ell=1$ term vanishes for a source centered on the origin (it is the dipole — absent because there is no "negative mass" to separate charge-like poles, one of gravity's structural distinctions from electromagnetism, §3.1.2); $\ell=2$ gives the quadrupole, $\ell=3$ the octupole, and so on. Each moment decays as $r^{-(\ell+1)}$, so at large distance the expansion is dominated by the lowest nonvanishing multipole — this is why planetary orbits are ellipses to leading order and why the corrections form a controlled hierarchy [Level B].

For real sources the angular dependence is more conveniently written in spherical harmonics $Y_{\ell m}$, and for the two-body dynamics that dominate this treatise a particularly useful form is the **symmetric trace-free (STF) tensor** representation: the $\ell$-th mass multipole moment is

$$M_L \equiv \int \rho(\mathbf{r}')\, r'^\ell\, \hat{n}_{\langle L\rangle}\, d^3r',$$

with $\hat{n}_{\langle L\rangle}$ the STF projection of the unit-vector product $\hat{n}_i\hat{n}_j\cdots$, and the exterior potential becomes $\Phi = -G\sum_\ell M_L \hat{n}_L / r^{\ell+1}$ with implicit index contraction [Level B; B56, B59]. The STF form is what makes the moments transform cleanly under rotations and what reappears verbatim — now as *relativistic* mass and current multipole moments — in the gravitational-wave generation formalism of Part 4 §4.4. The current moments $J_L$, built from mass currents $\rho\mathbf{v}$ rather than mass density, are the Newtonian seed of the gravitomagnetic sector: they are the multipoles responsible for frame dragging (§7.2.2) and have no electrostatic analog — a second structural difference from electromagnetism [Level B].

The first two moments carry the field's practical content. Earth's quadrupole moment $J_2 \approx 1.083\times10^{-3}$ [Level A, from satellite geodesy — no dedicated bibliography key; value standard in geodesy texts] measures the equatorial bulge produced by rotation and interior structure; it perturbs every satellite orbit and is the largest correction to the Keplerian field after the monopole. The rigorous tensor machinery — index conventions, STF algebra, and the relativistic generalization to radiative moments — is deferred to Part 4 §4.1 and §4.4, where the STF formalism earns its keep in gravitational-wave luminosity formulas.

### Worked Example 6.1 — Earth's quadrupole contribution to the potential

*Purpose:* quantify the largest non-spherical term in Earth's external field and verify units.

*Given:* Earth mass $M_\oplus = 5.97\times10^{24}\ \mathrm{kg}$, radius $R_\oplus = 6.371\times10^{6}\ \mathrm{m}$, $J_2 = 1.083\times10^{-3}$ [Level A, standard geodetic value]; evaluate the quadrupole term at the equatorial surface, $r = R_\oplus$, $\theta = 90°$ (where $P_2(\cos\theta) = -1/2$).

*Relationship:* the quadrupole potential is

$$\Phi_{J_2}(r,\theta) = -\frac{GM_\oplus}{r}\,J_2\left(\frac{R_\oplus}{r}\right)^{\!2} P_2(\cos\theta).$$

*Calculation:* at the equator, $r = R_\oplus$, $P_2(0) = -1/2$:

$$\Phi_{J_2}(R_\oplus,90°) = +\frac{GM_\oplus}{R_\oplus}\cdot\frac{J_2}{2}.$$

With $GM_\oplus/R_\oplus = g R_\oplus = 9.82\ \mathrm{m\,s^{-2}}\times6.371\times10^{6}\ \mathrm{m} = 6.26\times10^{7}\ \mathrm{m^2\,s^{-2}}$:

$$\Phi_{J_2} \approx 6.26\times10^{7}\times\frac{1.083\times10^{-3}}{2} \approx +3.4\times10^{4}\ \mathrm{m^2\,s^{-2}}.$$

*Unit check:* $GM/R$ has units $(\mathrm{m^3\,kg^{-1}\,s^{-2}})(\mathrm{kg})/(\mathrm{m}) = \mathrm{m^2\,s^{-2}}$ ✓ — a potential-energy-per-unit-mass, i.e., velocity-squared units.

*Interpretation:* the quadrupole raises the equatorial potential by $3.4\times10^4\ \mathrm{m^2\,s^{-2}}$, which is $J_2/2 \approx 5.4\times10^{-4}$ of the monopole potential $6.26\times10^{7}\ \mathrm{m^2\,s^{-2}}$. Small, but five orders of magnitude above the precision at which modern satellite geodesy and lunar laser ranging operate — and four orders of magnitude above the fractional precision of the equivalence-principle tests (§3.2). The same hierarchy explains why LAGEOS satellites, whose nodal precession is dominated by $J_2$, were used to extract the tiny Lense–Thirring signal (§2.6.2, §7.2.2): the Newtonian quadrupole is the noise floor beneath the relativistic signal [Level B].

## 3.3.3 Shell theorems, superposition, and boundary conditions

Newtonian gravity is linear: potentials of disjoint sources add, $\Phi_{\text{tot}} = \sum_i \Phi_i$, because Poisson's equation is linear in $\rho$ [Level A]. Three classical consequences organize everything that follows:

**Shell Theorem I (exterior field of a spherical shell).** Outside a spherically symmetric mass shell of total mass $M_s$, the potential is exactly $\Phi = -GM_s/r$, identical to a point mass at the center. *Proof sketch:* superpose the contributions of all mass elements; by symmetry the shell-averaged field vanishes for angular structure and only the monopole survives — equivalently, solve Poisson's equation outside with spherical symmetry, where the only solution regular at infinity is $-GM_s/r$ [Level A; B59, B61].

**Shell Theorem II (interior field of a hollow shell).** Inside a spherically symmetric *hollow* shell, $\Phi$ is constant and $\mathbf{g} = 0$ everywhere: the attractions of the near and far hemispheres cancel exactly at every interior point. This is one of the most counterintuitive results in classical physics — inside a uniform spherical cavity there is no gravitational force at all, no matter how massive the shell [Level A].

**Shell Theorem III (shell theorem for an interior observer).** A particle *inside* a spherically symmetric mass distribution feels only the mass interior to its radius: $g(r) = GM(r)/r^2$ for $r$ inside a spherically symmetric body, with $M(r)$ the enclosed mass. Combining I and III for a solid sphere gives $g \propto r$ inside and $g \propto 1/r^2$ outside, with the maximum at the surface [Level A].

**Consequences.** (i) *Orbital mechanics:* a test body orbiting a spherical primary obeys Kepler's laws exactly, and perturbing bodies contribute only through their own multipole moments — the mathematical basis of celestial perturbation theory since Lagrange (§2.2). (ii) *Galactic dynamics:* the flat rotation curves of spiral galaxies cannot be produced by the visible disk's Newtonian field; either the mass distribution extends (dark matter halos — §D48 territory) or the force law is modified (MOND, §6.7.5). Shell Theorem III is the statement that makes this inference clean: $v^2/r = GM(<r)/r^2$ measures the *enclosed* mass directly [Level B]. (iii) *No shielding:* because gravity has no negative mass, a shell cannot screen an interior from an *external* field — Theorem II holds only for the shell's own field, and superposition means external sources still act. This absence of gravitational shielding is experimentally confirmed to high precision and distinguishes gravity from all screened-force analogs [Level B]. (iv) *Boundary conditions:* the exterior multipole expansion requires $r > r'_{\max}$ and $
ho = 0$ in the exterior; inside matter the expansion diverges and the interior solution requires matching at the boundary — the same domain-of-validity bookkeeping that recurs in the relativistic multipole formalism [Level B].

## 3.4 The tidal tensor and the shape of the Earth

### 3.4.1 Tidal tensor and Newtonian geodesic deviation

Free fall removes the *uniform* part of gravity (equivalence principle, §3.2), but not its *gradient*. Two nearby test particles separated by $\xi^j$ experience a relative acceleration

$$\frac{d^2\xi^i}{dt^2} = -\frac{\partial^2\Phi}{\partial x^i\partial x^j}\,\xi^j \equiv -T_{ij}\,\xi^j,$$

where $T_{ij} = \partial_i\partial_j\Phi$ is the **tidal tensor** [Level A; B58, B59]. In empty space $\nabla^2\Phi = 0$ forces $\mathrm{Tr}\,T = 0$: tidal gravity is always *differential* — it stretches along one axis while squeezing along another, conserving volume to first order. This tracelessness is the Newtonian shadow of the relativistic statement that gravitational radiation carries no monopole or dipole piece (§3.7).

The eigenstructure of $T_{ij}$ for a point mass $M$ at distance $d$ is standard: along the line of centers the tidal acceleration is $+2GM\xi/d^3$ (stretching), and in the two transverse directions $-GM\xi/d^3$ each (squeezing), satisfying the trace condition $2 - 1 - 1 = 0$ [Level A]. Tidal forces set the **Roche limit** — the distance at which a self-gravitating satellite is pulled apart by the primary's tide — and drive tidal heating in eccentric orbits (Io's volcanism; §7.1). On Earth, the Moon and Sun each impose a time-varying tidal potential with two bulges; the ocean tide follows the equipotential, while the solid Earth yields by centimeters (§7.1.2 treats the geophysics; D37 owns the seismology).

The relativistic reading is already visible: in GR, geodesic deviation is governed by the Riemann tensor, $D^2\xi^\mu/d\tau^2 = -R^\mu{}_{\nu\alpha\beta}u^\nu u^\alpha \xi^\beta$, and in the Newtonian limit the only surviving components reduce precisely to $T_{ij} = \partial_i\partial_j\Phi$ [Level B; B58, B61]. The tidal tensor is therefore the bridge between Newtonian gravity and the curvature that Part 4 formalizes — and it is why gravitational-wave detectors are, at bottom, tidal instruments: an interferometer measures precisely the relative acceleration of free test masses, which in the wave zone is the passage of the tidal field itself (§3.7) [Level B].

### Worked Example 6.2 — Lunar tidal acceleration across Earth's diameter

*Purpose:* compute the differential acceleration that raises ocean tides and verify the magnitude against known tidal phenomenology.

*Given:* Moon mass $M_{\Moon} = 7.35\times10^{22}\ \mathrm{kg}$; Earth–Moon distance $d = 3.844\times10^{8}\ \mathrm{m}$; Earth radius $R_\oplus = 6.371\times10^{6}\ \mathrm{m}$; $G = 6.674\times10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$ [D35-B99].

*Relationship:* for $\xi \ll d$, the tidal tensor eigenvalue along the Earth–Moon line is $T_{zz} = 2GM_{\Moon}/d^3$; the maximum differential acceleration across a body of radius $R_\oplus$ is

$$\Delta a \approx T_{zz}R_\oplus = \frac{2GM_{\Moon}R_\oplus}{d^3}.$$

*Calculation:* numerator $= 2\times6.674\times10^{-11}\times7.35\times10^{22}\times6.371\times10^{6}$:
$2G = 1.335\times10^{-10}$; $\times M_{\Moon} = 9.81\times10^{12}\ \mathrm{m^3\,s^{-2}}$; $\times R_\oplus = 6.25\times10^{19}\ \mathrm{m^4\,s^{-2}}$. Denominator $d^3 = (3.844\times10^{8})^3 = 5.68\times10^{25}\ \mathrm{m^3}$. Thus

$$\Delta a \approx \frac{6.25\times10^{19}}{5.68\times10^{25}} \approx 1.1\times10^{-6}\ \mathrm{m\,s^{-2}}.$$

*Unit check:* $GM R/d^3 = (\mathrm{m^3\,kg^{-1}\,s^{-2}})(\mathrm{kg})(\mathrm{m})/(\mathrm{m^3}) = \mathrm{m\,s^{-2}}$ ✓ — an acceleration.

*Interpretation:* the lunar tide stretches Earth by a differential acceleration of order $10^{-6}\ \mathrm{m\,s^{-2}}$ — about $10^{-7}$ of surface gravity $g = 9.82\ \mathrm{m\,s^{-2}}$ [Level A for the estimate; Level C for the precise factor since the two-bulge geometry and Earth's rotation modify the equilibrium tide]. The corresponding equilibrium tidal height is $\Delta h \sim \Delta a/g \times R_\oplus \approx (1.1\times10^{-6}/9.82)\times6.37\times10^{6} \approx 0.7\ \mathrm{m}$ — the right order for observed ocean tides (actual tides reach meters because of resonance and basin geometry) [Level B]. The Sun contributes a comparable tide ($M_\odot/d^3$ scaling gives roughly 46% of the lunar value), which is why spring tides occur at new and full moon [Level A]. This $10^{-7}$ fractional effect is what GRACE-class missions must resolve to image mass transport — the experimental frontier of §3.4.2.

### 3.4.2 The geoid, gravity anomalies, and satellite gravimetry

Because Earth rotates and its mass is irregularly distributed, "level surface" and "mean sea level" nearly coincide only on an idealized Earth. The **geoid** is defined as the equipotential surface of Earth's gravity field (including the centrifugal potential) that best fits mean sea level globally; it departs from the reference ellipsoid by **geoid undulations** of order ±100 m [Level A; geodetic convention, no dedicated bibliography key]. The geoid is the surface on which an ideal spirit level would rest; oceanographers use it as the reference for sea-surface topography.

Deviations of the measured field from a reference model are **gravity anomalies**. The *free-air anomaly* removes the height dependence of the monopole term ($\partial g/\partial r = -2g/R$ to leading order); the *Bouguer anomaly* additionally removes the attraction of the topography above the reference surface and is used for crustal-density interpretation [Level B; B61]. These anomalies — typically tens to hundreds of milligals ($1\ \mathrm{Gal} = 10^{-2}\ \mathrm{m\,s^{-2}}$, so $1\ \mathrm{mGal} = 10^{-5}\ \mathrm{m\,s^{-2}}$) — map density structure from crustal roots to mantle plumes [Level A].

The modern determination of the field is **satellite gravimetry**. GRACE (Gravity Recovery and Climate Experiment, 2002–2017) flew two satellites in formation and measured the micron-scale change in their separation caused by passing mass anomalies — yielding monthly maps of total water storage, ice-sheet mass balance, and ocean-bottom-pressure change at ~300 km resolution [Level A for the mission and its published products; Level C here for specific numbers — no dedicated bibliography key, treatment at textbook/mission-report level]. GOCE (Gravity field and steady-state Ocean Circulation Explorer, 2009–2013) instead carried a drag-free gradiometer measuring the full tidal-tensor-like gradient tensor $T_{ij}$ directly — the same object as §3.4.1 — resolving the static field to ~80–100 km half-wavelength and producing the EGM2008-class high-degree harmonic models [Level A for the mission; Level C for resolution figures — no dedicated bibliography key]. The conceptual unity is worth stating: satellite gravimetry measures the *tidal tensor of Earth's own field* sampled along an orbit — the Newtonian object that becomes the Riemann tensor of the relativistic field in Part 4.

### 3.5.1 The post-Newtonian parameter (introductory)

The bridge from Newtonian gravity to general relativity is controlled by one dimensionless ratio. The **post-Newtonian parameter**

$$\varepsilon \sim \frac{GM}{c^2 r} \sim \frac{v^2}{c^2}$$

measures the strength of relativistic corrections for a body of mass $M$ at distance $r$ moving at speed $v$ (the two forms are equal by the virial relation for bound orbits) [Level B; B58, B59]. Its numerical values set the entire architecture of this treatise: for Mercury, $\varepsilon \approx GM_\odot/(c^2 a) \approx 1.5\times10^{-8}$ — small enough that Newtonian mechanics explains the orbit to parts in $10^7$, yet large enough that the residual $\sim 43''$/century perihelion advance (§2.3.2) was detectable with 19th-century instruments. For a compact binary at the last stable orbit, $\varepsilon$ approaches unity and the expansion fails — the merger requires numerical relativity (§6.4.2). The systematic expansion in powers of $\varepsilon$ — where odd half-integer powers carry radiation reaction — is the post-Newtonian framework whose bookkeeping Part 5 formalizes; the analogous expansion in powers of $G$ at fixed velocity is post-Minkowskian. Both are *approximation schemes about exact GR*, not alternative theories — a distinction the PPN formalism (§3.6.2, Part 6 §6.6) exploits to organize every experimental test in Part 8.

---

## WORKED EXAMPLE status note

Three worked examples appear in this installment: **6.1** (Earth's quadrupole potential at the equator, with unit check and the $J_2/2 \approx 5.4\times10^{-4}$ fractional correction), **6.2** (lunar tidal acceleration across Earth's diameter, $\approx 1.1\times10^{-6}\ \mathrm{m\,s^{-2}}$, with unit check and the ~$0.7$ m equilibrium-tide estimate), and the quick estimates embedded in §3.5.1 (Mercury's $\varepsilon \approx 1.5\times10^{-8}$). Earth parameters and $G$, $c$, $M_\odot$ follow CODATA/standard values [D35-B99]. The $J_2$ value is Level A geodetic data cited at textbook level (no dedicated bibliography key, consistent with Inst-05 practice for GRACE/GOCE).

## FIGURE descriptions (to be rendered)

- **Figure 3.1 (to be rendered).** Multipole hierarchy schematic: a lumpy mass distribution decomposed into monopole (spherical average), quadrupole (equatorial bulge / triaxial deformation), and octupole components, with arrows showing the $r^{-(\ell+1)}$ falloff of each term's exterior potential. Caption: "Each multipole moment of a mass distribution produces an exterior potential decaying one power of $r$ faster than the previous term; the expansion is the mathematical reason orbital mechanics separates into a dominant Keplerian part plus controlled perturbations [B59, B61]."
- **Figure 3.2 (to be rendered).** Tidal tensor geometry: a primary mass $M$ at distance $d$ with a small sphere of test particles around a secondary; the sphere is stretched along the line of centers (eigenvalue $+2GM/d^3$) and squeezed in the two transverse directions ($-GM/d^3$ each), illustrating tracelessness and the two-bulge tidal pattern. Caption: "Geodesic deviation in the Newtonian limit: the tidal tensor $T_{ij}=\partial_i\partial_j\Phi$ has one stretching and two squeezing eigenvalues summing to zero — the pattern that raises ocean tides, disrupts satellites inside the Roche limit, and, in its relativistic form, describes gravitational-wave strain (§3.4.1, §3.7)."

## SESSION CONTINUITY RECORD

**Completed in this installment:** Part 3 §3.3.2 (Legendre/STF multipole expansion of $1/|\mathbf{r}-\mathbf{r}'|$; mass moments $M_L$, current/gravitomagnetic moments $J_L$; Earth's $J_2$; STF formalism deferred to Part 4 §4.1/4.4), §3.3.3 (linear superposition; Shell Theorems I–III; orbital consequences; galactic-rotation-curve implication flagged for D48; no gravitational shielding; boundary conditions), §3.4.1 (tidal tensor $T_{ij}=\partial_i\partial_j\Phi$; tracelessness; point-mass eigenvalues $+2GM/d^3$, $-GM/d^3$; Roche limit and tidal heating pointers; Newtonian→GR geodesic-deviation bridge; detector-as-tidal-instrument remark), §3.4.2 (geoid definition and ±100 m undulations; free-air/Bouguer anomalies and mGal units; GRACE monthly gravity/time-variable fields; GOCE gradiometer/EGM2008-class models — all Level C without dedicated bibliography keys), §3.5.1 (PN parameter $\varepsilon = GM/(c^2r) \sim v^2/c^2$; Mercury $\varepsilon \approx 1.5\times10^{-8}$; PN vs post-Minkowskian distinction; pointer to Part 5). Two worked examples (6.1 quadrupole potential; 6.2 lunar tidal acceleration), two figure descriptions, one worked-example status note.

**Exact next scope:** Installment 07 = Part 3 §3.5–3.8 continued:
- §3.5.1 deepened as needed (PN bookkeeping orders: $\varepsilon^0$, $\varepsilon^1$, $\varepsilon^{3/2}$, $\varepsilon^2$, $\varepsilon^{5/2}$, $\varepsilon^3$, $\varepsilon^{7/2}$ — statement level) and §3.5 remainder if any;
- §3.6.1 metric perturbation $h_{\mu\nu}$, trace-reversed variables, harmonic gauge; §3.6.2 physical meaning of $h_+, h_\times$, detector-frame polarizations, extra polarizations in alternative theories;
- §3.7.1 GW as propagating curvature, strain $h = \Delta L/L$, frequency bands nHz–kHz;
- §3.8.1 IMR phases and characteristic strain/chirp; §3.8.2 memory effects (linear/nonlinear) at observable-vs-formal status level;
- §3.9–3.13 (PN/PPN concepts, detector types, standard siren, terminology distinctions, misconceptions) as word budget permits — per TOC these were originally slated for Inst-08 but the installment↔section shift continues.

**Open flags for next installment:** none new. Stage-2 flags still pending and avoided: B54 (IPTA DR2 pages), B55 (GWTC-4.0 citation details), B77 (Jacobson–Mattingly art. no.), B94 (Sesana title/pages), B96 (AURIGA authors). GRACE/GOCE and geoid/anomaly data remain Level C without dedicated bibliography keys.

**Cumulative word count (this installment):** 3,194 words per `wc -w` · **Cumulative treatise:** 22,076 words of 100,000 target (Inst-01: 2,884 + Inst-02: 3,861 + Inst-03: 4,018 + Inst-04: 4,181 + Inst-05: 3,938 + Inst-06: 3,194).

---
*End of PHYS-D35-Inst-06.md*
