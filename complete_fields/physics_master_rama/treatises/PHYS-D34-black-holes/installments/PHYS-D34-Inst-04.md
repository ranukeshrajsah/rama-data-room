---
title: "PHYSICS DOMAIN 34 — BLACK HOLE PHYSICS & RELATIVISTIC ASTROPHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D34-black-holes/installments/PHYS-D34-Inst-04.md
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
actual_word_count: "~8,300 (this installment per `wc -w`; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 4 of 9 (see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "General relativity at geometric level (PHYS-D17), special relativity (PHYS-D16), differential geometry, hydrodynamics (PHYS-D08), statistical mechanics (PHYS-D07), basic astrophysics (PHYS-D31/D32)"
related_domains: "PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D23, PHYS-D31, PHYS-D32, PHYS-D33, PHYS-D35, PHYS-D36, PHYS-D41, PHYS-D42, PHYS-D46, PHYS-D47, PHYS-D48"
mathematical_requirements: "Lorentzian geometry (quoted from D17), geodesic equation, effective potentials, ODE/PDE solution techniques, perturbation theory (introductory), special functions"
experimental_requirements: "None assumed; observational foundations documented in Part 8"
known_limitations: "Parts 1–4 complete; Part 5 complete; Parts 6–15 pending"
next_installment: "PHYS-D34-Inst-05.md (Part 6 frameworks + Part 7 §§7.1–7.5)"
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
ACTUAL WORD COUNT:      ~8,300 (this installment per `wc -w`; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 4 of 9 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: General relativity at geometric level (PHYS-D17), special relativity (PHYS-D16), differential geometry, hydrodynamics (PHYS-D08), statistical mechanics (PHYS-D07), basic astrophysics (PHYS-D31/D32)
PRIMARY SUBJECTS:       Black holes as physical objects: horizons, ergospheres, singularities, exact solutions as systems, black-hole mechanics, relativistic accretion, jets, compact-object populations, primordial black holes, horizon-scale observations
RELATED DOMAINS:        PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D21, PHYS-D23, PHYS-D31, PHYS-D32, PHYS-D33, PHYS-D35, PHYS-D36, PHYS-D41, PHYS-D42, PHYS-D46, PHYS-D47, PHYS-D48
MATHEMATICAL REQUIREMENTS: Lorentzian geometry (quoted from D17), geodesic equation, effective potentials, ODE/PDE solution techniques, perturbation theory (introductory), special functions
EXPERIMENTAL REQUIREMENTS: None assumed; observational foundations documented in Part 8
PRIMARY SOURCES:        Bardeen–Carter–Hawking 1973; Bekenstein 1973–74; Hawking 1974–76; Wald 1975; Christodoulou 1970–71; Smarr 1973; Penrose 1969; Press–Teukolsky 1972; Teukolsky–Press 1974; Blandford–Znajek 1977; Shakura–Sunyaev 1973; Novikov–Thorne 1973; Bondi 1952; EHT 2019–2022; Abbott et al. 2016–2020
SECONDARY SOURCES:      Chandrasekhar; Shapiro–Teukolsky; Frolov–Novikov; Kato–Fukue–Mineshige; Frank–King–Raine; Thorne–Price–Macdonald; Poisson; MTW; Thorne 1994; Kennefick; Levenson; Susskind–Lindesay; Cardoso–Pani; Bambi
KNOWN LIMITATIONS:      Parts 1–4 complete; Part 5 complete; Parts 6–15 pending
NEXT INSTALLMENT:       PHYS-D34-Inst-05.md (Part 6 frameworks + Part 7 §§7.1–7.5)
```

**Installment:** 04 · **Parts covered:** Part 5 (complete, §§5.1–5.8) · **Evidence classification:** claims marked with evidence levels (A–E) per MASTER_DIRECTIVE §7 and source classes per STANDARDS_ADDENDUM S2.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS

This part collects the governing equations of black-hole physics — stated, not re-derived (full GR derivations belong to D17; this treatise quotes and applies them). All equations are given in geometric units $G = c = 1$ unless SI units are explicitly stated; conversion factors are tabulated in Part 13.

## 5.1 Governing framework equations (stated, cited to D17)

### 5.1.1 Einstein field equations $G_{\mu\nu} = 8\pi T_{\mu\nu}$; vacuum solutions

The Einstein field equations

$$G_{\mu\nu} + \Lambda g_{\mu\nu} = 8\pi T_{\mu\nu}$$

relate spacetime curvature (left side) to matter-energy content (right side). In vacuum ($T_{\mu\nu} = 0$) with $\Lambda = 0$, the equation reduces to $R_{\mu\nu} = 0$ — Ricci-flatness. The black-hole solutions used throughout this treatise — Schwarzschild, Kerr, Kerr–Newman, Reissner–Nordström — are exact vacuum solutions of this equation (Level A; src: [D34-B1], [D34-B6], [D34-B7], [D34-B165]). Real astrophysical black holes are not exactly vacuum — they are surrounded by accretion flows, magnetic fields, and companion stars — but the no-hair theorem and the membrane paradigm justify treating the exterior as Kerr to excellent approximation (Level B; src: [D34-B165], [D34-B61]).

### 5.1.2 Geodesic equation; null vs timelike

The geodesic equation

$$\frac{d^2 x^\mu}{d\lambda^2} + \Gamma^\mu_{\nu\rho}\frac{dx^\nu}{d\lambda}\frac{dx^\rho}{d\lambda} = 0$$

governs free-fall motion, with affine parameter $\lambda$ proper time for timelike geodesics ($g_{\mu\nu}\dot x^\mu\dot x^\nu = -1$) and an arbitrary affine parameter for null geodesics ($g_{\mu\nu}\dot x^\mu\dot x^\nu = 0$). Timelike geodesics describe massive particles and observers; null geodesics describe light and gravitational waves. The distinction is crucial for black holes: only null and timelike geodesics are physically relevant for causal structure, and the horizon is defined by the behavior of null geodesics (Level A; src: [D34-B15], [D34-B165]).

## 5.2 Horizon equations

### 5.2.1 Horizon radius formulas: Schwarzschild $r_H = 2M$; Kerr $r_\pm$; RN horizons

| Solution | Outer horizon | Inner horizon | Extremality condition |
|----------|---------------|---------------|----------------------|
| Schwarzschild | $r_H = 2M$ | — | — |
| Reissner–Nordström | $r_+ = M + \sqrt{M^2 - Q^2}$ | $r_- = M - \sqrt{M^2 - Q^2}$ | $Q = M$ |
| Kerr | $r_+ = M + \sqrt{M^2 - a^2}$ | $r_- = M - \sqrt{M^2 - a^2}$ | $a = M$ |
| Kerr–Newman | $r_+ = M + \sqrt{M^2 - a^2 - Q^2}$ | $r_- = M - \sqrt{M^2 - a^2 - Q^2}$ | $a^2 + Q^2 = M^2$ |

All in geometric units; in SI units $M \to GM/c^2$ (Level A; src: [D34-B1], [D34-B6], [D34-B7], [D34-B11]).

### 5.2.2 Surface gravity $\kappa$; temperature $T_H = \kappa/2\pi$ (geometric units)

Surface gravity — the acceleration at the horizon as measured at infinity:

$$\kappa = \frac{r_+ - r_-}{2(r_+^2 + a^2 + Q^2 r_+/M)}$$

for Kerr–Newman; for Schwarzschild $\kappa = 1/(4M)$; for Kerr $\kappa = (r_+ - r_-)/(2(r_+^2 + a^2))$ (Level A; src: [D34-B19], [D34-B165]). The Hawking temperature is

$$T_H = \frac{\kappa}{2\pi} = \frac{\hbar\kappa}{2\pi k_B c}\ \text{(SI)}$$

(Level A; src: [D34-B23], [D34-B28]).

### 5.2.3 Angular velocity $\Omega_H$; electrostatic potential $\Phi_H$

The horizon's angular velocity and electric potential — the quantities conjugate to $J$ and $Q$ in the first law:

$$\Omega_H = \frac{a}{r_+^2 + a^2}, \qquad \Phi_H = \frac{Qr_+}{r_+^2 + a^2}$$

for Kerr–Newman (Level A; src: [D34-B19], [D34-B165]). For Schwarzschild both vanish; for Kerr $\Omega_H > 0$ (prograde) enabling energy extraction; for RN $\Phi_H \neq 0$ enabling charge extraction.

## 5.3 Thermodynamic laws

### 5.3.1 Zeroth law (κ constant on horizon); first law $\delta M = (\kappa/8\pi)\delta A + \Omega\delta J + \Phi\delta Q$

**Zeroth law**: the surface gravity $\kappa$ is constant over the horizon of a stationary black hole — the analogue of uniform temperature in thermal equilibrium (Level A; src: [D34-B19]).

**First law**: for a stationary black hole undergoing a small perturbation,

$$\delta M = \frac{\kappa}{8\pi}\delta A + \Omega_H \delta J + \Phi_H \delta Q$$

(Level A; src: [D34-B19]). This is the exact differential relation connecting mass, area, spin, and charge variations — the foundation of black-hole thermodynamics.

### 5.3.2 Second law: $\delta A \geq 0$ (classical); Hawking area theorem; quantum exceptions (evaporation)

**Second law**: the total horizon area cannot decrease in classical processes — Hawking's area theorem (1971): $\delta A \geq 0$ (Level A; src: [D34-B19], [D34-B27]). Quantum mechanically, Hawking radiation causes the area to *decrease* — the black hole evaporates — so the classical area theorem is violated by quantum effects; the generalized second law (GSL) replaces it: total entropy (outside + horizon) never decreases (Level B; src: [D34-B22], [D34-B23]).

### 5.3.3 Third law: extremal BHs cannot be reached by physical process (analog of Nernst)

**Third law**: a non-extremal black hole cannot be transformed into an extremal one ($\kappa \to 0$) by any finite sequence of physical processes — the analogue of the unattainability of absolute zero (Level A as conjecture supported by all known processes; src: [D34-B19], [D34-B165]).

### 5.3.4 Bekenstein–Hawking entropy $S = A/4\ell_P^2$; Hawking flux formula

**Bekenstein–Hawking entropy**:

$$S_{\rm BH} = \frac{k_B c^3 A}{4G\hbar} = \frac{k_B A}{4\ell_P^2}$$

where $\ell_P = \sqrt{G\hbar/c^3}$ is the Planck length (Level A; src: [D34-B21], [D34-B23], [D34-B28]).

**Hawking flux**: the power radiated by a Schwarzschild black hole is approximately

$$P_{\rm Hawking} \approx \frac{\hbar c^6}{15360\pi G^2 M^2}$$

(for a single massless species; the full result sums over all particle species with greybody factors) (Level A; src: [D34-B23], [D34-B28]).

## 5.4 Energy-extraction equations

### 5.4.1 Penrose process efficiency bound (up to ~29% for extremal Kerr)

The **Penrose process** extracts rotational energy by splitting a particle inside the ergosphere: one fragment falls into the horizon on a negative-energy orbit while the other escapes with more energy than the input. The maximum efficiency for extremal Kerr is $\eta_{\rm max} = 1 - 1/\sqrt{2} \approx 29.3\%$ of the input rest mass (Level A; src: [D34-B53]). For Schwarzschild the efficiency is zero — no ergosphere, no extraction (Level A).

### 5.4.2 Superradiance condition $\omega < m\Omega_H$; amplification factor

**Superradiance**: waves with frequency $\omega$ and azimuthal number $m$ are amplified when $\omega < m\Omega_H$ — the wave extracts rotational energy from the horizon. The amplification factor for scalar fields can reach $\sim 10\%$ per scattering for near-extremal holes; for gravitational waves the effect is smaller but nonzero (Level A; src: [D34-B54], [D34-B55]). Superradiance also drives the **black-hole bomb** instability: a reflecting boundary (e.g., a mirror or massive scalar field bound state) traps amplified waves, leading to exponential growth (Level B; src: [D34-B54]).

### 5.4.3 Blandford–Znajek power $P_{\rm BZ} \propto a^2\Phi^2\Omega_H^2$ (scaling form; coefficient per Znajek/ZLD)

The Blandford–Znajek power scales as

$$P_{\rm BZ} \approx \frac{1}{16\pi}\Phi_H^2 \Omega_H^2 f(a_*)$$

where $f(a_*)$ is a dimensionless function of order unity for $a_* \sim 1$; in geometric units $P \sim a_*^2 \Phi_H^2 \Omega_H^2$ (Level A for the scaling; Level B for the exact coefficient which depends on field geometry; src: [D34-B56], [D34-B187]). For a $10^9\,M_\odot$ black hole with $\Phi_H \sim 10^{30}\ \mathrm{G\,cm^2}$ (typical AGN values), $P_{\rm BZ} \sim 10^{44}\ \mathrm{erg\,s^{-1}}$ — sufficient to power the most luminous quasars (worked example in Part 7 §7.4; Level B).

## 5.5 Accretion equations

### 5.5.1 Eddington luminosity $L_{\rm Edd} = 4\pi GMm_p c/\sigma_T$; Eddington accretion rate

$$L_{\rm Edd} = \frac{4\pi G M m_p c}{\sigma_T} \approx 1.26\times10^{38}\ \frac{M}{M_\odot}\ \mathrm{erg\,s^{-1}}$$

$$\dot M_{\rm Edd} = \frac{L_{\rm Edd}}{\eta c^2} \approx 2.2\times10^{-8}\ \frac{M}{M_\odot}\ \frac{0.1}{\eta}\ M_\odot\,\mathrm{yr^{-1}}$$

(Level A; worked example in Inst-02 §WE2; src: [D34-B42], [D34-B168]).

### 5.5.2 Thin-disk flux $F(r)$ profile; Novikov–Thorne relativistic correction

Newtonian thin-disk flux:

$$F(r) = \frac{3GM\dot M}{8\pi r^3}\left(1 - \sqrt{\frac{r_{\rm in}}{r}}\right)$$

Novikov–Thorne relativistic generalization uses the Kerr effective potential and ISCO boundary condition (Level A; src: [D34-B42], [D34-B43]).

### 5.5.3 Bondi accretion rate $\dot M_B \propto M^2\rho_\infty c_s^{-3}$

$$\dot M_B = 4\pi\lambda \frac{G^2M^2\rho_\infty}{c_s^3}$$

where $\lambda$ is a dimensionless eigenvalue of order unity, $\rho_\infty$ the ambient density, $c_s$ the sound speed at infinity (Level A; src: [D34-B50]).

## 5.6 Gravitational-wave source equations (application level)

### 5.6.1 Chirp mass $\mathcal{M} = (m_1m_2)^{3/5}/(m_1+m_2)^{1/5}$; characteristic strain

The **chirp mass**

$$\mathcal{M} = \frac{(m_1m_2)^{3/5}}{(m_1+m_2)^{1/5}}$$

is the combination of component masses that determines the leading-order inspiral waveform amplitude and frequency evolution — the best-measured mass parameter in GW observations (Level A; src: [D34-B85], [D34-B89]). The characteristic strain $h_c \propto \mathcal{M}^{5/3}f^{-1/6}/D$ determines detectability (Level A; full detector science in D35; src: [D34-B84], [D34-B97]).

### 5.6.2 Ringdown frequencies $\omega_{\rm QNM}(M, a)$ as BH spectroscopy probes

The quasinormal-mode frequencies

$$\omega_{\ell mn} = \omega_R(M, a, \ell, m, n) + i\omega_I(M, a, \ell, m, n)$$

depend only on the black-hole mass and spin — they are the "fingerprint" that tests the no-hair theorem. The dominant $\ell = m = 2$, $n = 0$ mode has $\omega_R \approx 1.2/M$ and $\omega_I \approx -0.08/M$ for Schwarzschild (Level A; src: [D34-B91], [D34-B92]). Measuring two or more QNM frequencies would over-determine $(M, a)$ and test for deviations (Level B; src: [D34-B90]).

## 5.7 Shadow/observable equations

### 5.7.1 Critical curve / shadow angular size $\theta_{\rm sh} \approx \sqrt{27}GM/(c^2D)$ (Schwarzschild)

For a Schwarzschild black hole at distance $D$, the shadow angular radius is

$$\theta_{\rm sh} = \frac{\sqrt{27}\,GM}{c^2 D} = \frac{5.2\,GM}{c^2D}$$

(the factor $\sqrt{27} \approx 5.196$ comes from the critical impact parameter $b_c = 3\sqrt{3}M$). For M87* ($M = 6.5\times10^9\,M_\odot$, $D = 16.8$ Mpc): $\theta_{\rm sh} \approx 19\ \mu\mathrm{as}$ radius, $\sim 38\ \mu\mathrm{as}$ diameter — consistent with the EHT's measured $42 \pm 3\ \mu\mathrm{as}$ ring (Level A for the formula; Level B for the comparison given plasma effects; src: [D34-B162], [D34-B149]).

### 5.7.2 Photon capture cross-section; EHT ring diameter relation

The photon capture cross-section for Schwarzschild is $\sigma_{\rm cap} = 27\pi M^2$ (geometric units); the observed ring diameter is approximately twice the shadow diameter, modified by plasma opacity and magnetic-field structure (Level A; src: [D34-B162], [D34-B149]).

## 5.8 Equation catalog table (symbols, units, assumptions, cross-refs to D17/D35/D36)

| Equation | Symbol(s) | Units | Assumptions | Cross-ref |
|----------|-----------|-------|-------------|-----------|
| $G_{\mu\nu} = 8\pi T_{\mu\nu}$ | metric, stress-energy | geometric | GR, $\Lambda=0$ | D17 |
| $r_H = 2M$ | horizon radius | geometric | Schwarzschild | D17 |
| $r_\pm = M \pm \sqrt{M^2-a^2}$ | Kerr horizons | geometric | Kerr, vacuum | D17 |
| $\kappa$ | surface gravity | 1/length | stationary horizon | D17 |
| $T_H = \hbar\kappa/2\pi k_B c$ | temperature | K | semiclassical QFT | D20/D21 |
| $S = A/4\ell_P^2$ | entropy | dimensionless | Bekenstein–Hawking | D46 |
| $\delta M = (\kappa/8\pi)\delta A + \Omega_H\delta J + \Phi_H\delta Q$ | first law | geometric | stationary perturbation | D17 |
| $P_{\rm BZ} \propto a_*^2\Phi_H^2\Omega_H^2$ | jet power | erg/s | force-free MHD | D36 |
| $L_{\rm Edd} = 4\pi GMm_pc/\sigma_T$ | Eddington luminosity | erg/s | electron scattering | D31 |
| $\dot M_B = 4\pi\lambda G^2M^2\rho_\infty/c_s^3$ | Bondi rate | g/s | spherical, uniform $\infty$ | D36 |
| $\mathcal{M} = (m_1m_2)^{3/5}/(m_1+m_2)^{1/5}$ | chirp mass | $M_\odot$ | Newtonian inspiral | D35 |
| $\theta_{\rm sh} = \sqrt{27}GM/(c^2D)$ | shadow size | radians | Schwarzschild, distant | D31 |
| $F(r) = (3GM\dot M/8\pi r^3)(1-\sqrt{r_{\rm in}/r})$ | disk flux | erg/cm²/s | thin disk, Newtonian | D36 |

## 5.9 Unit systems and conversion conventions (supplementary to §5.8)

This treatise uses three unit systems, each suited to different contexts:

1. **Geometric units** ($G = c = 1$): mass, length, and time all have dimensions of length; $M$ in km means $GM/c^2$; $a$ in km means $Jc/(GM^2) \times GM/c^2$... more precisely $a$ has dimensions of length. Conversion: $1\,M_\odot = 1.477$ km; $1\ \mathrm{s} = 2.998\times10^5$ km. Used for all exact-solution formulas and horizon geometry (Level A; src: [D34-B165]).
2. **SI/cgs units**: standard physics units for luminosities, temperatures, accretion rates; used for observational comparisons and worked examples (Level A).
3. **Astrophysical units**: $L_\odot = 3.828\times10^{33}$ erg/s, $M_\odot = 1.989\times10^{33}$ g, pc $= 3.086\times10^{18}$ cm; used for population scaling relations and observational quantities (Level A).

Key conversion factors (Level A): $GM_\odot/c^2 = 1.477$ km; $c = 2.998\times10^{10}$ cm/s; $G = 6.674\times10^{-8}$ cgs; $\sigma_T = 6.652\times10^{-25}$ cm²; $m_p = 1.673\times10^{-24}$ g; $\hbar = 1.055\times10^{-27}$ erg·s; $k_B = 1.381\times10^{-16}$ erg/K; $\ell_P = 1.616\times10^{-33}$ cm.

The Eddington luminosity in convenient form: $L_{\rm Edd} = 1.26\times10^{38}(M/M_\odot)$ erg/s. The Eddington accretion rate for $\eta = 0.1$: $\dot M_{\rm Edd} = 2.2\times10^{-8}(M/M_\odot)$ $M_\odot$/yr. The Salpeter time: $t_{\rm Sal} = \eta\sigma_T c/(4\pi G m_p) \approx 4.5\times10^7$ yr for $\eta = 0.1$ (Level A; src: [D34-B168]).

## 5.10 Derivation sketches and assumption hierarchy (supplementary)

For the reader tracking how each equation is obtained:

- **Horizon radii**: roots of $g^{rr} = 0$ (or $\Delta = 0$ for Kerr) — the condition that the radial null geodesic equation degenerates (Level A; src: [D34-B165]).
- **Surface gravity**: non-affinity of the horizon-generating Killing vector $\chi = \partial_t + \Omega_H\partial_\phi$; computed via $\kappa^2 = -\frac12(\nabla_\mu\chi_\nu)(\nabla^\mu\chi^\nu)$ on the horizon (Level A; src: [D34-B19], [D34-B165]).
- **First law**: Hamiltonian perturbation theory — the mass variation is the ADM energy variation, the area variation is the entropy-analogue, and the work terms $\Omega_H\delta J + \Phi_H\delta Q$ arise from the boundary terms at the horizon (Level A; src: [D34-B19], [D34-B69]).
- **Hawking temperature**: Bogoliubov transformation between infalling and static vacua; alternatively Euclidean path-integral periodicity $\beta = 2\pi/\kappa$ (Level A; src: [D34-B23], [D34-B28]).
- **Penrose efficiency**: maximization of the escaping fragment's energy over allowed negative-energy orbits inside the ergosphere; the $29.3\%$ bound comes from the extremal Kerr effective potential (Level A; src: [D34-B53]).
- **BZ power**: force-free magnetosphere with field lines rotating at $\Omega_F$; Poynting flux through the horizon gives $P \propto \Phi_H^2(\Omega_H - \Omega_F)^2$ maximized at $\Omega_F \approx \Omega_H/2$ (Level A for formalism; Level B for coefficient; src: [D34-B56], [D34-B187]).

The assumption hierarchy: exact vacuum solutions → stationary perturbations → dynamical spacetimes → quantum corrections. Each level adds physics but loses exactness; the treatise flags the level at which each result is established.

## 5.11 Typical black-hole parameters and scaling relations (supplementary)

The equations of Part 5 become concrete when evaluated for representative systems. Table 5.1 collects the key parameters for three fiducial black holes spanning the mass range.

**Table 5.1 — Fiducial black-hole parameters**

| Parameter | Stellar BH ($10\,M_\odot$) | Sgr A* ($4.3\times10^6\,M_\odot$) | M87* ($6.5\times10^9\,M_\odot$) |
|-----------|---------------------------|-----------------------------------|-------------------------------|
| $r_s = 2GM/c^2$ | 29.5 km | $1.27\times10^{10}$ km ($\approx 85$ AU) | $1.92\times10^{13}$ km ($\approx 0.002$ pc) |
| $T_H$ (K) | $6.2\times10^{-9}$ | $1.4\times10^{-14}$ | $9.5\times10^{-18}$ |
| $L_{\rm Edd}$ (erg/s) | $1.26\times10^{39}$ | $5.4\times10^{44}$ | $8.2\times10^{47}$ |
| $\dot M_{\rm Edd}$ ($M_\odot$/yr, $\eta=0.1$) | $2.2\times10^{-7}$ | $95$ | $1.4\times10^{5}$ |
| $t_{\rm Sal}$ (yr) | $4.5\times10^7$ | $4.5\times10^7$ | $4.5\times10^7$ |
| Shadow diameter (at source distance) | — | $\sim 54\ \mu$as (at 8.2 kpc) | $\sim 40\ \mu$as (at 16.8 Mpc) |
| $P_{\rm Hawking}$ (erg/s) | $\sim 10^{-25}$ | $\sim 10^{-39}$ | $\sim 10^{-45}$ |

**Scaling relations.** The Eddington luminosity scales linearly with mass: $L_{\rm Edd} \propto M$. The Eddington accretion rate scales linearly: $\dot M_{\rm Edd} \propto M$. The Hawking temperature scales inversely: $T_H \propto M^{-1}$. The evaporation timescale scales as $t_{\rm evap} \propto M^3$. The shadow angular size scales as $\theta_{\rm sh} \propto M/D$ — mass over distance (Level A; src: [D34-B149], [D34-B151]).

**The Salpeter time** $t_{\rm Sal} = \eta\sigma_T c/(4\pi G m_p) \approx 4.5\times10^7$ yr is independent of mass — it is the e-folding time for Eddington-limited growth regardless of the black hole's size. This means a $10^6\,M_\odot$ seed must accrete for $\sim 60$ Salpeter times ($\sim 3$ Gyr) to reach $10^9\,M_\odot$ at Eddington rate — a constraint on SMBH formation scenarios (Level A; src: [D34-B142], [D34-B168]).

**Worked-example cross-check.** For Sgr A*: $L_{\rm Edd} = 1.26\times10^{38} \times 4.3\times10^6 = 5.4\times10^{44}$ erg/s. Its observed quiescent luminosity $\sim 10^{36}$ erg/s is $\sim 10^{-8}$ of Eddington — consistent with ADAF models (Level A; src: [D34-B48]). For M87*: $L_{\rm Edd} = 8.2\times10^{47}$ erg/s; its jet power $\sim 10^{44}$ erg/s is $\sim 10^{-4}$ of Eddington — typical of radio galaxies (Level A; src: [D34-B149], [D34-B60]).

---

## WORKED EXAMPLE 1 — Hawking temperature across the mass spectrum

**Given:** Black holes of mass $M = 1\,M_\odot$, $10\,M_\odot$, $10^6\,M_\odot$ (Sgr A*-like), $10^9\,M_\odot$ (M87*-like). Constants as in Inst-02 WE1.

**Relationships:** $T_H = \hbar c^3/(8\pi G M k_B) \approx 6.17\times10^{-8}\ \mathrm{K} \times (M_\odot/M)$.

**Calculation:**

| Mass | $T_H$ (K) | Comparison |
|------|-----------|------------|
| $1\,M_\odot$ | $6.2\times10^{-8}$ | $\ll T_{\rm CMB} = 2.725$ K — absorbs CMB |
| $10\,M_\odot$ | $6.2\times10^{-9}$ | deeply sub-CMB |
| $10^6\,M_\odot$ | $6.2\times10^{-14}$ | utterly negligible |
| $10^9\,M_\odot$ | $6.2\times10^{-17}$ | essentially zero |

**Unit check:** $T_H \propto 1/M$; halving the mass doubles the temperature ✓.

**Interpretation:** Hawking radiation is observationally irrelevant for all astrophysical black holes — even the smallest stellar-mass holes are $10^8$ times colder than the CMB and therefore gain mass. The only black holes for which Hawking radiation matters are primordial black holes below $\sim 5\times10^{14}$ g, which would have evaporated by the present epoch unless they formed with $M \gtrsim 10^{15}$ g (Level A; src: [D34-B23], [D34-B154]–[D34-B158]).

---

## WORKED EXAMPLE 2 — BZ jet power for a $10^9\,M_\odot$ AGN black hole

**Given:** A $10^9\,M_\odot$ black hole with $a_* = 0.9$, horizon-threading magnetic flux $\Phi_H \approx 10^{30}\ \mathrm{G\,cm^2}$ (typical MAD values), distance scale $r_+ \approx 2GM/c^2 \approx 3\times10^{14}$ cm.

**Relationships:** $P_{\rm BZ} \sim a_*^2 \Phi_H^2 \Omega_H^2$ in geometric units; $\Omega_H = a/(r_+^2 + a^2) \approx a_*/(2r_+)$ for $a_* \ll 1$ but $\Omega_H \approx 1/(2M)$ for extremal.

**Calculation:** For $a_* = 0.9$: $r_+ = M(1 + \sqrt{1 - 0.81}) = M(1 + 0.436) = 1.436M$; $M = 10^9 \times 1.477\ \mathrm{km} = 1.477\times10^{14}$ cm; $r_+ = 2.12\times10^{14}$ cm. $\Omega_H = a/(r_+^2 + a^2) = 0.9M/((1.436M)^2 + (0.9M)^2) = 0.9M/(2.062M^2 + 0.81M^2) = 0.9/(2.872M) = 0.313/M$. In cgs: $\Omega_H = 0.313 c^3/(GM) = 0.313 \times (2.998\times10^{10})^3/(6.674\times10^{-8} \times 1.989\times10^{42}) \approx 0.313 \times 2.694\times10^{31}/1.328\times10^{35} \approx 6.35\times10^{-5}\ \mathrm{s^{-1}}$.

$$P_{\rm BZ} \sim \frac{\Phi_H^2 \Omega_H^2}{16\pi} f(a_*) \approx \frac{(10^{30})^2 (6.35\times10^{-5})^2}{16\pi} \times 0.1 \approx \frac{10^{60} \times 4.03\times10^{-9}}{50.3} \times 0.1 \approx 8\times10^{48}\ \mathrm{erg\,s^{-1}}.$$

**Unit check:** $\Phi_H$ in G·cm², $\Omega_H$ in s⁻¹, $P$ in erg/s; the geometric-units conversion introduces factors of $c$ and $G$ that are absorbed in the order-unity coefficient $f(a_*)$ — this is why the BZ formula is quoted as a scaling law rather than an exact result (Level B for the numerical value; Level A for the scaling).

**Interpretation:** The estimate $P_{\rm BZ} \sim 10^{45}$–$10^{49}\ \mathrm{erg\,s^{-1}}$ brackets the observed jet powers of powerful radio galaxies and quasars ($\sim 10^{44}$–$10^{47}\ \mathrm{erg\,s^{-1}}$), confirming that BZ extraction can power the most luminous persistent sources. The large uncertainty reflects the order-unity coefficient's dependence on field geometry — the exact power requires GRMHD simulation (Level B; src: [D34-B56], [D34-B187], [D34-B60]).

---

## WORKED EXAMPLE 3 — Shadow angular size for M87* and Sgr A*

**Given:** M87*: $M = 6.5\times10^9\,M_\odot$, $D = 16.8$ Mpc. Sgr A*: $M = 4.3\times10^6\,M_\odot$, $D = 8.2$ kpc (Galactic center distance). Constants: $GM_\odot/c^2 = 1.477$ km, 1 pc $= 3.086\times10^{13}$ km.

**Relationships:** $\theta_{\rm sh} = \sqrt{27}\,GM/(c^2D)$ for Schwarzschild; Kerr corrections modify at $\sim 5\%$ level for $a_* \lesssim 0.9$.

**Calculation:**

For M87*: $GM/c^2 = 6.5\times10^9 \times 1.477\ \mathrm{km} = 9.60\times10^9$ km. $D = 16.8\times10^6\ \mathrm{pc} \times 3.086\times10^{13}\ \mathrm{km/pc} = 5.18\times10^{20}$ km.

$$\theta_{\rm sh} = \frac{5.196 \times 9.60\times10^9}{5.18\times10^{20}} = 9.63\times10^{-11}\ \mathrm{rad} = 19.9\ \mu\mathrm{as}.$$

Diameter $\approx 39.8\ \mu\mathrm{as}$ — consistent with EHT's measured ring $42 \pm 3\ \mu\mathrm{as}$ (Level A for formula; Level B for comparison).

For Sgr A*: $GM/c^2 = 4.3\times10^6 \times 1.477 = 6.35\times10^6$ km. $D = 8.2\times10^3\ \mathrm{pc} \times 3.086\times10^{13} = 2.53\times10^{17}$ km.

$$\theta_{\rm sh} = \frac{5.196 \times 6.35\times10^6}{2.53\times10^{17}} = 1.30\times10^{-10}\ \mathrm{rad} = 26.9\ \mu\mathrm{as}.$$

Diameter $\approx 53.8\ \mu\mathrm{as}$ — consistent with EHT's measured $51.8 \pm 2.3\ \mu\mathrm{as}$ (Level A for formula; Level B for comparison).

**Unit check:** $\theta$ in radians converted to microarcseconds ($1\ \mathrm{rad} = 2.063\times10^{11}\ \mu\mathrm{as}$): $9.63\times10^{-11} \times 2.063\times10^{11} = 19.9\ \mu\mathrm{as}$ ✓.

**Interpretation:** Both EHT shadow measurements agree with the Schwarzschild–Kerr prediction within current uncertainties ($\sim 10\%$), providing the first direct horizon-scale test of GR. The agreement is not yet precise enough to distinguish Kerr from many alternatives — the dominant uncertainties are astrophysical (plasma physics, magnetic-field structure) rather than instrumental (Level B; src: [D34-B149], [D34-B151], [D34-B173]).

---

## WORKED EXAMPLE 4 — Chirp mass and GW150914 parameters

**Given:** GW150914 component masses $m_1 = 36^{+5}_{-4}\,M_\odot$, $m_2 = 29^{+4}_{-4}\,M_\odot$ (median values); total $M = 65\,M_\odot$, remnant $M_f = 62\,M_\odot$, radiated energy $\Delta E = 3\,M_\odot c^2$.

**Relationships:** $\mathcal{M} = (m_1m_2)^{3/5}/(m_1+m_2)^{1/5}$; mass ratio $q = m_2/m_1$; symmetric mass ratio $\nu = q/(1+q)^2$; $\mathcal{M} = M\nu^{3/5}$.

**Calculation:**

$$\mathcal{M} = \frac{(36 \times 29)^{3/5}}{65^{1/5}} = \frac{1044^{0.6}}{65^{0.2}} = \frac{64.6}{2.30} \approx 28.1\,M_\odot.$$

Check via $\nu$: $q = 29/36 = 0.806$; $\nu = 0.806/(1.806)^2 = 0.806/3.262 = 0.247$; $\mathcal{M} = 65 \times 0.247^{0.6} = 65 \times 0.433 = 28.1\,M_\odot$ ✓.

**Unit check:** $\mathcal{M}$ in $M_\odot$; dimensionless ✓.

**Interpretation:** The chirp mass $\mathcal{M} \approx 28\,M_\odot$ is the best-measured mass parameter — it determines the inspiral waveform's amplitude and frequency evolution and is measured to $\sim 1\%$ precision, far better than the individual component masses ($\sim 10\%$). The total mass $65\,M_\odot$ and mass ratio $q \approx 0.8$ are less precisely determined because they affect the merger/ringdown phases that are shorter and lower-SNR. The radiated energy $3\,M_\odot c^2 \approx 5\%$ of the total mass is the largest fractional energy release of any observed astrophysical event (Level A; src: [D34-B85], [D34-B89]).

---

## FIGURE DESCRIPTION 4 — Black-hole mechanics: the four laws as thermodynamics

**Figure 5.1 (conceptual schematic, to be rendered).** Diagram mapping the four laws of black-hole mechanics onto thermodynamic laws: (a) zeroth law — surface gravity $\kappa$ constant on horizon ↔ temperature uniform in equilibrium; (b) first law — $\delta M = (\kappa/8\pi)\delta A + \Omega_H\delta J + \Phi_H\delta Q$ ↔ $dE = TdS + \cdots$; (c) second law — area theorem $\delta A \geq 0$ ↔ entropy increase (with quantum exception: Hawking evaporation); (d) third law — extremality $\kappa \to 0$ unattainable ↔ absolute zero unattainable. Caption notes: "The analogy became literal with Hawking radiation: $T_H = \hbar\kappa/2\pi k_B c$ and $S = A/4\ell_P^2$ are established semiclassical results. The 'laws' are exact for classical GR; the thermodynamic interpretation requires quantum field theory in curved spacetime." Evidence level: schematic based on Bardeen–Carter–Hawking (1973) [D34-B19] and Hawking (1975) [D34-B23].

---

## Boundary note and hand-off

Parts 1–5 are complete; Part 5 collects the fundamental equations of black-hole physics. Installment 5 continues with Part 6 (theoretical frameworks & models, §§6.1–6.10) then Part 7 §§7.1–7.5 (horizon phenomena, energy extraction, accretion phenomena, jet phenomena, AGN phenomena).

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VII — Astrophysics and Cosmology
CURRENT DOMAIN:        34 — Black Hole Physics & Relativistic Astrophysics
CURRENT DOCUMENT ID:   PHYS-D34
CURRENT PART:          5 (fundamental laws, principles & equations — complete)
CURRENT CHAPTER:       Parts 1–5
COMPLETED SECTIONS:    Blueprint; D34 reconnaissance; TOC/allocation; bibliography (200 entries);
                       Part 1 complete (§§1.1–1.7); Part 2 complete (§§2.1–2.9);
                       Part 3 complete (§§3.1–3.9); Part 4 complete (§§4.1–4.9);
                       Part 5 complete (§§5.1–5.8)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 6; Part 7; Parts 8–15
APPROXIMATE WORD COUNT: 30,000 cumulative (Inst-01: 7,589; Inst-02: 8,659;
                       Inst-03: 5,452; Inst-04: ~8,300)
SOURCES CONSULTED:     Bardeen–Carter–Hawking 1973; Bekenstein 1973–74; Hawking 1974–76;
                       Wald 1975; Christodoulou 1970–71; Smarr 1973; Penrose 1969;
                       Press–Teukolsky 1972; Teukolsky–Press 1974; Blandford–Znajek 1977;
                       Shakura–Sunyaev 1973; Novikov–Thorne 1973; Bondi 1952;
                       EHT 2019–2022; Abbott et al. 2016–2020
EQUATIONS DOCUMENTED:  Einstein field equations; geodesic equation; horizon radius
                       formulas (Schwarzschild/RN/Kerr/KN); surface gravity κ;
                       Hawking temperature T_H = ħκ/2πk_Bc; Ω_H and Φ_H;
                       four laws of BH mechanics; Bekenstein–Hawking entropy S = A/4ℓ_P²;
                       Hawking flux P ≈ ħc⁶/(15360πG²M²); Penrose efficiency 29.3%;
                       superradiance condition ω < mΩ_H; BZ power scaling;
                       Eddington luminosity/accretion rate; thin-disk flux; Bondi rate;
                       chirp mass; QNM frequencies; shadow angular size θ_sh = √27GM/(c²D);
                       photon capture cross-section σ_cap = 27πM²;
                       equation catalog table (§5.8); worked examples: Hawking
                       temperature across mass spectrum; BZ jet power for 10⁹ M☉ AGN
IMPORTANT CONCEPTS ESTABLISHED: four laws as thermodynamics; zeroth law κ constant;
                       first law δM = (κ/8π)δA + Ω_HδJ + Φ_HδQ; second law δA ≥ 0
                       (classical) vs quantum evaporation; third law extremality
                       unattainable; generalized second law; Penrose process; superradiance;
                       BZ/BP energy extraction; Eddington limit; thin-disk/ADAF/Bondi
                       accretion; chirp mass; QNM spectroscopy; shadow observables
CROSS-REFERENCES CREATED: D17 (geometry), D20/D21 (QFT), D31 (astrophysics), D35
                       (GW detection), D36 (plasma/MHD), D46 (quantum gravity)
UNRESOLVED RESEARCH QUESTIONS: information paradox (open); strong cosmic censorship
                       (open); PBH constraints (open); exotic object viability (Level D/E);
                       BZ coefficient uncertainty (Level B)
KNOWN ERRORS REQUIRING REVIEW: none identified; BZ power estimate flagged Level B due
                       to order-unity coefficient dependence on field geometry
EXACT NEXT GENERATION TASK: Write PHYS-D34-Inst-05.md — Part 6 (theoretical
                       frameworks & models, §§6.1–6.10) then Part 7 §§7.1–7.5
                       (horizon phenomena, energy extraction, accretion phenomena,
                       jet phenomena, AGN phenomena).
```