---
title: "PHYSICS DOMAIN 23 — NUCLEAR PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D23-nuclear-physics/installments/PHYS-D23-Inst-01.md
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
actual_word_count: "6,901 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 1 of 10 planned (see continuity record)"
academic_level: "Graduate/research monograph; prerequisites stated per section"
prerequisite_knowledge: "Quantum mechanics (Hilbert space, angular momentum), special relativity (E=mc²), basic nuclear notation (Z, N, A), statistical reasoning"
primary_subjects: "Atomic nuclei, nuclear structure, nuclear reactions, radioactive decay, fission and fusion physics, nuclear data"
related_domains: "PHYS-D18, PHYS-D19, PHYS-D20, PHYS-D21, PHYS-D22, PHYS-D31, PHYS-D32, PHYS-D33, PHYS-D36, PHYS-D40, PHYS-D41, PHYS-D43, PHYS-D45"
mathematical_requirements: "Quantum mechanics; angular momentum algebra; differential equations; probability/statistics; group theory (SU(2), seniority); scattering theory"
experimental_requirements: "None assumed; experiments documented in Parts 2 and 8"
primary_sources: "Rutherford 1911; Geiger–Nuttall 1912; Chadwick 1932; Fermi 1933; Bethe–Weizsäcker 1935; Hahn–Strassmann 1939; Meitner–Frisch 1939; Bohr–Wheeler 1939; Mayer 1948–49; B²FH 1957"
secondary_sources: "Krane; Wong; Heyde; Blatt–Weisskopf; Bohr–Mottelson; Ring–Schuck; Preston–Bhaduri; Satchler; Vandenbosch–Huizenga; Rhodes; Pais; Kragh; Serber Primer"
known_limitations: "Installments 2–10 pending; Parts 2b–15 incomplete"
next_installment: "PHYS-D23-Inst-02.md (Part 2 Part B: 1945–present, shell-model and modern era)"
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
ACTUAL WORD COUNT:      6,901 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 1 of 10 planned (see continuity record)
ACADEMIC LEVEL:         Graduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Quantum mechanics (Hilbert space, angular momentum), special relativity (E=mc²), basic nuclear notation (Z, N, A), statistical reasoning
PRIMARY SUBJECTS:       Atomic nuclei, nuclear structure, nuclear reactions, radioactive decay, fission and fusion physics, nuclear data
RELATED DOMAINS:        PHYS-D18, PHYS-D19, PHYS-D20, PHYS-D21, PHYS-D22, PHYS-D31, PHYS-D32, PHYS-D33, PHYS-D36, PHYS-D40, PHYS-D41, PHYS-D43, PHYS-D45
MATHEMATICAL REQUIREMENTS: Quantum mechanics; angular momentum algebra; differential equations; probability/statistics; group theory (SU(2), seniority); scattering theory
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Parts 2 and 8
PRIMARY SOURCES:        Rutherford 1911; Geiger–Nuttall 1912; Chadwick 1932; Fermi 1933; Bethe–Weizsäcker 1935; Hahn–Strassmann 1939; Meitner–Frisch 1939; Bohr–Wheeler 1939; Mayer 1948–49; B²FH 1957
SECONDARY SOURCES:      Krane; Wong; Heyde; Blatt–Weisskopf; Bohr–Mottelson; Ring–Schuck; Preston–Bhaduri; Satchler; Vandenbosch–Huizenga; Rhodes; Pais; Kragh; Serber Primer
KNOWN LIMITATIONS:      Installments 2–10 pending; Parts 2b–15 incomplete
NEXT INSTALLMENT:       PHYS-D23-Inst-02.md (Part 2 Part B: 1945–present, shell-model and modern era)
```

**Installment:** 01 · **Parts covered:** Part 1 (complete, §§1.1–1.6); Part 2 Part A (§§2.1–2.5, the discovery era 1896–1940) · **Evidence classification:** Level A–E tags applied inline with source keys [D23-Bnn] per `plan/BIBLIOGRAPHY.md`.

---

# PART 1 — INTRODUCTION, SCOPE AND DEFINITION


![PHYS-D23 Nuclear Physics: Binding energy per nucleon (semi-empirical mass formula)](assets/plots/binding_energy.png) <!-- asset:PHYS-D23-binding_energy.png -->
## 1.1 Formal definition and etymology

**Nuclear physics** is the branch of physics that studies the atomic nucleus — the compact, positively charged core of an atom composed of *Z* protons and *N* neutrons, bound together by the strong nuclear interaction — together with its static properties (mass, charge radius, spin, parity, electromagnetic moments), its excited states and decay modes, and the collisions and transmutations (reactions) in which one nucleus is transformed into another.

The nucleus is the smallest stable bound system of the strong interaction that nature presents for study. A typical nucleus contains A = Z + N ≈ 1–300 nucleons packed into a radius of order R ≈ r₀A^(1/3) with r₀ ≈ 1.2 fm (1 fm = 10⁻¹⁵ m), corresponding to an approximately constant nucleon density ρ ≈ 0.16 nucleons/fm³ — the *saturation density* of nuclear matter (Level A; src: [D23-B86] Krane; [D23-B99] NNDC conventions). Inside this tiny volume, the strong force binds nucleons with binding energies of several MeV per nucleon while the electromagnetic force, though acting between every proton pair, is weaker by roughly two orders of magnitude at nuclear distances because of the short range of the strong interaction. The result is a finite quantum many-body system with its own shell structure, collective modes, and phase transitions — the most complex *finite* quantum system experimentally accessible.

**Etymology.** The word *nucleus* (Latin, "kernel" or "inner core") was adopted into physics by Ernest Rutherford in his 1911 scattering paper, where he described the atom as containing "a tiny central nucleus" [D23-B01]. The discipline itself emerged from the study of *radioactivity* — Becquerel's 1896 discovery and the Curies' subsequent work — and acquired its modern name as the neutron (1932), artificial radioactivity (1934), and fission (1938–39) successively transformed the field. *Atomic physics* (D18) concerns the electrons and the atom as a whole; *nuclear physics* concerns the nucleus; *particle physics* (D22) concerns the nucleons' own constituents and the elementary forces. The boundary is drawn by energy and length scale: atomic physics works at eV–keV energies over ångström scales; nuclear physics at MeV energies over femtometer scales; particle physics at GeV scales.

At its core, nuclear physics is the study of a **finite, self-bound, strongly interacting quantum system** — a liquid-drop-like aggregate that nonetheless exhibits shell structure, superfluid pairing, and shape phase transitions. This dual character is what makes the discipline distinct from its neighbors. Atomic physics (D18) treats a nucleus as a point charge at the center of an electron cloud; the nucleus's own structure is invisible there except through hyperfine corrections. Particle physics (D22) resolves nucleons into quarks and gluons; nuclear physics treats the nucleon as an effective degree of freedom and asks what happens when hundreds of them are bound together. The discipline therefore occupies the mesoscopic territory between few-body quantum mechanics and bulk nuclear matter — a territory where *ab initio* methods (direct solution of the many-body Schrödinger equation with realistic forces) are at the edge of feasibility and where effective theories (energy density functionals, shell models) must be validated against data. That tension between microscopic and phenomenological description is the engine of the field's theoretical program (Level B; src: [D23-B58] Bender et al.; [D23-B63] Epelbaum et al.).

## 1.2 Objects of investigation and central questions

The objects of nuclear physics are all systems of A ≥ 2 nucleons — from the deuteron (¹H², A = 2) to superheavy elements with Z ≈ 118 — and the questions it asks fall into four families:

1. **Static structure of ground states.** What determines a nucleus's mass, radius, spin, parity, and electromagnetic moments? Why do certain nucleon numbers (the "magic numbers" 2, 8, 20, 28, 50, 82, 126) produce especially stable, spherical nuclei while most are deformed? What is the equation of state of asymmetric nuclear matter — the density dependence of the symmetry energy that also governs neutron stars? The mass table itself is an empirical achievement of the first rank: the AME2020 evaluation contains ~2,450 measured or evaluated atomic masses with uncertainties reaching ~10⁻⁸ u for Penning-trap data (Level A; src: [D23-B45] Audi et al., AME2020). (Level A framework; quantitative answers are active research, Level B–D; src: [D23-B58] Bender et al.; [D23-B53] Erler et al.; [D23-B59] Sorlin–Porquet.)
2. **Excited states and collective motion.** Nuclei possess rich spectra of excited states: single-particle excitations across shell gaps, pairing vibrations, surface vibrations, and rotations of deformed shapes. The experimental signature of collectivity is the appearance of rotational bands — sequences of states with energies E(I) ∝ I(I+1) for spin I — and vibrational multiplets; the theoretical signature is that no single-particle model can produce them, requiring explicit treatment of shape degrees of freedom (Level B; src: [D23-B83] Bohr–Mottelson; [D23-B19] Bohr 1954). What is the interplay between single-particle and collective degrees of freedom — the central tension of nuclear structure theory?
3. **Nuclear reactions.** What happens when two nuclei collide? Elastic scattering probes the optical potential; inelastic scattering and Coulomb excitation probe excited states; transfer reactions strip or add nucleons; fusion builds heavier systems; fission splits heavy ones. The reaction cross section σ(E) — measured in barns (1 b = 10⁻²⁸ m²) — varies over dozens of orders of magnitude with energy: from millibarns for charged-particle fusion at stellar energies (Coulomb-barrier suppressed) to barns for neutron capture at thermal energies to hundreds of millibarns for deep-inelastic heavy-ion collisions. Which mechanism dominates — compound-nucleus statistical decay or direct few-body processes — depends on energy, mass, and impact parameter, and the transition between regimes is itself a research topic (Level B–A; src: [D23-B27] Hauser–Feshbach; [D23-B28] Feshbach–Porter–Thomas; [D23-B90] Satchler).
4. **Radioactive decay.** Unstable nuclei transmute spontaneously via α, β±, electron capture, γ, spontaneous fission, and rarer channels (proton/neutron emission, cluster decay). What governs half-lives spanning more than 30 orders of magnitude, from ~10⁻²³ s resonances to 10⁹ yr actinides? (Level A phenomenology; Level B theory; src: [D23-B13] Gamow; [D23-B14] Gurney–Condon; [D23-B04] Fermi.)

The **chart of nuclides** — the (N, Z) map of all known isotopes — is the field's master map. Roughly 3,300 nuclides have been observed to date (Level A; src: [D23-B99] NNDC), of which only 253–254 are observationally stable; the rest decay. The boundaries of this map — the proton and neutron *drip lines* where separation energies vanish — are themselves research frontiers, probed by radioactive-beam facilities (Part 8; src: [D23-B53] Erler et al.).

## 1.3 Scope boundaries

**In scope** (per the domain reconnaissance and blueprint §D23): nuclear masses and binding energies; charge and matter radii; spins, parities, moments; all structure models from liquid drop to ab initio; all reaction mechanisms; all decay modes; fission and fusion *physics* (cross sections, barriers, fragment yields, burn physics); the nuclear-astrophysics interface at the level of nuclear *inputs* (reaction rates, masses, β-decay rates); and nuclear-specific experimental methods.

**Deferred to neighboring domains:**

- **D18 Atomic Physics** — electronic structure, atomic spectra, hyperfine interactions as atomic phenomena.
- **D19 Molecular Physics** — molecules containing nuclei as constituents.
- **D20 Quantum Mechanics** — Hilbert-space formalism, scattering theory foundations, identical-particle symmetrization. D23 *uses* these tools; it does not re-derive them.
- **D21 Quantum Field Theory** — second quantization foundations, renormalization. The nuclear shell model is second quantization *applied*; the formalism lives in D21.
- **D22 Particle Physics** — quark-gluon structure of nucleons, QCD, Standard Model. Nucleons are treated here as effective degrees of freedom; the connection to QCD via chiral effective field theory enters only as a nuclear-force input (Level B; src: [D23-B63] Epelbaum et al.; [D23-B64] Machleidt et al.).
- **D32 Stellar Physics / D31 Astrophysics** — stellar sites, supernova dynamics, merger hydrodynamics, nucleosynthesis *networks*. D23 owns the nuclear physics inputs: masses, half-lives, reaction cross sections, S-factors.
- **D33 Cosmology** — Big Bang nucleosynthesis.
- **D36 Plasma Physics** — fusion *confinement* (magnetic, inertial, electrostatic) and plasma physics. D23 owns the nuclear cross sections, barrier penetration, and burn physics.
- **D40 Medical Physics** — clinical dosimetry, imaging, therapy. D23 covers production and decay physics of medical isotopes.
- **D41 Experimental Physics** — generic detector and statistical methodology. Nuclear-specific instrumentation (Penning traps, storage rings, recoil separators, γ arrays) stays here with cross-references.
- **D43 Applied Physics** — reactor engineering, criticality safety, fuel cycles.
- **D45 Accelerator Physics** — accelerator design and beam dynamics; D23 treats accelerators as sources of projectiles.
- **D07 Statistical Mechanics** — ensemble theory; nuclear level densities and the compound-nucleus statistical hypothesis apply it.

Two boundary principles deserve emphasis. First, the **scale rule**: wherever a phenomenon can be described without resolving nucleon structure, it belongs to an adjacent domain; where the nucleus itself is the object, it is D23's. Second, the **input/output rule** for nuclear astrophysics: D23 owns the *nuclear physics inputs* — masses (AME2020/NUBASE2012 evaluations), β-decay rates, neutron-capture and charged-particle cross sections, fission yields — while D32 owns the astrophysical *sites* and networks that consume them. This division keeps a single authoritative home for each dataset while allowing each domain to cite the other without duplication.

## 1.4 Why nuclear physics matters

Three arguments establish the discipline's centrality:

**(a) The densest quantum laboratory.** Inside a nucleus, nucleons move at ~0.1–0.3c through a potential ~50 MeV deep — nonrelativistic but deeply quantum, with de Broglie wavelengths comparable to the nuclear size. The system sits at the boundary where independent-particle, collective, and clustering descriptions all partially succeed. Understanding it requires *ab initio* solution of the quantum many-body problem with a force that itself emerges from QCD — making nuclei the most demanding testbed of quantum many-body methods (Level B; src: [D23-B65] Navrátil et al.; [D23-B66] Carlson et al.; [D23-B67] Holt et al.). Results calibrated on nuclei feed back into neutron-star physics (Level B; src: [D23-B72] Steiner et al.; [D23-B73] Lattimer–Lim).

**(b) The energy and transmutation engine.** Nuclear fission and fusion release ~200 MeV and ~17–26 MeV per event respectively — roughly 10⁷ times chemical energies per nucleon. Every commercial reactor, every stellar luminosity, and every heavy element heavier than iron originates in nuclear processes. The physics — chain reactions, delayed neutrons, barriers, burn rates — is D23's subject (Level A; src: [D23-B77] Keepin; [D23-B91] Vandenbosch–Huizenga).

**(c) The bridge domain in the corpus.** D23 connects the quantum foundations (D20), field-theoretic tools (D21), particle physics (D22), statistical mechanics (D07), astrophysics (D31–D33), and applied domains (D36, D40, D43, D45). It is the corpus's principal site for studying *emergence*: how shell structure, pairing, and collectivity arise from underlying two- and three-body forces.

## 1.5 Branches and subdisciplines

Following the reconnaissance map, the discipline divides into ten branches:

1. **Nuclear structure** — masses, radii, moments; shell model (spherical and deformed); collective model; pairing; exotic nuclei.
2. **Nuclear reactions** — optical model, compound/direct/semi-direct mechanisms, transfer, fusion, heavy-ion collisions.
3. **Radioactivity and decay** — α, β, γ, EC, SF, cluster, drip-line emitters.
4. **Fission physics** — potential energy surfaces, fragment distributions, prompt/delayed neutrons, chain reactions.
5. **Fusion physics** — barrier penetration, stellar burning rates (physics side), confinement cross-references.
6. **Nuclear many-body theory** — Hartree–Fock, RPA/QRPA, shell-model diagonalization, GCM, ab initio.
7. **Nuclear astrophysics interface** — s-, r-, p-, ν-processes and the nuclear inputs they require.
8. **Applications** — energy, medicine (cross-ref), dating, industry, detection.
9. **History** — 1896–present (Parts 2 and 9).
10. **Experimental methods** — mass spectrometry, Penning traps, storage rings, γ spectroscopy, radioactive beams.

## 1.6 Contemporary relevance and frontiers

The field is in a vigorous experimental expansion. Facility-scale radioactive-beam programs — FRIB (USA), FAIR (Germany), SPIRAL2 (France), RAON (Korea), RIBF (Japan) — produce beams of nuclei far from stability, probing the drip lines, shell evolution, and waiting-point nuclei of the r-process (Level B; src: [D23-B65] Navrátil et al.; [D23-B71] Bosch et al.). Penning-trap and storage-ring mass spectrometry now reach ~10⁻⁸ relative precision, resolving nuclear masses that differ by a few keV — precision sufficient to test ab initio predictions directly (Level A; src: [D23-B70] Kluge; [D23-B71] Bosch et al.). The 2017 neutron-star-merger event GW170817 produced a kilonova whose light-curve modeling supports r-process production of heavy elements — the first direct multimessenger evidence for where the heaviest elements are made (Level B; src: [D23-B38] Kasen et al.). Meanwhile the search for the "island of stability" of superheavy elements (predicted near Z ≈ 114–126, N ≈ 184, where shell closures may confer half-lives of minutes to days rather than microseconds) proceeds one evaporation residue at a time at GSI, RIKEN, and JINR (Level B; src: [D23-B53] Erler et al.; [D23-B60] Walker–Podolyák). On the applied side, fission and fusion remain the two routes to star-scale energy, with the Joint European Torus and international tokamak program pushing toward fusion gain (physics of confinement cross-ref D36; nuclear physics inputs per Part 9).

---

# PART 2 — COMPLETE HISTORICAL DEVELOPMENT

*(Part 2 is delivered in two installments. This installment covers §§2.1–2.5, the discovery era through ~1940. Installment 2 covers §§2.6–2.9: the shell-model era, the thermonuclear/H-bomb era, the exotic-nuclei era, and historical controversies.)*

## 2.1 Radioactivity precursors and the discovery of the nucleus (1896–1903)

**Henri Becquerel's discovery (March 1896).** While investigating whether phosphorescent uranium salts emit X-rays, Becquerel found that uranium potassium sulfate exposed photographic plates wrapped in black paper — spontaneously, in the dark (Level A; src: [D23-B108] Pais; [D23-B109] Kragh). The effect was intrinsic to uranium, not induced: minerals containing uranium blackened plates proportionally to their uranium content. Becquerel's careful controls — showing the effect persisted without prior light exposure and scaled with uranium content — distinguished spontaneous radioactivity from phosphorescence and established the phenomenon as a property of the atom itself. This was the discovery of **radioactivity** — spontaneous emission of penetrating radiation by matter. The radiation's origins were unknown for half a century; the connection to nuclear transmutation would be the discipline's founding insight.

**Marie and Pierre Curie (1898–1902).** Marie Curie coined the term *radioactivité* and, with Pierre, isolated two new radioactive elements: **polonium** (July 1898, named for Poland) and **radium** (December 1898, from *radius*, ray) — from tonnes of pitchblende residue, using the radiation itself as the assay because no chemical balance could detect the quantities involved (Level A; src: [D23-B109] Kragh; [D23-B106] Rhodes). Their quantitative program established three enduring facts: (i) radioactivity is an atomic property proportional to the amount of the radioactive element, not a molecular or bulk effect; (ii) the specific activity (activity per unit mass) is an element fingerprint, enabling the discovery of new elements; and (iii) the energy released is enormous — a milligram of radium warms itself measurably, implying each decay releases ~MeV-scale energy, a million times any chemical bond energy and the first quantitative hint that nuclear transformations involve a new, much stronger interaction (Level A observation; interpretation Level B; src: [D23-B109]). Marie Curie received the 1903 Nobel Prize in Physics (shared with Becquerel and Pierre) and the 1911 Nobel Prize in Chemistry — the only person to win Nobels in two different sciences (Level A).

**Rutherford's classification (1899).** Ernest Rutherford separated the radiation into **α-rays** — massive, doubly charged particles stopped by thin metal foils, later shown to be helium nuclei — and **β-rays** — light, penetrating negative particles, later shown to be electrons (Level A; src: [D23-B108] Pais). The energies were already telling: α particles from natural sources carry ~4–9 MeV, β particles a continuous spectrum up to ~1–3 MeV — energies millions of times larger than chemical energies, pointing to a new, much stronger interaction than electromagnetism or chemistry. Rutherford and Soddy (1900) formulated the **transmutation law**: radioactive decay is the spontaneous disintegration of one element into another, with the activity decaying exponentially — introducing the concept of the **half-life**, defined by N(t) = N₀·2^(−t/T½), and establishing that decay is a probabilistic, memoryless process (Level A; src: [D23-B108]; [D23-B86] Krane).

## 2.2 The nuclear atom (1909–1920)

### 2.2.1 The Geiger–Marsden experiment and the scattering law

By 1909 the plum-pudding model — J. J. Thomson's 1904 picture of electrons embedded in a diffuse positive sphere — was the accepted atomic model, though challenged by Lenard's absorption experiments and the unexplained large-angle α scattering. The puzzle had a quantitative edge: if the positive charge were spread over the atomic volume (~10⁻¹⁰ m), the electric field at any interior point would be too weak to deflect a MeV α particle through more than a degree or two. Yet Geiger and Marsden's scintillation data showed rare events with deflections exceeding 90° — the empirical anomaly that demanded a concentrated charge. Hans Geiger and Ernest Marsden, working under Rutherford at Manchester, directed a collimated α beam from a radioactive source at extremely thin gold foil (thickness ~10⁻⁵ cm ≈ 400 atomic layers) and observed scintillations on a zinc-sulfide screen movable around the foil (Level A; src: [D23-B01] Rutherford 1911; [D23-B108] Pais).

Most α particles passed through with slight deflection — consistent with a diffuse charge distribution — but roughly **1 in 8,000** were deflected through angles greater than 90°, some nearly straight back. As Rutherford famously recalled, "It was almost as incredible as if you fired a 15-inch shell at a piece of tissue paper and it came back and hit you" (Level A; quotation as recorded in [D23-B108] Pais). A diffuse positive sphere cannot produce such events; a compact, massive, highly charged center can.

### 2.2.2 Rutherford's scattering law and the nuclear size

Rutherford modeled the α-nucleus encounter as Coulomb repulsion between point charges (the nuclear size being negligible compared with the distance of closest approach at the MeV energies used). For an α particle of charge +2e scattering off a nucleus of charge +Ze at center-of-mass energy E, energy and angular-momentum conservation yield the **Rutherford differential cross section**:

$$\frac{d\sigma}{d\Omega} = \left(\frac{1}{4\pi\varepsilon_0}\right)^2 \frac{Z^2 e^4}{16 E^2}\csc^4\frac{\theta}{2} = \left(\frac{k e^2 Z}{4E}\right)^2 \csc^4\frac{\theta}{2},$$

where the second form uses k e² = 1.44 MeV·fm and E is the center-of-mass energy (Level A; src: [D23-B01] Rutherford 1911; [D23-B86] Krane §3.4). The predicted 1/sin⁴(θ/2) angular dependence matched the Geiger–Marsden data quantitatively — the decisive test.

The same Coulomb analysis yields the **distance of closest approach** for head-on collision:

$$d = \frac{k e^2 \cdot 2Z}{E_{\text{cm}}} = \frac{2.88\, Z \ [\text{MeV·fm}]}{E_{\text{cm}}\ [\text{MeV}]}. \tag{1}$$

**Worked example — nuclear size from Rutherford scattering.** (Level A calculation; constants per CODATA 2022 [D23-B102].)

*Given:* α particles of laboratory energy E_lab ≈ 5 MeV from a RaC′ source scattering off a gold foil (Z = 79, A = 197); 1 b = 10⁻²⁸ m²; 1 fm = 10⁻¹⁵ m.

*Step 1 — center-of-mass energy.* For projectile mass m_α ≈ 4 u on target M ≈ 197 u, E_cm = E_lab · M/(M + m) ≈ 5 × 197/201 ≈ 4.90 MeV.

*Step 2 — distance of closest approach (head-on, θ = 180°).* d = 2.88 × 79 / 4.90 ≈ 46.4 fm ≈ 4.6 × 10⁻¹⁴ m.

*Step 3 — comparison with atomic size.* Gold's atomic radius is ~1.4 × 10⁻¹⁰ m; d/r_atom ≈ 3 × 10⁻⁴. The vast majority of α particles pass at impact parameters ≫ d, seeing only the screened nuclear charge — hence small deflections — while the rare head-on trajectories probe the nucleus directly. Rutherford's conclusion: the positive charge and nearly all the mass reside in a core smaller than ~10⁻¹⁴ m (his estimate), consistent with the modern charge radius of gold (~5.3 fm for ¹⁹⁷Au; Level A; src: [D23-B51] Wilkinson compilation).

*Unit check:* numerator k e²·2Z has units MeV·fm; denominator MeV; quotient in fm. ✓. The cross section formula's dimensions: (MeV·fm)²/MeV² = fm² = area. ✓. (1 fm² = 10⁻³⁰ m² = 0.01 b; the Rutherford cross section at 5 MeV and θ = 90° for Au is ~ (1.44×158/4.9)²/4 fm² ≈ 544 fm² ≈ 5.4 × 10³ b — enormous compared with nuclear reaction cross sections ~1 b, which is why Coulomb scattering dominates at low energy.)

**Figure 1** (to be rendered in Part 13 archive; description): Geiger–Marsden apparatus — a radioactive α source collimated through a slit, a thin gold foil at the center, and a rotatable zinc-sulfide scintillation screen; arrows show the incident beam and scattered trajectories at angle θ, with impact parameter b and distance of closest approach d marked. A companion panel shows the Rutherford scattering geometry: hyperbolic trajectory under repulsive Coulomb force, asymptotic incoming/outgoing angles, relation between scattering angle θ and impact parameter b.

The Geiger–Marsden result simultaneously established the **nuclear atom**: electrons orbit a massive positive core; the atom's size is set by electron orbits (~10⁻¹⁰ m) while the nucleus is ~10⁴–10⁵ times smaller. This was the decisive break with the plum-pudding model and the founding experiment of nuclear physics (Level A; src: [D23-B01]; [D23-B108]).

Two features of the result deserve emphasis. First, the agreement was *quantitative*, not merely qualitative: the measured angular distribution followed the predicted csc⁴(θ/2) law over more than four decades in intensity, which is what converted a surprising observation into a measured quantity (the nuclear charge Z) and a measured size. Second, the experiment worked *because* the α particle and the nucleus interact only electromagnetically at these distances — the strong force's range (~1–3 fm) is far smaller than the distance of closest approach (~tens of fm), so Rutherford scattering is a pure probe of the Coulomb field. This separation of scales — Coulomb at large distance, strong force at contact — organizes essentially all of nuclear reaction physics and returns in Parts 5–7.

### 2.2.3 Isotopes and the mass spectrograph

The new nuclear picture immediately raised a puzzle: elements have characteristic chemical properties (set by electron count, hence Z) yet radioactivity produces transmuted elements whose chemistry matches known elements — suggesting multiple species per element. **Frederick Soddy** and **Kasimir Fajans** formulated the **displacement rules** (1913): α decay lowers Z by 2 and A by 4; β decay raises Z by 1 at fixed A — placing products in a regular grid. Soddy coined the term **isotope** (1913) for atoms of the same element with different masses (Level A; src: [D23-B108] Pais).

**Francis Aston's mass spectrograph** (1920s) measured atomic masses to ~1 part in 10⁴ and revealed that isotopes have nearly **integer mass numbers** — the mass spectroscopic evidence that nuclei are built from countable constituents, later identified as protons and neutrons (Level A; src: [D23-B108]; [D23-B46] Firestone). Aston's mass measurements also exposed the **mass defect**: the atomic mass of a nucleus is less than the sum of its constituent nucleon masses by an amount corresponding to ~8 MeV per nucleon — the binding energy that makes nuclei stable against dissociation into free nucleons (Level A; quantitative evaluation in AME2020 [D23-B45]).

**Worked example — mass defect and binding energy of the deuteron.** (Level A; masses per CODATA 2022 / AME2020 [D23-B45][D23-B102].)

*Given:* atomic mass of deuterium m(²H) = 2.013553212745 u; proton mass m_p = 1.007276466621 u; neutron mass m_n = 1.00866491588 u; 1 u = 931.49410242 MeV/c².

*Step 1 — sum of constituents.* m_p + m_n = 2.0159413825 u. (Using atomic masses throughout automatically accounts for the electron masses, since ²H atom = p + n + e⁻.)

*Step 2 — mass defect.* Δm = 2.0159413825 − 2.0135532127 = 0.0023881698 u.

*Step 3 — binding energy.* B = Δm c² = 0.0023881698 × 931.49410242 MeV ≈ 2.22457 MeV.

*Unit check:* u × (MeV/c²)/u = MeV. ✓. *Interpretation:* the deuteron — the only bound two-nucleon system — is bound by just 2.22 MeV, an order of magnitude below the ~8 MeV/nucleon typical of medium and heavy nuclei. This smallness is the fingerprint of the nuclear force's short range and spin dependence: the deuteron exists only in the spin-triplet (S = 1) channel, has no bound singlet state, and its root-mean-square radius (~1.96 fm) is anomalously large — a "halo" in miniature that previews the exotic-nuclei physics of §2.8 (Level B; src: [D23-B86] Krane).

### 2.2.4 Moseley's atomic number

Henry Moseley's 1913–14 X-ray measurements showed that the characteristic Kα frequency of each element obeys ν ∝ (Z − 1)² — the first quantitative meaning of **atomic number Z** as a count of nuclear positive charge, resolving ordering ambiguities in Mendeleev's table (Level A; src: [D23-B109] Kragh; [D23-B108]). By 1920 the nuclear atom's basic vocabulary — Z protons, A nucleons, isotopes, mass defect — was established, awaiting the neutron to complete it.

## 2.3 The neutron and artificial radioactivity (1930–1934)

### 2.3.1 Bothe–Becker radiation and Chadwick's neutron

In 1930 Walther Bothe and Herbert Becker found that α bombardment of beryllium produced a highly penetrating, uncharged radiation they interpreted as γ-rays (Level A; src: [D23-B108] Pais). Irène and Frédéric Joliot-Curie showed in 1932 that this radiation could eject protons from paraffin — implying quanta of several MeV, unreasonably energetic for γ-rays from ⁹Be. James Chadwick resolved the puzzle in February 1932: the radiation consists of **neutral particles of mass ≈ proton mass** — the **neutron** (Level A; src: [D23-B03] Chadwick, Proc. Roy. Soc. A 136, 692–708).

Chadwick's analysis was quantitative: for the reaction ⁹Be(α,n)¹²C, momentum conservation and the measured proton-recoil energies fix both the neutron mass (m_n ≈ m_p within ~1%; the modern value is m_n c² = 939.565 MeV, exceeding m_p c² = 938.272 MeV by ~1.29 MeV — the mass difference that makes free-neutron β decay energetically allowed, Q ≈ 0.782 MeV) and the reaction's Q-value ≈ 5.7 MeV — the first quantitative nuclear reaction energy measurement (Level A; src: [D23-B03]; constants per [D23-B102] CODATA 2022). The neutron's other properties — spin ½, magnetic moment −1.913 μ_N, mean lifetime ≈ 880 s before β decay — were established in the following decade and are now CODATA-level constants (Level A). The neutron explained the non-integer mass defects of nuclei (A counts protons + neutrons; Z counts only charge), completed the nuclear composition picture, and opened an era of neutron-induced transmutations. Its electrical neutrality was the crucial practical property: neutrons penetrate the Coulomb barrier that repels charged projectiles, making them the ideal nuclear probe — a fact exploited by every reactor and by Fermi's Rome group within months.

### 2.3.2 Artificial radioactivity and Fermi's neutron bombardment

Irène and Frédéric Joliot-Curie demonstrated **artificial radioactivity** in January 1934: α bombardment of aluminum and boron produced new radioactive isotopes (³⁰P, ¹³N) that did not exist naturally — humans could now *make* radioactive nuclei (Level A; src: [D23-B109] Kragh; Nobel Prize 1935, jointly to Irène and Frédéric Joliot-Curie).

Enrico Fermi's Rome group immediately adopted neutrons — electrically neutral, hence not repelled by the nuclear Coulomb barrier — and bombarded the periodic table systematically. By 1934–35 they had produced dozens of new radioactive isotopes via (n,γ), (n,p), and (n,α) reactions, cataloging which elements captured neutrons and which transmuted. Their most consequential discovery came late in 1934: **hydrogenous materials slow neutrons** dramatically increase capture probabilities by allowing neutrons to thermalize to eV energies where capture cross sections are largest (the 1/v law for exothermic neutron capture makes thermal cross sections huge — barns to kilobarns for some nuclei). They also found that **cadmium** absorbs thermal neutrons so strongly (σ ~ 2,000 b for natural Cd) that a cadmium foil around the sample shuts off induced activity — the first demonstration of neutron absorption as a control mechanism, and incidentally the first hint of delayed-neutron precursor physics that would matter for reactor control (Level A; src: [D23-B04] Fermi 1933–34 theory and Rome experiments; [D23-B105] Segrè; [D23-B108] Pais).

### 2.3.3 Szilard's chain-reaction patent

In March 1934 — months after reading about Fermi's results — Leo Szilard conceived that a neutron-induced reaction could release further neutrons, and filed a British patent (No. 630,726, filed 12 March 1934, granted 1936) describing a self-sustaining neutron chain reaction and the idea of a critical mass of fissile material (Level A; src: [D23-B10] Szilard patent; [D23-B114] Szilard papers). The patent was kept secret under wartime pressure; it established the intellectual priority for the chain-reaction concept (Level A; priority documented in [D23-B114]).

## 2.4 Fission and the war years (1938–1945)

### 2.4.1 Hahn–Strassmann radiochemistry

By late 1938 Fermi's group and others had cataloged neutron-induced activities in uranium but could not identify the products. The pre-fission interpretation — that neutron capture produced "transuranic" elements (Z > 92) which then β-decayed — had become untenable: the observed activities refused to fit any placement in the periodic table, and their half-lives did not match systematic trends. Otto Hahn and Fritz Strassmann at Berlin performed meticulous radiochemistry on neutron-irradiated uranium — separating fractions by carrier chemistry, measuring half-lives and decay curves — and, in December 1938, identified **barium** (Z = 56, roughly half the charge of uranium) among the decay products, alongside lanthanum and radium (Level A; src: [D23-B07] Hahn & Strassmann, *Naturwissenschaften* 27 (1939), 11–15). Hahn's letter to Meitner ("we have something to talk about... perhaps you can suggest some fantastic explanation") set the physics explanation in motion. Hahn alone received the 1944 Nobel Prize in Chemistry — a decision long debated given Meitner's central role, which forms part of the historical-controversies discussion deferred to §2.9 (Level A historical fact; credit controversy discussed in Part 2b and [D23-B109] Kragh).

### 2.4.2 Meitner–Frisch explanation and Bohr–Wheeler theory

Lise Meitner and Otto Frisch, working together in Copenhagen in January 1939, provided the explanation: the uranium nucleus, treated as a liquid drop, could oscillate and split into two fragments, releasing ~200 MeV — about ten times the energy of any previously known nuclear process (Level A; src: [D23-B08] Meitner & Frisch, *Nature* 143 (1939), 239–240). Frisch confirmed the fragments experimentally days later.

Niels Bohr and John Archibald Wheeler developed the quantitative theory in 1939: a fissioning nucleus must surmount a potential-energy barrier at the saddle shape; for actinides the barrier is ~5–6 MeV, while neutron capture on ²³⁵U releases ~6.5 MeV of excitation — making ²³⁵U readily fissionable by *thermal* neutrons, whereas ²³⁸U requires fast neutrons (Level B; src: [D23-B09] Bohr & Wheeler, *Phys. Rev.* 56 (1939), 426–450). Bohr's compound-nucleus hypothesis (1936) — that the captured neutron's energy is shared among all nucleons, making decay statistical rather than direct — supplied the conceptual framework (Level B; src: [D23-B112] Bohr, *Collected Works* Vol. 9).

**Figure 2** (description): Schematic potential-energy surface for fission — deformation parameter (fragment separation) on the horizontal axis, energy on the vertical; the ground-state minimum, the fission barrier (saddle) at ~5–6 MeV for actinides, and the descent to two separated fragments at ~200 MeV lower energy; shell corrections (Strutinsky, §2.6 of Part 2b) modulate the liquid-drop curve at small and large deformation.

### 2.4.3 Frisch–Peierls memorandum and the MAUD report

In March 1940 Rudolf Peierls and Otto Frisch — refugees in Birmingham — wrote a memorandum showing that a kilogram-scale assembly of nearly pure ²³⁵U could achieve a divergent chain reaction, and estimating the critical mass and efficiency of a fission bomb (Level A; src: [D23-B11] Frisch–Peierls memorandum, March 1940). Their estimate, made on the back of an envelope, was refined by later calculations but the conclusion — feasibility — was correct. The British MAUD Committee report (July 1941) confirmed the weapon's practicality and triggered US involvement (Level A; src: [D23-B108] Pais; [D23-B106] Rhodes).

### 2.4.4 The chain reaction and the bomb

Leo Szilard and Eugene Wigner designed the reactor concept; Enrico Fermi's team at the University of Chicago built **Chicago Pile-1**, a graphite-and-uranium pile that achieved the first self-sustaining controlled nuclear chain reaction on **2 December 1942** — a dozen feet of graphite bricks and uranium lumps, watched by a balcony of dignitaries who had been sworn to secrecy (Level A; src: [D23-B106] Rhodes; [D23-B105] Segrè). CP-1 demonstrated the k-factor concept: each fission of ²³⁵U releases ~2–3 neutrons on average, and the multiplication factor k = (neutrons in generation n+1)/(neutrons in generation n) must exceed unity for divergence; control is achieved by inserting neutron-absorbing rods — the cadmium effect Fermi's Rome group had discovered eight years earlier, now an engineering control surface (Level A; reactor-kinetics formalism in [D23-B77] Keepin). The Manhattan Project concentrated effort at Los Alamos under J. Robert Oppenheimer, with theoretical foundations laid by Hans Bethe (bomb physics) and the "Los Alamos Primer" lectures by Robert Serber (April 1943) — the declassified primer remains the cleanest statement of bomb physics ever written (Level A; src: [D23-B12] Serber, LA-1, 1943).

The first test, **Trinity**, occurred at Alamogordo, New Mexico, on **16 July 1945** (Level A; src: [D23-B106]). The device was an implosion-type plutonium bomb — explosive lenses compressed a subcritical ²³⁹Pu sphere to supercritical density faster than it could disassemble — a mechanism far more demanding than the gun-type design feasible only for ²³⁵U because of ²³⁹Pu's high spontaneous-fission background. On 6 August 1945 a gun-type ²³⁵U device ("Little Boy") destroyed Hiroshima; on 9 August an implosion-type ²³⁹Pu device ("Fat Man") destroyed Nagasaki. Technical analyses of the explosions' neutronics, hydrodynamics, and fallout were published by Bethe, Evans, and Williams in *Reviews of Modern Physics* (1951) — a remarkable case of weapons physics declassified for the scientific literature within six years (Level A; src: [D23-B76]). Robert Serber's *Los Alamos Primer* (LA-1, 1943), the lecture notes that introduced the lab's young physicists to bomb physics, was declassified and remains the definitive concise statement of the underlying physics (Level A; src: [D23-B12]).

### 2.4.5 Ethics, secrecy, and the Szilard petition

The bomb's creation divided the physics community. Leo Szilard circulated a petition (July 1945, signed by ~70 Manhattan Project scientists including Fermi and Wigner, though Oppenheimer declined) urging demonstration of the weapon on an uninhabited site before military use against cities — it was suppressed and never reached President Truman (Level A; src: [D23-B106]; [D23-B114]). The episode remains the canonical case study in scientific responsibility and remains relevant to contemporary debates over nuclear stewardship (cross-ref D05).

## 2.5 Early theory consolidation (1928–1940)

The discovery era ran parallel to a theoretical consolidation that supplied the field's working equations:

- **α-decay theory (1928).** George Gamow, independently Ronald Gurney and Edward Condon, explained α decay as quantum tunneling through the Coulomb barrier — the first application of wave mechanics to nuclei, and the first quantitative account of radioactive decay (Level A; src: [D23-B13] Gamow, *Z. Phys.* 51 (1928), 204–212; [D23-B14] Gurney & Condon, *Nature* 122 (1928), 439–441). The physical picture: an α particle preformed inside the nucleus must tunnel through a Coulomb barrier whose height for heavy emitters is ~25–30 MeV while its decay energy Q_α is only ~4–9 MeV — classically forbidden, quantum mechanically inevitable with a probability that explains half-lives spanning 10⁻⁶–10¹⁰ yr. The Geiger–Nuttall law — an empirical linear relation between log(half-life) and Z_daughter/√Q_α (equivalently 1/√E for a given emitter series) — fell out of the WKB penetration integral, converting a mysterious empirical regularity into a test of barrier-penetration theory (Level A; src: [D23-B02] Geiger & Nuttall, *Phil. Mag.* 24 (1912), 611–620). The full derivation is deferred to Part 4 §4.5.1 and Part 5 §5.5.1.
- **β-decay theory (1933–34).** Enrico Fermi's theory of β decay — a contact four-fermion interaction producing electron + antineutrino — explained the continuous β spectrum that had defeated Bohr's energy-conservation defense (Pauli had proposed the neutrino in 1930 to save energy conservation; the antineutrino was confirmed by Reines and Cowan in 1956 via the inverse reaction ν̄_e + p → e⁺ + n in a water-Cherenkov detector near a reactor) (Level A; src: [D23-B04] Fermi, *La Ricerca Scientifica* 4 (1933), 491–495; English translation *Am. J. Phys.* 36 (1968); detection per [D23-B109] Kragh). Fermi's theory was the first successful quantum field theory of a weak process — the template later generalized into the V−A electroweak theory (cross-ref D21/D22).
- **The semi-empirical mass formula (1935).** Hans Bethe and C. F. von Weizsäcker independently derived the liquid-drop mass formula — volume, surface, Coulomb, asymmetry, and pairing terms — predicting binding energies and the valley of β stability (Level A; src: [D23-B05] Bethe & Weizsäcker, *Z. Phys.* 96 (1935), 331–347; [D23-B06] Weizsäcker). The model treats the nucleus as an incompressible charged fluid drop: volume and surface terms reflect the short-range saturated strong force, the Coulomb term the proton-proton repulsion, the asymmetry term the neutron-proton force difference, and the pairing term the extra binding of even–even nuclei. Its accuracy (~2–3 MeV rms for heavy nuclei) is remarkable for five parameters and remains the conceptual backbone of all modern mass models (Level B; modern surveys [D23-B53] Erler et al.; [D23-B54] Stone–Reinhard). Bethe's 1942 review "Theoretical Nuclear Physics" (Reports on Progress in Physics 9, 69–229) codified the field (Level A; src: [D23-B24]).
- **Isospin (1932–37).** Werner Heisenberg introduced isospin — the proton–neutron exchange symmetry of the nuclear force — in 1932; Eugene Wigner developed the formalism in 1937, showing that nuclear states organize into isospin multiplets (Level A; src: [D23-B15] Heisenberg, *Z. Phys.* 77–80 (1932–33); [D23-B16] Wigner, *Phys. Rev.* 51 (1937), 106–119). The physical content: the strong nuclear force acts identically on protons and neutrons to first approximation — it does not distinguish them — so states differing only by p↔n interchange are degenerate in isospin T and split only by the smaller symmetry-breaking terms (Coulomb repulsion and the neutron–proton mass difference). Mirror nuclei such as ³H/³He and the T = 1 triplet ¹⁴C/¹⁴N/¹⁴O are the classic multiplets; isospin later became the organizing symmetry of the Standard Model's weak isospin (cross-ref D22). The approximation is good to ~1–2% in energies — Level B as a symmetry, broken explicitly by electromagnetism.
- **Compound nucleus (1936).** Niels Bohr's hypothesis that a captured nucleon shares its energy among all A nucleons, so that decay proceeds statistically after equilibration, unified capture, evaporation, and resonance phenomena (Level B; src: [D23-B112] Bohr Collected Works Vol. 9). In modern terms the compound nucleus is a long-lived, highly excited intermediate state whose decay "forgets" the entrance channel — the physical basis of the Hauser–Feshbach statistical theory of reactions (Part 4 §4.4.3, Part 6 §6.2.2; Level B; src: [D23-B27] Hauser & Feshbach 1952).

By 1940 the field had its objects (nuclei, neutrons, isotopes), its discoveries (radioactivity, artificial radioactivity, fission), and its theoretical scaffolding (tunneling decay theory, mass formula, isospin, compound nucleus). The next installment takes up the post-war transformation: the shell model, the collective model, the thermonuclear age, and the exotic-nuclei revolution.

---

*Installment 1 ends at §2.5. Installment 2 continues Part 2 (§§2.6–2.9: shell model era 1948–1963; thermonuclear age; exotic nuclei 1970–present; historical controversies) and then proceeds to Part 3 (Fundamental Concepts and Terminology).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    V — Quantum and Fundamental Physics
CURRENT DOMAIN:        23 — Nuclear Physics
CURRENT DOCUMENT ID:   PHYS-D23
CURRENT PART:          2 (historical development, through §2.5 / year ~1940)
CURRENT CHAPTER:       Part 1 (complete); Part 2 Part A (complete)
COMPLETED SECTIONS:    Part 1 §§1.1–1.6; Part 2 §§2.1–2.5 (1896–1940 discovery era)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 2 Part B §§2.6–2.9; Parts 3–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: 6,901 of 80,000 target (Inst-01 only; ~8.6% cumulative)
SOURCES CONSULTED:     plan/RECONNAISSANCE.md; plan/TOC_AND_ALLOCATION.md;
                       plan/BIBLIOGRAPHY.md (keys cited: B01,B02,B03,B04,B05,B06,
                       B07,B08,B09,B10,B11,B12,B13,B14,B15,B16,B24,B76,B99,B102,
                       B105,B106,B108,B109,B112,B114)
EQUATIONS DOCUMENTED:  Rutherford differential cross section dσ/dΩ (Part 2 §2.2.2);
                       distance of closest approach d = 2.88 Z/E_cm fm (eq. 1);
                       both flagged Level A with unit checks
IMPORTANT CONCEPTS ESTABLISHED: nucleus definition (Z protons + N neutrons,
                       A=Z+N, r₀≈1.2 fm, ρ≈0.16 fm⁻³); magic numbers; drip lines;
                       chart of nuclides (~3,300 observed); transmutation;
                       half-life; isotopes; atomic number Z; neutron discovery
                       (Chadwick 1932); artificial radioactivity (Joliot-Curie,
                       Fermi 1934); slow neutrons & cadmium; Szilard patent
                       1934; fission (Hahn–Strassmann 1938; Meitner–Frisch
                       1939; Bohr–Wheeler barrier ~5–6 MeV); CP-1 1942;
                       Trinity 1945; Little Boy/Fat Man; Szilard petition;
                       α tunneling (Gamow/Gurney–Condon 1928); Geiger–Nuttall
                       law; Fermi β theory; Pauli neutrino/Reines–Cowan 1956;
                       Bethe–Weizsäcker mass formula 1935; Heisenberg isospin;
                       Wigner isospin formalism 1937; Bohr compound nucleus 1936
CROSS-REFERENCES CREATED: D18 (atomic), D19 (molecular), D20 (QM), D21 (QFT),
                       D22 (particle/QCD), D32/D31 (stellar sites), D33 (BBN),
                       D36 (fusion confinement), D40 (medicine), D41 (generic
                       experiments), D43 (reactor engineering), D45 (accelerators),
                       D07 (statistical mechanics), D05 (scientific responsibility)
UNRESOLVED RESEARCH QUESTIONS: none blocking; historical credit questions
                       (Hahn–Meitner, Szilard priority) deferred to Part 2b §2.9
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D23-Inst-02.md — Part 2 Part B:
                       §2.6 shell-model era (Mayer 1948–49, Jensen 1949, Nobel
                       1963, Nilsson 1955, Bohr–Mottelson 1953, Hill–Wheeler,
                       Strutinsky 1967–68); §2.7 thermonuclear age & H-bomb
                       (EBR-I 1951, Shippingport/Calder Hall, Teller–Ulam, Mike
                       1952, Hoyle 1953–54 + B²FH 1957); §2.8 exotic nuclei &
                       modern era (radioactive beams, Tanihata 1985 halos,
                       islands of inversion, shell quenching, mass models, GW170817
                       2017, FRIB/SPIRAL2); §2.9 historical controversies.
                       Target ~8,000 words.
```
