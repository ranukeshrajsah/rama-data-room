---
title: "PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D35-gravitational-physics/installments/PHYS-D35-Inst-08.md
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
ACTUAL WORD COUNT:      7,110 (this installment per `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installment 8 of 40 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–3 §§1.1–3.8; post-Newtonian bookkeeping
                        (§3.5); linearized gravity and TT gauge (§3.6);
                        IMR paradigm and chirp (§3.8); general relativity
                        at working level
PRIMARY SUBJECTS:       Post-Newtonian and post-Minkowskian approximations as
                        concepts; parameterized post-Newtonian (PPN) metric as
                        concept with γ/β preview; detector-type taxonomy
                        (interferometry, resonant mass, pulsar timing, atom
                        interferometry); standard sirens and absolute
                        distances; terminology distinctions (strain vs
                        amplitude, chirp vs total mass, redshift vs distance,
                        WEP vs SEP, multipole hierarchy); common-misconceptions
                        catalog — Part 3 close-out
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D16, PHYS-D17, PHYS-D31,
                        PHYS-D32, PHYS-D37, PHYS-D42, PHYS-D44, PHYS-D48
MATHEMATICAL REQUIREMENTS: Dimensional analysis; order-of-magnitude scaling;
                        Fourier-domain strain estimates; unit conversions
                        (arcseconds, megaparsecs, Hz)
EXPERIMENTAL REQUIREMENTS: Conceptual descriptions of ground/space
                        interferometers, resonant-mass detectors, pulsar timing
                        arrays, and atom-interferometric detectors; published
                        sensitivity figures at statement level
PRIMARY SOURCES:        Poisson & Will (B59); Will (B60); Weinberg (B61);
                        Landau & Lifshitz (B62); Maggiore Vol. 1 (B56);
                        Blanchet review (B66); Will review (B68)
SECONDARY SOURCES:      MTW (B58); Damour review (B67); Sathyaprakash &
                        Schutz (B82); detector references B83–B93, B95–B96,
                        B100–B107
KNOWN LIMITATIONS:      Installments 9–40 pending; Parts 4–15 incomplete; PPN
                        parameter catalog here is concept-level preview — full
                        treatment deferred to Part 6 §6.6; detector taxonomy
                        gives sensitivities at statement level only (Part 8
                        details); misconceptions catalog is pedagogical, not
                        exhaustive
NEXT INSTALLMENT:       PHYS-D35-Inst-09.md (Part 4 §4.1–4.5 as word budget
                        permits: STF tensor algebra; linearized GR wave
                        equation and retarded Green's function; gauge fixing
                        and residual gauge; multipole STF formalism; retarded
                        potentials — per continuity record)
```

**Installment:** 08 · **Parts covered:** Part 3 §3.9.1–3.9.2 (PN and PPN approximations as concepts) + §3.10.1 (detector-type taxonomy) + §3.11.1 (standard siren) + §3.12.1 (terminology distinctions) + §3.13.1 (misconceptions catalog) — **Part 3 complete** · **Evidence classification:** as Installments 1–7 — **A** measured/observed; **B** strongly supported theory; **C** accepted inference/indirect or textbook-level; **D** model-dependent or partial-evidence; **E** speculative. Stage-2-verified corrections now in the bibliography (B54, B55, B77, B89, B94, B96) are citable; only B89 retains a residual Stage-2 page/DOI flag and remains uncited.

---

# PART 3 — FUNDAMENTAL CONCEPTS AND TERMINOLOGY (concluded)

This installment closes Part 3. Having established the objects, history, and physical vocabulary of gravitational physics, we now fix the *approximation frameworks* — post-Newtonian and post-Minkowskian series as concepts, and the parameterized post-Newtonian metric as a concept — then complete the conceptual survey of detectors, cosmological applications, terminology, and misconceptions. Everything here is at the statement/concept level; the mathematical machinery (STF tensors, Green's functions, multipole expansions in full) is deferred to Part 4, and the experimental detail is deferred to Part 8.

## 3.9 Approximation frameworks as concepts

### 3.9.1 The post-Newtonian approximation as a concept

The **post-Newtonian (PN) approximation** is the statement that, for gravitationally bound systems moving slowly compared with light, every observable quantity can be expanded as a power series in the small parameter $
ε \sim GM/(c^2 r) \sim v^2/c^2$ introduced in §3.5.1 — the *Newtonian limit* being the zeroth order [Level B; B59, B61, B66]. The framework is not a theory of its own: each PN order is a controlled truncation of Einstein's equations, exact in principle at any finite order but practically limited by the asymptotic nature of the series (§3.5.2).

Three conceptual points deserve emphasis. First, the PN framework has *two sectors*: **conservative** terms (integer PN orders) that describe reversible orbital dynamics, and **dissipative** terms (half-integer orders) that describe radiation reaction — the back-reaction of emitted gravitational waves on the source [Level B; B64, B66]. Second, the framework's *domain of validity* is defined not by the formal series but by physics: the near-zone condition $r \ll \lambda_{GW}$ (the source must be small compared with the radiation wavelength), the weak-field condition $
ε \ll 1$, and the slow-motion condition $v \ll c$ [Level B; B56, B59]. When any of these fails — near merger, for ultra-relativistic encounters, or for strongly self-gravitating bodies — the PN series must be resummed (EOB, B36, B37) or abandoned for numerical relativity (B38, B39). Third, the PN framework is *complementary* to the post-Minkowskian expansion, which expands in powers of $G$ at fixed velocity rather than in $v/c$; the two are related by double expansion, and modern high-precision work (through 4PN/5PN in places) routinely combines them [Level B; B59, B66, B67].

The practical meaning for a physicist: "post-Newtonian" is a *regime label*, not a model. Saying "the binary's orbit is described at 3.5PN" means the phase and amplitude are computed to $(v/c)^7$ accuracy including radiation reaction to $(v/c)^5$ — a statement about error control, not about a different theory [Level B; B66].

A useful way to hold the concept is to think of PN theory as GR's *perturbation theory about flat space*. Just as quantum electrodynamics is organized as an expansion in the fine-structure constant $\alpha$, gravitational two-body dynamics is organized as an expansion in $\varepsilon \sim v^2/c^2$: each order adds Feynman-diagram-like contributions (in the modern effective-field-theory formulation, literally graviton-loop diagrams) that are finite, calculable, and — up to the practical limits of the expansion — systematically improvable [Level B; B66]. The analogy is imperfect but instructive: just as QED's series is asymptotic and must be truncated at finite order, so is PN theory; just as QED's lowest-order result (the Coulomb potential) is exact for static problems, so is Newtonian gravity exact for static, weak-field problems. The difference is that gravity's coupling is not dimensionless — $G$ has dimensions — so the expansion parameter involves both velocity and field strength, which is why the PN bookkeeping tracks $(v/c)^{2n}$ rather than a pure coupling constant [Level B; B59, B66].

### 3.9.2 The PPN formalism as a concept

If the PN expansion is GR's own approximation scheme, the **parameterized post-Newtonian (PPN) formalism** is the framework that asks a different question: *what would the weak-field, slow-motion limit look like if gravity were not exactly GR?* Introduced systematically by Will and Nordtvedt (B21), the PPN formalism writes the most general metric for a weak-field, slow-motion system consistent with conservation laws, in terms of a set of dimensionless parameters that measure deviations from GR [Level B; B59, B60, B68].

The two most famous parameters are **γ** (gamma) and **β** (beta), which enter the metric components $g_{00}$ and $g_{ij}$ at order $1/c^2$: γ measures how much space curvature is produced by unit mass (it controls light deflection and Shapiro delay), while β measures nonlinearity in the superposition of gravitational fields (it controls perihelion advance beyond the linear term). In GR, $\gamma = \beta = 1$ and all remaining PPN parameters vanish; in Nordström's scalar theory, for example, the metric differs in ways that the parameters expose [Level B; B60, B63].

The formalism's power is that it turns *tests of gravity* into *measurements of numbers*. Each PPN parameter has an observational channel — γ from light deflection and the Cassini ranging test (B14), β from lunar laser ranging (B17, B20), preferred-frame parameters from pulsar timing and solar-system dynamics, and so on — and the experimental program of Part 8 is essentially the program of constraining these parameters toward their GR values [Level B; B60, B68]. As of the research cutoff, the headline constraints are $|\gamma - 1| \lesssim 2.3\times10^{-5}$ from Cassini (B14) and $|\beta - 1| \lesssim 10^{-4}$–$10^{-5}$ from LLR analyses (B17; the precise bound depends on which parameters are fit simultaneously — Level C for the exact number), with several other parameters constrained at comparable or better levels [Level B for the program; C for current numerical bounds pending the full Part 6 catalog].

Two cautions frame the concept. First, the PPN formalism is a *metric* expansion — it assumes the gravitational field is weak and motion slow, which is why it is powerful for solar-system and some binary-pulsar tests but blind to strong-field phenomena; for those, one needs the strong-field PPN extensions or direct waveform comparison [Level B; B60]. Second, PPN parameters are *coordinates-independent combinations* only after fixing gauge conventions — the formalism is carefully constructed so that the parameters are physically meaningful, but interpreting an individual parameter without its companions can mislead [Level B; B60, B68]. The complete parameter catalog (ten parameters in the classic formulation, with modern extensions) is deferred to Part 6 §6.6; here the concept suffices: PPN is the Rosetta stone that translates "is GR right?" into "what are the numbers?"

It is worth stating explicitly what PPN is *not*. It is not a theory of gravity — it is a *parameterization* of the weak-field limit of any metric theory that respects the assumed symmetries (conservation laws, local Lorentz invariance, optional preferred-frame effects). A specific alternative theory (Brans–Dicke, f(R), Einstein-aether) *predicts* values for the PPN parameters; the experimental program then tests those predictions. This is why the PPN formalism is the natural bridge between "test GR" and "test alternatives": rather than building a separate experimental program for each theory, one measures the parameters and reads off which theories survive [Level B; B60, B68]. The converse also holds: a theory that predicts PPN parameters indistinguishable from GR in the weak field may still differ dramatically in the strong field — which is why GW observations of compact binaries provide tests that PPN alone cannot [Level B; B60].

## 3.10 Detector-type taxonomy

The frequency-band table of §3.7.1 listed detector *concepts*; this subsection fixes the *taxonomy* — the four physical mechanisms by which gravitational waves are actually measured, and the design trade-offs that assign each mechanism to its band.

### 3.10.1 The four detector classes

**Laser interferometry.** The dominant modern class. Two (or more) test masses are held in free fall at the ends of perpendicular arms; a gravitational wave changes the proper arm lengths differentially, and the phase shift of light circulating in the arms converts the strain $h = \Delta L/L$ into an interference signal [Level A; B91, B92]. Ground-based interferometers — LIGO (Hanford/Livingston), Virgo, and KAGRA — operate at 10–10⁴ Hz with arm lengths of 3–4 km and sensitivities reaching strain amplitude spectral densities near $10^{-23}\ \mathrm{Hz}^{-1/2}$ in the audio band [Level A; B91, B92, B93]. The approved LIGO–India observatory will extend the network's sky coverage and duty cycle [Level B for the project; B102]. Space-based interferometers — LISA (adopted by ESA in 2025 for a ~2035 launch), the Chinese Taiji and TianQin missions — replace the arms with free-flying spacecraft separated by millions of kilometres, opening the millihertz band where massive black-hole binaries, extreme-mass-ratio inspirals, and Galactic binaries live [Level A for mission status; B86, B87, B103, B104]. Third-generation concepts — the Einstein Telescope (B88), Cosmic Explorer (B89, Stage-2 citation flag pending), and DECIGO (B90) — aim to deepen ground sensitivity and open the decihertz band.

The interferometer's design is governed by a fundamental trade-off between *arm length* and *noise*. Longer arms give larger absolute displacements $\Delta L = hL$ for the same strain, but they also increase the susceptibility to seismic noise (ground) and require more laser power to maintain fringe contrast; shorter arms are easier to stabilize but measure smaller displacements. Ground interferometers solve this with power recycling and Fabry–Pérot cavities that effectively multiply the arm length by the cavity finesse (~10³–10⁴), while space interferometers use million-kilometre arms to reach the millihertz band where the required displacement sensitivity is far less demanding [Level B; B87, B91]. The noise budget is correspondingly different: ground detectors fight seismic noise at low frequency, thermal noise in the suspensions and coatings at mid frequency, and quantum (shot) noise at high frequency; space detectors must suppress residual acceleration noise from solar radiation pressure, thermal effects, and thruster noise to the femto-g level — the challenge that LISA Pathfinder (B86) was designed to retire [Level B; B86, B87].

**Resonant-mass detectors.** The original Weber concept (B95): a massive metal bar (or sphere) whose fundamental acoustic mode is excited when a passing wave's frequency matches the bar's resonance; strain is read out as vibration amplitude via piezoelectric or inductive transducers. The bandwidth is narrow (tens of Hz around the resonance, or a few modes for spheres), but the concept is simple, robust, and operates at cryogenic temperatures to suppress thermal noise. The Italian AURIGA detector and the earlier NAUTILUS established the cryogenic-bar technology that reached competitive narrowband sensitivity in the 1990s–2000s; none currently operates as a primary observatory, but the resonant-mass lineage directly informed interferometer noise analysis and remains a candidate for narrowband follow-up [Level A for the detectors' existence and status; B95, B96].

The resonant-mass concept is worth understanding because it is the *minimal* GW detector: a single massive object whose mechanical eigenfrequency is driven by the wave's tidal strain. The sensitivity is limited by the bar's quality factor $Q$ (how many cycles the oscillation persists), its mass (larger mass = larger displacement for the same strain), and its temperature (thermal noise $\propto \sqrt{k_B T}$). Cryogenic bars reached temperatures of ~0.1 K and strain sensitivities of ~$10^{-20}$ in narrow bands — competitive with early interferometers but limited by the narrow bandwidth that prevented chirp detection [Level B; B95, B96]. The spherical-mass variant (AURIGA used a bar; sphere proposals like AURIGA-NAUTILUS lineage targeted omnidirectional sensitivity with multiple modes) illustrates how mode structure determines directional response — a resonant mass couples preferentially to waves polarized along its axis, so a single bar has a quadrupolar antenna pattern similar in spirit to an interferometer's but fixed in space [Level B; B96].

**Pulsar timing arrays (PTAs).** The galaxy itself becomes the detector. Millisecond pulsars are extraordinarily stable clocks; a passing nanohertz gravitational wave perturbs the pulse arrival times by a characteristic quadrupolar spatial pattern — the **Hellings–Downs correlation** (B30) — which distinguishes a gravitational-wave background from any single-clock noise source. PTAs are sensitive to $10^{-9}$–$10^{-7}$ Hz, the band of supermassive black-hole binaries and early-universe backgrounds. As of the research cutoff, NANOGrav 15-yr (B50), EPTA DR2 (B52), InPTA DR1 (B53), PPTA DR2 (B107), and the combined IPTA DR2 (B54) analyses all report evidence consistent with a common-spectrum process whose spatial correlations follow the Hellings–Downs curve, interpreted most plausibly as a supermassive-binary background but with the spectral index and amplitude still being characterized — a Level C/D interpretation question resolved in Part 12 [Level A for the datasets and the statistical detections; Level C/D for the astrophysical interpretation].

The PTA measurement principle deserves a sentence of precision. A pulsar is a rotating neutron star whose radio beam sweeps past Earth with extraordinary regularity; the pulse arrival times (TOAs) are fitted to a timing model that accounts for the pulsar's spin-down, astrometric position, and interstellar dispersion. A gravitational wave passing between the pulsar and Earth adds a redshift perturbation $\delta z(t) = \frac{1}{2}\hat n^i \hat n^j \Delta h_{ij}$ (where $\hat n$ is the propagation direction) that appears as correlated residuals across the array. The Hellings–Downs curve is the *predicted* angular correlation of these residuals for an isotropic stochastic background — it is not a fit parameter but a signature: any detection that reproduces it is strong evidence for a GW origin, while a common-spectrum process without the spatial correlation would indicate a noise systematic [Level B; B30]. The current PTA evidence is precisely this: the common-spectrum process is detected, and the Hellings–Downs correlation is present but at modest significance — hence "evidence for" rather than "detection of" in the strictest sense, though the community consensus treats it as a GW background detection [Level A for the statistical results; Level C for the interpretation].

**Atom interferometry.** The youngest class: clouds of laser-cooled atoms in free fall serve as test masses whose wave-packet phase accumulates the metric perturbation directly; baselines of hundreds of metres to kilometres (ground) or thousands of kilometres (space constellations) target the decihertz band — the "gap" between ground interferometers and LISA where intermediate-mass binaries and early stellar-mass inspirals may be loudest. Concepts include MAGIS/ZAIGA-type terrestrial detectors and the proposed ELGAR space mission [Level B for the concepts; B83, B84, B85]. No atom-interferometric GW detection has been reported as of the cutoff; sensitivity projections remain model-dependent (Level C/D) [Level C; B83–B85].

The atom-interferometer concept exploits a genuinely quantum measurement: atoms are split into superpositions that travel along two paths for ~seconds, accumulating a phase $\Delta\phi = \mathbf{k}_{eff}\cdot\Delta\mathbf{x}$ where $\mathbf{k}_{eff}$ is the effective wavevector of the laser pulses and $\Delta\mathbf{x}$ is the differential displacement. Because atoms are in free fall and have no mechanical suspension, they are immune to the seismic and suspension thermal noise that limit ground interferometers at low frequency — but they are limited by laser phase noise, atom shot noise (finite atom number), and the difficulty of maintaining coherence over long baselines [Level B; B83, B84]. The decihertz band is scientifically attractive because it is where intermediate-mass black-hole binaries ($10^2$–$10^5\,M_\odot$) and the early inspiral of stellar-mass binaries would appear — a band that neither ground interferometers (seismic wall below ~10 Hz) nor LISA (arm-length rolloff above ~1 Hz) can reach [Level B; B85, B90].

The taxonomy's logic is one of *test-mass physics and baseline*: interferometers use macroscopic mirrors and kilometre-to-AU baselines for 10⁻⁴–10⁴ Hz; resonant masses use acoustic eigenmodes for narrowband audio coverage; PTAs use neutron stars themselves as clocks for nHz; atom interferometers use quantum superpositions for the decihertz gap. Each class trades bandwidth against sensitivity against technical risk — and the field's strategy is deliberately multi-band (§3.7.1).

## 3.11 Standard sirens

### 3.11.1 Absolute distances without a distance ladder

A **standard siren** is a gravitational-wave source whose luminosity distance $D_L$ can be read directly from the waveform, independent of any cosmic distance ladder [Level B; B46, B82]. The mechanism has two ingredients, both already introduced. First, the *amplitude* of the measured strain scales as $h \propto \mathcal{M}_c^{5/3} f^{2/3}/D_L$: the chirp mass $\mathcal{M}_c$ is measured to high precision from the frequency evolution $\dot f_{GW}$ (§3.8.1), so the unknown $D_L$ is the only remaining scale in the amplitude [Level A for the method's use in analyses; B46]. Second, if an electromagnetic or statistical redshift $z$ is also obtained, the pair $(D_L, z)$ traces the Hubble diagram directly — $D_L(z) = (c/H_0)\int_0^z dz'/E(z')$ — yielding a measurement of the Hubble constant $H_0$ that bypasses the traditional Cepheid–supernova ladder entirely [Level B; B46, B82].

The proof of principle was GW170817 (B43, B44): the first binary-neutron-star merger with a confirmed electromagnetic counterpart (GRB 170817A and the kilonova AT 2017gfo) yielded $D_L \approx 40\ \mathrm{Mpc}$ from the GW amplitude and $z \approx 0.0098$ from the host galaxy NGC 4993, giving $H_0 = 70^{+12}_{-8}\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$ — consistent with both the early- and late-universe values, and a demonstration that the method works [Level A; B46]. Subsequent dark-siren analyses (no EM counterpart; using galaxy catalogs or population priors to infer redshift statistically) have multiplied the sample and begun to compete with traditional $H_0$ measurements [Level B/C; B82, B47–B49].

The concept's limitations are as instructive as its successes. The distance measurement is *degenerate with inclination*: the observed strain amplitude depends on the binary's orbital inclination through the antenna-pattern-weighted combination of $h_+$ and $h_\times$ (§3.6.2), so $D_L$ and inclination must be fit jointly — for a single detector this inflates the distance uncertainty substantially, while a detector network and higher-order waveform modes break the degeneracy [Level B; B80, B81]. The method also assumes the waveform's absolute amplitude calibration is correct — a statement that is itself tested through detector calibration campaigns [Level B; B91]. And the cosmological inference depends on the source-frame vs detector-frame distinction: the waveform chirps at the *redshifted* masses $m_i(1+z)$, so source-frame parameters require knowing $z$ — which is exactly what the EM counterpart supplies [Level B; B46]. Standard sirens are therefore not a shortcut around cosmology but a new, complementary probe — one whose systematic errors (calibration, selection, population modeling) are the subject of Parts 9 and 12.

Two refinements complete the concept. First, **dark sirens**: when no EM counterpart is identified, the redshift can be inferred statistically by cross-correlating the GW sky localization with galaxy catalogs — each galaxy in the localization volume contributes a candidate redshift weighted by its luminosity and the binary's expected host demographics; the resulting $D_L$–$z$ pairs are noisier but vastly more numerous, and hierarchical population models combine them with the bright-siren events [Level B; B82, B47–B49]. Second, the method's *cosmological reach* is limited by the detector horizon: current ground interferometers see stellar-mass binaries to $z \lesssim 0.5$–$1$ for the loudest events, while LISA will see massive-black-hole binaries to $z \sim 10$–$20$ — the regime where dark energy dominates and the $D_L(z)$ relation is most sensitive to $w$ [Level B/C; B87, B82]. The standard siren is thus not a single technique but a *family* of methods — bright, dark, and population-level — whose precision improves with each observing run and each new detector [Level B].

## 3.12 Terminology distinctions

Gravitational-wave physics has developed a vocabulary in which similar-sounding terms carry distinct technical meanings. This subsection fixes the five distinctions most often conflated in secondary literature. Each is stated as a pair of quantities that are *not interchangeable*, with the consequence of confusing them noted. These distinctions are not pedantry: the difference between strain and displacement is four orders of magnitude, the difference between chirp mass and total mass is a factor of ~2, and the difference between redshift and distance is the entire content of cosmology — confusing them produces errors that no amount of subsequent calculation can repair.

### 3.12.1 The five distinctions

**(a) Strain vs amplitude vs displacement.** The *strain* $h = \Delta L/L$ (§3.7.1) is the dimensionless, gauge-invariant measure of the wave's tidal effect — what interferometers actually calibrate and what catalog papers quote. The *displacement* $\Delta L = hL$ is the corresponding absolute change in arm length for a specific detector — meaningful only with an arm length attached (for GW150914, $\sim 4\times10^{-18}\ \mathrm{m}$ on 4-km arms; Worked Example 7.1). The *amplitude spectral density* $\sqrt{S_n(f)}$ or the Fourier amplitude $|\tilde h(f)|$ is a frequency-domain quantity with units of $\mathrm{Hz}^{-1/2}$ — it describes how the signal's power is distributed across frequency, not a single number. Confusing these leads to errors of many orders of magnitude: a peak strain of $10^{-21}$ is not "the amplitude," nor is an ASD of $10^{-23}\ \mathrm{Hz}^{-1/2}$ a strain [Level B; B56, B80, B91].

**(b) Chirp mass vs total mass.** The *chirp mass* $\mathcal{M}_c = (m_1 m_2)^{3/5}/(m_1+m_2)^{1/5}$ (§3.8.1) is the mass combination that controls the leading frequency evolution — the best-measured mass parameter because it enters at lowest PN order. The *total mass* $M = m_1 + m_2$ sets the overall frequency scale (through $GM/c^3$) and the final remnant mass, but is measured less precisely because it enters at higher PN order. The *symmetric mass ratio* $\eta = m_1 m_2/M^2$ (ranging from 0.25 for equal masses to 0 for extreme ratios) controls the higher-order phase corrections that distinguish the individual masses $m_1, m_2$ — which require the full PN amplitude and spin information to extract [Level B; B66, B80, B81]. A catalog entry quoting "chirp mass $1.19\,M_\odot$, total mass $2.8\,M_\odot$" is reporting two different combinations of the same two physical masses.

**(c) Redshift vs distance.** The *redshift* $z$ is a directly observable quantity — for standard sirens, measured spectroscopically from the EM counterpart's host galaxy or statistically from galaxy catalogs. The *luminosity distance* $D_L$ is what the GW amplitude measures — also directly, but through a different physical channel. They are related by cosmology, not by identity: $D_L(z)$ depends on $H_0$, the matter density, and dark energy. A GW event alone yields $D_L$ but not $z$ (unless the waveform's redshifted masses are combined with population priors — the "dark siren" method); an EM observation alone yields $z$ but not $D_L$ without a distance ladder. The pair $(D_L, z)$ is what makes standard sirens a cosmological probe (§3.11.1) [Level B; B46, B82].

**(d) WEP vs SEP.** The **Weak Equivalence Principle** (WEP) states that all test bodies fall identically regardless of composition — operationally, that inertial mass equals passive gravitational mass. The **Strong Equivalence Principle** (SEP) extends this to bodies with significant self-gravity: not only must the body's center of mass fall universally, but its *internal gravitational binding energy* must also fall the same way — a stronger statement that is *not* a consequence of WEP and is violated by most metric alternatives to GR [Level B; B59, B60]. The **Nordtvedt effect** (§2.7.2) is the observable consequence: in scalar-tensor theories, the Earth and Moon fall toward the Sun with slightly different accelerations because their gravitational self-energies differ, producing a polarization of the lunar orbit that LLR measures to constrain SEP violation [Level A for the LLR measurements; B17, B20]. WEP is tested to ~$10^{-15}$ by MICROSCOPE (B22) and ~$10^{-13}$ by ground torsion balances; SEP is tested to ~$10^{-4}$–$10^{-3}$ by LLR — different principles, different experiments, different bounds [Level A for the experiments; B17, B22].

**(e) Quadrupole vs monopole/dipole radiation.** In GR, gravitational radiation is dominated by the **quadrupole** moment because of conservation laws: mass conservation forbids monopole radiation (the total mass cannot oscillate), and momentum conservation forbids dipole radiation (the dipole moment is proportional to the center-of-mass position, which moves uniformly for an isolated system). The leading radiative term is therefore the mass quadrupole $Q_{ij}$, with the current quadrupole and higher multipoles entering at higher PN orders and smaller amplitudes [Level B; B64, B66]. In *alternative* theories the hierarchy changes: scalar-tensor theories permit **dipole** radiation (the scalar field carries away energy at order $(v/c)^3$ rather than $(v/c)^5$), which is strongly constrained by binary-pulsar orbital decay — PSR J1738+0333 provides the tightest bound on scalar-tensor dipole emission [Level B for the theory; A for the pulsar constraints; B29, B35]. The quadrupole-only structure of GR is therefore not an assumption but a *prediction* that alternative theories violate in characteristic, observable ways.

A sixth distinction, less often conflated but equally important, deserves mention: **the two polarizations $h_+$ and $h_\times$ are not two independent waves.** They are two components of a *single* spin-2 field — the plus and cross are phase-shifted by 45° and represent the two helicity states of the graviton. A binary's waveform contains both in a fixed ratio determined by the inclination angle; what a detector measures is the antenna-pattern-weighted combination (§3.6.2), not a superposition of independent signals. Confusing the polarizations with independent modes leads to the error of expecting "two gravitational waves" from one source — there is one wave, with two polarization states, arriving simultaneously [Level B; B56, B59].

## 3.13 Common misconceptions catalog

The following catalog collects misconceptions that recur in popular and even semi-technical discussions of gravitational physics. Each entry states the misconception, the correct statement, and the evidence level. This is a pedagogical instrument, not an exhaustive list — it will be referenced by later installments when the underlying physics is treated in full.

### 3.13.1 The catalog

1. **"Gravitational waves travel faster than light."** False — in GR they propagate on null cones at $c$; modified-dispersion searches constrain deviations to $|v_{GW}/c - 1| \lesssim 10^{-15}$ from GW170817's multi-messenger arrival [Level A for the constraint; B42, B43].

2. **"LIGO 'hears' gravitational waves like sound."** False — LIGO is an interferometer measuring arm-length strain, not an acoustic detector; the audio-band analogy is metaphorical. The actual observable is a dimensionless strain $h \sim 10^{-21}$ (§3.7.1) [Level A; B40, B91].

3. **"LIGO measures the displacement of mirrors directly."** False — LIGO measures *phase shifts* in circulating laser light; the displacement $\Delta L$ is inferred from the calibrated strain, not measured as a position [Level B; B91].

4. **"The chirp mass is the total mass of the binary."** False — $\mathcal{M}_c = (m_1m_2)^{3/5}/(m_1+m_2)^{1/5}$ is a specific combination; for equal $1.4\,M_\odot$ stars it is $1.22\,M_\odot$, not $2.8\,M_\odot$ (§3.12.1b) [Level B].

5. **"Gravitational waves carry no energy."** False — the quadrupole luminosity formula and the observed orbital decay of binary pulsars (PSR 1913+16, B23, B25) demonstrate that GWs carry energy and angular momentum away from sources [Level A; B31].

6. **"Einstein predicted GWs in 1916 and they were detected in 2015 — a 99-year gap proves nothing."** Misleading — the gap reflects detector technology, not theoretical doubt; the quadrupole formula was worked out in 1918 and the first indirect evidence (binary-pulsar decay) came in 1975–79 [Level A; B7, B23, B25, B40].

7. **"The 1919 eclipse 'proved' GR."** Overstated — the eclipse result confirmed light deflection at the ~20% level and was consistent with GR's 1.75″ prediction, but the experimental precision was limited and the analysis had systematic uncertainties; modern VLBI constrains the same parameter to ~$10^{-4}$ [Level B; B10, B60, B68].

8. **"Joseph Weber detected gravitational waves in the 1960s."** False — Weber's bar claims (B95) were not confirmed by independent experiments and are now attributed to instrumental artifacts; the resonant-mass program did, however, develop cryogenic-detector technology that informed later work [Level A for the historical record; B95, B96].

9. **"PTAs detect individual supermassive black-hole binaries."** Premature — current PTA evidence is for a *stochastic background* (Hellings–Downs-correlated); individual continuous-wave sources are below current sensitivity, though a loud nearby binary could be resolved in future data releases [Level A for current status; B50, B52, B53, B54, B107].

10. **"LIGO sees every compact-binary merger in the universe.""** False — the detection horizon is finite (roughly hundreds of Mpc for BNS, several Gpc for BBH); the observed rate is a *detected* rate, corrected for selection effects in population inference (§4.12) [Level A; B47, B48, B49].

11. **"Post-Newtonian theory is valid right up to merger."** False — the PN series is asymptotic; near merger $\varepsilon \sim 0.1$–$0.3$ and the expansion must be resummed (EOB) or replaced by numerical relativity (§3.5.2, §3.9.1) [Level B; B36–B39, B66].

12. **"Gravitational waves can be blocked or shielded."** False — the shell theorems (§3.3.3) and the equivalence principle forbid gravitational shielding; GWs pass through matter essentially unattenuated [Level B; B59, B61].

13. **"A gravitational wave is a 'ripple in spacetime' that can be pictured as a physical wave in a medium."** Misleading — the wave is a propagating curvature perturbation of the metric itself, not a mechanical oscillation of a substrate; there is no "aether" for GWs to ripple through [Level B; B56, B61].

14. **"The 'strong' in strong equivalence principle means 'strong gravitational field.'"** False — SEP is about the *self-gravity of the test body* (Nordtvedt effect), not the strength of the external field; WEP applies in arbitrarily strong external fields as long as the body is test-particle-like [Level B; B59, B60].

15. **"Gravitational waves from the Big Bang have been directly detected."** False — no primordial GW background has been detected; PTA evidence is consistent with an astrophysical (supermassive-binary) origin, and cosmological backgrounds remain an open target (§7.9) [Level A for the negative claim; B50, B52].

16. **"The Hubble tension is caused by gravitational waves."** False — the $H_0$ discrepancy between early- and late-universe probes is a cosmological problem; standard sirens are a *new probe* of $H_0$ (§3.11.1) that may help resolve it, but GWs do not cause the tension [Level B; B46, B82].

17. **"All gravitational-wave sources are compact binaries."** False — continuous waves (spinning neutron stars), bursts (core collapse, cosmic strings), and stochastic backgrounds are distinct source classes (§7.8–7.9); compact binaries are the most studied because they are the loudest and best understood [Level B; B47–B49].

18. **"The speed of gravitational waves proves GR."** Overstated — $v_{GW} = c$ is also predicted by many alternative theories (scalar-tensor, massive gravity in the massless limit); the speed constraint rules out *some* modified-gravity models but not all [Level B; B42, B60, B76].

19. **"Gravitational waves are the only way to test GR."** False — solar-system tests (light deflection, Shapiro delay, perihelion advance, frame dragging) and binary-pulsar timing provide independent, complementary constraints, several at higher precision than current GW tests (§2.6–2.8, Part 8) [Level A; B14, B15, B17].

20. **"The two LIGO detectors 'triangulate' the source position."** Incomplete — two detectors give a timing-annulus on the sky; sky localization requires a network of three or more spatially separated detectors (or amplitude/polarization information) [Level B; B80, B81, B91].

21. **"Gravitational-wave strain is the same as the fractional change in distance."** True only in the TT-gauge, long-wavelength limit for freely falling test masses; near the source, inside the near zone, or for non-TT gauges the relation is more subtle (§3.6, Part 4) [Level B].

22. **"Neutron-star mergers prove that all heavy elements are made in mergers."** Overstated — GW170817 demonstrated that *at least some* r-process material is synthesized in mergers, but the relative contribution of mergers vs rare core-collapse supernovae remains an open question in nuclear astrophysics [Level C/D; B44, B45].

23. **"The cosmological constant is part of gravitational physics, not cosmology."** Boundary question — the $\Lambda$ term appears in the field equations but its physical interpretation (vacuum energy, dark energy) belongs primarily to cosmology (D33); this treatise treats it only where it affects gravitational dynamics [Level B; boundary statement].

24. **"Alternative theories of gravity are 'dead.'"** False — scalar-tensor theories survive in screened regimes (chameleon, symmetron, Vainshtein), massive gravity remains viable in certain limits, and MOND persists as a galactic-scale hypothesis; what is dead is the *unscreened* Brans–Dicke theory with $\omega \lesssim 10^4$ [Level B; B18, B63, B69–B72, B76].

25. **"Gravitational physics is 'finished' now that GWs are detected."** False — open problems include the neutron-star equation of state, the Hubble tension, the nature of dark matter/energy, quantum gravity, and the detection of memory effects and beyond-GR polarizations (§12, Part 12) [Level B; B68].

The catalog's recurring theme is that gravitational physics is *quantitative* in a way that popular descriptions obscure: every claim reduces to a number with units and an uncertainty, and the misconceptions above are almost all failures to respect that precision. The reader who has worked through Part 3 should now be able to state, for any gravitational-wave claim, which approximation is being used (Newtonian, PN, PPN, exact GR), which detector class is involved, which mass combination is quoted, and which distance/redshift convention applies. That fluency is the prerequisite for Part 4, where the concepts of this part are converted into the formalism — STF tensors, Green's functions, multipole moments — that makes the calculations explicit.

## Part 3 — close-out synthesis

Part 3 has established the conceptual vocabulary of gravitational physics: the three mass types and the equivalence-principle hierarchy (§3.1–3.2); the Newtonian potential, multipole expansion, shell theorems, and tidal tensor (§3.3–3.4); the PN parameter and bookkeeping (§3.5); the metric perturbation, gauges, and polarizations (§3.6); the strain, frequency bands, and IMR paradigm (§3.7–3.8); the approximation frameworks and PPN concept (§3.9); the detector taxonomy (§3.10); the standard siren (§3.11); the terminology distinctions (§3.12); and the misconceptions catalog (§3.13). The through-line is that *every concept introduced here has a precise mathematical statement deferred to Part 4* — the STF tensors of §4.1 formalize the multipoles of §3.3; the Green's function of §4.2 formalizes the retarded propagation of §3.6; the multipole moments of §4.4 formalize the radiation sources of §3.8; and the detector response of §4.10 formalizes the antenna patterns of §3.6. Part 3 has been the map; Part 4 is the territory.

## Worked Example 8.1 — Standard-siren distance for GW170817

*Purpose:* verify that the GW amplitude of GW170817 yields a luminosity distance consistent with the EM-measured host-galaxy distance, and that the resulting $H_0$ is sensible.

*Given:* GW170817 chirp mass $\mathcal{M}_c = 1.188\,M_\odot$ (detector frame; source frame is $1.188/(1+z)$ with $z=0.0098$, a <1% correction) [Level A; B43, B45]; luminosity distance $D_L \approx 40\ \mathrm{Mpc}$ from the GW amplitude [Level A; B46]; host galaxy NGC 4993 redshift $z = 0.0098$ [Level A; B44].

*Relationship:* leading-order strain for a face-on circular binary at GW frequency $f$:

$$h(f) \approx \frac{4\,(G\mathcal{M}_c)^{5/3}(\pi f)^{2/3}}{c^4 D_L}.$$

*Calculation:* take $f = 100\ \mathrm{Hz}$ (well inside the LIGO band for this event). Constants: $G = 6.674\times10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$, $c = 2.998\times10^8\ \mathrm{m\,s^{-1}}$, $M_\odot = 1.989\times10^{30}\ \mathrm{kg}$ [B99]. Then $G\mathcal{M}_c = 6.674\times10^{-11} \times 1.188 \times 1.989\times10^{30} = 1.577\times10^{20}\ \mathrm{m^3\,s^{-2}}$; $(G\mathcal{M}_c)^{5/3} = 10^{(5/3)\log_{10}(1.577\times10^{20})} = 10^{(5/3)(20.198)} = 10^{33.66} \approx 4.6\times10^{33}\ \mathrm{(m^3\,s^{-2})^{5/3}}$; $(\pi f)^{2/3} = (314.2)^{2/3} \approx 46.2\ \mathrm{s^{-2/3}}$; $D_L = 40\ \mathrm{Mpc} = 40 \times 3.086\times10^{22}\ \mathrm{m} = 1.23\times10^{24}\ \mathrm{m}$; $c^4 = (2.998\times10^8)^4 = 8.08\times10^{33}\ \mathrm{m^4\,s^{-4}}$.

$$h(100\ \mathrm{Hz}) \approx \frac{4 \times 4.6\times10^{33} \times 46.2}{8.08\times10^{33} \times 1.23\times10^{24}} = \frac{8.5\times10^{35}}{9.94\times10^{57}} \approx 8.6\times10^{-22}.$$

*Unit check:* numerator $(G\mathcal{M}_c)^{5/3}(\pi f)^{2/3}$ has units $(\mathrm{m^3\,s^{-2}})^{5/3}(\mathrm{s^{-1}})^{2/3} = \mathrm{m^5\,s^{-10/3-2/3}} = \mathrm{m^5\,s^{-4}}$; denominator $c^4 D_L$ has units $(\mathrm{m^4\,s^{-4}})(\mathrm{m}) = \mathrm{m^5\,s^{-4}}$; ratio dimensionless ✓.

*Interpretation:* the predicted characteristic strain ~$8.6\times10^{-22}$ at 100 Hz is consistent with the observed signal-to-noise (the event was detected at SNR ~ 32 in the combined network) given the detector noise floor of ~$10^{-23}\ \mathrm{Hz}^{-1/2}$ and the ~100 s of usable inspiral [Level A for the detection; Level B for the leading-order estimate — PN amplitude corrections of order $(v/c)^2 \sim 0.02$ modify the number at the few-percent level]. The distance $D_L = 40\ \mathrm{Mpc}$ combined with $z = 0.0098$ gives $H_0 \approx cz/D_L = (2.998\times10^5\ \mathrm{km\,s^{-1}})(0.0098)/(40\ \mathrm{Mpc}) \approx 73\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$ — matching the published $70^{+12}_{-8}$ within the low-redshift approximation [Level A; B46]. This example demonstrates the standard-siren mechanism end-to-end.

## Worked Example 8.2 — PPN γ and the deflection of light

*Purpose:* verify that the PPN parameter γ controls the light-deflection angle, and that the Cassini bound translates into a tight constraint on deviations from GR.

*Given:* PPN light-deflection formula for a ray grazing the Sun: $\alpha = \frac{1+\gamma}{2}\cdot\frac{4GM_\odot}{c^2 R_\odot}$ [Level B; B59, B60]; GR value $\gamma = 1$ gives $\alpha_{GR} \approx 1.75''$ (arcseconds) [Level B; B10]; Cassini bound $|\gamma - 1| \le 2.3\times10^{-5}$ [Level A; B14]; $M_\odot = 1.989\times10^{30}\ \mathrm{kg}$, $R_\odot = 6.957\times10^8\ \mathrm{m}$, $G = 6.674\times10^{-11}$, $c = 2.998\times10^8$ [B99].

*Relationship:* $\alpha = \frac{1+\gamma}{2}\cdot\frac{4GM_\odot}{c^2 R_\odot}$. For GR ($\gamma=1$): $\frac{4GM_\odot}{c^2 R_\odot} = \frac{4 \times 6.674\times10^{-11} \times 1.989\times10^{30}}{(2.998\times10^8)^2 \times 6.957\times10^8} = \frac{5.31\times10^{20}}{6.25\times10^{25}} = 8.49\times10^{-6}\ \mathrm{rad}$. Convert to arcseconds: $8.49\times10^{-6}\ \mathrm{rad} \times (206265''/\mathrm{rad}) = 1.75''$ ✓.

*Unit check:* $GM/(c^2 R)$ has units $(\mathrm{m^3\,s^{-2}})/((\mathrm{m^2\,s^{-2}})(\mathrm{m})) = 1$ — dimensionless; multiplied by $206265''/\mathrm{rad}$ gives arcseconds ✓.

*Interpretation:* the formula shows that *any* metric theory with $\gamma = 1$ predicts the same 1.75″ deflection regardless of other details — γ is the parameter that controls the "space curvature per unit mass" contribution. The Cassini bound $|\gamma - 1| \le 2.3\times10^{-5}$ implies $\alpha$ is constrained to $1.75'' \times (1 \pm 1.15\times10^{-5})$ — i.e., the deflection is known to about $2\times10^{-5}$ arcseconds, far tighter than any optical measurement can achieve. This is why the PPN program uses spacecraft radio tracking (Cassini) rather than telescope imaging: the *time delay* and *frequency shift* measurements exploit the $\gamma$-dependence of the Shapiro delay (§2.6.2) at parts-per-million precision [Level A; B14]. The example also illustrates a general PPN lesson: different parameters map to different observables, and the tightest constraints come from the most precisely measurable channels.

## WORKED EXAMPLE status note

Two worked examples appear in this installment: **8.1** (standard-siren distance for GW170817, $D_L \approx 40\ \mathrm{Mpc}$, $H_0 \approx 73\ \mathrm{km\,s^{-1}\,Mpc^{-1}}$ from $z = 0.0098$, with unit checks) and **8.2** (PPN γ light-deflection, $\alpha_{GR} = 1.75''$, Cassini bound $|\gamma-1| \le 2.3\times10^{-5}$, with unit checks). GW parameters follow the published GW170817 analyses [B43–B46]; PPN bounds follow Will's review [B68]; physical constants follow CODATA [B99]. The leading-order strain estimate in 8.1 is Level B (PN corrections neglected); the $H_0$ value is the low-redshift approximation to the published result.

## FIGURE descriptions (to be rendered)

- **Figure 3.5 (to be rendered).** Detector-type taxonomy tree: four branches (laser interferometry, resonant mass, pulsar timing arrays, atom interferometry) with sub-branches for ground vs space interferometers, cryogenic bars vs spheres, PTA collaborations (NANOGrav/EPTA/InPTA/PPTA/IPTA), and atom-interferometer concepts (MAGIS/ZAIGA/ELGAR); each leaf annotated with frequency band and representative sensitivity. Caption: "The four detector classes partition the gravitational-wave spectrum by test-mass physics and baseline: interferometers for 10⁻⁴–10⁴ Hz, resonant masses for narrowband audio coverage, PTAs for nHz, and atom interferometers for the decihertz gap (§3.10.1)."

- **Figure 3.6 (to be rendered).** Standard-siren geometry: a compact binary at luminosity distance $D_L$ emitting GWs (strain amplitude $h \propto \mathcal{M}_c^{5/3}f^{2/3}/D_L$) and, for GW170817, an EM counterpart (GRB + kilonova) whose host-galaxy redshift $z$ is measured spectroscopically; the pair $(D_L, z)$ traces the Hubble diagram. Caption: "A standard siren measures $D_L$ from the GW amplitude (with $\mathcal{M}_c$ from the chirp) and $z$ from the EM counterpart or galaxy catalog, yielding $H_0$ without a distance ladder (§3.11.1)."

## SESSION CONTINUITY RECORD

**Completed in this installment:** Part 3 §3.9.1 (PN approximation as concept — two sectors conservative/dissipative, domain of validity near-zone/weak-field/slow-motion, complementarity with PM, regime-label interpretation), §3.9.2 (PPN formalism as concept — Will–Nordtvedt parameterized metric, γ/β definitions and physical meaning, observational channels, current bounds Level B/C, strong-field limitation, gauge caveat, pointer to Part 6 §6.6 catalog), §3.10.1 (detector-type taxonomy — laser interferometry ground/space incl. LIGO–India B102, LISA B87, Taiji B103, TianQin B104, ET B88, DECIGO B90, CE B89 still flagged; resonant-mass Weber/AURIGA B95/B96; PTAs NANOGrav/EPTA/InPTA/PPTA/IPTA B50–B54, B107 with Hellings–Downs B30; atom interferometry B83–B85; design trade-off logic), §3.11.1 (standard siren — $D_L$ from amplitude + $\mathcal{M}_c$ from phase, $z$ from EM/statistical, GW170817 $H_0$ measurement B46, distance–inclination degeneracy, dark sirens, calibration caveat), §3.12.1 (five terminology distinctions: strain/amplitude/displacement, chirp vs total mass, redshift vs distance, WEP vs SEP incl. Nordtvedt, quadrupole vs dipole/monopole radiation), §3.13.1 (misconceptions catalog, 25 items with evidence levels). Two worked examples (8.1 GW170817 standard-siren distance ~$8.6\times10^{-22}$ strain at 100 Hz → $D_L = 40$ Mpc, $H_0 \approx 73$; 8.2 PPN γ deflection 1.75″ and Cassini bound), two figure descriptions, one worked-example status note. **Part 3 is now complete.**

**Exact next scope:** Installment 09 = Part 4 §4.1–4.5 per TOC (4a allocation), at mathematical-foundations level:
- §4.1.1 STF tensors: definition, algebra, index conventions (§4.1.2);
- §4.2.1 linearized GR wave equation $\Box\bar h_{\mu\nu} = -16\pi G T_{\mu\nu}/c^4$ (harmonic gauge) with source term;
- §4.2.2 retarded Green's function, causal propagation, far-zone expansion;
- §4.3.1–4.3.2 gauge freedom, residual gauge, TT gauge physical interpretation;
- §4.4.1–4.4.3 multipole expansion: mass-type and current-type STF moments, quadrupole tensor $Q_{ij}$, hierarchy of higher multipoles;
- §4.5.1–4.5.2 retarded potentials, gravitoelectromagnetism analogy (flagged), Liénard–Wiechert-type solutions (intro).

**Open flags for next installment:** none new. Stage-2 flags still pending and avoided: only B89 (Cosmic Explorer) retains a "verify page/DOI at Stage-2" note — avoided again here; B54, B55, B77, B94, B96 are now verified and were not needed this installment but are citable going forward. Detector-taxonomy sensitivity figures are statement-level (Level A/C); detailed noise budgets deferred to Part 8. PTA background interpretation remains Level C/D pending Part 12. Atom-interferometer sensitivity projections are Level C/D model-dependent.

**Cumulative word count (this installment):** 7,110 words per `wc -w` · **Cumulative treatise:** 32,826 words of 100,000 target (Inst-01: 2,884 + Inst-02: 3,861 + Inst-03: 4,018 + Inst-04: 4,181 + Inst-05: 3,938 + Inst-06: 3,194 + Inst-07: 3,640 + Inst-08: 7,110).

---
*End of PHYS-D35-Inst-08.md*
