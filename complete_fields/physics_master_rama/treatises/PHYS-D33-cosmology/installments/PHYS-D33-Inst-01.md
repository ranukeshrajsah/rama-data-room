---
title: "PHYSICS DOMAIN 33 — COSMOLOGY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D33-cosmology/installments/PHYS-D33-Inst-01.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D33
department: "VII — Astrophysics and Cosmology"
domain_number: 33
domain_title: Cosmology
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "85,000"
actual_word_count: "7,245 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 1 (of 10 planned)"
academic_level: "Postgraduate / research monograph; assumes D16, D17, D31, D32, D35 at statement level"
prerequisite_knowledge: "General relativity (FLRW metric and Friedmann equations as derived in D17), relativistic kinematics, statistical mechanics, basic galaxy/stellar astrophysics at survey level"
related_domains: "PHYS-D16, PHYS-D17, PHYS-D31, PHYS-D32, PHYS-D34, PHYS-D35, PHYS-D42, PHYS-D46, PHYS-D47, PHYS-D48, PHYS-D49"
mathematical_requirements: "Riemannian geometry (FLRW), tensor calculus, ODE/PDE, perturbation theory, statistical inference, special functions (spherical Bessel, hypergeometric)"
experimental_requirements: "None assumed; observational foundations documented in Part 8"
secondary_sources: "Dodelson–Schmidt; Weinberg Cosmology; Ryden; Kolb–Turner; Mukhanov; Liddle–Lyth; Peebles; Durrer; Kragh; Longair; Kennefick"
known_limitations: "Installments 2–10 pending; Parts 3–15 incomplete"
next_installment: "PHYS-D33-Inst-02.md (Part 2 §§2.6–2.14 complete + Part 3 §§3.1–3.10)"
---
# PHYSICS DOMAIN 33 — COSMOLOGY

```
DOCUMENT ID:            PHYS-D33
DEPARTMENT:             VII — Astrophysics and Cosmology
DOMAIN NUMBER:          33
DOMAIN TITLE:           Cosmology
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      85,000
ACTUAL WORD COUNT:      7,245 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 1 (of 10 planned)
ACADEMIC LEVEL:         Postgraduate / research monograph; assumes D16, D17, D31, D32, D35 at statement level
PREREQUISITE KNOWLEDGE: General relativity (FLRW metric and Friedmann equations as derived in D17), relativistic kinematics, statistical mechanics, basic galaxy/stellar astrophysics at survey level
PRIMARY SUBJECTS:       FLRW cosmology, Friedmann equations, thermal history (BBN/recombination/reionization), CMB physics, linear perturbation theory and structure formation, inflation observational consequences, dark energy/dark matter evidence, observational probes, H0 and S8 tensions
RELATED DOMAINS:        PHYS-D16, PHYS-D17, PHYS-D31, PHYS-D32, PHYS-D34, PHYS-D35, PHYS-D42, PHYS-D46, PHYS-D47, PHYS-D48, PHYS-D49
MATHEMATICAL REQUIREMENTS: Riemannian geometry (FLRW), tensor calculus, ODE/PDE, perturbation theory, statistical inference, special functions (spherical Bessel, hypergeometric)
EXPERIMENTAL REQUIREMENTS: None assumed; observational foundations documented in Part 8
PRIMARY SOURCES:        Einstein 1917; Friedmann 1922–24; Lemaître 1927/1931; Hubble 1929; Alpher–Bethe–Gamow 1948; Penzias–Wilson 1965; Dicke et al. 1965; Guth 1981; Linde/Albrecht–Steinhardt/Starobinsky 1980–83; COBE 1992; Riess/Perlmutter/Schmidt 1998; Planck 2018
SECONDARY SOURCES:      Dodelson–Schmidt; Weinberg Cosmology; Ryden; Kolb–Turner; Mukhanov; Liddle–Lyth; Peebles; Durrer; Kragh; Longair; Kennefick
KNOWN LIMITATIONS:      Installments 2–10 pending; Parts 3–15 incomplete
NEXT INSTALLMENT:       PHYS-D33-Inst-02.md (Part 2 §§2.6–2.14 complete + Part 3 §§3.1–3.10)
```

**Installment:** 01 · **Parts covered:** Part 1 complete (§§1.1–1.7), Part 2 §§2.1–2.5 · **Evidence classification:** Levels A–E per STANDARDS_ADDENDUM S2; citations keyed as [D33-Bnn] against `plan/BIBLIOGRAPHY.md`.

**Conventions fixed for the treatise** (per plan/RECONNAISSANCE.md §5): spacetime signature (−,+,+,+) inherited from D17; FLRW line element ds² = −c²dt² + a²(t)[dr²/(1−kr²) + r²dΩ²]; scale factor normalized a₀ = 1; c = 1 in equations unless restored; distances in Mpc (not h⁻¹ Mpc), h = H₀/100 km s⁻¹ Mpc⁻¹ stated per result; critical density ρ_c = 3H²/(8πG); density parameters Ω_i ≡ ρ_i/ρ_c; redshift 1+z = a₀/a; equation of state w ≡ p/ρ; primordial curvature power spectrum P_R(k) = A_s(k/k_*)^(n_s−1); luminosity distance d_L = (1+z)²d_A. Epistemic tags appear inline as (Level X; src: ...). Units: SI values given where a dimensional check is performed.

---

# PART 1 — INTRODUCTION, SCOPE AND DEFINITION


![PHYS-D33 Cosmology: Scale factor a(t) — matter+Λ CDM](assets/plots/scale_factor.png) <!-- asset:PHYS-D33-scale_factor.png -->
## 1.1 Formal definition and etymology

**Cosmology** is the branch of physics that treats the universe as a single physical system — a dynamical spacetime endowed with a matter-energy content, governed by general relativity and quantum field theory, whose geometry, composition, expansion history, thermal evolution, and the origin and growth of all structure within it constitute the object of study (Level A; src: Kragh [D33-B126], Weinberg *Cosmology* [D33-B53]). The word descends from the Greek *kosmos* (order, world) and *logos* (law, discourse): literally, "the discourse about the order of the world." Its modern usage as a physics discipline was fixed only in the twentieth century, when the discovery of the expansion of the universe made the cosmos an object of dynamical theory rather than of philosophical or theological speculation (Level A; src: Kragh [D33-B126], Kennefick [D33-B134]). Before roughly 1930, the study of the universe at large belonged to astronomy and natural philosophy; cosmology as a quantitative physical theory — with equations, predictions, and precision measurements — is a creature of general relativity and twentieth-century observational astronomy (Level A; src: Longair, *The Cosmic Century* [D33-B127]).

Two features distinguish cosmology from astronomy as normally practiced. First, cosmology asks questions about the *whole* system: not "what is this galaxy" but "what is the geometry and content of all space and time." Second, cosmology is unique in physics in that its object of study cannot be repeated or varied in a laboratory: the universe is a single realization of its governing equations, and nearly every inference is a chain of models connecting observables (photons, galaxy redshifts, gravitational waves) to parameters (Level A; src: Dodelson–Schmidt [D33-B51]). This single-realization problem is the source of both cosmology's methodological distinctiveness and its deepest uncertainties, which Parts 6 and 12 address directly.

The discipline's central claims rest on the **cosmological principle** — the hypothesis that the universe is, on sufficiently large scales, homogeneous (the same at every point) and isotropic (the same in every direction) (Level B; src: Weinberg [D33-B53], Peebles [D33-B57]). The hierarchy of formulations matters: the *perfect* cosmological principle (homogeneous and isotropic at all times, including the past — a stronger condition that leads to the steady-state theory) was abandoned after the CMB discovery (Level A; src: Bondi–Gold–Hoyle [D33-B09]); the *statistical* cosmological principle (homogeneity holds only in an ensemble sense) underlies modern inflationary and multiverse discussions (Level D; src: Liddle–Lyth [D33-B61]); and the working *cosmological principle* of ΛCDM is a statement about the spatial slices of the observable universe at each epoch, validated to high precision by CMB isotropy and galaxy surveys (Level A; src: Planck 2018 VII [D33-B45], eBOSS [D33-B36]). The observational basis — CMB isotropy to ΔT/T ~ 10⁻⁵, large-scale galaxy homogeneity, the Ehlers–Geren–Sachs theorem linking observed isotropy to homogeneous dynamics — is treated in Part 5 (Level A; src: [D33-B45], [D33-B57]).

What ΛCDM *is* must be stated precisely, because the term is routinely misused. ΛCDM is a **six-parameter phenomenological model** — spatially flat FLRW geometry, cold dark matter, baryons, photons, neutrinos, and a cosmological constant Λ — that fits the combined data of the cosmic microwave background, baryon acoustic oscillations, type Ia supernovae, weak lensing, and Big Bang nucleosynthesis with a χ² per degree of freedom near unity (Level A; src: Planck 2018 VI [D33-B26], DES Y3 [D33-B38], Pantheon+ [D33-B33]). It is simultaneously a model (with a definite parameter set), a paradigm (the framework of an evolving hot universe described by general relativity), and a provisional theory (the best current synthesis, subject to the tensions documented in Part 12). The identification of which components are "established" and which are placeholders for unknown physics is the central epistemic task of this treatise (Level A for the fit; Level B for the dark-sector interpretation; src: [D33-B26], [D33-B74]).

## 1.2 Objects of investigation

The objects of cosmological study, in order of fundamentality:

1. **The scale factor a(t)** — the single function describing the relative size of spatial slices of the universe; its time dependence is governed by the Friedmann equations derived in D17 and owned here as a cosmological object (Level A; src: D17 corpus treatise; Friedmann [D33-B02]).
2. **The cosmic contents** — the components entering the Friedmann equation: photons and neutrinos (radiation), baryons, dark matter (matter), vacuum energy (Λ or dynamical dark energy), and spatial curvature (Level A for the decomposition; Level B for the physical identity of the dark components; src: Planck 2018 VI [D33-B26]).
3. **Primordial perturbations** — the small inhomogeneities, generated quantum-mechanically in the early universe (probably during inflation), that seeded all structure; characterized by power spectra P_R(k) and P_m(k) (Level A for existence and measurement; Level B for inflationary origin; src: Planck 2018 X [D33-B96], Mukhanov [D33-B55]).
4. **The thermal history** — the sequence of equilibrium and freeze-out events: reheating, neutrino decoupling, e⁺e⁻ annihilation, Big Bang nucleosynthesis, recombination, reionization (Level A; src: Kolb–Turner [D33-B54], Cyburt et al. [D33-B48]).
5. **Horizon and distance structure** — particle horizons, event horizons, and the luminosity/angular-diameter/comoving distances that connect observables to the underlying geometry (Level A; src: Ryden [D33-B52], Weinberg [D33-B53]).
6. **The dark sector** — the evidence chains for non-baryonic dark matter and dark energy, the parameter constraints on their properties, and (deferred to D48) the particle/field-theory model space (Level A for evidence; Level C/D for particle identity; src: Bertone–Hooper–Silk [D33-B86], Amendola–Tsujikawa [D33-B83]).
7. **The cosmic microwave background** — the blackbody relic radiation at T₀ = 2.7255 ± 0.0006 K carrying the acoustic-peak fingerprint of the early universe (Level A; src: Fixsen 2009 via [D33-B59]; Penzias–Wilson [D33-B10]).
8. **Large-scale structure** — the cosmic web of galaxies, clusters, filaments, and voids, and its statistical description through correlation functions and power spectra (Level A; src: eBOSS [D33-B36], DESI 2024 BAO [D33-B37 — arXiv preprint at cutoff, journal version pending]).

## 1.3 Central questions

The central questions of cosmology divide into six, each corresponding to a program of measurement:

- **Geometry:** Is the universe spatially flat, positively, or negatively curved? ΛCDM answers "flat to within ~0.4%" from CMB+BAO (Ω_k = 0.0007 ± 0.0019 at 68% confidence in Planck 2018 base ΛCDM) (Level A; src: Planck 2018 VI [D33-B26]).
- **Composition:** What are the fractional densities Ω_m ≈ 0.315, Ω_Λ ≈ 0.685, Ω_b h² ≈ 0.0224, Ω_r ≈ 9×10⁻⁵? (Level A for values; Level B for the physical identities; src: [D33-B26], PDG [D33-B47].)
- **Origin:** How did the universe begin, and what (if anything) preceded the hot Big Bang? The inflationary paradigm is the leading answer (Level B; src: Guth [D33-B20], Planck 2018 X [D33-B96]); the answer is not unique and alternatives are surveyed at Level D in Part 6.
- **Evolution:** What is the thermal and structural history between the Planck era and the present? This is the best-determined program in the discipline: the timeline from BBN (t ~ 1–1000 s) through recombination (z ~ 1100) to reionization (z ~ 6–10) and structure formation is constrained by multiple independent probes (Level A; src: Cyburt et al. [D33-B48], Barkana–Loeb [D33-B71]).
- **Fate:** Will the universe expand forever, recollapse, or end in a vacuum-decay catastrophe? For ΛCDM the answer is indefinite accelerated expansion — the "Big Freeze" — modulo the vacuum-stability caveat discussed in §7.16 (Level A for the ΛCDM prediction; Level C for ultimate fate, since it depends on the dark-energy model; src: Planck 2018 VI [D33-B26]).
- **Parameters:** What are the values of the six ΛCDM parameters and their uncertainties, and are the tensions between probes (H₀, S₈) evidence of new physics or systematics? This is the live frontier of Part 12 (Level A for the measurements; Level B/C for interpretation; src: Riess et al. 2022 [D33-B34], Planck 2018 VI [D33-B26], Verde–Treu–Riess [D33-B75]).

The six-parameter program deserves emphasis because it defines what "measuring cosmology" means in practice. The base ΛCDM parameter set is {Ω_b h², Ω_c h², θ_MC (or 100θ_s), τ, ln(10¹⁰ A_s), n_s} — the physical baryon and cold-dark-matter densities, the angular scale of the sound horizon at last scattering, the optical depth to reionization, the amplitude and tilt of the primordial scalar spectrum (Level A; src: Planck 2018 VI [D33-B26]). Every other quoted number — H₀, Ω_m, σ₈, the age, distances — is *derived* from these six by the Friedmann equations and the perturbation theory of Parts 4–5. Cosmology's precision is therefore a chain of inference, and its uncertainties include both statistical error and the systematic uncertainty of the model itself.

## 1.4 Scope boundaries

**In scope for D33** (following plan/RECONNAISSANCE.md §2): the FLRW metric and Friedmann equations as applied to cosmology; kinematics (redshift, distances, horizons, lookback time); the thermal history (BBN, recombination, reionization); CMB physics at the level cosmology needs — spectrum, anisotropy sources, polarization, acoustic peaks, foregrounds at conceptual level; linear perturbation theory and structure formation (Boltzmann hierarchy at survey level, transfer functions, halo mass functions at phenomenological level, N-body methods at conceptual level); inflation at the level of slow-roll, perturbation spectra, and reheating overview with model-space detail deferred; dark energy as Λ, quintessence, and parameterizations; dark-matter evidence and candidate overview; observational probes (CMB, BAO, SNe Ia, weak lensing, Lyman-α, 21-cm, standard sirens); the H₀ and S₈ tensions; early-universe alternatives to inflation; fate-of-the-universe scenarios; and a flagged Level D/E treatment of multiverse and speculative cosmology.

**Deferred to neighboring domains:**

- **D17 General Relativity** owns the Einstein field equations, Riemannian geometry, the derivation of the FLRW metric and Friedmann first integrals, and classical tests of GR. D33 *assumes* those results and cites them; it owns all cosmological *applications* — dynamics, perturbations, thermal history, observations. This is the sharpest technical boundary: the same equations serve two treatises, and the division is applications-versus-foundations (Level A; src: corpus D17; BLUEPRINT.md §4.1).
- **D16 Special Relativity** owns Lorentz kinematics and SR radiation thermodynamics. Cosmological redshift is *not* a special-relativistic Doppler shift except in the low-z, peculiar-velocity limit; the metric-expansion interpretation is owned here (Level A; src: Weinberg [D33-B53]).
- **D31 Astrophysics** owns galaxies, the ISM, AGN, and multi-messenger astronomy as object-level physics. D33 consumes their baryonic outputs (metal enrichment, feedback, the baryon budget) as inputs and treats them as cosmological probes/tracers only at the level needed for parameter inference.
- **D32 Stellar Physics** owns stellar structure, evolution, and nucleosynthesis. D33 owns Big Bang nucleosynthesis and the Population-III/reionization *context*; stellar yields are inputs (Level A; src: [D33-B48], [D33-B44]).
- **D34 Black Hole Physics** owns black-hole physics; supermassive black holes enter D33 only as cosmological probes (e.g., via the M–σ relation and early-BH constraints) and as gravitational-wave sources.
- **D35 Gravitational Physics** owns GW detection science, waveform modeling, and the standard-siren *method*. D33 owns the cosmological inference from standard sirens and the stochastic GW background as a probe (Level A for GW170817 results; src: Abbott et al. [D33-B41], [D33-B43]).
- **D48 Dark Matter & Dark Energy Physics** owns the *model space*: DM particle candidates and detection methods, DE microphysics (quintessence potentials, phantom, k-essence, coupled DE), and modified-gravity theories. D33 owns the cosmological *evidence chain* and parameter constraints that motivate them — the sharpest boundary in the corpus (Level A for the ruling; src: plan/RECONNAISSANCE.md §7, BLUEPRINT.md §4).
- **D46 Quantum Gravity** owns the Planck-era completion (bounce models beyond survey level, loop quantum cosmology detail); D33 notes these at Level D and defers.
- **D47 String Theory** owns string cosmology and brane-world detail; D33 surveys landscape/multiverse implications at Level D/E only.
- **D42 Computational Physics** owns numerical-method foundations; D33 documents the cosmology-specific codes (CAMB/CLASS, Gadget, 21cmFAST) as infrastructure (Level A; src: [D33-B116]).

The boundary ruling with D48 deserves one further clarification because it governs the treatise's internal architecture. When D33 says "dark matter" it means the *cosmological evidence* — the CMB acoustic-peak heights requiring non-baryonic clustering, the matter power spectrum requiring cold (non-relativistic) dark matter, the BBN baryon budget Ω_b h² ≈ 0.0224 being too small to account for Ω_m ≈ 0.315, the bullet cluster's lensing mass offset from baryons (Level A; src: [D33-B26], [D33-B48], [D33-B19]). When D48 says "dark matter" it means the *particle candidates* — WIMPs, axions, sterile neutrinos, primordial black holes — and their detection. The evidence chain lives here; the model space lives there. The same division applies to dark energy: D33 owns w(z) parameterizations, distance–redshift and growth observables, and the ΛCDM parameter constraints; D48 owns quintessence potentials, phantom fields, modified gravity, and the cosmological-constant problem's field-theoretic side (Level A for the ruling; src: [D33-B83], [D33-B85]).

## 1.5 Why cosmology matters

Cosmology is the only branch of physics with access to physics at the highest energy scales and the largest distance scales simultaneously. The CMB's temperature anisotropies encode quantum fluctuations stretched to cosmological size during inflation — effectively a detector for physics at ~10¹⁶ GeV, far beyond any terrestrial accelerator (Level B for the inflationary interpretation; src: Planck 2018 X [D33-B96], Lyth [D33-B99]). The same anisotropies measure the baryon density to ~1% and the helium abundance from BBN probes physics at ~1 MeV — the energy scale of electroweak symmetry breaking — using only the CMB and quasar absorption spectra (Level A; src: [D33-B26], [D33-B48]). Cosmology is also the only laboratory for the cosmological constant problem — the ~120-orders-of-magnitude discrepancy between the observed vacuum energy density and QFT estimates (Level A for the discrepancy's existence; Level C/D for proposed resolutions; src: Weinberg [D33-B53], D17 corpus treatise). And cosmology is where the two greatest empirical tensions of contemporary physics — the Hubble constant and the structure-amplitude (S₈) discrepancies — are being fought out between independent measurement chains (Level A for the measurements; Level B for the discrepancy significance; src: [D33-B34], [D33-B26], [D33-B75]).

For the corpus, D33 is the **observational synthesis domain** for fundamental physics: it consumes the field equations of D17, the particle physics of D22, the dark-sector model space of D48, and the detection science of D35, and it returns parameter constraints that feed back into all of them. The Planck satellite's measurement of Σm_ν < 0.12 eV (95% CL) is a neutrino-mass bound competitive with laboratory experiments (Level A; src: Planck 2018 VI [D33-B26], PDG [D33-B47]); BBN's baryon density Ω_b h² = 0.0224 ± 0.0001 agrees with the CMB's independent determination to ~1% — a nontrivial consistency test spanning 10 orders of magnitude in redshift (Level A; src: [D33-B48], [D33-B26]); and the LIGO/Virgo standard-siren measurement H₀ = 70^{+12}_{−8} km s⁻¹ Mpc⁻¹ from GW170817 (Level B; src: [D33-B43]) demonstrates that gravitational waves are an independent cosmological probe. These cross-domain constraints are why cosmology sits at position 32 in the corpus generation order — after GR, particle physics, and astrophysics, before the dark-sector and quantum-gravity frontiers (Level A; src: BLUEPRINT.md §6).

A methodological point deserves emphasis here because it shapes everything that follows. Cosmology is the only branch of physics in which the object of study is a *single realization* of its governing equations: there is one universe, observed once, at one epoch, with no ensemble average available. This is the root of the **cosmic variance** problem — the fundamental limit that even a perfect measurement of the CMB temperature field on the sky cannot determine the underlying power spectrum better than the finite number of observable modes allows (Level A; src: Dodelson–Schmidt [D33-B51]). At the largest angular scales the uncertainty is irreducible: the quadrupole and octupole of the CMB carry only 2l + 1 modes each, so the measured C_l at low l is a single draw from a statistical distribution, not a precise measurement of the ensemble power spectrum (Level A; src: [D33-B51], Planck 2018 VII [D33-B45]). Cosmic variance is not an experimental error to be reduced by better instruments; it is a property of the single-universe problem, and it bounds what cosmology can ever know about the initial conditions — a point that Part 12 develops in the context of fundamental limits (Level A; src: [D33-B51]).

## 1.6 Branches and subdiscipline map

The discipline organizes into fifteen branches (plan/RECONNAISSANCE.md §3), which are layers of a single formalism rather than independent subfields:

1. **Foundations:** FLRW metric, Friedmann equations, cosmological parameters (Ω_m, Ω_Λ, H₀, n_s, A_s).
2. **Kinematics:** redshift, distances, horizons, age, lookback.
3. **Thermal history:** radiation era, matter era, Λ era; BBN; recombination; reionization.
4. **CMB:** spectrum, anisotropies, polarization, acoustic physics, foregrounds.
5. **Primordial perturbations:** quantum origin, power spectra, transfer functions.
6. **Structure formation:** linear growth, halo mass function, N-body simulations, baryonic feedback.
7. **Inflation:** slow-roll, observables, reheating — model space → D48.
8. **Dark energy:** Λ, quintessence, parameterizations — microphysics → D48.
9. **Dark matter:** evidence chain, candidates overview — detection → D48.
10. **Observational probes:** CMB experiments, BAO, SNe Ia, weak lensing, Lyman-α, 21-cm, standard sirens, CMB lensing.
11. **Tensions:** H₀ (SH0ES vs Planck), S₈, other emerging discrepancies.
12. **Alternatives:** bouncing/ekpyrotic, string gas, varying constants, MOND-cosmology pointers → D48/D49.
13. **Fate of the universe:** Big Freeze, Big Rip, Big Crunch, vacuum decay.
14. **Speculative frontier:** multiverse, anthropic reasoning — Level D/E.
15. **Numerical/computational infrastructure:** Boltzmann codes (CLASS/CAMB), N-body codes, emulators.

The cross-referencing is structural: the Friedmann equations (branch 1) govern the thermal history (branch 3), which sets the initial conditions for perturbations (branch 5), which grow into structure (branch 6), which is probed by the observational programs (branch 10), whose parameter constraints feed back into the dark-sector questions (branches 7–9) and the tensions (branch 11). No branch is independent; the treatise's Part structure mirrors this dependency chain.

## 1.7 How to read this treatise

The notation, conventions, and epistemic-tagging scheme are fixed in the header block above and in plan/RECONNAISSANCE.md §5. Three reading rules follow from the corpus standards:

- **Equation tags.** Every numbered equation carries the form D33-m.k (Part m, equation k) for the equation index of Part 13. Unnumbered displayed equations are intermediate steps.
- **Evidence tags.** Every important claim carries (Level X; src: ...) per STANDARDS_ADDENDUM S2. Level A = established law or highly confirmed finding; B = strongly supported with extensive evidence; C = well-supported model with known limitations; D = active theoretical framework or hypothesis with partial evidence; E = speculative conjecture. Multiverse and speculative cosmology are explicitly Level D/E throughout; they are never presented as established physics.
- **Boundary tags.** Material owned by neighboring domains is cited, not re-derived: the FLRW metric and Friedmann equations (D17), the standard-siren method (D35), the dark-sector model space (D48), the quantum-gravity completion (D46/D47). Where a boundary is soft — e.g., inflation's slow-roll formalism (D33) versus its potential model space (D48) — the treatise states the observational consequences here and the field-theoretic machinery there.

The reader should also note the treatise's deliberate asymmetry: Parts 1–8 develop the established physics (ΛCDM and its observational foundations) in full technical detail; Parts 9–10 cover applications and advanced topics at survey level; Parts 11–14 provide the comparative, frontier, and critical synthesis; and Part 15 archives the bibliography. The speculative material — multiverse, anthropic reasoning, quantum cosmology — is confined to flagged Level D/E sections and never contaminates the established physics.

---

# PART 2 — COMPLETE HISTORICAL DEVELOPMENT

*(Part 2 spans §§2.1–2.14, ~8,000 words total. This installment covers §§2.1–2.5 — prehistory through Hubble's law and the distance-scale wars — ≈3,000 words; §2.6 onward begins in Installment 2.)*

## 2.1 Pre-scientific and early-modern cosmology

The earliest cosmologies were mythic and philosophical rather than physical, but they established the questions cosmology still asks: What is the structure of the world? Is it finite or infinite? Does it have a beginning? The Babylonian and Egyptian cosmologies placed Earth at the center of a finite, layered cosmos; the Greek philosophical tradition — Thales, Anaximander, Pythagoras — introduced naturalistic explanations, and Anaximander's "apeiron" (the boundless) is arguably the first Western infinite-universe concept (Level A for the historical record; src: Kragh [D33-B126]).

The dominant framework for two millennia was the **Aristotelian–Ptolemaic cosmos**: a finite, spherical universe centered on Earth, bounded by the sphere of fixed stars, with crystalline spheres carrying the Moon, Mercury, Venus, the Sun, Mars, Jupiter, Saturn, and the "fixed" stars in nested circular motion (Level A; src: Kragh [D33-B126]). This model was not merely descriptive; it was *physical* in the Aristotelian sense — the sublunary sphere was made of the four elements (earth, water, air, fire) with natural motions toward or away from the center, while the celestial spheres were made of a fifth element (quintessence) with eternal, perfect circular motion. The cosmology was inseparable from physics and metaphysics: a finite universe was required by the impossibility of actual infinity, and an eternal, unchanging cosmos was required by the perfection of the heavens (Level A; src: Kragh [D33-B126]).

The **Copernican revolution** (1543–1610) displaced Earth from the center but retained the finite spherical cosmos: Copernicus's *De revolutionibus* made the Sun the center of planetary motion, but the sphere of fixed stars remained the outer boundary, and the stars' lack of observable parallax was explained by their immensity rather than by the absence of a boundary (Level A; src: Kragh [D33-B126]). Galileo's telescopic observations (1609–1610) — the phases of Venus, the moons of Jupiter, the mountains on the Moon — destroyed the celestial-terrestrial distinction and the perfection of the heavens, but did not by themselves establish an expanding or infinite universe. The cosmological question — finite or infinite, static or dynamic — remained open until the nineteenth century (Level A; src: Kragh [D33-B126], Longair [D33-B127]).

## 2.2 The Newtonian universe

Newton's *Principia* (1687) provided the first mathematical cosmology: an infinite, static, Euclidean space filled with matter interacting by inverse-square gravity (Level A; src: Kragh [D33-B126]). Newton himself recognized the conceptual difficulty — an infinite uniform distribution of matter has no well-defined gravitational potential — and invoked a divine arrangement to keep the stars in equilibrium (Level A; src: Kragh [D33-B126]). The Newtonian cosmos was finite in mass-density but infinite in extent, static, and eternal — the "absolute space" of the *Scholium*.

The first quantitative challenge was **Olbers' paradox** (formulated 1823, though the problem was known earlier): if the universe is infinite, eternal, and uniformly filled with stars, every line of sight should terminate on a stellar surface, and the night sky should be as bright as the surface of the Sun (Level A; src: Kragh [D33-B126]). The paradox has three standard resolutions, all of which are partially correct: (i) the universe has a finite age, so light from distant stars has not had time to reach us; (ii) the universe is expanding, so distant light is redshifted and dimmed; and (iii) the universe is finite in extent. The modern resolution combines (i) and (ii): the observable universe is finite in age (~13.8 Gyr) and the expansion redshifts the radiation from distant sources by a factor (1+z) that grows without bound (Level A; src: Ryden [D33-B52], Weinberg [D33-B53]). The paradox is historically important because it was the first *quantitative* argument that the cosmos must be non-static or non-infinite — a conclusion Newtonian physics could not supply but which the expanding-universe solutions of general relativity would (Level A; src: [D33-B126]).

The nineteenth century also saw the first stellar-structure cosmology. **Kant's "island universes"** (1755) proposed that the Milky Way is one of many gravitationally bound stellar systems — a conceptual leap toward the galaxy as a cosmological object — though Kant had no observational evidence for external galaxies (Level A; src: Kragh [D33-B126]). **Herschel's star counts** (1780s–1810s) mapped the Milky Way's structure by counting stars in different directions, finding the Sun near the center of a flattened disk of stars — the first empirical map of the Galaxy's large-scale structure (Level A; src: Kragh [D33-B126]). And **Boltzmann's thermodynamic resolution** of Olbers' paradox (1890s) argued that the finite age and the absorption of starlight by intervening matter could account for the dark sky — a resolution that was physically incomplete (absorption re-radiates) but which correctly identified the thermodynamic character of the problem (Level A; src: Kragh [D33-B126]).

By 1900 the cosmological problem was sharpened but unresolved: Newtonian gravity allowed an infinite static universe but could not explain its stability or the dark night sky; Olbers' paradox demanded either finite age or expansion; and the "nebulae" — faint smudges now known to be external galaxies — were catalogued by Messier, Herschel, and later Dreyer but their nature (star clusters vs. external galaxies) was contested (Level A; src: Kragh [D33-B126], Longair [D33-B127]).

## 2.3 Nineteenth–early twentieth century foundations

The transition from Newtonian to relativistic cosmology was prepared by three developments: the recognition that "nebulae" might be external galaxies, the measurement of their radial velocities, and the theoretical availability of a new theory of gravity.

**The nebulae question.** By the early 1900s, spectroscopy had revealed that the "spiral nebulae" had spectra resembling stellar aggregates rather than gaseous clouds, and their radial velocities were systematically measured. Vesto Slipher at Lowell Observatory measured spectra of ~40 nebulae between 1912 and 1917, finding that most were *redshifted* — receding from us — with velocities up to ~1100 km s⁻¹ (the Andromeda nebula being a notable blueshifted exception) (Level A; src: Slipher [D33-B05]). Slipher's data were the first systematic evidence for large-scale cosmic motion, though their interpretation was unclear: a static universe could accommodate random velocities, but the systematic recession was suggestive (Level A; src: [D33-B05], Nussbaumer–Bieri [D33-B129]).

**Velocity–distance hints.** Before Hubble's 1929 paper, several astronomers had noted correlations between nebular distance and recession velocity. Wirtz (1918) and Lundmark (1924) found tentative velocity–distance relations using crude distance estimates; de Sitter's 1917 relativistic solution predicted a systematic redshift proportional to distance even in a *static* universe — an effect arising from the geometry of his solution rather than from expansion (Level A; src: de Sitter [D33-B06], Wirtz 1918, Lundmark 1924 via Kragh [D33-B126]). These hints were suggestive but not decisive because the distance scale was uncertain by factors of several (Level A; src: [D33-B126]).

**The Great Debate and the nature of the nebulae.** The question of whether the spiral nebulae were external galaxies or gas clouds within the Milky Way was settled only in 1920 by the "Great Debate" between Harlow Shapley (who argued for a single large Galaxy with the Sun far from the center) and Heber Curtis (who argued for island universes — external galaxies comparable to the Milky Way). The debate was inconclusive at the time because the decisive evidence — Cepheid variables in M31 proving its extragalactic distance — was not yet available; Shapley's distance scale placed M31 inside the Galaxy, Curtis's placed it outside (Level A; src: Kragh [D33-B126], Longair [D33-B127]). Hubble's 1924 detection of Cepheids in M31, and his 1929 distance–velocity relation, resolved the debate decisively in Curtis's favor: the nebulae were external galaxies, and the universe contained many "island universes" distributed through expanding space (Level A; src: Hubble [D33-B04], [D33-B129]). The resolution was one of cosmology's great examples of a question settled by a single decisive observation — the period–luminosity relation applied to a specific star in a specific galaxy — rather than by argument (Level A; src: [D33-B126]).

**The theoretical readiness.** Einstein's general relativity (1915) provided the first field equations capable of describing a dynamical cosmos; de Sitter's 1917 solution (with Λ and no matter) and Einstein's own 1917 static solution (with matter and Λ) showed that GR admitted cosmological solutions fundamentally different from Newtonian statics (Level A; src: Einstein [D33-B01], de Sitter [D33-B06]). The stage was set: GR provided the mathematics, Slipher provided the velocities, and the distance scale was the missing ingredient.

## 2.4 General relativity and the expanding universe

Einstein's 1917 paper "Kosmologische Betrachtungen zur allgemeinen Relativitätstheorie" introduced the cosmological constant Λ to allow a static, matter-filled universe — the only solution Einstein believed compatible with the observed stability of the cosmos (Level A; src: Einstein [D33-B01]). His model was a static three-sphere of constant radius, with Λ precisely tuned to balance gravitational attraction against a universal repulsion. The model was immediately recognized as unstable: any perturbation would cause the sphere to expand or contract, and there was no physical mechanism for the required fine-tuning (Level A; src: Kragh [D33-B126]).

Alexander Friedmann, a Russian meteorologist and mathematician, found the first *dynamical* solutions in 1922–24. His 1922 paper "Über die Krümmung des Raumes" gave a closed (positively curved) expanding universe; his 1924 paper extended this to open (negatively curved) and flat solutions. Crucially, Friedmann showed that the Einstein equations admit a one-parameter family of solutions — the scale factor a(t) evolving according to what we now call the Friedmann equations,

(ȧ/a)² = (8πG/3)ρ − kc²/a²,

with the cosmological constant optional (Level A; src: Friedmann [D33-B02]). The solutions are mathematically complete: for a given equation of state p = wρ, the scale factor evolves as a power law a ∝ t^(2/3(1+w)) in the matter- and radiation-dominated eras, and exponentially in the Λ-dominated era — the mathematical skeleton of the entire thermal history that Parts 4–7 will develop (Level A; src: [D33-B02], Weinberg [D33-B53]). Friedmann's work was mathematically complete but physically unappreciated for nearly a decade because it lacked an observational motivation — the expansion of the universe was not yet known (Level A; src: [D33-B126]).

Georges Lemaître, a Belgian physicist and Catholic priest, independently derived expanding-universe solutions and, crucially, connected them to observation. His 1927 paper (in French) gave the expanding-universe model and a linear velocity–distance relation with a constant of proportionality ~600 km s⁻¹ Mpc⁻¹ — the first quantitative estimate of what we now call the Hubble constant, derived from Slipher's velocities and his own distance estimates (Level A; src: Lemaître [D33-B03]). His 1931 English paper "The expanding universe" (MNRAS 91, 483–490) presented the model to the English-speaking world, and his companion 1931 paper in *Nature* ("The beginning of the world from the point of view of quantum theory") introduced the "hypothesis of the primeval atom" — the idea that the universe began from a dense initial state, a single quantum-like nucleus whose decay produced the expanding cosmos, an early formulation of what would become the Big Bang theory (Level A; src: Lemaître [D33-B03]). Lemaître's work was the first to make the expanding universe *physical* rather than merely mathematical: he showed that the redshifts were a Doppler-like effect of expansion, that the universe had a finite age (~10¹⁰ years in his estimate), and that the expansion was the observable consequence of a hot, dense beginning (Level A; src: [D33-B03], Nussbaumer–Bieri [D33-B129]).

The reception of these ideas was mixed. Friedmann's papers were read by few and cited by almost none until the 1930s; Lemaître's 1927 paper was published in a Belgian journal and its English translation did not appear until 1931; and Einstein's initial rejection of expanding solutions delayed the community's acceptance by nearly a decade (Level A; src: Kragh [D33-B126]). The delay was not merely sociological: without Slipher's velocities and Hubble's distances, the expanding solutions were mathematical curiosities, not physics. Cosmology's history is a case study in how a correct theory can lie dormant until the observational program catches up with it (Level A; src: [D33-B126]).

Einstein's acceptance of the expanding universe came in 1931–32, after Lemaître's correspondence and the mounting observational evidence. In a 1931 paper and a letter to Lemaître, Einstein acknowledged that the static solution was unstable and that the expanding solutions were the physically relevant ones; he abandoned the cosmological constant (though he would later call it his "greatest blunder" — a judgment now recognized as premature, since Λ returned in 1998) (Level A; src: Kragh [D33-B126]). The expanding universe was established as the standard cosmological model by the mid-1930s, though its physical implications — a hot early state, nucleosynthesis, a relic radiation background — were not yet understood (Level A; src: [D33-B126]).

## 2.5 Hubble's law and the distance scale

Edwin Hubble's 1929 paper "A relation between distance and radial velocity among extra-galactic nebulae" (PNAS 15, 168–173) established the linear distance–velocity relation that defines modern cosmology (Level A; src: Hubble [D33-B04]). Using Cepheid variables in M31 and M33 (observed by Hubble himself) and brightest stars in more distant nebulae, Hubble measured distances to ~24 nebulae out to ~2 Mpc and combined them with Slipher's velocities to find v ≈ H·d with H ≈ 500 km s⁻¹ Mpc⁻¹ — the first empirical determination of the expansion rate (Level A; src: Hubble [D33-B04], Nussbaumer–Bieri [D33-B129]). The discovery was revolutionary but its numerical value was wrong by a factor ~7: the true value is ~70 km s⁻¹ Mpc⁻¹, and the discrepancy arose almost entirely from systematic errors in the distance scale (Level A; src: [D33-B129], Brush [D33-B135]).

**The distance-indicator chain.** Hubble's distances rested on a chain of standard candles, each with its own systematic uncertainties: Cepheid variables (the primary indicator for nearby galaxies), RR Lyrae stars (for globular clusters and nearer galaxies), and "brightest stars" (for more distant systems). The chain was calibrated by the Cepheid period–luminosity relation, which Hubble had calibrated using only ~12 Cepheids in the Magellanic Clouds and M31 — a sample later shown to be contaminated by non-Cepheid variables and affected by unresolved companions (Level A; src: [D33-B129], Freedman et al. 2001 [D33-B121]). The distance scale was thus uncertain by factors of 2 or more, and the Hubble constant inherited this uncertainty (Level A; src: [D33-B129]).

**The Hubble constant wars.** The twentieth century saw a protracted debate over H₀ that mirrors modern tensions. In 1952, Walter Baade's revision of the Cepheid distance scale — based on his recognition that there are two populations of Cepheids with different period–luminosity relations — doubled the distances to external galaxies and halved H₀ to ~250 km s⁻¹ Mpc⁻¹ (Level A; src: Kragh [D33-B126], Longair [D33-B127]). In the 1950s–60s, Allan Sandage and others refined the distance scale further, bringing H₀ down to ~50–75 km s⁻¹ Mpc⁻¹, while Gérard de Vaucouleurs argued for higher values ~100 km s⁻¹ Mpc⁻¹ — the "Hubble wars" that persisted into the 1990s (Level A; src: Kragh [D33-B126]). The Hubble Space Telescope Key Project (2001) finally resolved the distance-scale ambiguity, measuring H₀ = 72 ± 8 km s⁻¹ Mpc⁻¹ using Cepheids, SNe Ia, and other indicators — a value consistent with modern measurements (Level A; src: Freedman et al. 2001 [D33-B121]). The modern tension between the local distance-ladder value (SH0ES: H₀ = 73.04 ± 1.04 km s⁻¹ Mpc⁻¹, Riess et al. 2022) and the early-universe CMB value (Planck: H₀ = 67.4 ± 0.5 km s⁻¹ Mpc⁻¹) is the direct descendant of this historical debate — the same distance-scale systematics, now at the percent level (Level A for both measurements; Level B for the >5σ discrepancy; src: Riess et al. 2022 [D33-B34], Planck 2018 VI [D33-B26], Verde–Treu–Riess [D33-B75]).

**Worked example — Hubble's 1929 data and the distance-scale revision.** Hubble's original data point for the Virgo cluster region: distance d ≈ 1.0 Mpc (his estimate), velocity v ≈ 500–1000 km s⁻¹. His derived Hubble constant H = v/d ≈ 500/1.0 ≈ 500 km s⁻¹ Mpc⁻¹ (Level A; src: Hubble [D33-B04]). Modern recalibration: the same Cepheid is ~2× farther (Baade's Population II correction), so d ≈ 2.0 Mpc and H ≈ 500/2.0 ≈ 250 km s⁻¹ Mpc⁻¹. Further refinements (Sandage, HST Key Project) brought the distance scale to its modern value, giving H₀ ≈ 70 km s⁻¹ Mpc⁻¹ — a factor ~7 lower than Hubble's original estimate, almost entirely from distance errors, not velocity errors (velocities were measured spectroscopically to ~5% accuracy even in 1929) (Level A; src: [D33-B129], [D33-B121]). **Unit check:** v in km s⁻¹, d in Mpc → H in km s⁻¹ Mpc⁻¹, the standard unit. Converting to SI: 1 km s⁻¹ Mpc⁻¹ = 1000 m s⁻¹ / (3.0857×10²² m) ≈ 3.24×10⁻²⁰ s⁻¹, so H₀ = 70 km s⁻¹ Mpc⁻¹ ≈ 2.27×10⁻¹⁸ s⁻¹. The Hubble time 1/H₀ ≈ 4.4×10¹⁷ s ≈ 14 Gyr, consistent with the age of the oldest stars (~13 Gyr) — a consistency check that would have been impossible with Hubble's original H = 500 (which gives 1/H ≈ 2 Gyr, younger than known stars, a contradiction that helped motivate the distance-scale revision) (Level A; src: [D33-B129], Kragh [D33-B126]).

**Figure 2.1 (schematic, described):** A chronological map of cosmology's development, 1917–1998, arranged as a horizontal timeline with four lanes: (i) theory (Einstein 1917 static → Friedmann 1922/1924 → Lemaître 1927/1931 → expanding universe accepted ~1931); (ii) observation (Slipher 1912–17 → Hubble 1929 → Baade 1952 distance revision → Sandage/de Vaucouleurs Hubble wars → HST Key Project 2001); (iii) thermal history (Gamow/Alpher–Herman 1948 BBN+CMB prediction → Penzias–Wilson 1965 detection → Dicke et al. interpretation → COBE 1992 anisotropies); (iv) acceleration (SNe Ia 1998 → Nobel 2011 → ΛCDM concordance 2000s → Planck precision era 2013–2018). The figure's purpose is to display the *convergence structure*: cosmology was born when GR's mathematical solutions, Slipher's velocities, and the distance-scale program forced a single expanding-universe picture, and was reborn when the CMB and SNe Ia independently confirmed the hot Big Bang and its acceleration.

**Hubble's synthesis and the role of Humason.** Hubble's 1929 paper was the culmination of a decade of work, much of it by his collaborator Milton Humason, whose spectroscopic measurements of faint nebulae provided the recession velocities for the most distant objects in Hubble's sample (Level A; src: Nussbaumer–Bieri [D33-B129]). Hubble's 1936 book *The Realm of the Nebulae* gave the definitive contemporary synthesis of the expanding universe, presenting the velocity–distance relation, the extragalactic distance scale, and the large-scale distribution of galaxies as a coherent picture — the first book-length treatment of observational cosmology (Level A; src: [D33-B129], Longair [D33-B127]). The book also documented the limitations Hubble himself recognized: the distance scale was uncertain, the "galactic" versus "extragalactic" nature of some objects was unclear, and the physical mechanism of the redshift was not understood — redshift was an empirical relation, not yet a consequence of general relativity's expanding solutions (Level A; src: [D33-B129]).

The historical narrative has its contested points. The priority of the expanding-universe discovery is disputed: Lemaître published first (1927), Friedmann derived the mathematics earlier (1922), and Hubble supplied the decisive observational demonstration (1929). The "Hubble–Lemaître law" nomenclature, adopted by the IAU in 2018, acknowledges both contributions (Level A; src: Nussbaumer–Bieri [D33-B129], Kragh [D33-B126]). The discovery of the accelerating expansion in 1998 was itself contested — the two teams (Supernova Cosmology Project and High-z Supernova Search Team) published independently within weeks, and the result was initially met with skepticism before being confirmed by WMAP, Planck, and independent probes (Level A; src: Riess et al. 1998 [D33-B28], Perlmutter et al. 1999 [D33-B29], Schmidt et al. 1998 [D33-B30]). And the steady-state theory (Bondi–Gold–Hoyle 1948) was a serious rival to the hot Big Bang until the CMB discovery effectively ended it — a reminder that cosmology's "established" models have been overturned before (Level A; src: Bondi–Gold–Hoyle [D33-B09]).

---

*Installment 1 ends at §2.5. Installment 2 continues Part 2 (§§2.6–2.14: the hot Big Bang takes shape, the CMB discovery, the quasar era and structure discovery, precision cosmology prehistory, the inflation revolution, the acceleration discovery, the precision era, the tension era, historiography and contested narratives) and begins Part 3 (Fundamental Concepts and Terminology, §§3.1–3.10).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VII — Astrophysics and Cosmology
CURRENT DOMAIN:        33 — Cosmology
CURRENT DOCUMENT ID:   PHYS-D33
CURRENT PART:          2 (historical development, through §2.5)
CURRENT CHAPTER:       Ch. 1–2 (Parts 1–2)
COMPLETED SECTIONS:    Blueprint; D33 reconnaissance; TOC/allocation (85k, 10 installments);
                       bibliography (135 entries); Part 1 complete (§§1.1–1.7);
                       Part 2 §§2.1–2.5 (prehistory → Hubble's law/distance scale)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 2 §§2.6–2.14 (~4,500 w); Parts 3–15 (see plan/TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: 7,245 of 85,000 target (~8.5%)
SOURCES CONSULTED:     Einstein 1917 [B01]; Friedmann [B02]; Lemaître [B03]; Hubble 1929 [B04];
                       Slipher [B05]; de Sitter 1917 [B06]; BGH steady state [B09];
                       Bondi–Gold–Hoyle [B09]; Kragh [B126]; Longair Cosmic Century [B127];
                       Nussbaumer–Bieri [B129]; Brush [B135]; Kennefick [B134];
                       textbooks Weinberg [B53], Ryden [B52], Dodelson–Schmidt [B51];
                       Planck 2018 [B26], Riess 2022 [B34], HST Key Project [B121],
                       Bullet Cluster [B19], DESI [B37]
EQUATIONS DOCUMENTED:  ρ_c = 3H²/(8πG) (verbal); 1+z = a₀/a (verbal); d_L = (1+z)²d_A
                       (verbal); Hubble law v = H·d with numbers (1929: ~500 km/s/Mpc,
                       modern: ~70; unit check km/s/Mpc → s⁻¹ ≈ 3.24×10⁻²⁰); Hubble time
                       1/H₀ ≈ 14 Gyr vs stellar ages ~13 Gyr
IMPORTANT CONCEPTS ESTABLISHED: cosmology vs astronomy distinction; cosmological
                       principle hierarchy (perfect/statistical/working); ΛCDM as
                       six-parameter model vs paradigm vs theory; FLRW scale factor;
                       cosmic contents (baryons/DM/DE/radiation/neutrinos/curvature);
                       six-parameter program {Ω_b h², Ω_c h², θ_MC, τ, ln(10¹⁰A_s), n_s};
                       Olbers' paradox and its resolutions; Copernican revolution;
                       Newtonian static universe; island universes; Herschel star counts;
                       Boltzmann thermodynamic Olbers resolution; Slipher redshifts;
                       de Sitter 1917 solution; Wirtz/Lundmark velocity-distance hints;
                       Einstein 1917 static model; Friedmann 1922–24 expanding solutions;
                       Lemaître 1927/1931 primeval atom; Einstein's 1931 acceptance;
                       Hubble 1929 distance-velocity relation; distance-indicator chain;
                       Cepheid period-luminosity calibration; Baade 1952 Population I/II
                       revision; Hubble constant wars (Sandage vs de Vaucouleurs);
                       HST Key Project 2001; Hubble–Lemaître law nomenclature
FIGURES DOCUMENTED:    Figure 2.1 — chronological map of cosmology 1917–1998
                       (theory/observation/thermal history/acceleration lanes, described)
WORKED EXAMPLES:       Hubble 1929 velocity-distance data → H ≈ 500 km s⁻¹ Mpc⁻¹;
                       Baade distance doubling → ~250; modern ~70; unit conversion
                       to s⁻¹ and Hubble-time consistency check (~14 Gyr vs ~13 Gyr stars)
CROSS-REFERENCES CREATED: D17 (GR foundations/FLRW metric), D16 (SR kinematics),
                       D31 (galaxies/ISM/AGN), D32 (stellar physics/BBN inputs),
                       D34 (BH probes), D35 (GW detection science), D42 (numerical
                       methods), D46/D47 (quantum/string cosmology), D48 (dark-sector
                       model space)
UNRESOLVED RESEARCH QUESTIONS: none blocking; dark-sector model space deferred to D48;
                       H0/S8 tensions to be developed in Parts 7/12
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D33-Inst-02.md — complete Part 2 (§§2.6–2.14:
                       hot Big Bang takes shape 1948; CMB discovery 1965; quasar era and
                       structure discovery; precision cosmology prehistory 1970s;
                       inflation revolution 1980–83; acceleration discovery 1998;
                       precision era 2000s; tension era 2010s–2020s; historiography)
                       then Part 3 (Fundamental Concepts & Terminology, §§3.1–3.10,
                       ~7,000 words planned for Inst-02: Part 2 remainder + Part 3 opening).
```
