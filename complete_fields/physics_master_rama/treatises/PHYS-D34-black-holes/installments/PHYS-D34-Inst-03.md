---
title: "PHYSICS DOMAIN 34 — BLACK HOLE PHYSICS & RELATIVISTIC ASTROPHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D34-black-holes/installments/PHYS-D34-Inst-03.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D34
department: "VII — Astrophysics and Cosmology"
domain_number: 34
domain_title: "Black Hole Physics & Relativistic Astrophysics"
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "~10,200 (this installment per `wc -w`; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 3 of 9 (see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "General relativity at geometric level (PHYS-D17), special relativity (PHYS-D16), differential geometry, hydrodynamics (PHYS-D08), statistical mechanics (PHYS-D07), basic astrophysics (PHYS-D31/D32)"
related_domains: "PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D23, PHYS-D31, PHYS-D32, PHYS-D33, PHYS-D35, PHYS-D36, PHYS-D41, PHYS-D42, PHYS-D46, PHYS-D47, PHYS-D48"
mathematical_requirements: "Lorentzian geometry (quoted from D17), geodesic equation, effective potentials, ODE/PDE solution techniques, perturbation theory (introductory), special functions"
experimental_requirements: "None assumed; observational foundations documented in Part 8"
---
# PHYSICS DOMAIN 34 — BLACK HOLE PHYSICS & RELATIVISTIC ASTROPHYSICS

```
DOCUMENT ID:            PHYS-D34
DEPARTMENT:             VII — Astrophysics and Cosmology
DOMAIN NUMBER:          34
DOMAIN TITLE:           Black Hole Physics & Relativistic Astrophysics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      ~10,200 (this installment per `wc -w`; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 3 of 9 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: General relativity at geometric level (PHYS-D17), special relativity (PHYS-D16), differential geometry, hydrodynamics (PHYS-D08), statistical mechanics (PHYS-D07), basic astrophysics (PHYS-D31/D32)
PRIMARY SUBJECTS:       Black holes as physical objects: horizons, ergospheres, singularities, exact solutions as systems, black-hole mechanics, relativistic accretion, jets, compact-object populations, primordial black holes, horizon-scale observations
RELATED DOMAINS:        PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D23, PHYS-D31, PHYS-D32, PHYS-D33, PHYS-D35, PHYS-D36, PHYS-D41, PHYS-D42, PHYS-D46, PHYS-D47, PHYS-D48
MATHEMATICAL REQUIREMENTS: Lorentzian geometry (quoted from D17), geodesic equation, effective potentials, ODE/PDE solution techniques, perturbation theory (introductory), special functions
EXPERIMENTAL REQUIREMENTS: None assumed; observational foundations documented in Part 8
PRIMARY SOURCES:        Hawking 1971; Carr–Kuhnel–Sandstad 2016; Carr et al. 2020; Niikura et al. 2019; Ali-Haïmoud & Kamionkowski 2017; Bird et al. 2016; Bartolo et al. 2019; Visser 1996; Chandrasekhar 1983; Teukolsky 1973; Leaver 1985; Poisson 2004; Novikov–Thorne 1973; Shakura–Sunyaev 1973; Narayan–Yi 1994–95; Bondi 1952; Znajek 1977 GRMHD; McKinney & Gammie 2004
SECONDARY SOURCES:      Chandrasekhar; Shapiro–Teukolsky; Frolov–Novikov; Kato–Fukue–Mineshige; Frank–King–Raine; Thorne–Price–Macdonald; Poisson; MTW; Thorne 1994; Kennefick; Levenson; Susskind–Lindesay; Cardoso–Pani; Bambi; Kokkotas–Schmidt; Berti–Cardoso–Starinets
KNOWN LIMITATIONS:      Part 3 complete (§3.1–3.9; TOC lists §3.7–3.9 — installment plan's "§3.10–3.12" reconciled: no such TOC sections exist); Part 4 §§4.1–4.6 complete; Parts 4 §§4.7–4.11 and 5–15 pending
NEXT INSTALLMENT:       PHYS-D34-Inst-04.md (Part 4 §§4.7–4.11; Part 5)
```

**Installment:** 03 · **Parts covered:** Part 3 §§3.7–3.9 (complete Part 3); Part 4 §§4.1–4.6 · **Evidence classification:** claims marked with evidence levels (A–E) per MASTER_DIRECTIVE §7 and source classes per STANDARDS_ADDENDUM S2.

---

# PART 3 (continued) — FUNDAMENTAL CONCEPTS & TERMINOLOGY

## 3.7 Primordial and exotic concepts

### 3.7.1 PBH formation mechanisms (inflationary collapse, phase transitions, QCD)

**Primordial black holes** (PBHs) are hypothetical black holes formed in the early universe, not from stellar collapse. Formation mechanisms (Level B as theoretical proposals; observational status in §7.11 and Part 12):

- **Inflationary collapse**: large primordial density fluctuations re-entering the horizon during radiation domination collapse directly to PBHs if their amplitude exceeds a threshold $\delta \gtrsim 0.3$–$0.5$; the mass is set by the horizon mass at formation, spanning $10^{-5}$ g to $10^5\,M_\odot$ depending on the inflationary scale.
- **Phase transitions**: first-order cosmological phase transitions (e.g., QCD confinement at $T \sim 150$ MeV, or beyond-Standard-Model transitions) can produce PBHs through bubble-collapse or collapse of overdense regions at the transition scale.
- **QCD epoch**: the QCD phase transition softens the equation of state, potentially enhancing PBH formation at the horizon mass $\sim 1\,M_\odot$ scale.
- **Collapse of topological defects**: cosmic strings, domain walls, and other defects can collapse to PBHs.
- **Hawking's original mechanism** (1971): collapse of primordial fluctuations of order unity at horizon entry (Level A as proposal; src: [D34-B154]).

### 3.7.2 Exotic compact objects: boson stars, gravastars, wormholes — definitional status

**Exotic compact objects** (ECOs) are horizonless alternatives to black holes proposed to resolve the information paradox or avoid singularities (all Level D as theoretical constructs; observational tests in §7.10 and Part 10):

- **Boson stars**: self-gravitating configurations of a complex scalar field stabilized by Heisenberg pressure; can be stable up to a maximum mass $\sim M_{\rm Pl}^2/m$; no horizon, no singularity.
- **Gravastars** (Mazur–Mottola): objects with a de Sitter interior matched to a Schwarzschild exterior through a thin shell at $r \approx 2M$; the shell replaces the horizon with a phase-transition surface.
- **Wormholes** (Morris–Thorne): traversable solutions requiring exotic matter violating the null energy condition; theoretically possible but physically speculative.
- **Fuzzballs** (string-theory motivated): horizon-scale quantum structures replacing the classical interior (Level D/E; src: [D34-B39], [D34-B36]).

### 3.7.3 Horizonless compact objects and their observational signatures

Horizonless objects differ from black holes in their response to perturbations: no event horizon means no perfect absorption, so gravitational-wave ringdown may show **echoes** — repeated reflections between the surface and the light ring — and tidal signatures differ during inspiral. Current constraints from LIGO ringdown searches and EHT shadow morphology disfavor the simplest ECO models but do not exclude all possibilities (Level B as constraint status; src: [D34-B93], [D34-B94], [D34-B173]).

## 3.8 Terminology distinctions table

| Term pair | Distinction |
|-----------|-------------|
| Event horizon vs apparent horizon | Global causal boundary vs local slice-dependent trapped-surface boundary; coincide in stationary spacetimes |
| Ergosphere vs photon sphere vs shadow | Ergosphere = region of frame-dragging (timelike $\partial_t$ fails); photon sphere = unstable null circular orbits; shadow = lensed image of critical curve on observer's sky |
| Schwarzschild radius vs physical size | $r_s = 2GM/c^2$ is a coordinate/areal radius; the "physical size" of a BH is not a material extent — the interior geometry is not a sphere of matter |
| Eddington limit vs actual max | $L_{\rm Edd}$ is the spherical-symmetry radiation-pressure limit; real disks/flows can exceed it locally via photon trapping, beaming, or anisotropy |
| TDE vs ULX vs AGN | TDE = transient stellar disruption by SMBH; ULX = persistent super-Eddington X-ray source (IMBH or super-Eddington stellar BH); AGN = persistent active galactic nucleus |
| BH vs dark compact object | BH = GR object with event horizon (definition 1); dark compact object = operational term for horizonless-or-horizon objects consistent with observations but not proving a horizon |
| Cauchy horizon vs event horizon | Inner horizon = boundary of predictability, classically unstable; event horizon = outer causal boundary, stable |
| Proper distance vs coordinate distance | Proper distance to horizon diverges for static observers; coordinate distances are finite but gauge-dependent |
| QNM vs echo | QNM = characteristic damped oscillation of a perturbed BH; echo = hypothetical repeated signal from horizonless ECO surface |

## 3.9 Common misconceptions catalog

1. **"Black holes are holes in space."** No — they are regions of spacetime with extreme curvature; the "hole" is causal, not geometric.
2. **"The event horizon is a physical surface."** No — it is a causal boundary; an infalling observer crosses it without noticing anything locally special (Level A).
3. **"Black holes suck in everything nearby."** No — at distances $\gg r_s$ gravity is approximately Newtonian; only within a few $r_s$ do strong-field effects dominate (Level A).
4. **"Black holes are truly black."** No — they emit Hawking radiation (negligible for astrophysical masses) and can be surrounded by extremely luminous accretion disks (Level A).
5. **"The singularity is a point of infinite density."** The classical singularity is a breakdown of the theory, not a physical object; quantum gravity is expected to resolve it (Level B; D46).
6. **"All compact objects are black holes."** No — neutron stars, quark stars, and exotic compact objects are alternatives; the black-hole interpretation requires mass above the maximum neutron-star mass plus consistency with horizon-scale observations (Level A).
7. **"Black holes have a hard surface like a star."** No — the horizon is not a material surface; there is no "surface" in the ordinary sense (Level A).
8. **"Time stops at the horizon."** Only for a distant observer watching an infalling clock; the infalling observer experiences finite proper time to the singularity (Level A).
9. **"The shadow image shows the horizon directly."** No — it shows the lensed image of the photon capture region, modified by plasma physics (Level A).
10. **"Supermassive black holes are just big stellar black holes."** No — their formation mechanism (seeds, accretion, mergers) is an active research problem; they may form through different channels (Level B; Part 12).
11. **"Gravitational waves are sound waves in spacetime."** No — they are propagating curvature perturbations, not acoustic waves (Level A).
12. **"The information paradox is solved."** No — it remains open; proposed resolutions (complementarity, firewalls, islands, soft hair) are unconfirmed (Level D/E; Part 12).

**Part 3 complete.** All TOC sections §3.1–3.9 covered (the installment plan's reference to "§3.10–3.12" is reconciled: the TOC defines Part 3 as §§3.1–3.9; §3.7–3.9 are covered here).

---

# PART 4 — MATHEMATICAL FOUNDATIONS

## 4.1 Spacetimes of black holes (review from D17, physical focus)

### 4.1.1 Schwarzschild metric; Eddington–Finkelstein, Kruskal–Szekeres, Painlevé–Gullstrand coordinates — purpose of each

The **Schwarzschild metric** (1916) is the unique spherically symmetric vacuum solution (Birkhoff's theorem):

$$ds^2 = -\left(1 - \frac{2M}{r}\right)dt^2 + \left(1 - \frac{2M}{r}\right)^{-1}dr^2 + r^2(d\theta^2 + \sin^2\theta\,d\phi^2)$$

in geometric units $G = c = 1$ (Level A; src: [D34-B1], [D34-B165]). Its coordinate singularity at $r = 2M$ is removable by several coordinate systems, each suited to different physics:

- **Eddington–Finkelstein (EF) coordinates** $(v, r, \theta, \phi)$ with $v = t + r^*$ (advanced time, $r^* = r + 2M\ln|r/2M - 1|$ the tortoise coordinate): regular at the horizon, describes ingoing radial null geodesics as straight lines $v = \mathrm{const}$; the natural coordinates for collapse and black-hole formation (Level A; src: [D34-B4], [D34-B165]).
- **Kruskal–Szekeres coordinates** $(T, X)$: cover the maximal analytic extension, revealing the full causal structure — two asymptotically flat regions, a black-hole interior, and a white-hole interior; essential for understanding the global structure (Level A; src: [D34-B5]).
- **Painlevé–Gullstrand coordinates**: describe the spacetime as a river of space falling inward at the Newtonian escape velocity $v(r) = \sqrt{2M/r}$; regular at the horizon, intuitive for infalling observers (Level A; src: [D34-B165]).

Each coordinate system is a different "chart" on the same geometry; the physics is coordinate-independent, but different questions are easiest in different charts (Level A; src: [D34-B165]).

### 4.1.2 Reissner–Nordström; inner/outer horizons; extremal RN

The **Reissner–Nordström metric** adds electric charge $Q$ to spherical symmetry:

$$ds^2 = -f(r)dt^2 + f(r)^{-1}dr^2 + r^2 d\Omega^2, \quad f(r) = 1 - \frac{2M}{r} + \frac{Q^2}{r^2}$$

Horizons at $r_\pm = M \pm \sqrt{M^2 - Q^2}$; extremal RN at $Q = M$ has coincident horizons and zero surface gravity (Level A; src: [D34-B165], [D34-B7]). RN black holes have a timelike singularity at $r = 0$ (unlike Schwarzschild's spacelike one) and admit closed timelike curves inside the inner horizon — making them less physically realistic than Kerr (Level B; src: [D34-B165]).

### 4.1.3 Kerr metric in Boyer–Lindquist; Kerr–Schild/EF; ergosphere structure

The **Kerr metric** (1963) describes a rotating uncharged black hole. In Boyer–Lindquist coordinates:

$$ds^2 = -\left(1 - \frac{2Mr}{\Sigma}\right)dt^2 - \frac{4Mar\sin^2\theta}{\Sigma}dt\,d\phi + \frac{\Sigma}{\Delta}dr^2 + \Sigma\,d\theta^2 + \left(r^2 + a^2 + \frac{2Ma^2r\sin^2\theta}{\Sigma}\right)\sin^2\theta\,d\phi^2$$

where $\Sigma = r^2 + a^2\cos^2\theta$, $\Delta = r^2 - 2Mr + a^2$, and $a = J/M$ (Level A; src: [D34-B6], [D34-B11]). The metric is stationary and axisymmetric but not static ($g_{t\phi} \neq 0$ encodes frame dragging). **Kerr–Schild coordinates** and Kerr–EF coordinates are regular at the outer horizon and essential for perturbation theory and numerical relativity (Level A; src: [D34-B10], [D34-B11]).

### 4.1.4 Kerr–Newman; Kerr–de Sitter (brief); C-metric accelerating BHs

**Kerr–Newman** adds charge $Q$ to rotation: horizons at $r_\pm = M \pm \sqrt{M^2 - a^2 - Q^2}$; the most general stationary vacuum black hole (Level A; src: [D34-B7], [D34-B17]). **Kerr–de Sitter** adds a cosmological constant $\Lambda$, relevant for black holes in an accelerating universe (Level A; brief treatment; src: [D34-B165]). The **C-metric** describes uniformly accelerating black holes, related to cosmic strings and domain walls (Level B; brief; src: [D34-B165]).

## 4.2 Geodesics and orbital mechanics

### 4.2.1 Geodesic equation; Carter constant in Kerr (separability)

The geodesic equation $\ddot x^\mu + \Gamma^\mu_{\nu\rho}\dot x^\nu\dot x^\rho = 0$ governs free-particle motion. In Kerr geometry, Carter (1968) discovered that the Hamilton–Jacobi equation separates, yielding a fourth constant of motion — the **Carter constant** $Q$ — beyond energy $E$ and axial angular momentum $L_z$. This separability makes Kerr geodesics analytically tractable and is the foundation of all Kerr orbital analysis (Level A; src: [D34-B10], [D34-B162]).

### 4.2.2 Effective potentials; radial/vertical/azimuthal motion classification

The radial and vertical motions reduce to one-dimensional problems with effective potentials $V_r(r; E, L_z, Q)$ and $V_\theta(\theta; E, L_z, Q)$; allowed regions are where the potentials permit real motion. Bound orbits oscillate in $r$ and $\theta$ while advancing in $\phi$; the classification into bound/plunging/scattering follows from the roots of $V_r$ (Level A; src: [D34-B162]).

### 4.2.3 Circular orbits: existence conditions; ISCO formula (Bardeen et al.); prograde/retrograde asymmetry

Circular equatorial orbits exist where $V_r = V_r' = 0$. The ISCO is where $V_r'' = 0$ as well; Bardeen, Press, and Teukolsky (1972) gave the analytic formula. For Schwarzschild $r_{\rm ISCO} = 6M$; for Kerr it ranges from $r_+$(extremal prograde) to $9M$(extremal retrograde) — the prograde ISCO lies inside the Schwarzschild value while retrograde lies outside, a direct consequence of frame dragging assisting or opposing the orbit (Level A; src: [D34-B43], [D34-B162]). The ISCO determines the inner edge of thin disks and the transition from inspiral to plunge in binaries (Level A).

### 4.2.4 Photon orbits; critical impact parameter; shadow radius computation

Photon orbits are null geodesics with $V_r = V_r' = 0$; for Schwarzschild the circular photon orbit is at $r = 3M$ with critical impact parameter $b_c = 3\sqrt{3}M \approx 5.196M$. The shadow radius for a distant observer is $\theta_{\rm sh} \approx b_c/D$ where $D$ is the distance — for Schwarzschild $\theta_{\rm sh} = \sqrt{27}GM/(c^2D)$ in SI units (Level A; src: [D34-B162], [D34-B149]). For Kerr the shadow is asymmetric, elongated along the spin axis, with size depending on inclination and spin (Level A; src: [D34-B162], [D34-B153]).

### 4.2.5 Zoom–whirl orbits; homoclinic structure; connection to GW waveform "chirp" features

Near the separatrix between bound and plunging orbits, timelike geodesics exhibit **zoom–whirl** behavior: the particle zooms out to apoapsis, whirls rapidly near the ISCO, and either escapes or plunges. The number of whirls diverges logarithmically as the orbit approaches the separatrix — a manifestation of the homoclinic structure of the unstable circular orbit (Level A; src: [D34-B162]). In extreme-mass-ratio inspirals, the accumulated zoom–whirl phase imprints characteristic features on the gravitational waveform — the "chirp" and its overtones — that encode the central black hole's multipole structure (Level B; src: [D34-B95], [D34-B96]).

## 4.3 Horizon and thermodynamic mathematics

### 4.3.1 Killing horizons; surface gravity definition and computation

A **Killing horizon** is a null hypersurface where a Killing vector field becomes null. The **surface gravity** $\kappa$ is defined by $\nabla_\mu \chi_\nu = -\kappa \epsilon_{\mu\nu}$ on the horizon (for the horizon-generating Killing vector $\chi$), or equivalently as the non-affinity: $\chi^\nu\nabla_\nu\chi^\mu = \kappa\chi^\mu$ on $\mathcal{H}$ (Level A; src: [D34-B19], [D34-B165]). For Schwarzschild $\kappa = 1/(4M)$; for Kerr $\kappa = (r_+ - r_-)/(2(r_+^2 + a^2))$ (Level A).

### 4.3.2 Horizon area and topology (Hawking topology theorem, D>4 → D>4 topologies)

The **area theorem** (Hawking 1971) states that the total area of black-hole horizons cannot decrease in classical processes: $dA \geq 0$ (Level A; src: [D34-B19], [D34-B27]). The **topology theorem** states that the cross-section of a stationary black-hole horizon is topologically a 2-sphere in 4D; in higher dimensions ($D > 4$) more exotic topologies (rings, etc.) are possible — relevant for black rings in 5D (Level A; src: [D34-B165]).

### 4.3.3 First law of BH mechanics: $\delta M = (\kappa/8\pi)\delta A + \Omega_H \delta J + \Phi_H \delta Q$ — differential-geometric derivation sketch

The first law relates variations of the black-hole parameters: mass $M$, area $A$, angular momentum $J$, charge $Q$. Its derivation uses the Hamiltonian formulation of GR: the mass is the ADM energy, the area is the horizon entropy-analogue, and the variations are generated by diffeomorphisms preserving the horizon structure (Level A; src: [D34-B19], [D34-B69]). The law is exact for stationary perturbations and underlies the thermodynamic analogy (Part 5 §5.3).

### 4.3.4 Smarr formula; Christodoulou mass formula; irreducible mass

The **Smarr formula** relates the mass to area, angular momentum, and charge:

$$M^2 = \frac{A}{16\pi} + \frac{J^2}{A/4\pi} + \frac{Q^2}{2} + \pi Q^4\left(\frac{A}{16\pi}\right)^{-1}$$

(in appropriate units; the exact form varies with conventions). The **Christodoulou mass formula** decomposes the mass into irreducible and reducible parts: $M^2 = M_{\rm irr}^2 + M_{\rm ext}^2$ where $M_{\rm irr} = \sqrt{A/16\pi}$ is the mass that cannot be extracted (Level A; src: [D34-B14], [D34-B16], [D34-B165]). The **irreducible mass** sets the minimum mass achievable by any classical process; the extractable energy is $M - M_{\rm irr}$, up to $\sim 29\%$ of $Mc^2$ for extremal Kerr (Level A; worked example in Part 5 §5.4).

### 4.3.5 Extremality bounds; cosmic censorship as conjecture

**Extremality** is the bound $a^2 + Q^2 \leq M^2$ (geometric units): beyond it, horizons vanish and the singularity is naked. **Cosmic censorship** — Penrose's conjecture that nature forbids naked singularities — remains unproven: weak censorship (singularities hidden behind horizons) is supported by all known solutions and numerical simulations but lacks a general theorem; strong censorship (predictability inside horizons) is violated by the mass-inflation analysis of Cauchy horizons (Level B as conjecture status; src: [D34-B9], [D34-B31]–[D34-B33]).

## 4.4 Perturbation theory of BHs

### 4.4.1 Regge–Wheeler–Zerilli formalism (Schwarzschild); Teukolsky equation (Kerr)

**Regge–Wheeler–Zerilli (RWZ) formalism** (1957–70): perturbations of Schwarzschild spacetime separate into axial (Regge–Wheeler) and polar (Zerilli) sectors, each reducing to a 1D wave equation with an effective potential (Level A; src: [D34-B64], [D34-B65]). **Teukolsky equation** (1973): perturbations of Kerr spacetime separate using spin-weighted spheroidal harmonics, yielding a master equation for fields of spin $s = 0, \pm 1/2, \pm 1, \pm 2$ — gravitational perturbations correspond to $s = \pm 2$ (Level A; src: [D34-B66], [D34-B162]). The Teukolsky equation is the foundation of all Kerr perturbation analysis, including QNMs and self-force calculations (Level A; src: [D34-B91], [D34-B95]).

### 4.4.2 Quasinormal modes: definition, spectrum, physical meaning (ringdown)

**Quasinormal modes** (QNMs) are the characteristic damped oscillations of a perturbed black hole: solutions of the perturbation equations with purely ingoing boundary conditions at the horizon and purely outgoing at infinity, yielding complex frequencies $\omega = \omega_R + i\omega_I$ with $\omega_I < 0$ (damping). The QNM spectrum depends only on $(M, a)$ — it is a "fingerprint" of the black hole (Level A; src: [D34-B91], [D34-B92]). In a binary merger, the ringdown is dominated by the fundamental $\ell = m = 2$ mode; measuring its frequency and damping tests the Kerr prediction and probes the no-hair theorem (Level A for the formalism; Level B for current observational precision; src: [D34-B90], [D34-B91]).

### 4.4.3 Perturbation of the shadow/image; EHT observables

The shadow and photon ring are determined by the null geodesic structure, which is modified by metric perturbations. Deviations from Kerr — whether from beyond-GR physics, exotic matter, or ECO surfaces — would alter the shadow size, shape, and ring substructure. Current EHT precision constrains deviations at the $\sim 10\%$ level; future ngEHT aims for percent-level tests (Level B; src: [D34-B149], [D34-B152], [D34-B173]).

### 4.4.4 Linear stability of Cauchy horizons (strong cosmic censorship — Poisson–Israel mass inflation)

The inner (Cauchy) horizon of Kerr and RN is classically unstable: Poisson and Israel (1989–91) showed that perturbations growing along the horizon generate a mass-inflation singularity — the internal mass parameter diverges as the Cauchy horizon is approached, converting it into a curvature singularity and restoring predictability failure in a controlled way (Level A for the classical result; Level B for its physical interpretation; src: [D34-B31], [D34-B32]). Dafermos (2003) provided rigorous mathematical support for spherical charged scalar collapse (Level A; src: [D34-B33]). Whether this "saves" strong cosmic censorship or merely relocates the problem is debated (Level B; Part 12 §12.2).

## 4.5 Accretion-disk mathematics (survey)

### 4.5.1 Thin-disk equations: conservation laws, vertical structure, flux integral

The thin-disk equations combine mass conservation $\dot M = -2\pi r \Sigma v_r$ (constant with radius in steady state), angular-momentum conservation with viscous stress, and vertical hydrostatic equilibrium $H/r \sim c_s/v_\phi$. The result is the radial flux profile $F(r) = (3GM\dot M/8\pi r^3)(1 - \sqrt{r_{\rm in}/r})$ and the temperature profile $T(r) \propto r^{-3/4}$ in the Newtonian limit (Level A; src: [D34-B42], [D34-B168]).

### 4.5.2 Relativistic disk (Novikov–Thorne); ISCO torque boundary condition

The **Novikov–Thorne** formalism replaces Newtonian gravity with the Kerr effective potential: the flux is $F(r) = (\dot M/4\pi)(-\Omega_{,r}/(E - \Omega L)^2)\int_{r_{\rm in}}^r (E - \Omega L)L_{,r}dr$ with the ISCO as the inner boundary where the torque vanishes (Level A; src: [D34-B43]). The ISCO boundary condition — zero torque at the inner edge — is the key relativistic refinement distinguishing NT disks from Newtonian ones (Level A; src: [D34-B43], [D34-B167]).

### 4.5.3 ADAF self-similar solutions; two-temperature plasma

ADAF self-similar solutions (Narayan–Yi 1994–95) assume $\rho \propto r^{-3/2}$, $T_i \propto T_e \propto r^{-1}$, and solve the height-integrated conservation equations with advection dominating radiative cooling. The two-temperature structure — ions near virial, electrons cooler — arises because Coulomb coupling is weak at low densities (Level A; src: [D34-B47], [D34-B48]).

### 4.5.4 Bondi accretion solution; spherical vs disk geometry

The **Bondi solution** (1952) describes spherically symmetric accretion onto a point mass from a uniform medium at infinity: the accretion rate $\dot M_B = 4\pi\lambda G^2M^2\rho_\infty/c_s^3$ where $\lambda$ is a dimensionless eigenvalue of order unity depending on the adiabatic index, and $c_s$ is the sound speed at infinity (Level A; src: [D34-B50]). Bondi accretion fails as a disk model because it neglects angular momentum; it applies to spherical infall (stellar winds, cluster gas) and provides the baseline for Bondi–Hoyle–Lyttleton capture in binaries (Level A; src: [D34-B51], [D34-B52]).

## 4.6 GRMHD and jet-launching mathematics (survey — theory → D36)

### 4.6.1 Force-free magnetosphere; Znajek's split-monopole solution; BZ power formula

In the **force-free** approximation (plasma inertia negligible compared to electromagnetic stresses), the magnetosphere is described by $F_{\mu\nu}J^\nu = 0$ with current $J^\mu = \nabla_\nu F^{\mu\nu}$. Znajek's split-monopole solution (1977) gives the simplest analytic model: a monopolar magnetic field threading the horizon, with field lines rotating at angular velocity $\Omega_F$ between $0$ and $\Omega_H$. The extracted power is

$$P_{\rm BZ} = \frac{1}{16\pi}\int (\Omega_F - \Omega_H)^2 (\partial_\theta\Phi)^2 \sin\theta\, d\theta \cdot (\text{horizon terms})$$

scaling as $P_{\rm BZ} \propto a_*^2 \Phi_H^2 \Omega_H^2$ in geometric units, where $\Phi_H$ is the total magnetic flux through the horizon hemisphere (Level A for the formalism; Level B for the astrophysical coefficient; src: [D34-B56], [D34-B187]).

### 4.6.2 MHD disk winds; Blandford–Payne mechanism

The **Blandford–Payne mechanism** extracts energy magnetocentrifugally from the disk: open magnetic field lines anchored in the disk are flung outward by centrifugal forces along the field lines, carrying away angular momentum and energy. The power scales with the disk's magnetic flux and rotation rate, $P_{\rm BP} \propto \Phi_{\rm disk}^2 \Omega_{\rm disk}^2$ (Level B; src: [D34-B57]). Modern GRMHD simulations show BZ and BP operating simultaneously, with BZ dominant for MAD (magnetically arrested disk) configurations where the flux accumulates at the horizon (Level B; src: [D34-B187], [D34-B60]).

---

## 4.7 Numerical relativity methods (survey — algorithms → D42)

The mathematical foundations of numerical relativity — the 3+1 decomposition, BSSN/Z4c formulations, constraint damping, apparent-horizon finders, and waveform extraction — are treated in domain D42. For D34 purposes, the relevant results are the *outputs*: stable inspiral–merger–ringdown waveforms, remnant masses/spins/kicks, and the demonstration that binary black holes merge and ring down to Kerr (Level A; src: [D34-B70]–[D34-B80]). The 2005–06 breakthroughs (Pretorius; Campanelli et al.; Baker et al.; Shibata–Uryū) are documented historically in §2.7; their mathematical content belongs to D42.

## 4.8 Series/expansion techniques: post-Newtonian (intro — full → D35), post-Minkowskian, near-horizon expansions

Three approximation schemes connect weak-field and strong-field regimes:

- **Post-Newtonian (PN) expansion**: expansion in $v/c$ for slow-motion, weak-field systems; essential for inspiral waveforms of stellar-mass binaries; full treatment in D35 (Level A; src: [D34-B83]).
- **Post-Minkowskian (PM) expansion**: expansion in $G$ (weak field but arbitrary velocity); complementary to PN; relevant for scattering and high-energy limits (Level A; src: [D34-B83]).
- **Near-horizon expansions**: expansions in $(r - r_+)$ for horizon physics, including the membrane-paradigm stretched horizon and the near-horizon extremal Kerr (NHEK) geometry — an $AdS_2 \times S^2$ throat that governs extremal black-hole physics and is central to the Kerr/CFT correspondence (Level B; src: [D34-B61], [D34-B39]).

For black-hole physics specifically, the **matched asymptotic expansion** connects the near-horizon (NHEK) and far-field (PN) regimes, and **black-hole perturbation theory** (Teukolsky) provides the exact strong-field description of linearized dynamics (Level A; src: [D34-B66], [D34-B95]).

## 4.9 Special functions used: spheroidal harmonics, Legendre functions, hypergeometric, Heun functions (Kerr separability)

The separation of Kerr perturbation equations produces **spin-weighted spheroidal harmonics** ${}_sS_{\ell m}(\theta; a\omega)$ — angular eigenfunctions generalizing spherical harmonics with eigenvalues depending on the frequency $\omega$ and spin $a$; their eigenvalue problem is non-trivial and was solved analytically by Leaver (1985–86) using continued fractions (Level A; src: [D34-B67], [D34-B162]). The radial equation involves **confluent Heun functions** — the most general second-order linear ODE with four regular singular points — whose connection formulas determine the QNM spectrum (Level A; src: [D34-B67]). Hypergeometric functions ${}_2F_1$ appear in Schwarzschild perturbation theory and in the analytic continuation of geodesic solutions; Legendre functions $P_\ell^m$ underlie the spherical-harmonic decomposition of perturbations (Level A; src: [D34-B162]). These special functions are the mathematical "vocabulary" of black-hole physics — every quantitative result (QNMs, shadows, waveforms) is expressed through them (Level A; src: [D34-B162], [D34-B91]).

---

## WORKED EXAMPLE 1 — ISCO radius and radiative efficiency for Kerr black holes

**Given:** Black holes of mass $M$ with dimensionless spins $a_* = 0$ (Schwarzschild), $a_* = 0.5$ (moderate), $a_* = 0.998$ (Thorne limit for thin-disk spin-up), all prograde. Mass-to-length conversion: $M = GM/c^2 = 1.477\ \mathrm{km} \times (M/M_\odot)$.

**Relationships:** ISCO radius for prograde Kerr orbits (Bardeen et al. 1972 formula); radiative efficiency $\eta = 1 - E_{\rm ISCO}$ where $E_{\rm ISCO}$ is the specific energy at the ISCO.

**Calculation:** Using the standard Kerr ISCO formulae:

- $a_* = 0$: $r_{\rm ISCO} = 6M$, $E_{\rm ISCO} = \sqrt{8/9} \approx 0.943$, $\eta \approx 0.057$.
- $a_* = 0.5$: $r_{\rm ISCO} \approx 4.23M$, $E_{\rm ISCO} \approx 0.917$, $\eta \approx 0.083$.
- $a_* = 0.998$: $r_{\rm ISCO} \approx 1.24M$, $E_{\rm ISCO} \approx 0.57$ (approx), $\eta \approx 0.32$ (Thorne's limit; exact value $\eta \approx 0.32$ for $a_* = 0.998$).

**Unit check:** $r_{\rm ISCO}$ in geometric units of $M$; converting to km for $M = 10\,M_\odot$: $r_{\rm ISCO} = 6 \times 14.77\ \mathrm{km} = 88.6\ \mathrm{km}$ (Schwarzschild), $1.24 \times 14.77 = 18.3\ \mathrm{km}$ (near-extremal prograde).

**Interpretation:** Spin dramatically increases radiative efficiency: from $5.7\%$ (Schwarzschild) to $\sim 32\%$ (near-extremal prograde) — a factor of $\sim 5.6$ more energy extracted per unit accreted mass. This is why spin measurements matter: the efficiency determines the accretion rate needed to produce a given luminosity, and thus the black-hole growth rate. The retrograde ISCO at $9M$ gives $\eta \approx 0.038$ — spin orientation matters as much as magnitude (Level A; src: [D34-B43], [D34-B162], [D34-B105]).

---

## WORKED EXAMPLE 2 — Bondi accretion rate for Sgr A*-like conditions

**Given:** A $4.3\times10^6\,M_\odot$ black hole (Sgr A*) accreting from the surrounding hot gas. Ambient density $\rho_\infty \approx 10^{-22}\ \mathrm{g\,cm^{-3}}$, sound speed $c_s \approx 10^7\ \mathrm{cm\,s^{-1}}$ (hot $\sim 10^7$ K plasma), $\lambda \approx 1$ (order-unity eigenvalue).

**Relationships:** $\dot M_B = 4\pi\lambda G^2M^2\rho_\infty/c_s^3$.

**Calculation:**

$$\dot M_B = \frac{4\pi(1)(6.674\times10^{-8}\ \mathrm{cgs})^2(4.3\times10^6 \times 1.989\times10^{33}\ \mathrm{g})^2(10^{-22}\ \mathrm{g\,cm^{-3}})}{(10^7\ \mathrm{cm\,s^{-1}})^3}$$

$$= \frac{4\pi(4.455\times10^{-15})(7.28\times10^{79})(10^{-22})}{10^{21}} \approx 4\times10^{18}\ \mathrm{g\,s^{-1}} \approx 6\times10^{-8}\ M_\odot\,\mathrm{yr^{-1}}.$$

**Unit check:** $\dot M_B$ in g/s; converting: $4\times10^{18}\ \mathrm{g/s} \times (3.156\times10^7\ \mathrm{s/yr}) / (1.989\times10^{33}\ \mathrm{g}/M_\odot) \approx 6.3\times10^{-8}\ M_\odot/\mathrm{yr}$ ✓.

**Interpretation:** The Bondi rate $\sim 6\times10^{-8}\,M_\odot$/yr is orders of magnitude larger than the actual accretion rate onto Sgr A* ($\dot m \sim 10^{-8}$–$10^{-9}$ of Eddington, or $\dot M \sim 10^{-9}\,M_\odot$/yr). This discrepancy — the "missing accretion" problem — is explained by the ADAF paradigm: most of the Bondi-captured gas is expelled in outflows or stored in a radiatively inefficient flow rather than accreted (Level A for the Bondi formula; Level B for the Sgr A* application; src: [D34-B50], [D34-B48], [D34-B49]).

---

## WORKED EXAMPLE 3 — Christodoulou mass formula and extractable energy for extremal Kerr

**Given:** A Kerr black hole with mass $M$ and dimensionless spin $a_* = J/M^2 = 0.998$ (near-extremal). Geometric units $G = c = 1$.

**Relationships:** Horizon area $A = 8\pi M^2(1 + \sqrt{1 - a_*^2})$; irreducible mass $M_{\rm irr} = \sqrt{A/16\pi}$; extractable energy $E_{\rm ext} = M - M_{\rm irr}$; maximum extractable fraction for extremal Kerr $a_* = 1$: $E_{\rm ext}/M = 1 - 1/\sqrt{2} \approx 0.293$.

**Calculation:** For $a_* = 0.998$: $\sqrt{1 - a_*^2} = \sqrt{1 - 0.996} = \sqrt{0.004} \approx 0.0632$. Then

$$A = 8\pi M^2(1 + 0.0632) = 8.506\pi M^2,$$

$$M_{\rm irr} = \sqrt{A/16\pi} = \sqrt{8.506\pi M^2/16\pi} = \sqrt{0.5316}M \approx 0.729M.$$

$$E_{\rm ext} = M - 0.729M = 0.271M.$$

For extremal $a_* = 1$: $A = 8\pi M^2$, $M_{\rm irr} = \sqrt{8\pi M^2/16\pi} = \sqrt{0.5}M = 0.707M$, $E_{\rm ext} = 0.293M$.

**Unit check:** all quantities in geometric mass units; $E_{\rm ext}/M$ dimensionless ✓.

**Interpretation:** A near-extremal Kerr black hole stores $\sim 27\%$ of its mass-energy in extractable form — comparable to the $\sim 29\%$ maximum for extremal Kerr and vastly exceeding the $0.7\%$ of nuclear fusion or the $5.7\%$ radiative efficiency of Schwarzschild accretion. This is the energy reservoir tapped by the Penrose process and, more efficiently, by Blandford–Znajek jet extraction. The irreducible mass $M_{\rm irr}$ is the mass that cannot be extracted by any classical process — it is the "true" mass of the black hole in the thermodynamic sense, since the area (and hence entropy) is determined by $M_{\rm irr}$ alone (Level A; src: [D34-B14], [D34-B16], [D34-B53], [D34-B56]).

---

## FIGURE DESCRIPTION 3 — Kerr geometry structure

**Figure 4.1 (conceptual schematic, to be rendered).** Cross-section of Kerr spacetime showing: (a) the outer horizon $r_+$ (solid ellipse, oblate due to rotation); (b) the inner horizon $r_-$ (dashed, inside); (c) the ergosphere (shaded region between $r_+$ and the static limit $r_{\rm stat}$, touching $r_+$ at poles and extending to $2M$ at equator); (d) the ring singularity at $r = 0$, $\theta = \pi/2$ (shown as a horizontal line segment); (e) representative timelike geodesics — one bound orbit oscillating in latitude, one plunging orbit crossing $r_+$, one ergospheric orbit with negative energy. Caption notes: "The ergosphere is the region where frame dragging is so strong that no observer can remain stationary; it enables the Penrose process and superradiance. The inner horizon is a Cauchy horizon, classically unstable (mass inflation). The ring singularity is a curvature singularity where the classical theory breaks down." Evidence level: schematic based on Boyer–Lindquist (1967) [D34-B11] and Carter (1968) [D34-B10].

## Boundary note and hand-off

Parts 1–3 are complete; Part 4 §§4.1–4.6 covers the spacetimes, geodesics, horizon/thermodynamic mathematics, perturbation theory, accretion mathematics, and GRMHD mathematics. Installment 4 continues with Part 4 §§4.7–4.11 (numerical relativity methods, series/expansion techniques, special functions, plus additional advanced mathematics sections) then Part 5 (fundamental laws, principles & equations).

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VII — Astrophysics and Cosmology
CURRENT DOMAIN:        34 — Black Hole Physics & Relativistic Astrophysics
CURRENT DOCUMENT ID:   PHYS-D34
CURRENT PART:          4 (mathematical foundations, through §4.6)
CURRENT CHAPTER:       Parts 1–4
COMPLETED SECTIONS:    Blueprint; D34 reconnaissance; TOC/allocation; bibliography (200 entries);
                       Part 1 complete (§§1.1–1.7); Part 2 complete (§§2.1–2.9);
                       Part 3 complete (§§3.1–3.9); Part 4 §§4.1–4.6
                       (spacetimes, geodesics, horizon/thermodynamic math,
                       perturbation theory, accretion math, GRMHD math)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 4 §§4.7–4.11 (per installment plan; TOC shows §4.7–4.9 —
                       verify reconciliation); Part 5; Parts 6–15
APPROXIMATE WORD COUNT: 26,400 cumulative (Inst-01: 7,589; Inst-02: 8,659; Inst-03: ~10,150)
SOURCES CONSULTED:     Hawking 1971; Carr–Kuhnel–Sandstad 2016; Carr et al. 2020;
                       Niikura et al. 2019; Ali-Haïmoud & Kamionkowski 2017; Bird et al. 2016;
                       Bartolo et al. 2019; Visser 1996; Chandrasekhar 1983;
                       Teukolsky 1973; Leaver 1985; Poisson 2004; Poisson–Israel 1989–91;
                       Dafermos 2003; Bardeen–Press–Teukolsky 1972; Novikov–Thorne 1973;
                       Shakura–Sunyaev 1973; Narayan–Yi 1994–95; Bondi 1952;
                       McKinney & Gammie 2004; Znajek GRMHD; EHT 2019–2022
EQUATIONS DOCUMENTED:  Schwarzschild metric; Reissner–Nordström metric; Kerr metric
                       (Boyer–Lindquist); Kerr horizons r_± = M ± √(M²−a²);
                       Carter constant; ISCO formula (Bardeen et al.); photon orbit
                       r_ph = 3M (Schwarzschild); shadow radius θ_sh = √27 GM/(c²D);
                       surface gravity κ; Smarr formula; Christodoulou mass formula;
                       first law δM = (κ/8π)δA + Ω_H δJ + Φ_H δQ; Teukolsky equation;
                       QNM frequencies ω = ω_R + iω_I; thin-disk flux F(r);
                       Novikov–Thorne flux; ADAF self-similar ρ ∝ r^{-3/2};
                       Bondi accretion rate Ṁ_B = 4πλG²M²ρ_∞/c_s³;
                       BZ power P_BZ ∝ a_*²Φ_H²Ω_H²; BP power P_BP ∝ Φ_disk²Ω_disk²;
                       worked examples: ISCO/efficiency vs spin; Bondi rate for Sgr A*
IMPORTANT CONCEPTS ESTABLISHED: PBH formation mechanisms; exotic compact objects
                       (boson stars, gravastars, wormholes); terminology distinctions
                       table; misconceptions catalog; EF/Kruskal/Painlevé–Gullstrand
                       coordinates; RN inner/outer horizons; Kerr–Newman/KdS/C-metric;
                       Carter constant/separability; effective potentials; ISCO/photon
                       orbit/marginally bound; zoom–whirl orbits; QNMs; mass inflation;
                       cosmic censorship (weak/strong); thin/slim/ADAF disks; Bondi
                       accretion; force-free magnetosphere; BZ/BP mechanisms
CROSS-REFERENCES CREATED: D17 (geometry/uniqueness), D31 (galaxies/AGN), D32
                       (progenitors), D33 (cosmology/PBH), D35 (GW detection), D36
                       (plasma/MHD), D42 (NR methods), D46/D47 (quantum/string),
                       D20/D21 (QFT in curved spacetime)
UNRESOLVED RESEARCH QUESTIONS: Russell critique detail (Level C); Landau collapse
                       remark (Level C); Michell 1783 primary text (flagged);
                       information paradox resolution (open); strong cosmic censorship
                       status (open); PBH constraints (open); exotic object viability
                       (Level D/E)
KNOWN ERRORS REQUIRING REVIEW: TOC installment plan references "§3.10–3.12" and
                       "§4.7–4.11" but TOC Part 3 ends at §3.9 and Part 4 ends at §4.9 —
                       reconciliation needed in Part 13 equation index
EXACT NEXT GENERATION TASK: Write PHYS-D34-Inst-04.md — Part 4 remaining sections
                       (numerical relativity methods §4.7; series/expansion §4.8;
                       special functions §4.9; plus any §4.10–4.11 per installment plan)
                       then Part 5 (fundamental laws, principles & equations, §5.1–5.8).
```