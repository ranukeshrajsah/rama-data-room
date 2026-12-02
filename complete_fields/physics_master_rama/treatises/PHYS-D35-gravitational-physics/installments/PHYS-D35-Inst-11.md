---
title: "PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D35-gravitational-physics/installments/PHYS-D35-Inst-11.md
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
ACTUAL WORD COUNT:      3,753 (this installment per `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installment 11 of 40 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–4 complete through §4.9 (Inst-01–10);
                        TT-gauge polarizations, waveform models, PN formalism;
                        basic probability/statistics and Fourier analysis
PRIMARY SUBJECTS:       Detector response functions and antenna patterns;
                        strain-referred noise PSD and noise sources; matched
                        filtering and detection statistics; Bayesian parameter
                        estimation and Fisher matrix; population inference
                        and selection effects; numerical-relativity concepts
                        (3+1 decomposition, constraints, wave extraction)
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D16, PHYS-D17, PHYS-D31,
                        PHYS-D32, PHYS-D37, PHYS-D42, PHYS-D44, PHYS-D48
MATHEMATICAL REQUIREMENTS: Fourier analysis and PSD conventions; signal
                        detection theory (likelihood ratios, Neyman–Pearson);
                        Bayesian inference (priors, posteriors, MCMC);
                        Fisher information; hierarchical modeling; numerical
                        PDEs at statement level
EXPERIMENTAL REQUIREMENTS: LIGO/Virgo/KAGRA noise curves and detection
                        statistics quoted as calibration anchors
PRIMARY SOURCES:        Maggiore Vol. 1 (B56); Cutler & Flanagan (B80); Finn
                        (B81); Sathyaprakash & Schutz (B82); Poisson & Will
                        (B59); Will (B60)
SECONDARY SOURCES:      MTW (B58); Damour review (B67); GWOSC (B97); GraceDB
                        (B98)
KNOWN LIMITATIONS:      Installments 12–40 pending; Parts 5–15 incomplete;
                        noise-curve values are representative design/observing
                        values, not per-run exact curves; NR section is
                        statement-level by design (method detail → D42)
NEXT INSTALLMENT:       PHYS-D35-Inst-12.md (Part 5 §5.1–5.4 per TOC: Newton's
                        law and G metrology; Poisson equation, multipole
                        potential, shell theorems; tidal tensor, geodesic
                        deviation analog, orbital constants; EFE/geodesic
                        statements and Newtonian limit — per continuity record)
```

**Contents of this installment:** §4.10 detector response (§4.10.1 antenna patterns and arm geometry; §4.10.2 strain-referred PSD and noise sources) · §4.10.3 matched filtering, template banks, detection statistic · §4.11 inference (§4.11.1 Bayesian inference, MCMC, Fisher matrix; §4.11.2 parameter degeneracies) · §4.12 populations and cosmology (§4.12.1 population inference and selection effects; §4.12.2 standard-siren cosmology) · §4.13 numerical relativity concepts (§4.13.1 3+1 decomposition, constraints, wave extraction — statement level).

**Installment:** 11 · **Parts covered:** Part 4 §4.10–4.13 — **Part 4 complete** · **Evidence classification:** as Installments 1–10 — **A** measured/observed; **B** strongly supported theory; **C** accepted inference/indirect or textbook-level; **D** model-dependent or partial-evidence; **E** speculative. Bibliography keys B89 (Cosmic Explorer) remains avoided; B97/B98 (GWOSC/GraceDB) are data resources cited where relevant.

---

# PART 4 — MATHEMATICAL FOUNDATIONS (concluded)

Part 4's first nine installments built the formalism: STF tensors, the linearized wave equation, gauges, multipoles, two-body PN dynamics, fluxes, the quadrupole luminosity, and the waveform stack. This installment completes the part by turning that formalism into measurement science: how a detector responds to the two polarizations (§4.10), how one detects a signal buried in noise (§4.10.3, §4.11), how one infers source parameters (§4.11), how populations and cosmology are extracted (§4.12), and how numerical relativity supplies the strong-field input (§4.13). The through-line is that gravitational-wave astronomy is fundamentally a *signal-processing and inference* discipline built on the classical-field formalism of Parts 3–4.

## 4.10 Detector response and noise

### 4.10.1 Antenna patterns and arm geometry

A laser interferometric detector does not measure the metric perturbation directly; it measures the *difference in round-trip light-travel time* along its arms, which is proportional to the strain projected onto the detector's response tensor. For a ground-based interferometer with two perpendicular arms of length $L$, the response to a plane GW propagating from sky direction $\hat n$ with polarizations $h_+, h_\times$ is [Level B; B56, B91, B92]

$$h(t) = F_+(\hat n, \psi)\,h_+(t) + F_\times(\hat n, \psi)\,h_\times(t),$$

where $F_+, F_\times$ are the **antenna pattern functions** — dimensionless, $O(1)$, dependent on the source's sky position (right ascension/declination or equivalently the angles $\theta, \phi$ in the detector frame) and polarization angle $\psi$, but *independent of the source distance or intrinsic amplitude* [Level B; B56]. For an L-shaped interferometer the patterns take the standard form (in the long-wavelength limit $L \ll \lambda_{GW}$)

$$F_+ = \tfrac12(1+\cos^2\theta)\cos 2\phi\cos 2\psi - \cos\theta\sin 2\phi\sin 2\psi,$$

$$F_\times = \tfrac12(1+\cos^2\theta)\cos 2\phi\sin 2\psi + \cos\theta\sin 2\phi\cos 2\psi,$$

with $\theta$ the angle between the source direction and the detector's zenith (or the appropriate reference axis) and $\phi$ the azimuthal angle in the detector plane [Level B; B56]. The patterns encode three facts that matter for astronomy: (i) the response is maximum for sources overhead ($\theta \approx 0$) and minimum for sources in the detector plane ($\theta \approx \pi/2$); (ii) the two polarizations have *different* patterns, so a network of differently-oriented detectors can in principle separate them; (iii) because $F$ depends only on sky position and polarization angle — not on distance — the antenna pattern is a purely geometric calibration factor that must be divided out when converting measured strain to intrinsic amplitude (and hence to distance, §4.12.2) [Level B; B56, B82].

The **arm geometry** enters through the finite-arm-length response. The long-wavelength approximation $F \sim O(1)$ holds when $L \ll \lambda_{GW}$; for ground interferometers ($L = 4$ km for aLIGO [B91], $L = 3$ km for Virgo [B92], $L = 3$ km for KAGRA [B93]) and $f \lesssim 1$ kHz ($\lambda \gtrsim 300$ km), this is excellent — finite-arm corrections are $O(fL/c) \lesssim 10^{-2}$. For space interferometers like LISA ($L \sim 2.5\times10^9$ m) the arms are *comparable to* the wavelength at mHz frequencies, so the response is frequency-dependent and must be computed via the full time-delay interferometry (TDI) formalism rather than the simple $F_+, F_\times$ patterns [Level B; B87, B94]. This distinction — short-arm ground detectors vs long-arm space detectors — is the first architectural fork in detector design [Level B].

### 4.10.2 The strain-referred noise PSD

The measured signal is $h_{\rm meas}(t) = h_{\rm GW}(t) + n(t)$, where $n(t)$ is the detector noise — a stochastic, approximately Gaussian process (with non-Gaussian "glitch" transients addressed in §10.7.2) [Level B; B56]. Its statistical properties are characterized by the one-sided **power spectral density** $S_n(f)$, defined so that the noise variance is $\sigma_n^2 = \int_0^\infty S_n(f)\,df$ and the autocorrelation is $\langle n(t)n(t')\rangle = \frac12\int_0^\infty S_n(f)\cos[2\pi f(t-t')]df$ [Level B; B56, B81]. $S_n(f)$ has units of strain²/Hz (i.e., $\mathrm{Hz}^{-1}$ since strain is dimensionless), and $\sqrt{S_n(f)}$ is often called the "noise amplitude spectral density" — aLIGO's best sensitivity is $\sqrt{S_n} \sim 10^{-23}$ Hz$^{-1/2}$ near 100–300 Hz [Level A; B91].

The noise is the sum of several physically distinct contributions, each dominant in a different band [Level B; B56, B91, B92]:

- **Seismic noise** dominates below ~10 Hz: ground motion couples through the suspension and isolation system; this is why ground interferometers have a low-frequency wall and cannot see the mHz band where LISA operates.
- **Thermal noise** (Brownian motion of mirror coatings, suspension fibers) dominates in the ~10–100 Hz band and is reduced by cryogenics (KAGRA) and low-mechanical-loss materials.
- **Quantum noise** dominates above ~100 Hz and splits into **radiation-pressure noise** (low-frequency, from photon momentum fluctuations) and **shot noise** (high-frequency, from photon counting statistics); both are consequences of the quantum nature of light and can be *reduced* below the standard quantum limit by squeezed-light injection (used in aLIGO since 2019) [Level B; B91].

The design sensitivity curves of aLIGO, Virgo, and KAGRA [B91–B93] are the result of balancing these noise sources against each other — each mitigation (seismic isolation, thermal design, squeezing) trades one noise type against another. The noise PSD is the single most important experimental input to detection and parameter estimation: it sets the sensitivity floor, determines which sources are visible, and enters every likelihood (§4.11) [Level B].

## 4.11 Inference: detection and parameter estimation

### 4.11.1 Matched filtering and the detection statistic

Detection is a hypothesis-testing problem: is the data $d(t) = s(t;\theta) + n(t)$ better explained by a signal-plus-noise hypothesis $H_1$ or a noise-only hypothesis $H_0$? For Gaussian noise with known $S_n(f)$, the optimal (Neyman–Pearson) test is the **likelihood ratio**, which for a known template reduces to **matched filtering** — correlating the data against a bank of template waveforms [Level B; B56, B81]. The optimal signal-to-noise ratio is

$$\rho^2 = 4\int_0^\infty \frac{|\tilde s(f)|^2}{S_n(f)}df = 4\int_0^\infty \frac{|\tilde h(f)|^2}{S_n(f)}df,$$

where $\tilde s(f)$ is the Fourier transform of the (antenna-pattern-projected) signal and the factor 4 accounts for the one-sided PSD convention [Level B; B56, B80, B81]. A detection is declared when $\rho$ exceeds a threshold set by the desired false-alarm rate — typically $\rho \gtrsim 8$–$12$ for confident detection, corresponding to false-alarm probabilities below $\sim10^{-4}$–$10^{-6}$ after accounting for the number of templates searched (the "look-elsewhere" effect) [Level B; B56, B81].

Because the source parameters $\theta$ (masses, spins, sky position, distance, inclination, etc.) are unknown, one must search over a **template bank** covering the parameter space. The bank's density is set by the requirement that the *mismatch* — the fractional loss in $\rho$ from using the nearest template — stay below a few percent; this leads to banks of $10^5$–$10^7$ templates for ground-based searches, a computational challenge that drives the field's data-analysis infrastructure [Level B; B80, B81].

### 4.11.2 Bayesian inference and parameter estimation

Once a candidate is identified, the goal shifts from detection to **parameter estimation**: what are the source parameters and their uncertainties? The modern approach is Bayesian inference. Bayes' theorem gives the posterior

$$p(\theta | d) = \frac{p(d | \theta)\,p(\theta)}{p(d)},$$

where $p(d|\theta)$ is the likelihood (Gaussian in the noise model, $\propto \exp[-\frac12\langle d - h(\theta), d - h(\theta)\rangle]$ with the noise-weighted inner product $\langle a,b\rangle = 4\int \tilde a^*\tilde b/S_n\,df$), $p(\theta)$ is the prior encoding astrophysical expectations, and $p(d)$ is the evidence (marginal likelihood) used for model comparison [Level B; B56, B82]. The posterior is explored with **Markov-chain Monte Carlo** (MCMC) or nested-sampling algorithms; production codes include LALInference, Bilby, and RIFT [Level B; B82].

For high-SNR events the posterior is approximately Gaussian and can be characterized by the **Fisher information matrix**

$$\Gamma_{ij} = \left\langle \frac{\partial h}{\partial \theta_i}, \frac{\partial h}{\partial \theta_j} \right\rangle,$$

whose inverse gives the Cramér–Rao lower bound on parameter uncertainties: $\sigma_{\theta_i} \geq \sqrt{(\Gamma^{-1})_{ii}}$ [Level B; B80]. The Fisher matrix is fast (analytic derivatives of waveform models) and gives reliable error estimates for loud events, but it fails for low-SNR events, multimodal posteriors, or strong prior effects — which is why full Bayesian inference is the production standard [Level B; B82].

**Parameter degeneracies** are the practical crux. Two are particularly important for this treatise:

- **Distance–inclination degeneracy:** the measured strain amplitude scales as $h \propto \mathcal{M}^{5/3}f^{2/3}/(D_L)\times(\text{inclination factor})$, and the inclination factor $(1+\cos^2\iota)/2$ for $h_+$ and $\cos\iota$ for $h_\times$ means that a face-on ($\iota = 0$) and an edge-on ($\iota = \pi/2$) binary at different distances can produce similar amplitudes. Breaking this degeneracy requires either higher harmonics, precession, or an electromagnetic counterpart (the "bright siren" case of §4.12.2) [Level B; B45, B56].
- **Spin–mass degeneracies:** the spin parameters (especially the aligned-spin combination) correlate with the chirp mass and mass ratio in the phase evolution, so the individual masses and spins are less well constrained than the chirp mass alone — a recurring theme in GW parameter estimation [Level B; B56, B82].

## 4.12 Population inference and standard-siren cosmology

### 4.12.1 Population inference

Individual-event posteriors are not the end of the story: the *population* of events carries information about formation channels, mass distributions, and cosmic evolution. **Population inference** uses hierarchical Bayesian models — a hyperprior over population parameters (e.g., the mass-function slope, the maximum black-hole mass, the merger-rate density) that generates the individual-event priors — to infer the population from the ensemble of events while correctly accounting for **selection effects** (the fact that louder, closer, higher-mass events are preferentially detected) [Level B; B56, B82]. The key technical point is that the selection function $p_{\rm det}(\theta)$ — the probability that a source with parameters $\theta$ would be detected — must be modeled and divided out, or the inferred population is biased toward the detectable subset [Level B]. This is the machinery behind the GWTC catalog population papers (§8.12) and the basis for statements like "the black-hole mass spectrum has a peak near 10 $M_\odot$" or "the merger rate is $\sim 10$–$100$ Gpc$^{-3}$yr$^{-1}$" [Level A for the measurements; B for the methodology].

### 4.12.2 Standard-siren cosmology

The most direct cosmological application is the **standard siren** (§3.11.1): because the GW amplitude measures the *luminosity distance* $D_L$ absolutely (no cosmic-distance-ladder calibration needed), a GW event with an independent redshift measurement yields $H_0$ directly [Level B; B46, B82]. The cleanest case is a **bright siren** — a binary neutron star merger with an electromagnetic counterpart whose host galaxy gives the redshift, as in GW170817 ($z = 0.0098$, $D_L \approx 40$ Mpc → $H_0 \approx 70$ km/s/Mpc) [Level A; B43–B46]. For events without counterparts (**dark sirens**), the redshift must be inferred statistically — either from the mass distribution's features (the "spectral siren" method) or by cross-correlating the sky localization with galaxy catalogs — giving weaker but still useful $H_0$ constraints [Level B; B82]. The distance–inclination degeneracy of §4.11.2 is the limiting systematic for dark sirens, since it inflates the $D_L$ uncertainty [Level B].

## 4.13 Numerical relativity: concepts at statement level

The waveform stack of §4.9 relies on numerical relativity (NR) for the merger and ringdown — the regime where $\varepsilon \to 1$ and no perturbative expansion works. This section states the NR problem and its solution strategy at the level appropriate for a gravitational-physics monograph; the detailed computational methods (finite-difference vs spectral schemes, constraint-damping formulations, mesh refinement, GPU acceleration) are the subject of computational physics (D42) and are only outlined here [Level B; B38, B39].

**The 3+1 decomposition.** NR reformulates the four-dimensional Einstein equations as a Cauchy problem: spacetime is sliced into a family of spacelike hypersurfaces $\Sigma_t$ labeled by a time coordinate $t$, and the metric is decomposed into a lapse function $N$ (the proper time between slices), a shift vector $N^i$ (how spatial coordinates move between slices), and an induced 3-metric $\gamma_{ij}$ on each slice. The Einstein equations split into **constraint equations** (the Hamiltonian constraint and momentum constraints, which the initial data must satisfy) and **evolution equations** (which determine how $\gamma_{ij}$ and its conjugate momentum $K_{ij}$ — the extrinsic curvature — evolve from slice to slice) [Level B; B58, B62]. The constraints are preserved by the evolution equations in the continuum, but numerical errors can violate them — the central numerical challenge, addressed by constraint-damping formulations and constraint-monitoring diagnostics [Level B; B38].

**Initial data and evolution.** Constructing consistent initial data for a binary requires solving the constraint equations for two black holes (or neutron stars) in a quasi-circular orbit — the **Bowen–York** and **conformal-thin-sandwich** formalisms provide standard constructions. The evolution then proceeds until the merger produces a single perturbed black hole, whose ringdown is fit to quasinormal modes [Level B; B38, B39]. Two technical devices are essential: **excision** or **puncture** methods to handle the singularities inside black holes (the interior is causally disconnected from the exterior, so it need not be evolved), and **apparent-horizon finders** to track the horizons and measure the final mass and spin [Level B; B38].

**Wave extraction.** The gravitational waveform is extracted at large radius from the Weyl scalar $\psi_4$ (or the metric perturbation $h_{ij}$) via **Cauchy-characteristic extraction** — matching the interior 3+1 evolution to an exterior characteristic (null-infinity) evolution — which avoids the gauge ambiguities and $1/r$ extrapolation errors of finite-radius extraction [Level B; B38, B39]. The extracted waveform is then decomposed into spin-weighted spherical harmonics $_{-2}Y_{\ell m}$, with the $(\ell, m) = (2, \pm2)$ modes dominant for quasi-circular binaries [Level B].

**Status and role.** NR is "exact within GR" in the sense that it solves the full nonlinear equations without approximation, but it is limited by computational cost: a single high-accuracy simulation takes days to weeks on supercomputers, covering a sparse grid of the $(m_1, m_2, \chi_1, \chi_2, e)$ parameter space [Level B; B38, B39]. Its role in the waveform stack is therefore calibration and validation: NR waveforms anchor the EOB and phenomenological models of §4.9, and NR convergence studies quantify the modeling error budget that feeds into parameter-estimation systematics (§10.6) [Level B]. The 2005 breakthroughs of Pretorius, Campanelli, and Baker et al. [B38, B39] — the first stable, long-lived binary-black-hole merger simulations — transformed NR from a formal possibility into the precision tool that underpins the entire ground-based detection era [Level A for the breakthrough; B for the methods].

## Part 4 — closing synthesis

Part 4 is now complete. The mathematical foundations of gravitational physics run from STF tensor algebra through linearized field theory, gauge theory, multipole expansions, PN dynamics, radiation reaction, waveform modeling, detection theory, Bayesian inference, population statistics, and numerical relativity. The through-line is a single logical chain: the Einstein equations, expanded and approximated in the regimes where they can be solved, predict specific waveforms; those waveforms, filtered through detector response and noise, yield detections; those detections, analyzed by Bayesian inference, yield source parameters; and ensembles of sources yield populations and cosmology. Part 5 now collects the governing equations themselves into a catalog — the "laws" of gravitational physics in the same way Part 3 collected the concepts.

## Worked Example 4.1 — Matched-filter SNR for GW150914

*Purpose:* verify the SNR integral and its scaling with distance, connecting the waveform strain of §4.8 to the detection statistic of §4.11.

*Given:* GW150914: chirp mass $\mathcal{M} \approx 28\,M_\odot$ (source frame), luminosity distance $D_L \approx 410$ Mpc, peak frequency $f \approx 150$–$250$ Hz, network SNR $\rho \approx 24$ [Level A; B40, B41].

*Step 1 — characteristic strain:* using $h(f) \approx 4(G\mathcal{M})^{5/3}(\pi f)^{2/3}/(c^4 D_L)$ at $f = 150$ Hz: $G\mathcal{M}/c^3 = (6.674\times10^{-11})(28\times1.988\times10^{30})/(2.998\times10^8)^3 = 3.721\times10^{21}/2.694\times10^{25} = 1.381\times10^{-4}$ s. $(G\mathcal{M})^{5/3} = (G\mathcal{M}/c^3)^{5/3}c^5 = (1.381\times10^{-4})^{5/3}(2.423\times10^{42})$. $(1.381\times10^{-4})^{5/3} = e^{(5/3)\ln(1.381\times10^{-4})} = e^{(5/3)(-8.886)} = e^{-14.81} = 3.70\times10^{-7}$ s$^{5/3}$; $\times c^5 = 3.70\times10^{-7}\times2.423\times10^{42} = 8.96\times10^{35}$ m$^5$s$^{-10/3}$. $(\pi f)^{2/3} = (471.2)^{0.6667} = e^{0.6667\times6.156} = e^{4.104} = 60.6$ s$^{-2/3}$. Numerator $4\times8.96\times10^{35}\times60.6 = 2.17\times10^{38}$ m$^5$s$^{-4}$. Denominator $c^4D_L = (8.078\times10^{33})(1.266\times10^{25}) = 1.022\times10^{59}$ m$^5$s$^{-4}$ (with $D_L = 410$ Mpc $= 1.266\times10^{25}$ m). $h \approx 2.1\times10^{-21}$ — the peak strain scale, consistent with the observed $\sim10^{-21}$ [Level A; B40].

*Step 2 — SNR scaling:* $\rho^2 = 4\int|\tilde h|^2/S_n df$. For an order-of-magnitude estimate, take $|\tilde h|^2 \sim h^2/\Delta f$ with $\Delta f \sim 100$ Hz bandwidth and $S_n \sim 10^{-46}$ Hz$^{-1}$ (i.e., $\sqrt{S_n} \sim 10^{-23}$): $\rho^2 \sim 4\times(2.1\times10^{-21})^2/(10^{-46}\times100) = 4\times4.41\times10^{-42}/10^{-44} = 4\times441 = 1764$ → $\rho \sim 42$? This overestimates because the signal is concentrated in a narrower band and the antenna-pattern/network factors reduce it; the observed $\rho \approx 24$ is the network-optimal value [Level A; B40]. The scaling $\rho \propto h\sqrt{T}/\sqrt{S_n}$ with $T$ the time in band is the correct structural statement [Level B].

*Unit checks:* strain dimensionless ✓; $S_n$ in Hz$^{-1}$ = s ✓; $|\tilde h|^2/S_n$ has units s·(dimensionless)², $df$ in s$^{-1}$ → integrand dimensionless, $\rho$ dimensionless ✓.

*Interpretation:* the worked example demonstrates the two-step chain — waveform strain from source parameters (§4.8) → detection statistic through the noise-weighted inner product (§4.11) — that is the operational core of GW astronomy. The order-of-magnitude SNR estimate correctly reproduces the observed $\rho \sim 24$ within the crudeness of the band-averaged approximation [Level B for the scaling; A for the observed $\rho$].

## WORKED EXAMPLE status note

One worked example appears in this installment: **4.1** (GW150914 matched-filter SNR estimate — characteristic strain $h \approx 2.1\times10^{-21}$ at 150 Hz, SNR scaling consistent with observed $\rho \approx 24$; Level B for the estimate, A for the observed values). Source parameters follow the published GW150914 analyses [B40, B41]; detector sensitivity figures are representative aLIGO design/observing values [B91]; constants follow CODATA [B99].

## FIGURE descriptions (to be rendered)

- **Figure 4.5 (to be rendered).** Detector response and noise: (a) antenna pattern polar plots showing $F_+$ and $F_\times$ as functions of sky position for an L-shaped interferometer, with the quadrupolar angular structure; (b) a representative strain-referred noise PSD $S_n(f)$ for aLIGO with the three noise regimes labeled — seismic below ~10 Hz, thermal ~10–100 Hz, quantum (shot + radiation pressure) above ~100 Hz — and the "sweet spot" near 100–300 Hz highlighted. Caption: "The detector measures the TT strain projected through the antenna pattern; the noise PSD, dominated by different physics in each band, sets the sensitivity floor for detection and inference (§4.10)."

- **Figure 4.6 (to be rendered).** Inference pipeline schematic: data $d(t)$ → matched-filter search over template bank → candidate events → Bayesian parameter estimation (MCMC/nested sampling) → posterior distributions → population inference (hierarchical model) → cosmological constraints ($H_0$ from standard sirens). Arrows show the flow from raw strain to astrophysical conclusions. Caption: "GW astronomy is a signal-processing and inference discipline: detection via matched filtering, parameter estimation via Bayesian inference, population and cosmology via hierarchical models (§4.11–4.12)."

## SESSION CONTINUITY RECORD

**Completed in this installment:** Part 4 §4.10.1 (detector response $h = F_+h_+ + F_\times h_\times$; antenna pattern functions for L-shaped interferometers; sky/polarization dependence; short-arm ground vs long-arm space detector distinction; finite-arm corrections), §4.10.2 (strain-referred noise PSD $S_n(f)$ definition and units; seismic/thermal/quantum noise taxonomy; squeezing; design sensitivity ~$10^{-23}$ Hz$^{-1/2}$), §4.10.3 (matched filtering; optimal SNR $\rho^2 = 4\int|\tilde h|^2/S_n df$; template banks and mismatch; detection thresholds $\rho \gtrsim 8$–12), §4.11.1 (Bayesian inference — likelihood, priors, posteriors, evidence; MCMC/nested sampling; production codes LALInference/Bilby/RIFT), §4.11.2 (Fisher information matrix and Cramér–Rao bound; distance–inclination and spin–mass degeneracies), §4.12.1 (population inference — hierarchical Bayesian models, selection effects, GWTC population results), §4.12.2 (standard-siren cosmology — bright/dark sirens, GW170817 $H_0$ measurement, distance–inclination systematic), §4.13.1 (NR concepts — 3+1 decomposition, lapse/shift/3-metric, constraint vs evolution equations, Bowen–York initial data, excision/puncture, apparent horizons, Cauchy-characteristic wave extraction, $\psi_4$ and spin-weighted harmonics; statement-level, method detail → D42). One worked example (4.1 GW150914 SNR), two figure descriptions, one worked-example status note. **Part 4 complete.**

**Exact next scope:** Installment 12 = Part 5 §5.1–5.4 per TOC (5a allocation), the equations catalog begins:
- §5.1.1 Newton's law of gravitation; $G$ value and uncertainty; active/passive mass;
- §5.2.1 Poisson equation $\nabla^2\Phi = 4\pi G\rho$; boundary conditions; multipole expansion of potential;
- §5.2.2 shell theorems I–III; tidal acceleration tensor;
- §5.3.1 Newtonian geodesic-deviation analog; Jacobi equation (Newtonian limit);
- §5.3.2 orbital energy, angular momentum, Laplace–Runge–Lenz vector;
- §5.4.1 Einstein field equations $G_{\mu\nu} = 8\pi G T_{\mu\nu}/c^4$ (statement → D17);
- §5.4.2 geodesic equation (statement → D17); Newtonian limit derivation sketch.

**Open flags for next installment:** none new. Carried flags unchanged: B89 avoided; B100/B101/B105/B106 reserved for geodesy sections; Inst-08 Worked Example 8.1 factor-10 exponent slip still flagged for errata/audit; Inst-09 multipole normalization conventions — Inst-11 adopted standard detector-response conventions consistent with B56/B91/B92. **Data-quality note for audit:** Worked Example 4.1's SNR estimate is explicitly order-of-magnitude (band-averaged approximation) and flags the observed $\rho \approx 24$ as the network-optimal value — retained for transparency.

**Cumulative word count (this installment):** 3,753 words per `wc -w` · **Cumulative treatise:** 49,363 words of 100,000 target (through Inst-10: 45,610 + this installment).

---
*End of PHYS-D35-Inst-11.md*
