---
title: "PHYSICS DOMAIN 23 — NUCLEAR PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D23-nuclear-physics/installments/PHYS-D23-Inst-08.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D23
department: "V — Quantum and Fundamental Physics"
domain_number: 23
domain_title: Nuclear Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "7,545 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 8 of 10 planned (see continuity record)"
academic_level: "Graduate/research monograph; prerequisites stated per section"
---
# PHYSICS DOMAIN 23 — NUCLEAR PHYSICS

```
DOCUMENT ID:            PHYS-D23
DEPARTMENT:             V — Quantum and Fundamental Physics
DOMAIN NUMBER:          23
DOMAIN TITLE:           Nuclear Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      7,545 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 8 of 10 planned (see continuity record)
ACADEMIC LEVEL:         Graduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–6 of this treatise (reaction/decay equations §5.4–§5.5, reaction/fission/fusion/decay models §6.2–§6.3, structure phenomena §7.1); quantum scattering theory, statistical mechanics, stellar astrophysics
PRIMARY SUBJECTS:       Reaction phenomena (elastic scattering and diffraction, inelastic and Coulomb excitation, compound-nucleus formation and statistical decay, direct reactions, transfer reactions and spectroscopic factors, fusion barrier penetration and capture versus complete fusion, heavy-ion collisions and nuclear matter); fission phenomena (PES evolution and saddle-to-scission dynamics, fragment mass/charge/energy distributions, prompt and delayed neutrons, ternary fission, spontaneous versus induced versus photofission); fusion phenomena (stellar burning pp chain/CNO/triple-α/advanced stages, Coulomb barrier and S-factor systematics, terrestrial confinement regimes); decay phenomena (α decay systematics and cluster radioactivity, β decay allowed/forbidden and β-delayed emission, γ decay isomeric transitions and internal conversion, spontaneous fission half-lives)
RELATED DOMAINS:        PHYS-D03, PHYS-D18, PHYS-D20, PHYS-D21, PHYS-D22, PHYS-D26, PHYS-D32, PHYS-D33, PHYS-D36, PHYS-D40, PHYS-D41, PHYS-D42, PHYS-D43, PHYS-D45
MATHEMATICAL REQUIREMENTS: Optical-model scattering amplitudes and diffraction; DWBA/ADWA T-matrix factorization; Hauser–Feshbach statistical decay; Hill–Wheeler penetrability; coupled-channels fusion; Gamow–Teller/Fermi β-decay operators and ft systematics; WKB tunneling for α and cluster decay; S-factor extrapolation; reactor kinetics for delayed neutrons
EXPERIMENTAL REQUIREMENTS: None assumed; measurement methods documented in Part 8
PRIMARY SOURCES:        Rutherford 1911; Geiger–Nuttall 1912; Chadwick 1932; Fermi 1933; Gamow 1928; Gurney–Condon 1928; Bethe–Weizsäcker 1935; Bohr–Wheeler 1939; Hill–Wheeler 1953; Hauser–Feshbach 1952; Feshbach–Porter–Thomas 1957; Gamow–Critchfield 1940; Caughlan–Fowler 1988; Keepin 1965; NUBASE2012; AME2020; ENDF/B-VIII.0; PREX-II 2021
SECONDARY SOURCES:      Blatt–Weisskopf; Bohr–Mottelson; Satchler; Vandenbosch–Huizenga; Fröbrich–Lipperheide; Hodgson; Krane; Wong; Evans; Heyde; Greiner–Maruhn; Nilsson–Ragnarsson; Preston–Bhaduri; Caurier et al.; Clayton; Savran et al.; Bortignon–Bracco–Broglia; Walker–Podolyák; RIPL-3; REACLIB; STARLIB
KNOWN LIMITATIONS:      Installments 9–10 pending; Parts 1–6 complete; Part 7 complete after this installment; Parts 8–15 incomplete
NEXT INSTALLMENT:       PHYS-D23-Inst-09.md (Part 8 Experimental Foundations & Measurement §§8.1–8.5, then Part 9 Applications §§9.1–9.6 if space permits)
```

**Installment:** 08 · **Parts covered:** Part 7 complete — §7.2 Reaction phenomena (§§7.2.1–7.2.7), §7.3 Fission phenomena (§§7.3.1–7.3.5), §7.4 Fusion phenomena (§§7.4.1–7.4.3), §7.5 Decay phenomena (§§7.5.1–7.5.4) · **Evidence classification:** Level A–E tags applied inline with source keys [D23-Bnn] per `plan/BIBLIOGRAPHY.md`.

---

# PART 7 (CONCLUSION) — REACTION, FISSION, FUSION, AND DECAY PHENOMENA

## Installment 8: What the models do — the phenomena themselves

*(Installment 7 covered structure phenomena of §7.1. This installment completes Part 7 with the process phenomena of §§7.2–7.5. Throughout, §7.2–§7.5 treat the *observable* mechanisms — the phenomena as measured — while Part 8 will treat how they are measured and Part 10 will treat their extreme frontiers.)*

## 7.2 Reaction phenomena

Where §7.1 asked what a nucleus *is*, §7.2 asks what happens when one nucleus meets another. The reaction mechanism — how the entrance-channel flux partitions among elastic, inelastic, transfer, compound, and direct channels — is the empirical core of nuclear reaction physics. Every subsection below is organized around a characteristic *signature*: the angular distribution, the excitation pattern, or the excitation-function shape that distinguishes the mechanism (Level B; src: [D23-B90]; [D23-B26]; [D23-B92]).

### 7.2.1 Elastic scattering and diffraction

Elastic scattering — *a* + *A* → *a* + *A* — is the most abundant and most informative channel because it requires no internal excitation. Its angular distribution is generated by the partial-wave series of §4.4.1: the scattering amplitude is a sum over *l* of the partial-wave amplitudes weighted by Legendre polynomials, and each partial wave *l* samples the potential at a characteristic radius *r* ~ *l*/(*k*+1)·ℏ (Level A; src: [D23-B26]; [D23-B92]). Two regimes are separated by the Coulomb barrier. **Above the barrier** (energies ≳ 50–100 MeV for medium systems), the nuclear phase shifts are large and the elastic angular distribution exhibits **Fraunhofer diffraction**: a series of oscillatory minima and maxima whose positions follow approximately *R*θ ≈ *n*λ, with *R* the nuclear radius and λ the reduced de Broglie wavelength — the direct nuclear analogue of optical diffraction from a black disk. The first diffraction minimum gives a radius determination competitive with electron scattering: for ¹²C + ¹²C at ~300 MeV, the diffraction pattern yields *R* ≈ 2.7–2.8 fm (Level B; src: [D23-B93]; [D23-B29]). **Below the barrier** and for charged particles at low energy, the Coulomb repulsion dominates and the cross section approaches the **Rutherford formula** dσ/dΩ = (*k*Z₁Z₂e²/4*E*_cm)²csc⁴(θ/2) of §5.4.1 — deviations from Rutherford at forward angles reveal the nuclear amplitude; the small nuclear correction at intermediate angles is the classic "optical-model interference" that maps the real part of the ion–ion potential (Level A; src: [D23-B90]; [D23-B92]).

The elastic channel is also the diagnostic for **reaction cross sections**: the reaction cross section σ_reac is extracted as the integrated difference between the measured elastic distribution and the Coulomb-only prediction, and it measures the total non-elastic flux — inelastic, transfer, and compound — without resolving them (Level B; src: [D23-B93]; [D23-B28]). Interaction cross sections measured on exotic beams (Tanihata et al.'s method) are reaction cross sections corrected for the Coulomb contribution, and they are the primary experimental route to matter radii of drip-line nuclei — the halo measurements of §7.1.6 rest on precisely this extraction (Level A; src: [D23-B50]; [D23-B93]). Elastic scattering thus plays a dual role: it is simultaneously a probe of the *optical potential* (all non-explicit channels absorbed into *W*) and of *ground-state structure* (radii, deformation lengths through the real potential) (Level B; src: [D23-B93]; [D23-B90]).

### 7.2.2 Inelastic excitation and Coulomb excitation

Inelastic scattering excites discrete states — rotations, vibrations, particle–hole excitations — and its cross sections are the primary spectroscopy tool for collective states. Two mechanisms dominate. **Nuclear inelastic scattering** proceeds through the same optical potential with the transition density ρ_tr(r) replacing the ground-state density: the deformation length δ = β_l *R* and the deformation parameter β_l are extracted directly from the measured cross sections, which for strong collective transitions can exceed the single-particle estimate by factors of 10–100 — the *collective enhancement* (Level A; src: [D23-B83]; [D23-B90]). The **Coulomb excitation** mechanism operates in the opposite regime: for heavy ions at bombarding energies *below* the Coulomb barrier, the electromagnetic field of the projectile is strong enough to excite low-lying collective states — especially E2 rotational transitions in deformed nuclei and E1 transitions in exotic nuclei — while the nuclei never come into nuclear contact. The Coulomb excitation cross section is calculable *exactly* from the known electromagnetic multipole operators and the classical trajectory of the relative motion, making it a **model-independent** probe of B(Eλ) transition probabilities and hence of deformation and charge radii (Level A; src: [D23-B90]; [D23-B83]). The condition for pure Coulomb excitation — bombarding energy well below the barrier and scattering angles outside the grazing angle — is enforced experimentally by the "safe-energy" criterion *E*_lab ≲ *V*_b·(1+*A*_p/*A*_t)·(some fraction); violation leads to nuclear interference that must be treated by coupled channels (Level B; src: [D23-B90]; [D23-B83]).

Coulomb excitation is the workhorse of exotic-beam spectroscopy: radioactive beams cannot be produced in quantities sufficient for traditional spectroscopy, but a single pass through a high-Z target (e.g., Pb or Au) at safe energy excites the giant dipole resonance and low-lying collective states with cross sections of millibarns to barns. Measurements of Coulomb-excitation cross sections on neutron-rich isotopes have mapped the evolution of deformation across shell closures — the onset of collectivity in the *N* = 20 and *N* = 28 islands of inversion of §7.1.2 is directly visible in enhanced B(E2) values — and have measured the pygmy dipole resonance strength that constrains neutron skins (Level B; src: [D23-B61]; [D23-B59]; [D23-B50]). A subtlety: Coulomb excitation measures *electromagnetic* transition strengths, which for E1 transitions in exotic nuclei are dominated by the neutron-skin oscillation and therefore carry the symmetry-energy information of §7.1.6 rather than purely structural information (Level B; src: [D23-B61]; [D23-B72]).

### 7.2.3 Compound nucleus formation and statistical decay; pre-equilibrium emission

The compound-nucleus picture of §6.2.2 — the nucleus as an equilibrated, memory-erased intermediate — produces its most characteristic phenomenological signature: **isotropic or weakly anisotropic angular distributions** in the center-of-mass frame and **cross sections that factorize** into formation and decay probabilities. The experimental test is the famous **Bohr independence hypothesis**: reactions leading to the same compound nucleus at the same excitation energy and angular momentum should populate exit channels identically regardless of entrance channel. Verified to within a few percent for light and medium nuclei across hundreds of entrance channels, the hypothesis fails measurably for heavy systems where direct and pre-equilibrium components leak memory of the entrance channel, and it fails systematically at low excitation where level densities are too sparse for statistical averaging (Level B; src: [D23-B26]; [D23-B92]; [D23-B40]).

The energy regime controls the mechanism balance. At incident energies below ~10 MeV per nucleon the compound process dominates; between ~10 and ~100 MeV per nucleon **pre-equilibrium emission** produces the continuum component of light-particle spectra — protons, deuterons, tritons, and α particles emitted before full equilibration, modeled by the exciton/GDH machinery of §6.2.2; above ~100 MeV per nucleon the reaction approaches the participant–spectator picture of heavy-ion collisions (§7.2.7) and the compound concept loses meaning (Level B; src: [D23-B92]; [D23-B103]; [D23-B48]). The compound nucleus's lifetime — τ ~ ℏ/Γ, from ~10⁻¹⁶ s for light systems to ~10⁻¹⁰ s for actinides at moderate excitation — spans the boundary between "direct" (10⁻²² s) and "statistical" (10⁻¹⁶–10⁻¹⁰ s), and the isotope shifts in lifetimes as function of excitation trace the transition from isolated resonances through the Ericson fluctuation regime to overlapping resonances (Level B; src: [D23-B92]; [D23-B26]).

### 7.2.4 Direct reactions: stripping, pickup, inelastic, and charge exchange

Direct reactions are the non-equilibrated complement of the compound process: the interaction time is too short for equilibration, the outgoing particle retains entrance-channel memory, and the angular distributions show **forward-peaked or diffractive patterns** rather than isotropy. The classic direct-reaction taxonomy, in order of increasing complexity, comprises (i) **inelastic scattering** to discrete states (one-step collective excitation), (ii) **stripping** — a nucleon transfers from projectile to target — and its inverse **pickup**, (iii) **charge-exchange** reactions (p,n) or (³He,t) that convert a proton to a neutron or vice versa and probe Gamow–Teller strength, and (iv) **knockout** reactions (p,2p), (e,e′p) that remove a single nucleon and measure spectroscopic factors and momentum distributions (Level A; src: [D23-B90]; [D23-B79]). The angular distributions of stripping/pickup reactions exhibit characteristic **diffraction-like oscillations** whose period is set by the momentum transfer and whose envelope is shaped by the optical potentials — the pattern that makes *l* and *j* assignment of the transferred nucleon possible (Level B; src: [D23-B90]; [D23-B85]).

Charge-exchange reactions deserve special mention because they are the only practical probe of Gamow–Teller β-strength at energies far from stability: the (p,n) reaction at ~100–200 MeV and ~0° scattering angle excites the same spin–isospin operator that governs β decay, and the measured cross sections calibrate the GT strength distributions needed for r-process β-decay rates (§7.5.2). The proportionality between charge-exchange cross section and B(GT) is established at the ~10–20% level after corrections for the isovector spin response; systematic studies on stable nuclei validate the method against known β strengths (Level B; src: [D23-B36]; [D23-B125]; [D23-B79]). The charge-exchange reaction is also the probe of choice for isobaric analog states — the isospin-forbidden-looking transitions that reveal isospin mixing in medium and heavy nuclei (Level B; src: [D23-B16]; [D23-B79]).

### 7.2.5 Transfer reactions and spectroscopic factors

Transfer reactions — (d,p), (p,d), (³He,α), (α,t), multi-nucleon transfers — are the sharpest single-particle probe in nuclear physics because a transferred nucleon carries the quantum numbers of its parent orbital. In the DWBA factorization of §6.2.3, the measured cross section is C²S times a kinematically determined single-particle cross section σ_sp computed from optical potentials; the extracted **spectroscopic factor** C²S is the probability that the target ground state contains the specific particle–hole configuration feeding the residual state. Systematic (d,p) and (p,d) measurements on stable nuclei established that C²S values cluster near shell-model predictions for single-particle states near closed shells but fall systematically lower — by the quenching factor of §6.2.3 — in open-shell and heavy systems (Level A for the systematic; Level B for the extraction method; src: [D23-B90]; [D23-B79]).

On radioactive beams, transfer reactions populate nuclei *beyond* the projectile: a neutron-rich beam like ³⁰Ne undergoing (d,p) or two-neutron transfer produces ³¹Ne, ³²Ne — isotopes inaccessible to direct production — extending spectroscopy along isotopic chains. The extracted spectroscopic factors map the evolution of single-particle strength across shell closures and are the experimental input that validates or refutes the shell-evolution calculations of §7.1.2: the disappearance of *N* = 20 magicity in ³¹Na–³⁴Si is confirmed by (d,p) measurements showing the pf-shell intruder strength at low excitation (Level B; src: [D23-B59]; [D23-B85]; [D23-B79]). Multi-nucleon transfer — up to 6–8 neutrons in damped collisions of actinides — extends the reach further but at the cost of selectivity: the populated states are statistical mixtures, and spectroscopic interpretation requires γ-ray coincidence to resolve individual transitions (Level B; src: [D23-B91]; [D23-B39]). The frontier problem is the **quenching puzzle** itself: whether the ~0.6 factor is a universal renormalization or a signal of missing correlations that varies with mass and excitation — the answer determines the reliability of all shell-model spectroscopic factors used in reaction rates (Level C; src: [D23-B79]; [D23-B90]).

### 7.2.6 Fusion: barrier penetration, capture versus complete fusion, and deep sub-barrier hindrance

The reaction phenomenology of §6.2.5 now viewed from the experimental side. Fusion cross sections σ_fus(*E*) show three regimes: **above-barrier** saturation toward the geometric limit π*R*²(1 − *V*_b/*E*), **near-barrier** exponential enhancement by channel coupling that can raise sub-barrier cross sections by orders of magnitude over the single-barrier prediction, and **deep sub-barrier** where the coupled-channels enhancement eventually fails and cross sections fall more steeply than theory — the **hindrance** phenomenon of §6.2.5 (Level B; src: [D23-B92]; [D23-B90]). The phenomenological content is the barrier distribution *D*(*E*) extracted from dσ/d*E*: coupled systems show multi-peak structures that enumerate the eigenbarriers of the channel space, and the lowest eigenbarrier can lie ~10–20% below the bare barrier for strongly coupled systems (Level A; src: [D23-B90]; [D23-B92]).

The critical experimental distinction for heavy systems is **capture versus complete fusion**: the dinuclear system can be captured over the barrier — forming a touching configuration — yet re-separate as quasifission fragments before equilibrating into a compound nucleus. Experimentally this is resolved by detecting evaporation residues (ERs) — the surviving compound-nucleus products after neutron emission — versus fission-like fragments; the ER cross sections for superheavy-element production can be 10⁴–10⁶ times smaller than the capture cross sections because quasifission dominates (Level A for the phenomenon; Level B for the magnitude; src: [D23-B39]; [D23-B91]). This capture–complete-fusion competition is the central obstacle to reaching the island of stability: optimal beam energies and projectiles are chosen to maximize ER yield, and the observed hot/cold fusion systematics — hot fusion with actinide targets vs cold fusion with Pb/Bi targets — reflect the balance between fusion barrier height and quasifission probability (Level B; src: [D23-B39]; [D23-B53]). For light systems relevant to stellar burning, the same physics appears as the Gamow-window penetrability of §7.4.2 — the S-factor is the phenomenological compression of all the barrier and structure physics into a slowly varying function (Level B; src: [D23-B34]; [D23-B125]; [D23-B126]).

### 7.2.7 Heavy-ion collisions: collective flow, multifragmentation, and the nuclear matter phase diagram

Above ~20–50 MeV per nucleon, heavy-ion collisions enter a regime where the mean-field reaction models of §6.2 fail: the collision time becomes comparable to the equilibration time, densities reach 2–3 times saturation, and the observables — collective flow, fragment production, particle ratios — map directly onto the **nuclear equation of state** (Level B; src: [D23-B75]; [D23-B74]). The experimental program has three pillars. **Collective flow**: the azimuthal anisotropy of emitted particles — directed flow *v*₁ and elliptic flow *v*₂ — measures the pressure gradients generated by the compressed, collectively expanding fireball; the magnitude of flow constrains the nuclear incompressibility *K*∞ ≈ 230–250 MeV and the momentum dependence of the mean field (Level B; src: [D23-B75]; [D23-B74]). **Multifragmentation**: at excitation energies of ~3–8 MeV per nucleon the expanding system breaks into many intermediate-mass fragments (IMFs) rather than two fission fragments; the fragment-size distribution shows a power-law component characteristic of a phase transition, and the **nuclear liquid–gas phase transition** — the coexistence of a dense liquid phase and a dilute gas phase of nucleons and light clusters — has been mapped experimentally by varying beam energy and system size, locating the critical point near *T* ≈ 15–18 MeV and ρ ≈ 0.3–0.4ρ₀ (Level B for the phase transition; Level C for the critical-point location; src: [D23-B75]; [D23-B74]). **Particle production and flow systematics**: the energy and system-size dependence of pion, kaon, and light-cluster yields calibrate the density reached and the symmetry-energy dependence of particle production — kaon and pion yields are the standard probes of the high-density symmetry energy relevant to neutron stars (Level B; src: [D23-B72]; [D23-B73]; [D23-B74]).

The connection to structure physics is the phase diagram itself: multifragmentation occupies the finite-temperature extension of the potential energy surfaces of §6.2.4 — the same shell and pairing energies that create fission barriers and shape isomers control the fragment yields and the isoscaling of fragment N/Z ratios. Modern analyses couple transport models (BUU/QMD/AMD) to statistical decay codes to predict IMF yields, and the agreement with data validates the underlying EOS constraints used for neutron-star matter (Level B; src: [D23-B75]; [D23-B74]; [D23-B72]).

## 7.3 Fission phenomena

Fission is where nuclear structure meets irreversible dynamics. §6.2.4 gave the models — the potential energy surface and TDGCM evolution — and the phenomena of §7.3 are what those models predict and what experiment measures: how the system traverses the barrier, what fragments emerge, how many neutrons they carry, and what distinguishes spontaneous, induced, and photofission (Level B; src: [D23-B91]; [D23-B22]).

### 7.3.1 Potential energy surface evolution and saddle-to-scission dynamics

The fission trajectory on the multidimensional PES of §6.2.4 proceeds through a sequence of stages with distinct timescales. **Barrier penetration** (for spontaneous fission, τ ~ 10⁻³–10⁹ years) is followed by **descent from saddle to scission** — the dynamical stage lasting ~10⁻²¹–10⁻²⁰ s during which the nucleus elongates, develops a neck, and the collective kinetic energy builds. At the **scission configuration** the neck ruptures and two fragments form; the total time from saddle to scission is ~1–5×10⁻²¹ s according to TDGCM and Langevin calculations (Level B; src: [D23-B91]; [D23-B22]). The fragment properties are largely determined *before* scission: the mass split is frozen by the shell structure of the nascent fragments at the outer barrier and saddle, while the total kinetic energy is set by the Coulomb repulsion at scission, TKE ≈ *Z*₁*Z*₂e²/*r*_scission, which for actinides gives ~170–200 MeV depending on fragment charge and scission distance (Level B; src: [D23-B91]; [D23-B23]).

The saddle-to-scission dynamics is the frontier of fission theory. TDGCM calculations on the Gogny D1S functional reproduce fragment mass distributions and TKE systematics without parameters, but the **scission point** itself — where the neck density falls below ~0.05–0.1 fm⁻³ — is treated phenomenologically, and the role of **dissipation** (energy loss from collective to intrinsic degrees of freedom) remains under debate: analyses of fragment kinetic energies and angular distributions suggest moderate dissipation (friction parameter β ~ 10²¹–10²² s⁻¹), while microscopic transport models predict weaker damping (Level B for dissipation existence; Level C for its magnitude; src: [D23-B91]; [D23-B22]; [D23-B58]). The pre-scission neutron and γ emission — particles evaporated during the saddle-to-scission descent — carry direct information about the timescale: measured pre-scission neutron multiplicities of ~0.5–1 per fission and pre-scission γ multiplicities of ~5–10 indicate a descent time of ~10⁻²⁰–10⁻¹⁹ s, longer than the pure collective estimate, supporting significant dissipation (Level B; src: [D23-B91]; [D23-B77]).

### 7.3.2 Fragment mass, charge, and energy distributions; shell effects in fragments

The fragment observables — mass yield Y(*A*), charge yield Y(*Z*), total kinetic energy TKE(*A*), and neutron multiplicity ν(*A*) — are the fingerprint of the PES. For actinides the mass distribution is **asymmetric**: the heavy fragment peaks near *A* ≈ 138–144 and the light near *A* ≈ 92–100, with the complementary split near *A*_H + *A*_L = *A*_CN; the asymmetry is a shell effect — the heavy fragment is driven toward the doubly magic region around ¹³²Sn (*Z* = 50, *N* = 82) while the light fragment compensates with its own shell structure (Level B; src: [D23-B91]; [D23-B23]). The **charge distribution** is narrower than the mass distribution because charge equilibration between the nascent fragments is faster than mass equilibration; the most probable charge follows the unchanged-charge-density rule *Z*/*A* ≈ constant with a small charge polarization toward symmetry (Level B; src: [D23-B91]).

The mass distribution evolves with excitation: neutron-induced fission of ²³⁵U shows a symmetric component growing with incident neutron energy, washing out the asymmetric peaks by ~20–30 MeV excitation; spontaneous fission of heavy actinides and transfermium elements shows increasingly symmetric or even symmetric-peaked distributions as *Z* increases — the trend toward symmetric fission in superheavies is understood as the approaching Businaro–Gallone transition where the liquid-drop PES loses its asymmetric minimum (Level B; src: [D23-B91]; [D23-B39]). For exotic neutron-rich nuclei produced at radioactive-beam facilities, fission fragment yields probe shell structure far from stability: measurements at ISOLDE and GSI of fission of neutron-rich Rb, Cs, and even heavier species show anomalous fragment distributions that trace new shell closures and the quenching of *N* = 82 in very neutron-rich fragments — a direct experimental window into shell evolution at the drip lines (Level B; src: [D23-B39]; [D23-B59]).

**Figure 9** (description): Fission fragment mass-yield curves. Horizontal axis: fragment mass number *A* (range ~70–160); vertical axis: independent fission yield (log or linear scale, arbitrary units). Three curves are shown for ²³⁵U + thermal neutron (compound nucleus ²³⁶U*): (a) the asymmetric distribution with twin peaks at *A* ≈ 95 and *A* ≈ 140 and a symmetric valley at *A* ≈ 118 suppressed by ~2 orders of magnitude; (b) the same system at higher excitation (~20 MeV neutron energy) showing the symmetric component growing; (c) spontaneous fission of a transfermium nucleus (e.g., ²⁵⁶Fm) showing a nearly symmetric single peak. Annotations mark the doubly magic fragment shell ¹³²Sn (*Z* = 50, *N* = 82) driving the heavy peak, the Businaro–Gallone transition toward symmetric fission at high *Z*, and the complementary light-fragment peak near *A* ≈ 95.

### 7.3.3 Prompt neutrons and delayed neutrons

Each fission produces on average **ν_p ≈ 2.4–2.5 prompt neutrons** for thermal-neutron fission of ²³⁵U (total ν ≈ 2.43 including delayed; the prompt component is ~2.4), emitted within ~10⁻¹⁴–10⁻¹⁶ s of scission from the accelerated fragments — the neutrons are evaporated from the fragments' high excitation (~10–20 MeV above their particle thresholds) as the fragments fly apart (Level A; src: [D23-B91]; [D23-B77]). The prompt-neutron energy spectrum is approximately Maxwellian with temperature *T* ≈ 1.3–1.5 MeV (mean energy ~2 MeV), slightly hardened by the fragment velocity boost in the lab frame; the multiplicity ν_p(*A*) varies with fragment mass — heavy fragments emit more neutrons because they are more neutron-rich and more excited — producing the characteristic sawtooth dependence of ν on fragment mass (Level B; src: [D23-B91]; [D23-B77]).

**Delayed neutrons** are emitted not at scission but in the β-decay chains of the neutron-rich fission fragments: a fragment undergoes β⁻ decay to a state *above* its neutron separation energy, which then emits a neutron. The delayed-neutron emission probability *P*_n per fission is small (~0.0065 for ²³⁵U thermal — about 0.65% of fissions produce a delayed neutron) but its **time distribution is long** — half-lives from ~0.01 s to ~55 s — because the β decays are slow compared with prompt emission. The six delayed-neutron precursor groups identified by Keepin have half-lives approximately 55.7 s, 22.0 s, 6.6 s, 2.3 s, 0.61 s, and 0.23 s, corresponding to precursors ⁸⁷Br, ¹³⁷I, ⁹⁰Br, ⁸⁸Br, ⁸⁶As, and ⁹⁵Y respectively (with the heaviest contributing most); the group structure is the basis of reactor kinetics because delayed neutrons dominate the **effective** neutron generation time (Level A; src: [D23-B77]; [D23-B44]).

**Worked example — delayed versus prompt neutron importance in ²³⁵U thermal fission.** (Level A for the nuclear data; Level B for the reactor-kinetics interpretation; constants CODATA 2022 [D23-B102], NUBASE2012 [D23-B44].)

The evaluated values for thermal-neutron-induced fission of ²³⁵U are: prompt neutron multiplicity ν_p ≈ 2.43 (including the small delayed contribution to the total ν ≈ 2.43–2.45 depending on evaluation; use ν_total ≈ 2.43, ν_delayed ≈ 0.0065, so ν_prompt ≈ 2.42); delayed neutron fraction β ≈ 0.0065 (i.e., ~0.65% of fission neutrons are delayed). For a thermal reactor the neutron generation time differs enormously between the two components: prompt neutrons appear with the fission timescale τ_f ~ 10⁻⁸–10⁻⁷ s (the mean time between fissions per neutron in a thermal system), while delayed neutrons appear with effective decay constant λ_d ≈ 0.08 s⁻¹ corresponding to a mean delayed-neutron emission time τ_d ≈ 1/λ_d ≈ **12.5 s** (the six-group weighted average of the precursor half-lives: Σ a_i/λ_i with precursor abundances a_i; the longest group, T½ ≈ 55.7 s, dominates the tail). The **effective neutron generation time** is

$$\ell_{\mathrm{eff}} = (1-\beta)\ell_p + \beta\,\ell_d \approx \ell_p + \beta(\ell_d - \ell_p),$$

with ℓ_p ~ 10⁻⁴–10⁻³ s (thermal neutron lifetime) and ℓ_d ~ 12 s: for β = 0.0065, ℓ_eff ≈ 10⁻³ + 0.0065×12 ≈ **0.079 s** — roughly 80× longer than the prompt-neutron generation time of ~10⁻³ s. This is why a thermal reactor is controllable: without delayed neutrons the neutron population would respond on millisecond timescales; the delayed fraction stretches the response to ~0.1 s, giving operators and control rods time to respond. The unit check: β is dimensionless, ℓ_p and ℓ_d in seconds, so ℓ_eff is in seconds — consistent. (The exact ℓ_eff depends on the precursor group constants and the reactor's neutron lifetime; the order-of-magnitude result β·ℓ_d ~ 0.08 s is robust.)

### 7.3.4 Ternary fission and charged-particle emission

In addition to the two main fragments, a small fraction (~0.2–0.4% of fissions) produces a **third light charged particle** — most commonly an α particle (~90% of ternary events), but also protons, tritons, and occasionally ⁶He or ¹⁰Be — emitted preferentially perpendicular to the fission axis. Ternary fission arises because the α particle can be preformed at the scission configuration as a cluster (the same α-clustering physics as §7.1.9 and §7.5.1) and escapes through the neck region; the ternary α energy is ~10–20 MeV, much higher than normal α decay because it is accelerated by the fragment Coulomb fields (Level B; src: [D23-B91]; [D23-B77]). The mass and charge distributions of ternary fragments carry information about the scission configuration and the neck dynamics — the ternary α multiplicity correlates with fragment mass asymmetry and TKE, supporting models in which the α is emitted from the neck between the two heavy fragments (Level B; src: [D23-B91]). Ternary fission is also the mechanism of **beta-delayed ternary fission** in very neutron-rich actinides, where the β-decay daughter undergoes fission with ternary emission — a process studied for its role in r-process fission recycling (Level B; src: [D23-B39]; [D23-B36]).

### 7.3.5 Spontaneous versus induced versus photofission

Fission proceeds through three experimentally distinct entrances. **Spontaneous fission** is quantum tunneling through the fission barrier from the ground state: for actinides the half-lives span an enormous range — ²³⁸U T½_SF ~ 8×10¹⁵ yr (negligible vs its α decay), ²³⁹Pu ~ 2.4×10⁴ yr, ²⁴⁰Pu ~ 1.2×10¹¹ yr, ²⁵²Cf ~ 2.6 yr — scaling exponentially with *Z*²/*A* and the barrier penetrability (Level A; src: [D23-B44]; [D23-B91]). **Induced fission** — neutron, proton, or heavy-ion induced — proceeds over or through the barrier with cross sections determined by the entrance-channel transmission and the Hauser–Feshbach decay competition between fission and neutron/γ emission; the ²³⁵U(n,f) cross section is ~585 barns for thermal neutrons (the famous 1/v behavior below ~1 eV) and drops to ~1–2 barns at ~1 MeV (Level A; src: [D23-B47]; [D23-B48]). **Photofission** — fission induced by γ absorption — proceeds through the giant dipole resonance: the γ excites the GDR (~10–15 MeV for actinides), which decays preferentially by neutron emission but has a fission branch of ~1–10% depending on the nucleus; photofission cross sections are ~10–100 mb near the GDR peak (Level B; src: [D23-B62]; [D23-B91]). The three entrances populate the same compound nucleus at different excitation and angular momentum, and the **fission probability** P_f = Γ_f/Γ_total as a function of excitation — the ratio of fission width to total width — is the key quantity that determines whether a compound nucleus fissions or decays by particle emission; for actinides P_f approaches unity at high excitation (~20–30 MeV) while for lighter nuclei P_f remains small because the fission barrier exceeds the neutron separation energy (Level B; src: [D23-B91]; [D23-B22]).

## 7.4 Fusion phenomena

§7.4 treats fusion as a *phenomenon* — the nuclear burning that powers stars and (aspirationally) terrestrial reactors. The models of §6.2.5 give the machinery; here the focus is the astrophysical and technological consequences (Level B; src: [D23-B95]; [D23-B34]).

### 7.4.1 Stellar burning: pp chain, CNO cycle, triple-α, and advanced stages

The fusion reactions that power stars are the same barrier-penetration processes as §7.2.6 but at energies far below the Coulomb barrier — the Gamow window of §5.4.4 where the exponentially suppressed tunneling probability balances the exponentially falling Maxwellian tail. In the Sun's core (*T* ~ 1.5×10⁷ K, *kT* ~ 1.3 keV), the pp chain dominates because the CNO cycle's higher Coulomb barrier (*Z* = 6,7 vs *Z* = 1) makes it ~10³–10⁴ times slower at solar temperatures despite its faster rate at higher temperatures (Level A; src: [D23-B32]; [D23-B95]). The pp chain converts four protons to ⁴He in three branches (pp-I, pp-II, pp-III) with different neutrino signatures; the bottleneck is the weak p + p → d + e⁺ + ν reaction with its ~10¹⁰-year timescale, which is why the Sun burns slowly (Level B; src: [D23-B32]; [D23-B33]).

The **CNO cycle** dominates in more massive stars (*M* ≳ 1.3*M*⊙) where *T* ≳ 1.8×10⁷ K: the catalytic cycle uses C, N, and O nuclei as catalysts, and its rate is proportional to the catalyst abundance rather than the pp bottleneck — the CNO cycle is therefore a *primary* energy source whose rate directly measures stellar metallicity, and it is the basis of the CNO neutrino problem resolved by SNO (Level A; src: [D23-B32]; [D23-B33]). The **triple-α process** produces carbon and oxygen in helium burning: ⁴He + ⁴He ⇌ ⁸Be (unstable, T½ ~ 10⁻¹⁶ s), then ⁸Be + ⁴He → ¹²C* (the Hoyle state at 7.654 MeV) → ¹²C + 2γ. The Hoyle state's existence — predicted by Hoyle in 1954 and confirmed in 1957 — is the fine-tuning that makes carbon production possible: without the resonance at just the right energy, the triple-α rate would be ~10⁸ times slower and essentially no carbon would form (Level A; src: [D23-B121]; [D23-B122]; [D23-B95]). Advanced burning stages — carbon, neon, oxygen, silicon burning — proceed through sequences of α captures and photodisintegrations ending at ⁵⁶Ni, the most tightly bound nucleus per nucleon (Level B; src: [D23-B95]; [D23-B33]).

### 7.4.2 Coulomb barrier and tunneling; S-factor systematics

The astrophysical fusion rate is controlled by the penetrability through the Coulomb barrier: the cross section σ(*E*) = *S*(*E*)·exp(−2πη)/*E*, where *S*(*E*) is the slowly varying astrophysical S-factor that removes the dominant exponential dependence and η = *Z*₁*Z*₂e²/(ℏ*v*) is the Sommerfeld parameter (Level A; src: [D23-B34]; [D23-B125]; [D23-B126]). The reaction rate in a stellar plasma is the Maxwellian average

$$\langle \sigma v \rangle = \sqrt{\frac{8}{\pi\mu(kT)^3}}\int_0^\infty S(E)\,E\,e^{-2\pi\eta}e^{-E/kT}\,dE,$$

and the integrand peaks at the Gamow energy *E*₀ = 1.22(*Z*₁²*Z*₂²*A*T*⁹... )^1/6 — the standard form *E*₀ ≈ 0.122 (*Z*₁²*Z*₂²*A*T*₆⁹)^{1/6} MeV with *A* the reduced mass in amu and *T*₆ the temperature in 10⁶ K — where the tunneling probability and the Maxwellian population balance (Level B; src: [D23-B34]; [D23-B95]). The S-factor systematics encode the nuclear structure: S(*E*) is roughly constant for non-resonant reactions but shows resonant peaks (e.g., the 0.45 MeV resonance in ¹²C(α,γ)¹⁶O, the subthreshold 7.12 MeV state) and threshold effects that must be measured or calculated; the recommended rates in REACLIB and STARLIB compile these S-factors for ~80,000 reactions relevant to nucleosynthesis (Level B; src: [D23-B125]; [D23-B126]).

The practical challenge is extrapolation: laboratory measurements reach down to ~50–200 keV for light systems but stellar energies are ~10–100 keV for CNO and ~20–30 keV for the pp chain — the extrapolation from the lowest measured energy to the Gamow peak spans factors of 2–10 in energy and relies on theory (R-matrix, effective field theory, or microscopic models) to constrain S(*E*) at unmeasured energies (Level B; src: [D23-B125]; [D23-B126]; [D23-B34]). For heavier systems the problem is worse: the *s*-process neutron captures and the *r*-process (n,γ)/(γ,n) rates depend on γ strength functions and level densities of §6.3 rather than on charged-particle tunneling, and their uncertainties — sometimes factors of 10–100 for exotic nuclei — are the dominant uncertainty in r-process abundance predictions (Level B; src: [D23-B36]; [D23-B37]; [D23-B125]; [D23-B126]).

### 7.4.3 Terrestrial fusion regimes

Terrestrial fusion — if achieved — would use the same nuclear physics but at vastly different conditions: laboratory energies of ~10–100 keV (near the Gamok window but not identical to stellar conditions), densities ~10²⁰ times higher than stellar cores, and confinement times ~10⁸ times shorter. The physics inputs are the same S-factors and barrier penetrabilities, but the engineering regimes differ: **magnetic confinement** (tokamak/stellarator, cross-ref D36) confines a ~10–20 keV deuterium–tritium plasma at densities ~10²⁰ m⁻³; **inertial confinement** (laser-driven implosion, cross-ref D36) compresses fuel to ~1000× solid density for ~10⁻¹⁰ s; **electrostatic confinement** (fusors, IEC) achieves the highest temperatures but lowest densities and has never approached break-even (Level B; src: [D23-B110] historical context; physics inputs per D36). The nuclear-physics requirements — the D-T cross section peaking at ~64 keV with σ ≈ 5 barns, the Lawson criterion relating *nτT* to ignition, and the tritium breeding ratio — are documented as physics inputs only here; the plasma physics, confinement, and engineering belong to PHYS-D36 (Level B; src: [D23-B47]; [D23-B103]).

## 7.5 Decay phenomena

The decay phenomena of §7.5 are the spontaneous transformations of §3.2 and §5.5 viewed as *physics processes*: the tunneling, phase-space, and selection-rule mechanisms that determine which nuclei decay, how fast, and by what mode (Level B; src: [D23-B44]; [D23-B13]).

### 7.5.1 α decay systematics and cluster decay

α decay is the paradigmatic tunneling decay: the α particle (⁴He nucleus) preforms at the nuclear surface (§6.3), tunnels through the Coulomb+centrifugal barrier, and emerges with the Q-value shared between α and recoil. The Geiger–Nuttall law of §5.5.1 — log T½ = *a* + *b*/√*E*_α — organizes the systematics over ~30 orders of magnitude in half-life from ~10⁻⁶ s (superheavy α emitters) to ~10¹⁰ yr (²³⁸U), with the slope *b* ∝ *Z*_daughter/√*E*_α encoding the barrier penetrability (Level A; src: [D23-B2]; [D23-B13]; [D23-B14]). The α-decay chain systematics — the sequence of α decays from actinides down to stability — trace the valley of stability and provide the only experimental data on the masses and structure of superheavy nuclei beyond direct mass measurements (Level B; src: [D23-B44]; [D23-B53]).

**Cluster decay** generalizes α emission to heavier clusters: the emission of ¹⁴C from ²²³Ra (discovered 1984), ²⁰O, ²³F, ²⁴Ne, ²⁸Mg, and ³⁴Si from heavy actinides — nuclei where Q_cluster > 0 but the Coulomb barrier is too high for prompt emission, leaving spontaneous cluster decay as the only channel. The decay constant follows the same WKB penetrability with a cluster preformation factor P_cluster ~ 10⁻¹⁰–10⁻¹⁵ — vastly smaller than P_α ~ 10⁻³–10⁻² because the heavier cluster has much lower preformation probability; the Geiger–Nuttall systematics extend to cluster decay with a steeper slope reflecting the higher *Z* of the cluster (Level B for the phenomenon; Level C for preformation factors; src: [D23-B91]; [D23-B13]; [D23-B94]). The observed cluster-decay branches — e.g., ²³⁴U → ²⁰⁶Pb + ²⁸Mg with T½ ~ 10²⁶ yr and branch ~10⁻¹⁰ — are so rare that only a handful of cluster emitters are known, all in the actinide region where shell effects stabilize the daughter nucleus (the doubly magic or near-magic daughter is the key structural driver) (Level B; src: [D23-B91]; [D23-B44]).

### 7.5.2 β decay: allowed/forbidden transitions and β-delayed emission

β decay — the weak-interaction conversion of a neutron to a proton (β⁻) or vice versa (β⁺) with emission of an electron/positron and neutrino — is governed by Fermi's theory with the phase-space factor *f* and the nuclear matrix element. The comparative half-life *ft* = *f*·T½ classifies transitions: allowed (Δ*J* = 0,±1, no parity change, log *ft* ~ 3.5–6) dominated by Fermi and Gamow–Teller operators; first-forbidden (Δ*J* = 0,±1,±2 with parity change, log *ft* ~ 6–9); higher-forbidden (~9–13). The superallowed 0⁺→0⁺ Fermi transitions — e.g., ¹⁰C, ¹⁴O, ³⁴Cl, ⁵⁰Mn, ⁵⁴Co decays — are the precision probes of the weak interaction: their *ft* values test conserved vector current (CVC) and determine the *V*_ud CKM matrix element, which combined with *V*_us and *V*_ub tests CKM unitarity (Level A; src: [D23-B124]; [D23-B4]).

The **Gamow–Teller quenching** of §6.3 — *g*_A^eff ≈ 0.9–1.0 vs free *g*_A ≈ 1.27 — is the central systematic uncertainty in GT strength predictions for r-process β-decay rates and β-delayed neutron emission probabilities; modern QRPA calculations on HFB/EDF ground states (FRDM+QRPA, RIPL-3) predict the full B(GT;*E*_x) distributions but carry ~30–50% uncertainties in the absolute normalization (Level B for the systematics; Level C for the quenching origin; src: [D23-B79]; [D23-B124]; [D23-B103]).

**β-delayed neutron emission** (β-delayed n) is the phenomenon where the β-decay daughter is populated above its neutron separation energy and emits a neutron: the probability *P*_n = Σ BR_β(*i*)·*P*_n(*i*) of §5.4.5 — crucial for reactor kinetics (§7.3.3) and r-process decay paths. Near the neutron drip line essentially *all* β decays are delayed-neutron emitters, and the competition between β-delayed n, β-delayed 2n, and direct neutron emission determines the r-process path: the waiting-point nuclei at *N* = 50, 82, 126 shell closures β-decay with *P*_n ~ 10–100%, and the resulting neutron emission feeds back into the r-process flow (Level B; src: [D23-B36]; [D23-B37]; [D23-B44]; [D23-B103]). β-delayed proton and α emission occur near the proton drip line and in proton-rich isotopes, providing the only access to their structure (Level B; src: [D23-B44]).

### 7.5.3 γ decay: isomeric transitions, internal conversion, and giant resonance decay

γ decay — electromagnetic de-excitation of nuclear states — spans fourteen orders of magnitude in transition probability, from prompt γ rays (E1, E2, M1 transitions with T½ ~ 10⁻¹⁵–10⁻⁹ s) to isomeric transitions (highly forbidden E3, E4, E5 transitions with T½ ~ µs to years). The transition rate is given by the Weisskopf single-particle estimate Γ_W ∝ *E*γ^{2*L*+1}·*B*(σ*L*), where the reduced transition probability B(σ*L*) is the structure input — collective states have B(E2) ~ 100–1000 W.u. (Weisskopf units) while single-particle states have ~1 W.u., and the isomeric hindrance arises when the transition requires a high multipolarity or a *K*-forbidden change (§7.1.8) (Level A; src: [D23-B83]; [D23-B60]).

**Internal conversion** (IC) is the competing process where the nuclear de-excitation energy is transferred directly to an atomic electron rather than emitted as a γ photon: the conversion coefficient α(*L*) = Γ_IC/Γ_γ depends on multipolarity, transition energy, and atomic number (*Z*), and for low-energy, high-*L*, high-*Z* transitions IC dominates — e.g., the 2.3 keV M1 transition in ²²⁹Th has α ~ 400, making it an almost pure conversion transition with a 7 µs half-life used in nuclear clocks (Level B; src: [D23-B83]; [D23-B44]). The total decay rate is Γ_tot = Γ_γ(1 + α_tot), and the measured half-life gives Γ_γ only after IC correction — a systematic that must be applied in all precise γ-decay measurements (Level A; src: [D23-B44]; [D23-B96]).

Giant resonances decay by γ emission to the ground state and by particle emission to the continuum: the GDR's γ-decay branch is ~1–10% of its total width (the rest is neutron/proton emission), and the γ-decay probability is directly related to the γ strength function of §6.3 through detailed balance — measuring the γ-decay branch of the GDR constrains the γ strength function at the GDR energy, which is an input to Hauser–Feshbach calculations (Level B; src: [D23-B62]; [D23-B82]). The **Mössbauer effect** — recoilless γ absorption/emission in solids — exploits the tiny nuclear recoil to achieve natural-linewidth γ spectroscopy, providing the most precise measurements of nuclear level energies and hyperfine interactions; it is the basis of Mössbauer spectroscopy in condensed matter and the precision test of gravitational redshift (Level A; src: [D23-B78]).

### 7.5.4 Spontaneous fission half-lives and cluster radioactivity

Spontaneous fission competes with α decay and β decay in heavy nuclei, and its half-life is determined by the barrier penetrability of §6.2.4: T½_SF spans ~10⁻⁵ s (very heavy transfermium) to ~10¹⁶ yr (light actinides). The SF systematics follow the Bohr–Wheeler fissility parameter *x* and the shell corrections — nuclei near deformed shell closures have longer SF half-lives, while those near the Businaro–Gallone transition (symmetric fission region) fission faster (Level B; src: [D23-B91]; [D23-B22]). The **cluster radioactivity** of §7.5.1 is the rarest decay mode: ~10 known emitters, all actinides, with half-lives 10¹⁵–10²⁷ yr and branching ratios 10⁻⁹–10⁻¹⁶ relative to α decay — the "radioactivity" is so slow that it was discovered only in 1984 (Level A; src: [D23-B91]; [D23-B13]). The unified description — α decay, cluster decay, and fission as tunneling through a barrier whose shape depends on the decay coordinate — is one of the great unifying pictures of nuclear decay physics (Level B; src: [D23-B91]; [D23-B13]).

### 7.5.5 Synthesis: the decay-mode landscape

The four decay subsections above assemble into a coherent map of how nuclei transform. **α decay and cluster decay** dominate the proton-rich side of the chart where Q_α > 0 and the Coulomb barrier permits tunneling on observable timescales — the Geiger–Nuttall systematics compress all α emitters onto a single line whose slope encodes the daughter charge. **β decay** dominates the neutron-rich side, with the allowed/forbidden classification and ft systematics organizing the rate spectrum; near the drip lines it competes with direct neutron/proton emission. **γ decay** is universal — every excited state de-excites electromagnetically — but is usually fast enough to be invisible except for isomers and the competition with particle emission in compound nuclei. **Spontaneous fission** is confined to the heaviest systems where the fissility parameter *x* approaches unity; it competes with α decay in a region of the chart where both half-lives span tens of orders of magnitude (Level B; src: [D23-B44]; [D23-B91]; [D23-B13]). The decay-mode boundaries in the chart of nuclides — where one mode gives way to another — are determined by the Q-value landscape of §3.2 and the barrier heights of §5.5, and their experimental mapping is one of the achievements of evaluated nuclear data (NUBASE2012, AME2020) that underpins all of nuclear physics (Level A; src: [D23-B44]; [D23-B45]; [D23-B49]).

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    V — Quantum and Fundamental Physics
CURRENT DOMAIN:        23 — Nuclear Physics
CURRENT DOCUMENT ID:   PHYS-D23
CURRENT PART:          7 COMPLETE; Parts 8–15 pending
CURRENT CHAPTER:       Part 7 complete; Parts 8–15 pending
COMPLETED SECTIONS:    Part 1 §§1.1–1.6 (Inst-01); Part 2 §§2.1–2.9
                       (Inst-02); Part 3 §§3.1–3.6 (Inst-03); Part 4
                       §§4.1–4.7 (Inst-04–05); Part 5 §§5.1–5.6
                       (Inst-05–06); Part 6 §§6.1–6.4 (Inst-06–07);
                       Part 7 §§7.1–7.5 (Inst-07–08)
CURRENT INSTALLMENT:   PHYS-D23-Inst-08.md (this document)
NEXT INSTALLMENT:      PHYS-D23-Inst-09.md (Part 8 Experimental
                       Foundations & Measurement §§8.1–8.5, then
                       Part 9 Applications §§9.1–9.6 if space permits)
ACTUAL WORDS TO DATE:  60,199 (cumulative through Inst-08: 52,654 + 7,545)
EVIDENCE KEYS CITED THIS INSTALLMENT: B2,B4,B13,B14,B16,B22,B23,B26,
                       B28,B29,B32,B33,B34,B36,B37,B39,B40,B44,B45,B47,
                       B48,B49,B50,B53,B58,B59,B60,B61,B62,B72,B73,B74,
                       B75,B77,B78,B79,B82,B83,B85,B90,B91,B92,B93,B94,
                       B95,B96,B102,B103,B110,B121,B122,B124,B125,B126
NEW EQUATIONS DOCUMENTED: Maxwellian reaction-rate integral
                       ⟨σv⟩ = √(8/πμ(kT)³)∫S(E)E e^(−2πη)e^(−E/kT)dE
                       (§7.4.2); effective neutron generation time
                       ℓ_eff = (1−β)ℓ_p + βℓ_d (§7.3.3 worked example);
                       Gamow energy E₀ ≈ 0.122(Z₁²Z₂²AT₆⁹)^(1/6) MeV
                       (§7.4.2); total γ-decay rate Γ_tot = Γ_γ(1+α_tot)
                       (§7.5.3); P_n = Σ BR_β·P_n(i) applied to r-process
                       waiting points (§7.5.2)
IMPORTANT CONCEPTS ESTABLISHED: elastic scattering diffraction and
                       reaction cross sections; Coulomb excitation as
                       model-independent B(Eλ) probe; Bohr independence
                       hypothesis and its limits; pre-equilibrium vs
                       compound emission energy regimes; direct-reaction
                       taxonomy (stripping/pickup/charge-exchange/knockout);
                       spectroscopic factors and the quenching puzzle;
                       capture vs complete fusion and quasifission;
                       deep sub-barrier fusion hindrance; heavy-ion
                       collective flow and nuclear liquid-gas phase
                       transition; fission saddle-to-scission dynamics
                       and pre-scission particle emission; fragment
                       mass/charge/TKE distributions and shell effects;
                       prompt (~2.4) vs delayed (6-group, β≈0.0065)
                       neutrons; ternary fission; photofission via GDR;
                       stellar pp chain/CNO/triple-α/advanced burning;
                       S-factor extrapolation and REACLIB/STARLIB;
                       terrestrial fusion regimes (magnetic/inertial/
                       electrostatic, cross-ref D36); Geiger–Nuttall
                       systematics; cluster radioactivity (¹⁴C, ²⁰O,
                       ²⁴Ne, ²⁸Mg, ³⁴Si emitters); β-decay ft systematics
                       and superallowed 0⁺→0⁺ Fermi transitions; CKM
                       unitarity via V_ud; Gamow–Teller quenching;
                       β-delayed n/p/α emission; internal conversion
                       coefficients and Mössbauer effect; SF half-life
                       systematics
CROSS-REFERENCES CREATED: D36 (plasma confinement physics for §7.4.3);
                       D32 (stellar sites and r-process for §7.4–7.5);
                       D33 (neutrino physics via superallowed β decay
                       and CNO neutrinos); D40/D43 (medical/reactor
                       applications of isomers and delayed neutrons);
                       D41/D42 (QRPA methods and evaluated data);
                       D45 (ENDF/RIPL nuclear data standards)
UNRESOLVED RESEARCH QUESTIONS: spectroscopic factor quenching origin;
                       deep sub-barrier fusion hindrance mechanism;
                       fission scission-point treatment and dissipation
                       magnitude; cluster preformation factors; g_A
                       quenching in QRPA; S-factor extrapolation to
                       stellar energies; γ strength function at low
                       energies; island of stability location;
                       multifragmentation critical-point parameters;
                       r-process waiting-point β-decay rates
KNOWN ERRORS REQUIRING REVIEW: none flagged; all in-text citations use
                       keys verified in plan/BIBLIOGRAPHY.md
EXACT NEXT GENERATION TASK: Write PHYS-D23-Inst-09.md — Part 8
                       Experimental Foundations & Measurement
                       §§8.1–8.5: nuclear spectroscopy instruments
                       (Penning traps, storage rings, HPGe/clover/GRETINA-
                       AGATA, charged-particle and neutron detectors, β
                       spectrometers), radii and moments measurements
                       (electron scattering, muonic atoms, isotope shifts,
                       PREX), radioactive beam facilities and methods
                       (ISOL vs in-flight, Coulomb excitation, knockout,
                       transfer/deep-inelastic), data evaluation
                       (ENSDF/NuDat/AME2020/NUBASE2012, ENDF/B-VIII.0,
                       RIPL-3/TENDL/JENDL, evaluation methodology), and
                       experimental frontiers (FAIR, FRIB, HIE-ISOLDE,
                       RAON, storage-ring mass measurements, γ factories).
                       Estimated ~5,000 words; then Part 9 Applications
                       §§9.1–9.6 if space permits (~4,000 words).
```
