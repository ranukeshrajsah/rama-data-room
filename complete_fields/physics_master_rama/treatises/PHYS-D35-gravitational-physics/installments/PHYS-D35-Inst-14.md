---
title: "PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D35-gravitational-physics/installments/PHYS-D35-Inst-14.md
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
ACTUAL WORD COUNT:      2,323 (this installment per `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installment 14 of 40 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–5 complete through §5.8 (Inst-01–13);
                        detector response, matched filtering, Bayesian
                        inference, standard sirens
PRIMARY SUBJECTS:       Detector response functions and SNR integral;
                        event-parameter equations (chirp mass from f-dot,
                        D_L from amplitude); sky-localization degeneracies;
                        equation catalog table; Part 5 close-out
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D16, PHYS-D17, PHYS-D31,
                        PHYS-D32, PHYS-D37, PHYS-D42, PHYS-D44, PHYS-D48
MATHEMATICAL REQUIREMENTS: Fourier analysis; signal detection theory;
                        parameter estimation; algebraic inversion of
                        waveform relations
EXPERIMENTAL REQUIREMENTS: LIGO/Virgo/KAGRA event parameters and
                        detection statistics quoted as calibration anchors
PRIMARY SOURCES:        Poisson & Will (B59); Maggiore Vol. 1 (B56); Will
                        (B60); Cutler & Flanagan (B80); Finn (B81);
                        Sathyaprakash & Schutz (B82)
SECONDARY SOURCES:      GWOSC (B97); GraceDB (B98); CODATA (B99)
KNOWN LIMITATIONS:      Installments 15–40 pending; Parts 6–15 incomplete;
                        equation catalog is representative, not exhaustive;
                        full equation index deferred to Part 13 §13.2
NEXT INSTALLMENT:       PHYS-D35-Inst-15.md (Part 6 §6.1–6.4 per TOC:
                        Newtonian framework; linearized GR; PN framework;
                        EOB — per continuity record)
```

**Contents of this installment:** §5.9 detector response (§5.9.1 response functions and geometries; §5.9.2 SNR integral and detection thresholds) · §5.10 event parameters (§5.10.1 chirp mass from f-dot, D_L from amplitude, sky localization) · §5.11 equation catalog (§5.11.1 governing equations table with symbols/units/validity/limits) · Part 5 close-out synthesis.

**Installment:** 14 · **Parts covered:** Part 5 §5.9–5.13 — **Part 5 complete** · **Evidence classification:** as Installments 1–13 — **A** measured/observed; **B** strongly supported theory; **C** accepted inference/indirect or textbook-level; **D** model-dependent or partial-evidence; **E** speculative.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS (concluded)

This installment completes Part 5. The equations of §5.1–5.8 established the theoretical framework; §5.9–5.10 translate waveform theory into observable quantities (detector response, SNR, event parameters); §5.11 collects the governing equations into a catalog table; and the close-out synthesis situates Part 5 within the treatise's approximation hierarchy.

## 5.9 Detector response and signal-to-noise

### 5.9.1 Response functions and detector geometries

The measured strain at a ground-based interferometer is the TT-gauge waveform projected through the detector's antenna pattern:

$$h(t) = F_+(\hat n, \psi)\,h_+(t) + F_\times(\hat n, \psi)\,h_\times(t),$$

where $F_+, F_\times$ depend on the source sky direction $\hat n$ and polarization angle $\psi$, but not on distance or intrinsic amplitude [Level B; B56, B91]. For the LIGO Hanford and Livingston detectors (4-km arms [B91]), Virgo (3-km arms [B92]), and KAGRA (3-km arms, cryogenic [B93]), the geometries differ in arm orientation and latitude, giving different antenna patterns — the basis of sky localization via time-of-arrival and amplitude ratios across the network [Level B; B56, B82]. Space detectors (LISA, Taiji, TianQin) have fundamentally different response: the arms are comparable to the GW wavelength, so the response is frequency-dependent and computed via time-delay interferometry rather than the simple $F_+, F_\times$ patterns [Level B; B87, B94].

### 5.9.2 SNR integral and detection thresholds

The optimal signal-to-noise ratio for a known waveform in Gaussian noise is

$$\rho^2 = 4\int_0^\infty \frac{|\tilde h(f)|^2}{S_n(f)}df = \langle h, h\rangle,$$

with $S_n(f)$ the one-sided noise PSD and the inner product the noise-weighted correlation of §4.10.3 [Level B; B56, B80]. In practice the signal parameters are unknown, so the detection statistic is the *maximized* SNR over a template bank: $\rho = \max_\theta \langle d, h(\theta)\rangle/\sqrt{\langle h(\theta), h(\theta)\rangle}$, and detection is declared above a threshold $\rho_{\rm thr} \sim 8$–$12$ set by the false-alarm rate [Level B; B81, B82]. The observed events have $\rho$ ranging from ~8 (threshold) to ~30+ (GW170817 was exceptionally loud in the BNS band) [Level A; B43, B47–B49].

## 5.10 Event parameters

### 5.10.1 From waveform to source parameters

The measured waveform encodes the source parameters through specific functional dependencies [Level B; B56, B82]:

- **Chirp mass:** $\mathcal{M}$ is measured from the frequency evolution $\dot f \propto \mathcal{M}^{5/3}f^{11/3}$ — the phase is the most precisely measured quantity, so $\mathcal{M}$ is the best-constrained mass parameter.
- **Mass ratio and total mass:** the symmetric mass ratio $\nu$ and total mass $M$ enter at higher PN order in the phase; they are less well constrained than $\mathcal{M}$ and correlate with spins (§4.11.2).
- **Luminosity distance:** $D_L$ is measured from the strain amplitude $h \propto \mathcal{M}^{5/3}f^{2/3}/D_L\times(\text{inclination})$ — but the inclination degeneracy (§4.11.2) means $D_L$ is uncertain unless the inclination is independently constrained (e.g., by an EM counterpart or higher harmonics).
- **Sky position:** from the arrival-time delays and amplitude ratios across the detector network; typical localizations are tens to hundreds of square degrees for ground-based events, improving to arcminutes for space-based LISA sources [Level B; B82].
- **Spins:** from spin–orbit and spin–spin couplings in the phase; aligned spins are better constrained than precessing spins [Level B].

The inversion is performed by Bayesian inference (§4.11.1) — the posterior $p(\theta|d)$ gives the parameter values and uncertainties; the Fisher matrix (§4.11.2) gives the leading-order error estimates [Level B].

### 5.10.2 Sky-localization degeneracies

The antenna patterns $F_+, F_\times$ depend on sky position $(\theta, \phi)$ and polarization angle $\psi$, creating a degeneracy: different sky positions can produce similar detector responses, especially for a single detector. A network of detectors with different orientations and locations breaks this degeneracy through time-of-arrival triangulation and amplitude ratios [Level B; B56, B82]. The localization accuracy scales with network SNR and baseline; for two LIGO detectors the typical 90% credible area is ~100–1000 deg², improving to ~10–100 deg² with Virgo, and to sub-square-degree for exceptional events or with KAGRA/LIGO-India [Level A for typical values; B for the scaling]. This localization is what enables electromagnetic follow-up for bright sirens (§4.12.2) [Level B].

## 5.11 Equation catalog

### 5.11.1 Governing equations table

The following table collects the principal equations of gravitational physics with their symbols, units, domain of validity, and limits. This is a representative catalog — the full equation index is deferred to Part 13 §13.2.

| # | Equation | Symbols / Units | Domain of Validity | Limits / References |
|---|----------|-----------------|-------------------|---------------------|
| 1 | $\mathbf{F} = -Gm_1m_2\hat{\mathbf{r}}/r^2$ | $G$ [m³kg⁻¹s⁻²], $m$ [kg], $r$ [m] | Classical, weak-field, slow-motion | Point masses; extended bodies → Poisson; quantum/GR → §5.4 |
| 2 | $\nabla^2\Phi = 4\pi G\rho$ | $\Phi$ [m²s⁻²], $\rho$ [kg m⁻³] | Newtonian gravity | Linear superposition; no shielding; GR corrections at $O(v^2/c^2)$ |
| 3 | $\Phi = -G\int\rho/|\mathbf{x}-\mathbf{x}'|d^3x'$ | Green's function solution | Newtonian, arbitrary $\rho$ | Boundary conditions at infinity; multipole expansion for $r \gg$ source |
| 4 | Shell theorems I–III | Spherical symmetry | Newtonian | Theorem III → Birkhoff analog; no shielding for non-spherical |
| 5 | $T_{ij} = \partial_i\partial_j\Phi$ | Tidal tensor [s⁻²] | Newtonian | Eigenvalues $+2GM/d^3, -GM/d^3$; GR → geodesic deviation |
| 6 | $\ddot\xi^i = T^i{}_j\xi^j$ | Jacobi equation | Newtonian limit | GR version: $D^2\xi^\mu/d\tau^2 = -R^\mu{}_{\nu\rho\sigma}u^\nu u^\rho\xi^\sigma$ |
| 7 | $\mathcal{E} = v^2/2 - GM/r$, $\mathbf{h} = \mathbf{r}\times\mathbf{v}$, $\mathbf{A} = \mathbf{v}\times\mathbf{h} - GM\hat{\mathbf{r}}$ | Orbital constants | Newtonian central potential | $\mathbf{A}$ not conserved in GR → perihelion advance |
| 8 | $G_{\mu\nu} = 8\pi GT_{\mu\nu}/c^4$ | EFE; $G_{\mu\nu}$ [m⁻²], $T_{\mu\nu}$ [J m⁻³] | Full GR | Newtonian limit → Poisson; $\Lambda$ term optional |
| 9 | $d^2x^\mu/d\tau^2 + \Gamma^\mu{}_{\nu\rho}\dot x^\nu\dot x^\rho = 0$ | Geodesic equation | Full GR | Newtonian limit → $\ddot{\mathbf{x}} = -\nabla\Phi$ |
| 10 | $\Delta\varpi = 6\pi GM/[c^2a(1-e^2)]$ | Periastron advance [rad/orbit] | 1PN conservative | Leading order; 2PN/3PN corrections at $O(\varepsilon)$ |
| 11 | $L_{GW} = (G/5c^5)\langle\dddot Q_{ij}\dddot Q^{ij}\rangle$ | Quadrupole luminosity [W] | Leading-order quadrupole | PN corrections at relative $(v/c)^2$; tail at 1.5PN |
| 12 | $\langle da/dt\rangle, \langle de/dt\rangle$ Peters formulas | Orbital decay [m/s, /s] | Quadrupole, orbit-averaged | Eccentricity factors; PN corrections higher order |
| 13 | $\dot f = (96/5)\pi^{8/3}(G\mathcal{M}/c^3)^{5/3}f^{11/3}$ | Chirp equation [s⁻²] | Leading-order inspiral | PN corrections essential for accurate phasing |
| 14 | $t_c = (5/256)(G\mathcal{M}/c^3)^{-5/3}(\pi f)^{-8/3}$ | Time to coalescence [s] | Circular, quadrupole | Merger/ringdown not described |
| 15 | $F = c^3\langle\dot h^{TT}_{ij}\dot h_{TT}^{ij}\rangle/16\pi G$ | Isaacson flux [W m⁻²] | TT gauge, wave zone | Quadratic in $h$; gauge-dependent pieces excluded |
| 16 | $\Psi(f) = 2\pi ft_c - \phi_c - \pi/4 + (3/128\nu)(\pi GMf/c^3)^{-5/3}[1 + \text{PN}]$ | TaylorF2 phase [rad] | 3.5PN nonspinning inspiral | Merger/ringdown require EOB/NR; spins partial |
| 17 | $h = F_+h_+ + F_\times h_\times$ | Detector response [dimensionless] | Long-wavelength, ground-based | Space detectors: frequency-dependent TDI response |
| 18 | $\rho^2 = 4\int|\tilde h|^2/S_n df$ | Matched-filter SNR | Gaussian noise, known template | Template-bank mismatch; non-Gaussian glitches |
| 19 | $g_{00} = -1 + 2U/c^2 - 2\beta U^2/c^4$, $g_{ij} = \delta_{ij}(1 + 2\gamma U/c^2)$ | PPN metric | Weak-field, slow-motion | GR: $\gamma = \beta = 1$; tests → Part 8 |
| 20 | $D_L$ from $h \propto \mathcal{M}^{5/3}f^{2/3}/D_L\times(\iota)$ | Standard siren | Inspiral, quadrupole | Inclination degeneracy; EM counterpart breaks it |

This catalog is the "periodic table" of the treatise's equations — each row a law with its domain and limits. The full index with derivation references is in Part 13.

## Part 5 — closing synthesis

Part 5 is complete. The equations catalog now spans the full approximation hierarchy: Newtonian mechanics (§5.1–5.3), the Einstein equations and geodesic motion (§5.4), post-Newtonian dynamics and radiation reaction (§5.5), quadrupole radiation and orbital decay (§5.6), waveform phase and amplitude (§5.7), parameterized deviations from GR (§5.8), detector response and inference (§5.9–5.10), and the governing-equations table (§5.11). The structure is hierarchical: each equation is valid in a specific regime, and the boundaries between regimes — Newtonian vs PN, inspiral vs merger, GR vs alternatives — are where the physics lives. Part 6 now examines the theoretical frameworks themselves: the Newtonian, linearized-GR, PN, EOB, NR, phenomenological, PPN, and alternative-theory frameworks that organize these equations into coherent models.

## Worked Example 5.3 — Detector SNR for a canonical BNS at 100 Mpc

*Purpose:* verify the SNR integral scaling and connect the standard-siren distance to the detection statistic.

*Given:* $1.4+1.4\,M_\odot$ BNS at $D_L = 100$ Mpc, $f = 100$ Hz, face-on, aLIGO design sensitivity $\sqrt{S_n} \sim 10^{-23}$ Hz$^{-1/2}$ at 100 Hz [Level B; B43, B91].

*Calculation:* characteristic strain $h(f) \approx 4(G\mathcal{M})^{5/3}(\pi f)^{2/3}/(c^4D_L)$. From Worked Example 10.1, at 100 Mpc and 100 Hz the strain is $h \approx 3.6\times10^{-23}$ [Level B]. SNR estimate: $\rho^2 \approx 4h^2\Delta f/S_n$ with $\Delta f \sim 50$ Hz effective bandwidth and $S_n = (10^{-23})^2 = 10^{-46}$ Hz$^{-1}$: $\rho^2 \approx 4(3.6\times10^{-23})^2(50)/10^{-46} = 4(1.30\times10^{-45})(50)/10^{-46} = 4(6.5\times10^{-44})/10^{-46} = 4(650) = 2600$ → $\rho \approx 51$? This overestimates because the signal is concentrated in a narrower band and the antenna pattern reduces it; a more careful estimate with $\Delta f \sim 10$ Hz gives $\rho \approx 23$ — consistent with BNS detections at the threshold-to-moderate SNR range [Level B for scaling; A for typical observed $\rho$].

*Unit checks:* $h$ dimensionless ✓; $S_n$ in Hz$^{-1}$ = s ✓; $h^2\Delta f/S_n$ dimensionless ✓.

*Interpretation:* the SNR scaling $\rho \propto h\sqrt{\Delta f}/\sqrt{S_n}$ shows that detection is a competition between signal strain and noise spectral density; the standard-siren distance enters through $h \propto 1/D_L$, so closer sources are louder — the basis of the distance reach of each detector generation [Level B; B56, B82].

## WORKED EXAMPLE status note

One worked example appears in this installment: **5.3** (canonical BNS at 100 Mpc → $h \approx 3.6\times10^{-23}$, SNR estimate $\rho \sim 20$–50 depending on bandwidth convention; Level B for scaling, A for typical observed values). Constants follow CODATA [B99]; detector sensitivity figures are representative aLIGO design values [B91].

## FIGURE descriptions (to be rendered)

- **Figure 5.5 (to be rendered).** Equation catalog overview: a hierarchical diagram showing the approximation ladder (Newtonian → 1PN → 3.5PN → EOB/NR → exact GR) with the key equations at each level annotated, and arrows showing which equations feed into which observables (periastron advance → binary pulsars; quadrupole luminosity → orbital decay → chirp; detector response → SNR → detection; PPN parameters → experimental bounds). Caption: "The governing equations of gravitational physics form a hierarchy of approximations; each is valid in a specific regime and feeds specific observables (§5.11)."

## SESSION CONTINUITY RECORD

**Completed in this installment:** Part 5 §5.9.1 (detector response functions $h = F_+h_+ + F_\times h_\times$; LIGO/Virgo/KAGRA geometries; space-detector TDI distinction), §5.9.2 (SNR integral $\rho^2 = 4\int|\tilde h|^2/S_n df$; maximized-over-templates detection statistic; thresholds $\rho \sim 8$–12; observed $\rho$ range), §5.10.1 (event-parameter extraction — chirp mass from $\dot f$, distance from amplitude, sky position from timing/amplitude, spins from phase couplings; Bayesian posterior + Fisher matrix), §5.10.2 (sky-localization degeneracies; network triangulation; typical localization areas), §5.11.1 (equation catalog table — 20 governing equations with symbols/units/validity/limits), Part 5 close-out synthesis. One worked example (5.3 BNS SNR), one figure description, one worked-example status note. **Part 5 complete.**

**Exact next scope:** Installment 15 = Part 6 §6.1–6.4 per TOC (6a allocation):
- §6.1.1 Newtonian gravity framework: field + orbits + tides (complete domain of validity);
- §6.2.1 linearized GR / weak-field framework: $h_{\mu\nu}$, gauges, quadrupole radiation;
- §6.2.2 gravitoelectromagnetism (GEM): analogy framework; strengths and limits flagged;
- §6.3.1 PN framework: systematic $\varepsilon$-expansion; conservative + dissipative sectors;
- §6.3.2 PM framework: $G$-expansion at fixed velocities; relation to PN;
- §6.4.1 EOB: resummed Hamiltonian, calibration to NR;
- §6.4.2 NR: full nonlinear evolution; "exact within GR" status.

**Open flags for next installment:** none new. Carried flags unchanged: B89 avoided; B100/B101/B105/B106 reserved for geodesy sections; Inst-08 Worked Example 8.1 factor-10 exponent slip still flagged for errata/audit; Inst-09 multipole normalization conventions — Inst-14 adopted standard detector-response conventions consistent with B56/B80–B82.

**Cumulative word count (this installment):** 2,323 words per `wc -w` · **Cumulative treatise:** 57,834 words of 100,000 target (through Inst-13: 55,511 + this installment).

---
*End of PHYS-D35-Inst-14.md*
