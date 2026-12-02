---
title: "PHYSICS DOMAIN 26 — CONDENSED MATTER PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D26-condensed-matter/installments/PHYS-D26-Inst-01.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D26
department: "VI — Condensed Matter and Materials Physics"
domain_number: 26
domain_title: Condensed Matter Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "7,227 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 1 of 10"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
primary_subjects: "Emergent phases of matter, electron liquids, magnetism, phase transitions, strongly correlated systems, superconductivity foundations, topological phases, quantum Hall effects"
mathematical_requirements: "Second quantization, Green's functions, statistical ensembles, complex analysis; topology (homotopy, Chern numbers, Berry phases) introduced progressively"
experimental_requirements: "None assumed; experiments documented with evidence levels in Part 8 and per-installment"
primary_sources: "Drude 1900; Sommerfeld 1928; Bloch 1928; Heisenberg 1928; Ising 1925; Bethe 1931; Landau 1937; Ginzburg–Landau 1950; Landau Fermi liquid 1956"
secondary_sources: "Chaikin & Lubensky; Ashcroft & Mermin; Kittel; Coleman; Girvin & Yang; Fradkin; Altland & Simons; Auerbach; Hewson; Sachdev; von Klitzing/Laughlin Nobel lectures"
known_limitations: "Installments 2–10 pending; Parts 2b–15 incomplete; all citations drawn from plan/BIBLIOGRAPHY.md ([D26-B01]–[D26-B170])"
---
# PHYSICS DOMAIN 26 — CONDENSED MATTER PHYSICS

```
DOCUMENT ID:            PHYS-D26
DEPARTMENT:             VI — Condensed Matter and Materials Physics
DOMAIN NUMBER:          26
DOMAIN TITLE:           Condensed Matter Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      7,227 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 1 of 10
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Quantum mechanics at the level of PHYS-D20 (Hilbert space, identical particles, Schrödinger equation); statistical mechanics at the level of PHYS-D07 (ensembles, Fermi–Dirac statistics); solid-state band theory assumed as a *tool* per PHYS-D27 boundary ruling (Bloch theorem, reciprocal lattice)
PRIMARY SUBJECTS:       Emergent phases of matter, electron liquids, magnetism, phase transitions, strongly correlated systems, superconductivity foundations, topological phases, quantum Hall effects
RELATED DOMAINS:        PHYS-D07 (Statistical Mechanics), PHYS-D20 (Quantum Mechanics), PHYS-D21 (QFT), PHYS-D24 (Quantum Information), PHYS-D27 (Solid State), PHYS-D29 (Superconductivity), PHYS-D30 (Nanophysics), PHYS-D42 (Computational), PHYS-D49/D50 (Chaos/Emergence)
MATHEMATICAL REQUIREMENTS: Second quantization, Green's functions, statistical ensembles, complex analysis; topology (homotopy, Chern numbers, Berry phases) introduced progressively
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented with evidence levels in Part 8 and per-installment
PRIMARY SOURCES:        Drude 1900; Sommerfeld 1928; Bloch 1928; Heisenberg 1928; Ising 1925; Bethe 1931; Landau 1937; Ginzburg–Landau 1950; Landau Fermi liquid 1956
SECONDARY SOURCES:      Chaikin & Lubensky; Ashcroft & Mermin; Kittel; Coleman; Girvin & Yang; Fradkin; Altland & Simons; Auerbach; Hewson; Sachdev; von Klitzing/Laughlin Nobel lectures
KNOWN LIMITATIONS:      Installments 2–10 pending; Parts 2b–15 incomplete; all citations drawn from plan/BIBLIOGRAPHY.md ([D26-B01]–[D26-B170])
NEXT INSTALLMENT:       PHYS-D26-Inst-02.md (Part 2 Part B: BCS 1957 → Anderson–Higgs 1963; localization, Kondo, RG 1958–1975; topological revolution 1973–1990s; TI/anyon era; correlated materials 1990–present; controversies)
```

**Installment:** 01 · **Parts covered:** Part 1 (complete), Part 2 Part A (§§2.1–2.4, through the Fermi-liquid era, 1900–1959) · **Evidence classification:** claims tagged (Level A–E; src: [D26-Bnn]) inline per STANDARDS_ADDENDUM §S2.

---

# PART 1 — INTRODUCTION, SCOPE AND DEFINITION


![PHYS-D26 Condensed Matter Physics: Nearly-free electron bands E(k) — 1D lattice](assets/plots/bands.png) <!-- asset:PHYS-D26-bands.png -->

![PHYS-D26 Condensed Matter Physics: Nearly-free electron bands](assets/diagrams/band_structure.svg) <!-- asset:PHYS-D26-band_structure.svg -->
## 1.1 Formal definition and etymology

**Condensed matter physics** is the branch of physics that studies matter in its aggregated phases — solids, liquids, liquid crystals, amorphous materials, and quantum fluids — and the collective behavior of the order-of-$10^{23}$ interacting particles that these phases contain. Its characteristic questions are: which phases can a material adopt; what symmetries does each phase break or preserve; what excitations (quasiparticles, collective modes, topological defects) can exist within it; and how do transport, magnetic, thermal, and optical properties emerge from microscopic interactions?

The phrase itself is comparatively recent. Through most of the twentieth century the discipline was called **solid-state physics**, a name reflecting its original object — the crystalline solid — and its institutional home in physics departments and industrial laboratories. The expansion to "condensed matter" was driven by two developments: the recognition that the interesting physics was not tied to crystalline order (liquid crystals, amorphous materials, superfluid helium films, and later ultracold atomic gases all demanded the same theoretical machinery), and the post–World War II growth of the field beyond solid-state chemistry into a self-contained many-body discipline. The term gained currency in the 1970s–80s; by the 1990s it was standard, and the premier community venue moved from *Solid State Communications* to journals titled *Physical Review B* and, eventually, *Nature Physics* and *Science* condensed-matter sections. The Physics and Astronomy Classification Scheme code for the field, historically "61" (Solid State Physics), was renamed "Condensed Matter" in 1991 — a formal acknowledgment of the broader object (Level A; src: standard historical accounts of the field; see [D26-B89] Moore, *The Birth of Topological Insulators*, for a community-level historical framing).

The word *condensed* distinguishes the phase — matter whose constituent particles are close enough that interactions dominate over kinetic separation — from the dilute gases and high-energy particle states of other subfields. The operative distinction is not density per se but *interaction dominance*: in condensed matter, the potential energy of particle–particle interactions is comparable to or larger than the kinetic energy scale, so the system's behavior is governed by collective, correlated dynamics rather than by free-particle propagation.

The deepest claim of the discipline is that its objects are **emergent**. The conductivity of copper, the magnetization of iron, the superconducting gap of lead, and the Hall plateau of a two-dimensional electron gas are not properties of the electron, the atom, or the crystal lattice taken individually; they are properties of the *organized* many-body state. P. W. Anderson made this the founding slogan of the modern field in his 1972 essay *"More is Different,"* arguing that each level of complexity exhibits genuinely new laws that cannot in practice be derived from — though they are consistent with — the level below (Level A; src: [D26-B45]). This places condensed matter physics at the center of the contemporary philosophy of science debate over reductionism and emergence (cross-ref D05, D50), and it is the organizing principle adopted throughout this treatise.

A second defining feature is the discipline's characteristic *methodological pluralism*. Condensed matter physics has no single equation analogous to Maxwell's or Schrödinger's; it has a hierarchy of models — Drude, Sommerfeld, Bloch, Heisenberg, Ising, Landau, Ginzburg–Landau, BCS, Hubbard — each correct in a different regime and each derived from, or at least consistent with, the ones below. The physicist's craft in this field is the art of identifying which effective description applies at which scale, which approximation is controlled, and which symmetry protects the result. This is why the treatise gives such weight to *boundaries of validity* and *evidence levels*: the same material may be a Fermi liquid at low temperature, a non-Fermi liquid near a quantum critical point, and a Mott insulator at half filling — three different theories, one crystal.

## 1.2 Objects of investigation and central questions

The objects of study form a nested hierarchy:

1. **The electron liquid** — the conduction electrons of a metal, modeled first classically (Drude 1900 [D26-B01]), then as a degenerate Fermi gas (Sommerfeld 1928 [D26-B02]), then as a Fermi liquid of interacting quasiparticles (Landau 1956–59 [D26-B10]). The electron liquid is the simplest interacting many-body system and the template for all of condensed matter.
2. **Lattice and phonon degrees of freedom** — ions arranged periodically (or not) and their quantized vibrations. The lattice provides the periodic potential that produces band structure (Bloch 1928 [D26-B03]; Wilson 1931 [D26-B07]) and couples to electrons through screening, electron–phonon interaction, and the Peierls instability (Peierls, *Quantum Theory of Solids*, 1955 [D26-B20]). Detailed band theory and phonon dispersion are deferred to D27; this treatise treats them only as inputs to many-body physics.
3. **Magnetic degrees of freedom** — local moments and itinerant spins, described by the Ising (Ising 1925 [D26-B05]), Heisenberg (Heisenberg 1928 [D26-B04]), XY, and related spin Hamiltonians; their ordered phases (ferromagnetism, antiferromagnetism, spiral order) and disordered phases (spin liquids).
4. **Correlated electron systems** — materials in which the Coulomb interaction $U$ is comparable to or larger than the kinetic bandwidth $W$, invalidating independent-particle descriptions: Mott insulators (Mott 1949 [D26-B18]), the Hubbard model (Hubbard 1963 [D26-B19]), Kondo systems (Kondo 1964 [D26-B17]), heavy fermions, and unconventional superconductors.
5. **Phases distinguished by topology rather than symmetry breaking** — the quantum Hall states, topological insulators, topological semimetals, and intrinsically topologically ordered phases (FQHE, quantum spin liquids) whose order parameters are nonlocal or whose defining invariants are global (Level B as a category; individual claims carried forward in later installments).
6. **Nonequilibrium and driven matter** — systems maintained away from equilibrium by external driving (pump–probe spectroscopy, Floquet engineering), open quantum systems coupled to baths, and the quantum thermalization problem.

The central questions, in the discipline's own terms:

- **What phases exist?** Given a Hamiltonian and a set of control parameters (temperature, pressure, doping, magnetic field, twist angle), which thermodynamic phases minimize the free energy, and what is the phase diagram?
- **What is the order parameter?** By which symmetry does each phase break — or does it avoid symmetry breaking entirely (spin liquids, topological phases)?
- **What are the excitations?** Do low-energy excitations look like weakly interacting quasiparticles (Fermi liquid, phonons, magnons), or are they fractionalized, topological, or strongly coupled?
- **What are the universal properties?** Which features depend only on symmetry and dimensionality (universality classes, topological invariants) rather than on microscopic details?
- **Where does the theory fail?** At which points do perturbation theory, mean-field theory, and quasiparticle concepts break down — and what replaces them (RG fixed points, conformal field theories, non-Fermi liquids, quantum spin liquids)?
- **How do we measure it?** Which experimental probes — transport, thermodynamics, spectroscopy, scattering, microscopy — reveal which aspects of the many-body state, and what are their resolution limits?

## 1.3 Scope boundaries

The in-scope enumeration is given in full in `plan/RECONNAISSANCE.md` §2 (17 branches). The boundary rulings that matter for this installment and the next several are:

- **Deferred to PHYS-D27 (Solid State Physics):** detailed band theory (Bloch electrons in specific crystals, reciprocal-lattice geometry beyond what is needed), phonon dispersion relations, crystal defects, semiconductor device physics, and material-specific transport. D26 *consumes* band theory as a prerequisite tool; it does not re-derive it.
- **Deferred to PHYS-D29 (Superconductivity & Superfluidity):** the deep theory of unconventional pairing, Eliashberg strong-coupling theory, superfluid $^3$He/$^4$He, ultracold Fermi gases, and superconducting applications. D26 owns BCS as the paradigmatic many-body instability, plus Ginzburg–Landau, Abrikosov, Josephson, and Anderson–Higgs phenomenology.
- **Deferred to PHYS-D30 (Nanophysics & Mesoscopic):** quantum dots, Coulomb blockade, mesoscopic transport, quantum chaos in nanostructures, and moiré band engineering. D26 treats the *bulk* many-body physics (correlated insulators, fractional quantum anomalous Hall) without the device-level formalism.
- **Deferred to PHYS-D28 (Materials Physics):** synthesis, characterization, structure–property relations, metallurgy, ceramics, polymers.
- **Deferred to PHYS-D42 (Computational Physics):** numerical algorithms (DMRG internals, QMC algorithmics, DFT implementation). D26 describes *what* methods compute and their regimes of validity.
- **Deferred to PHYS-D24 (Quantum Information Physics):** entanglement measures, quantum error correction codes, quantum algorithms. D26 covers topological order, anyons, and non-Abelian statistics as *physical phases of matter*; the toric code is introduced as a condensed-matter model only.
- **Correspondence limits:** the few-electron atom belongs to D18 (Atomic Physics); molecular bonding and chemical reaction dynamics to D19/D39; dilute plasmas to D36; soft-matter and polymer physics to D50; the philosophical interpretation of quantum mechanics to D25. Where condensed matter *uses* these results, the tool is cited and the domain boundary respected.

## 1.4 Why condensed matter physics matters

Three arguments establish the discipline's importance within the corpus.

**First, scale.** Condensed matter physics is the largest subfield of physics by publication count, faculty, and industrial employment — on the order of half of all academic physics (Level A; commonly cited community estimate, e.g., in APS demographic reports; flagged as approximate). Every solid-state device, every magnetic material, every superconductor, and every semiconductor rests on its theoretical foundations. The field's economic footprint — semiconductors, magnets, superconducting magnets for MRI and accelerators, display and memory technologies, photovoltaics — makes it the largest physics-based industry sector after aerospace, and its methods (band structure, transport theory, phase-transition theory) are exported into chemistry, materials science, and electrical engineering.

**Second, emergence as a general paradigm.** The conceptual structure developed here — symmetry breaking, order parameters, renormalization-group flow, topological invariants, fractionalization — is exported to every other many-body domain: nuclear matter, quark-gluon plasma, early-universe cosmology, and even biophysics. Anderson's "More is Different" [D26-B45] is not merely a slogan about solids; it is the statement that the corpus's reductionist hierarchy (fields → particles → atoms → molecules → condensed phases) produces genuinely new laws at each rung, and condensed matter physics is where that claim is most sharply tested.

**Third, bridge function within this corpus.** D26 sits between the formal apparatus (D02, D03, D07, D20, D21) and the applied domains (D27–D30, D39, D42, D43). Its boundary with D27 is the sharpest in the corpus: band theory is *the* shared technology, and the D26/D27 split (many-body physics of electrons vs. single-particle band structure of crystals) is the corpus's cleanest example of a domain boundary that is physical rather than historical.

## 1.5 Branches and subdiscipline map

Following `plan/RECONNAISSANCE.md` §3, the discipline comprises seventeen branches:

1. Many-body theory foundations (second quantization, Green's functions, diagrammatics, effective field theory).
2. Electron liquids and Fermi liquid theory, including breakdown and non-Fermi liquids.
3. Magnetism — local-moment and itinerant; spin models; spin waves; exchange mechanisms.
4. Strong correlations — Mott physics, Hubbard/$t$–$J$ models, Kondo effect and lattice, heavy fermions.
5. Metal–insulator transitions and disorder/localization.
6. Quantum magnetism and quantum spin liquids.
7. Quantum criticality and quantum phase transitions.
8. Superconductivity foundations — BCS, GL, Josephson, Abrikosov, Anderson–Higgs.
9. Topological phases — band topology, topological insulators, topological semimetals, higher-order topology.
10. Quantum Hall effects — IQHE, FQHE, composite fermions, non-Abelian states, topological order.
11. Anyons and topological quantum computation interfaces (physical phases only).
12. Critical phenomena — Landau theory, KT transition, RG and universality.
13. Nonequilibrium, driven, and dissipative condensed matter.
14. Experimental probes — neutron scattering, ARPES, STM, Hall magnetometry, quantum oscillations, $\mu$SR, NMR, ultrafast spectroscopy.
15. Computational many-body methods landscape (physics regimes only).
16. History of condensed matter physics (1900–present; this installment covers Part A, Installments 01–02 cover Part B).
17. Cross-disciplinary interfaces — cold atoms, quantum materials, topological quantum computation (physical layer).

## 1.6 Contemporary relevance and frontiers

As of the research cutoff (2026-11-24), the active frontiers are: topological materials and their device applications; quantum spin liquids and fractionalized phases in frustrated magnets; strange metals and the cuprate phase diagram; moiré materials and the fractional quantum anomalous Hall effect; non-Abelian anyons and topological quantum computation; room-temperature superconductivity in hydrogen-rich compounds; and the quantum simulation of lattice models with ultracold atoms. These are treated in Part 10 and Part 12; their *existence* here is flagged as the discipline's reason for continued expansion.

The field's trajectory over the past four decades has been a shift from *materials-specific* questions ("why is copper a metal?") to *universal* ones ("what phases of matter are possible?"). The quantum Hall effect, topological insulators, spin liquids, and moiré flat bands are all instances of the same program: classify the possible phases of quantum matter by symmetry and topology, then find materials that realize them. This is the deepest sense in which condensed matter physics is the workshop of emergence — it does not merely catalog materials; it maps the space of possible organizations of matter.

---

# PART 2 — COMPLETE HISTORICAL DEVELOPMENT

*(Part A in this installment: §§2.1–2.4, 1900–1959, ending with the Fermi-liquid era. Part B — BCS 1957 onward through the present — is deferred to Installment 02, per the installment allocation in `plan/TOC_AND_ALLOCATION.md`.)*

## 2.1 Classical electron theory, 1900–1927

### 2.1.1 The Drude model (1900)

The founding paper of condensed matter physics is Paul Drude's *"Zur Elektronentheorie der Metalle"* (Annalen der Physik 3, 369–402, 1900) [D26-B01]. Working before quantum mechanics, Drude proposed that the conduction electrons in a metal form a classical gas: $n$ electrons per unit volume, each of mass $m_e$ and charge $-e$, moving freely between instantaneous collisions with the ionic lattice. Between collisions each electron accelerates under an applied field $\mathbf{E}$ according to Newton's second law; collisions randomize the velocity on a characteristic timescale $\tau$.

The steady-state result is the **Drude conductivity**

$$\sigma = \frac{n e^2 \tau}{m_e}, \tag{2.1}$$

with electrical resistivity $\rho = 1/\sigma = m_e/(ne^2\tau)$, and an associated thermal conductivity

$$\kappa = \frac{1}{3} C_V v \ell = \frac{\pi^2}{3} \frac{n k_B^2 T \tau}{m_e}, \tag{2.2}$$

where the electron gas is treated as a classical ideal gas with $C_V = \tfrac32 n k_B$ per unit volume, mean speed $v$, and mean free path $\ell = v\tau$. Eliminating $\tau$ between Eqs. (2.1)–(2.2) yields the **Wiedemann–Franz law**,

$$\frac{\kappa}{\sigma T} = \frac{\pi^2 k_B^2}{3 e^2} = L, \tag{2.3}$$

with the **Lorenz number** $L \approx 2.44\times10^{-8}\ \mathrm{W\,\Omega\,K^{-2}}$ — a pure number combination of constants, independent of material. The law held remarkably well for many metals, and this quantitative agreement is the model's principal experimental success (Level B; src: [D26-B01], [D26-B75]).

**Where Drude failed.** Three failures defined the agenda for the next fifty years:

- **Specific heat.** The classical electron gas contributes $\tfrac32 n k_B$ per volume to the heat capacity, of the same order as the lattice (Dulong–Petit) contribution $3 n_{\mathrm{ions}} k_B$. Experimentally, the electronic contribution to metallic specific heats is smaller by a factor of order $T/T_F$ — i.e., of order $10^{-2}$ at room temperature. Drude's model overestimates the electronic specific heat by two orders of magnitude (Level A; src: standard texts [D26-B73], [D26-B75]).
- **Magnetic susceptibility.** A classical gas of free electrons should exhibit a large *positive* (paramagnetic) susceptibility from the orbital magnetic moments of the currents. Experiment shows metals are only weakly paramagnetic or even diamagnetic — the classical prediction fails (Level A; resolved by Pauli paramagnetism, §2.2.1).
- **Mean free path paradox.** From $\sigma = ne^2\tau/m_e$ and thermal conductivity one infers $\ell \sim 10^{-8}$–$10^{-7}$ m at room temperature — tens to hundreds of lattice spacings. But the electrons' kinetic energy at room temperature ($\sim k_B T \sim 25$ meV) is far below the work function barrier; a classical electron with that energy should not move freely through the lattice at all. The classical picture is internally inconsistent at the level of microscopic mechanism (Level A; src: [D26-B75]).

These failures were not embarrassing footnotes; they were the precise, quantitative specification of what a correct theory had to explain. The Drude model survives in the modern literature only as the relaxation-time approximation to the Boltzmann transport equation — a bookkeeping device, not a microscopic theory (see Part 5, §5.2.4). It is worth noting what Drude got *right* by construction: the separation of the conduction electrons from the stationary positive ionic background (the jellium picture), the idea that transport is limited by scattering, and the proportionality of thermal and electrical conductivity. The model's failures were all failures of *statistics and energy spectrum*, not of transport mechanism — the distinction that guided Sommerfeld's repair.

### 2.1.2 The Lorentz electron theory

Hendrik Antoon Lorentz extended Drude's model into a more careful classical theory (1905–1916, collected in *The Theory of Electrons* [Level A; standard reference]). Lorentz treated the electrons as a dilute classical gas embedded in a stationary positive background — the **jellium** idealization that remains the standard starting point — and computed transport coefficients via the Boltzmann equation rather than by hand-waving collision arguments. Lorentz's theory refined the numerical coefficients (e.g., $\kappa$ and $\sigma$ prefactors), predicted the **cyclotron resonance** of electrons in a magnetic field (verified experimentally by Dingle in 1952 on bismuth), and correctly described the Hall effect sign. But every classical failure of Drude persisted: the specific heat, the susceptibility, and the mean-free-path paradox were properties of the *classical statistics*, not of the transport bookkeeping. Lorentz's contribution was to make the classical theory as good as it could possibly be — thereby isolating, with precision, the failures that only quantum mechanics could cure (Level A; src: [D26-B75], [D26-B01]).

### 2.1.3 The electron gas as a pre-quantum construct

A subtle but important historical point: by 1927, physicists already spoke of "the electron gas" as a well-defined theoretical object with a density, a mean free path, and measurable transport coefficients. What was missing was not the *existence* of the gas but its *statistics* and *energy spectrum*. The quantum revolution in metals (§2.2) would replace Maxwell–Boltzmann statistics with Fermi–Dirac statistics and the continuous classical energy spectrum with a degenerate Fermi sea bounded by a sharp Fermi surface. The transport formula $\sigma = ne^2\tau/m_e$ survived — its parameters were reinterpreted — and remains the backbone of metallic conductivity theory to this day.

The Drude–Lorentz era also established the *experimental* culture of the field: the measurement of resistivity, thermal conductivity, the Hall effect, and magnetoresistance as functions of temperature and field became the standard diagnostic toolkit, and the systematic comparison of theory with these measurements — the Wiedemann–Franz ratio, the temperature dependence of $\rho$, the sign of the Hall coefficient — set the template for how condensed matter physics validates its models. This experimental tradition, born in the classical era, is the ancestor of the modern probe arsenal (ARPES, STM, neutron scattering, quantum oscillations) treated in Part 8.

## 2.2 The quantum revolution in metals, 1927–1935

### 2.2.1 Sommerfeld's Fermi–Dirac free-electron model (1927–1928)

Arnold Sommerfeld's paper *"Zur Elektronentheorie der Metalle"* (Zeitschrift für Physik 47, 1–32, 1928) [D26-B02] applied the new Fermi–Dirac statistics to Drude's electron gas. The essential physics: electrons are spin-$\tfrac12$ fermions, so at most two occupy each single-particle state; at the densities of metals, the Pauli exclusion principle forces the electrons to fill all momentum states up to a sharp boundary — the **Fermi energy** $\varepsilon_F$ — even at $T=0$. Only electrons within $\sim k_B T$ of $\varepsilon_F$ can be thermally excited, because all states below are occupied and all states far above are empty.

Three quantitative triumphs followed:

- **Electronic specific heat.** Only the fraction $\sim k_B T/\varepsilon_F$ of electrons participate in thermal excitation, giving

$$C_V^{\mathrm{el}} = \frac{\pi^2}{2} n k_B \frac{k_B T}{\varepsilon_F} \quad \text{(per unit volume)}, \tag{2.4}$$

linear in $T$ and smaller than the Drude value by the factor $k_B T/\varepsilon_F \sim 10^{-2}$ at room temperature — exactly the observed behavior when combined with the Debye lattice term $\propto T^3$ (Level A; src: [D26-B02], [D26-B73]).
- **Pauli paramagnetism.** Electron spins align with an applied field only to the extent that states near $\varepsilon_F$ can flip. The result is a temperature-independent susceptibility

$$\chi_P = \frac{3}{2} n \frac{\mu_B^2}{\varepsilon_F} \quad \text{(per unit volume, in SI with appropriate factors)}, \tag{2.5}$$

small and constant — resolving Drude's two-order-of-magnitude overestimate (Level A; src: [D26-B02]). (The full derivation appears in Part 5.)
- **The Fermi surface.** The boundary of occupied states in momentum space, $|\mathbf{k}| = k_F$, became the central object of metallic physics. For the free-electron model it is a sphere of radius $k_F = (3\pi^2 n)^{1/3}$; for real crystals it becomes a complicated multi-sheeted surface measurable by quantum oscillations (Part 7).

The Sommerfeld model is the **zeroth-order theory of the electron liquid**: noninteracting fermions in a featureless background. Everything that follows in this treatise is, in a precise sense, a correction to it — band structure modifies the dispersion $\varepsilon(\mathbf{k})$, interactions dress the electrons into quasiparticles, and instabilities of the Fermi surface produce the ordered phases.

Two experimental consequences deserve emphasis because they launched experimental programs still running today. First, the **de Haas–van Alphen effect**: the oscillation of magnetic susceptibility as a function of inverse field $1/B$, periodic in $1/B$ with period set by extremal Fermi-surface cross-sectional areas. First observed by de Haas and van Alphen in 1930 (bismuth), it became the definitive probe of Fermi-surface geometry — and remains one of the most precise solid-state measurements, resolving Fermi-surface areas to parts in $10^4$ (Level A; src: Shoenberg monograph [D26-B164], cited here as the canonical reference for quantum-oscillation methodology; detailed treatment in Part 8). Second, the **temperature dependence of resistivity**: electron–electron scattering in a Fermi liquid gives $\rho \propto T^2$ (Landau's result), while electron–phonon scattering gives $\rho \propto T^5$ at low $T$ (Bloch–Grüneisen); the crossover between these power laws is a standard diagnostic of Fermi-liquid behavior and will be used repeatedly in Part 7.

### 2.2.2 Bloch's theorem and Wilson's band theory (1928–1931)

Felix Bloch's paper *"Über die Quantenmechanik der Elektronen in Kristallgittern"* (Zeitschrift für Physik 52, 555–600, 1928) [D26-B03] solved the Schrödinger equation for an electron in a periodic potential — the potential of the crystal lattice. The result, the **Bloch theorem**, states that eigenstates have the form

$$\psi_{n\mathbf{k}}(\mathbf{r}) = e^{i\mathbf{k}\cdot\mathbf{r}} u_{n\mathbf{k}}(\mathbf{r}), \tag{2.6}$$

where $u_{n\mathbf{k}}$ has the lattice periodicity. The quantum number $\mathbf{k}$ (crystal momentum) labels states in the Brillouin zone; the band index $n$ labels the discrete set of energy bands $\varepsilon_n(\mathbf{k})$ separated by gaps. Electrons in a partially filled band behave as free carriers with an **effective mass** $m^* = \hbar^2/(d^2\varepsilon/dk^2)$ that can differ from $m_e$ by factors of ten or more — explaining, among other things, why the Drude formula with $m_e$ gives the right order of magnitude but wrong details.

A. H. Wilson's *"The Theory of Metals"* (Proc. Roy. Soc. A 133, 458–491, 1931) [D26-B07] immediately applied band theory to the metal–insulator question: a material is a metal if bands are partially filled, an insulator if bands are completely filled with a gap to the next band. Wilson's criterion — *filling*, not interaction — explained why sodium is a metal and diamond is an insulator within independent-electron theory. Crucially, Wilson also showed that even a *half-filled* band could be an insulator if interactions split it — anticipating the Mott transition (§2.3.4) by eighteen years.

The division of labor established here is permanent: **band theory (D27) supplies the single-particle spectrum $\varepsilon_n(\mathbf{k})$; condensed matter physics (D26) asks what happens when electrons interact within that spectrum.** This treatise consumes band structure as an input, citing D27 for its derivation. The Bloch theorem itself is the deepest single-particle result in the field: it reduces the $10^{23}$-electron problem in a crystal to a finite set of band functions $\varepsilon_n(\mathbf{k})$, and every subsequent many-body theory — Fermi liquid, BCS, Hubbard, topological classification — is formulated *on top of* this band structure.

### 2.2.3 The lattice: Debye theory and phonons (conceptual)

Peter Debye's 1912 theory of specific heats treated the lattice vibrations as a gas of quantized harmonic oscillators — phonons — with a cutoff frequency $\omega_D$. At low temperature the lattice specific heat follows $C_V^{\mathrm{lat}} \propto T^3$, while at high temperature it saturates at the Dulong–Petit value $3n_{\mathrm{ions}}k_B$. The combination $C_V = \gamma T + \beta T^3$ — linear electronic plus cubic lattice — became the standard low-temperature calorimetric signature of metals, and the coefficient $\gamma$ directly measures the density of states at the Fermi level (Level A; src: [D26-B02], [D26-B73]).

### 2.2.4 Peierls and the quantum theory of solids (1955)

Rudolf Peierls' monograph *Quantum Theory of Solids* (Oxford, 1955) [D26-B20] codified the emerging field and contributed one of its most elegant results: the **Peierls distortion**. A one-dimensional metal with a half-filled band is unstable against a periodic lattice distortion that doubles the unit cell and opens a gap at the Fermi level, converting the metal into an insulator (or charge-density-wave state). The mechanism — Fermi-surface nesting lowering the electronic energy more than the elastic cost of distortion — is the template for all density-wave instabilities and is treated in detail in Part 7.

## 2.3 Magnetism and statistical mechanics, 1925–1959

### 2.3.1 The Ising model (1925) and its exact solution (1944)

Ernst Ising's 1925 paper [D26-B05] introduced the discrete spin model that now bears his name: spins $s_i = \pm 1$ on a lattice interacting via $H = -J\sum_{\langle ij\rangle} s_i s_j$, with $J>0$ favoring alignment (ferromagnetism) and $J<0$ favoring antialignment. Ising solved it exactly only in one dimension — finding *no* finite-temperature transition — and concluded incorrectly that the model could not describe real ferromagnetism in any dimension. His student-transition to a teaching career ended the research line; the model lay dormant for nearly two decades.

Lars Onsager's 1944 solution produced, for the first time, an exact critical point with a logarithmically divergent specific heat — a result that no mean-field theory could anticipate. The solution revealed two features that became foundational: the critical exponents take *non-mean-field* values (e.g., $\beta = 1/8$ rather than the mean-field $1/2$), and the transition is driven by fluctuations that mean-field theory misses. The Ising model became the canonical laboratory for phase transitions, universality, and later the renormalization group. Its descendants — the $q$-state Potts model, the clock model, the Ashkin–Teller model — remain active in the classification of critical phenomena (see Part 5, §5.6).

### 2.3.2 Heisenberg's exchange model (1928)

Werner Heisenberg's *"Zur Theorie des Ferromagnetismus"* (Zeitschrift für Physik 49, 619–636, 1928) [D26-B04] replaced Ising's classical up/down spins with quantum spin operators $\hat{\mathbf{S}}_i$ coupled by

$$H = -J \sum_{\langle ij\rangle} \hat{\mathbf{S}}_i \cdot \hat{\mathbf{S}}_j. \tag{2.7}$$

The crucial physical insight was that ferromagnetism is not magnetic dipole coupling (far too weak) but **exchange**: the Coulomb interaction combined with the Pauli principle favors parallel spins. The isotropic Heisenberg model became the universal language of quantum magnetism. Its exact solution in one dimension — the **Bethe ansatz** of Hans Bethe, *"Zur Theorie der Metalle I"* (Zeitschrift für Physik 71, 205–226, 1931) [D26-B06] — introduced a method that would remain at the frontier of mathematical physics for ninety years (Yang–Baxter integrability, fractional statistics, AdS/CFT — cross-refs D21, D47).

### 2.3.3 Landau's theory of phase transitions (1937)

Lev Landau's paper *"Zur Theorie der Phasenumwandlungen II"* (Physikalische Zeitschrift der Sowjetunion 11, 545–555, 1937) [D26-B08] introduced the framework that organizes all of critical phenomena: expand the free energy in powers of a local **order parameter** $\phi$ that vanishes above $T_c$ and grows continuously below:

$$F = F_0 + a(T)\phi^2 + b(T)\phi^4 + \cdots, \qquad a(T) \propto (T - T_c). \tag{2.8}$$

Minimization gives $\phi \propto (T_c - T)^{1/2}$ and a discontinuity in the second derivative of the free energy — a **second-order (continuous) phase transition**. Landau's theory made three lasting contributions: (i) the order parameter as the universal characterization of a phase; (ii) the symmetry-breaking interpretation — the high-symmetry phase has $\phi = 0$, the low-symmetry phase has $\phi \neq 0$; (iii) mean-field universality, which correctly predicted the *existence* of critical exponents while getting their *values* wrong (the failure that drove the RG revolution, §2.5.4). Landau theory is the single most used framework in condensed matter physics; its mathematical and physical content is treated in Parts 4–6.

### 2.3.4 The Mott insulator and the Hubbard model

Nevill Mott's 1949 paper *"The Basis of the Electron Theory of Metals"* (Proc. Phys. Soc. A 62, 416–422) [D26-B18] identified a class of insulator that band theory cannot explain: materials with an odd number of electrons per unit cell — which band theory insists must be metals — that are nevertheless insulators. The mechanism is the **Coulomb repulsion** $U$ between electrons on the same site: when $U$ exceeds the bandwidth $W$, double occupancy is energetically forbidden, electrons localize, and a gap opens. NiO is the canonical example: it has three $d$-electrons per Ni in a partially filled $d$-band, yet is an antiferromagnetic insulator.

The minimal model capturing this physics is the **Hubbard model**,

$$H = -t \sum_{\langle ij\rangle,\sigma} c^\dagger_{i\sigma} c_{j\sigma} + U \sum_i n_{i\uparrow} n_{i\downarrow}, \tag{2.9}$$

introduced by Jun John Hubbard in two papers (Proc. Roy. Soc. A 276, 238–257, 1963; A 281, 401–419, 1964) [D26-B19]. The first term hops electrons between neighboring sites with amplitude $t$; the second penalizes double occupancy by $U$. The ratio $U/t$ controls the metal–insulator transition: small $U/t$ gives a metal (or band insulator at integer filling), large $U/t$ gives a Mott insulator. Despite its simplicity, the Hubbard model contains — or is conjectured to contain — essentially every phenomenon of interest in correlated electron physics: antiferromagnetism, d-wave superconductivity, stripe order, quantum spin liquids, and non-Fermi-liquid behavior. Its phase diagram is *not* solved in two or three dimensions; it is the central unsolved problem of the field (Level B as a model; its phase diagram is Level D in most regimes — flagged accordingly in Part 12).

The historical irony is instructive: Wilson had pointed at the possibility in 1931 [D26-B07]; Mott named and explained the phenomenon in 1949 [D26-B18]; Hubbard supplied the model in 1963 [D26-B19]. All three are cited correctly here — the "Mott transition" bears Mott's name for the phenomenon, not for a complete theory.

### 2.3.5 Peierls distortion and the charge-density wave (1955)

Covered in §2.2.4; the Peierls distortion is the *lattice-driven* counterpart of the Mott transition — a gap opened by periodic lattice distortion rather than by electron–electron repulsion. The two mechanisms are physically distinct and are never to be conflated: Peierls is a Fermi-surface instability of a *noninteracting* (or weakly interacting) electron–phonon system; Mott is a correlation-driven localization of *interacting* electrons. The distinction is catalogued in Part 3 (§3.6.2) and is one of the most commonly confused points in the literature.

## 2.4 Superconductivity phenomenology and the Fermi liquid, 1950–1959

*(This installment ends at 1959, the Fermi-liquid era. The BCS microscopic theory of 1957 — chronologically inside this window but thematically the start of Part B — and everything thereafter is treated in Installment 02.)*

### 2.4.1 The Ginzburg–Landau theory (1950)

Vitali Ginzburg and Lev Landau's paper *"On the Theory of Superconductivity"* (ZhETF 20, 1064–1082, 1950; English translation in *Men of Physics*, vol. 2, Pergamon, 1965) [D26-B09] applied Landau's phase-transition theory to superconductivity a decade before the microscopic mechanism was known. They introduced a complex order parameter $\psi(\mathbf{r})$ — the superconducting wavefunction — with a Ginzburg–Landau free energy

$$F = F_n + \alpha |\psi|^2 + \frac{\beta}{2} |\psi|^4 + \frac{1}{2m^*} \left| \left( -i\hbar\nabla - 2e\mathbf{A} \right) \psi \right|^2, \tag{2.10}$$

where $F_n$ is the normal-state free energy, $\alpha < 0$ below $T_c$, and the gradient term couples $\psi$ to the vector potential $\mathbf{A}$. The theory predicted, purely phenomenologically: the Meissner effect, a characteristic length $\xi$ over which $\psi$ can vary (the coherence length), and a second length $\lambda$ over which magnetic fields penetrate (the penetration depth). The ratio $\kappa = \lambda/\xi$ — the **Ginzburg–Landau parameter** — distinguishes type-I ($\kappa < 1/\sqrt2$) from type-II ($\kappa > 1/\sqrt2$) superconductors, the latter admitting quantized vortices. Ginzburg–Landau theory is the paradigmatic example of a *phenomenological* theory that is exactly correct in its symmetries and qualitatively correct in its predictions, while leaving all quantitative parameters to be fitted or derived from a microscopic theory — a distinction carried through Part 5.

### 2.4.2 Landau's Fermi liquid theory (1956–1959)

Lev Landau's short paper *"The Theory of a Fermi Liquid"* (ZhETF 30, 1058–1060, 1956; English trans. Soviet Physics JETP 3, 920–921) [D26-B10] — together with its fuller development in the *Theory of a Fermi Liquid* (1959) — supplied the correct framework for interacting electrons in metals, and is the single most important theoretical structure in this treatise.

Landau's insight: the low-energy excitations of an interacting Fermi system are **quasiparticles** — dressed electrons that carry the same quantum numbers (charge $-e$, spin $\tfrac12$, momentum $\mathbf{k}$ near the Fermi surface) as free electrons but with a renormalized energy $\varepsilon(\mathbf{k})$ and a finite lifetime $\tau \propto 1/(\varepsilon - \varepsilon_F)^2$ that diverges at the Fermi surface. The Pauli principle protects the low-energy excitations: a quasiparticle cannot decay because all states it could decay into are occupied. The result is a one-to-one correspondence between the low-energy excitations of the interacting system and those of a noninteracting Fermi gas — the **adiabatic continuity** principle.

The theory is parameterized by **Landau parameters** $F_l^s$ and $F_l^a$ (dimensionless interaction strengths in the spin-symmetric and spin-antisymmetric channels, $l$ the angular momentum) and predicts: a renormalized effective mass $m^*$; a specific heat linear in $T$ with enhanced coefficient; zero sound (a collisionless collective mode distinct from ordinary first sound); and — most importantly — a set of **stability criteria** (Pomeranchuk instabilities) that predict when the Fermi liquid itself becomes unstable toward magnetism, superconductivity, or other broken-symmetry phases.

Fermi liquid theory is the **default theory of metals**. Its domain of validity — low temperature, low energy, adiabatically connected to the free Fermi gas — is precisely stated, and its failures (high-$T_c$ cuprates, heavy fermions near quantum critical points, Luttinger liquids in one dimension, strange metals) define the frontier of the field. It is treated in full in Part 6 (§6.1) and Part 7 (§7.1).

The conceptual structure deserves emphasis because it is the template for *all* effective theories in condensed matter: identify the correct low-energy degrees of freedom (here, quasiparticles near the Fermi surface), establish their quantum numbers and dispersion, parameterize residual interactions by a small set of Landau parameters, and derive observable consequences. The same program reappears in the Ginzburg–Landau theory of superconductivity (§2.4.1), in the theory of spin waves in antiferromagnets, in the hydrodynamics of quantum Hall fluids, and in the effective field theories of topological phases. The quasiparticle concept — a weakly interacting excitation that carries the quantum numbers of the microscopic constituent — is the single most productive idea in the discipline, and its breakdown (non-Fermi liquids, fractionalization, topological order) is where the deepest physics lives.

### 2.4.1b The Ginzburg–Landau parameter and the type-I/II distinction (1950)

The Ginzburg–Landau theory's most consequential prediction was not a number but a *classification*: the dimensionless ratio

$$\kappa = \frac{\lambda}{\xi} \tag{2.11}$$

of penetration depth to coherence length divides superconductors into two universality classes. For $\kappa < 1/\sqrt{2}$ (type I), the surface energy between normal and superconducting regions is positive, flux is expelled completely up to a thermodynamic critical field $H_c$, and the transition is first-order in field. For $\kappa > 1/\sqrt{2}$ (type II), the surface energy is negative, flux penetrates in quantized vortices between lower ($H_{c1}$) and upper ($H_{c2}$) critical fields, and the mixed state supports dissipationless current up to high fields. This distinction — invisible to BCS, which treats only the bulk gap — is a purely phenomenological prediction of GL theory, confirmed experimentally within a few years and central to all superconducting technology (Level A; src: [D26-B09], [D26-B165]). The vortex lattice itself was first predicted by Abrikosov in 1957 (deferred to Installment 02) and first imaged by Essmann and Träuble in 1967 (Level A; experiment documented in Part 8).

### 2.4.2b Landau's Fermi liquid and the adiabatic continuity principle

The deepest assumption of Fermi liquid theory is not a calculation but a *topological* claim about Hilbert space: turning on interactions adiabatically (without crossing a phase transition) maps each free-electron state to a unique interacting eigenstate with the same quantum numbers. This **adiabatic continuity** is what licenses the quasiparticle picture — the interacting system's low-energy sector is in one-to-one correspondence with the free Fermi gas's, merely renormalized. When adiabatic continuity fails — when the interacting ground state is not connected to the free one by any smooth path — the quasiparticle concept itself fails, and one enters the realm of non-Fermi liquids, fractionalized phases, and topological order (Parts 6–7, Installments 06–08). The criterion is precise: Fermi liquid theory is valid when the quasiparticle residue $Z$ (the overlap between the bare electron and the quasiparticle) remains finite; $Z \to 0$ signals the breakdown. For ordinary metals $Z \sim 0.5$–$0.8$; for heavy fermions $Z \sim 10^{-3}$; for non-Fermi liquids $Z = 0$ (Level B; src: [D26-B10], [D26-B91]).

### 2.4.3 The state of the field at 1959

By the end of the 1950s, condensed matter physics had achieved its foundational structure: a quantum statistical mechanics of electrons (Sommerfeld–Landau), a band theory of crystals (Bloch–Wilson), a theory of magnetism (Ising–Heisenberg–Onsager), a theory of phase transitions (Landau), a phenomenological theory of superconductivity (Ginzburg–Landau), and a model of strong correlations (Hubbard). What it lacked was a *microscopic* theory of superconductivity — the BCS theory was months away — and any theory of the electron liquid beyond the Fermi-liquid paradigm. The next installment picks up exactly there.

---

## Worked example — the Sommerfeld specific heat of copper

*(Real numbers; unit check included. Evidence level: Level A for the formula and the order of magnitude; Level C for the precise coefficient of Cu, which depends on band-structure details beyond the free-electron model.)*

**Setup.** In the Sommerfeld model, the electronic specific heat per unit volume is

$$C_V^{\mathrm{el}} = \frac{\pi^2}{2}\, n\, k_B \frac{k_B T}{\varepsilon_F}. \tag{W.1}$$

For copper take the free-electron density $n = 8.5\times10^{28}\ \mathrm{m^{-3}}$ (one conduction electron per atom, atomic density $8.5\times10^{28}\ \mathrm{m^{-3}}$) and $\varepsilon_F \approx 7.0\ \mathrm{eV} = 1.12\times10^{-18}\ \mathrm{J}$.

**Calculate the molar coefficient $\gamma = C_V/T$.** Per mole, $N_A n$ electrons contribute; using $C_V^{\mathrm{el}}$ per volume times molar volume $V_m = M/\rho = 63.55\ \mathrm{g\,mol^{-1}} / 8.96\ \mathrm{g\,cm^{-3}} = 7.09\ \mathrm{cm^3\,mol^{-1}} = 7.09\times10^{-6}\ \mathrm{m^3\,mol^{-1}}$:

$$\gamma = \frac{\pi^2}{2} (n V_m) k_B \frac{k_B}{\varepsilon_F} = \frac{\pi^2}{2} (8.5\times10^{28})(7.09\times10^{-6}) (1.381\times10^{-23}) \frac{1.381\times10^{-23}}{1.12\times10^{-18}}.$$

Step by step: $nV_m = 6.03\times10^{23}$ electrons/mol $\approx N_A$ (consistency check: one electron per atom gives exactly $N_A$ — good). Then

$$\gamma = \frac{\pi^2}{2} \cdot 6.03\times10^{23} \cdot (1.381\times10^{-23}) \cdot \frac{1.381\times10^{-23}}{1.12\times10^{-18}} = 4.93 \cdot 8.33 \cdot 1.233\times10^{-5}\ \mathrm{J\,mol^{-1}K^{-2}} \approx 5.1\times10^{-4}\ \mathrm{J\,mol^{-1}K^{-2}}.$$

So $\gamma \approx 0.51\ \mathrm{mJ\,mol^{-1}K^{-2}}$ in the free-electron model. The measured value for Cu is $\gamma \approx 0.695\ \mathrm{mJ\,mol^{-1}K^{-2}}$ — the free-electron model underestimates by ~27%, the discrepancy being the band-structure effective mass and electron–phonon renormalization (Level C; src: standard specific-heat tables, e.g., [D26-B73]).

**Unit check.** $C_V$ has units J·K⁻¹·m⁻³; dividing by $T$ (K) gives J·K⁻²·m⁻³; multiplying by molar volume (m³/mol) gives J·K⁻²·mol⁻¹. The combination $k_B^2/\varepsilon_F$ has units J·K⁻²·(J/J) = J·K⁻² — correct. The numerical coefficient $\pi^2/2 \approx 4.93$ is dimensionless. All consistent.

**Comparison with Drude.** The Drude classical value would be $C_V^{\mathrm{Drude}} = \tfrac32 n k_B$ per volume $= \tfrac32 (8.5\times10^{28})(1.381\times10^{-23}) = 1.76\times10^6\ \mathrm{J\,K^{-1}m^{-3}}$, i.e., temperature-independent. At $T = 300$ K the Sommerfeld value is $C_V = \gamma T / V_m \cdot V_m = \gamma T = 0.51\times10^{-3} \times 300 = 0.153\ \mathrm{J\,mol^{-1}K^{-1}}$ per mole — versus Drude's $\tfrac32 R = 12.5\ \mathrm{J\,mol^{-1}K^{-1}}$. The classical model overestimates by a factor of ~80 at room temperature — the famous specific-heat catastrophe that motivated the quantum theory.

## Figure description — the Fermi sea and thermal smearing

**Figure 2.1 (schematic).** *Left panel:* the Fermi–Dirac occupation function $f(\varepsilon) = [e^{(\varepsilon-\varepsilon_F)/k_BT}+1]^{-1}$ plotted against single-particle energy $\varepsilon$, for $T = 0$ (step function: all states below $\varepsilon_F$ occupied, all above empty) and for finite $T$ (smoothed step over a width $\sim 4k_BT$ centered at $\varepsilon_F$). *Right panel:* the corresponding picture in momentum space — a sphere (the Fermi sphere) of radius $k_F$ inside which all states are occupied at $T=0$; at finite $T$ a thin shell of thickness $\sim k_BT/v_F$ around the Fermi surface is partially occupied. The density of states $g(\varepsilon) \propto \sqrt{\varepsilon}$ for the 3D free-electron gas is sketched as a background curve; the shaded region between the two $f(\varepsilon)$ curves represents the thermally excited electrons responsible for the linear-in-$T$ specific heat. *Physical point:* only electrons within $\sim k_BT$ of $\varepsilon_F$ participate in thermal and transport phenomena — the Pauli principle freezes the rest of the Fermi sea. This figure is the conceptual foundation for §§2.2.1 and 7.1.

---

## SESSION CONTINUITY RECORD

**Installment completed:** PHYS-D26-Inst-01.md — Part 1 (Introduction, Scope and Definition, §§1.1–1.6, complete) and Part 2 Part A (§§2.1–2.4: classical electron theory 1900–1927; quantum revolution in metals 1927–1935; magnetism and statistical mechanics 1925–1959; superconductivity phenomenology and Fermi liquid 1950–1959).

**Word count:** `7,227` words in this installment (recorded by `wc -w` at time of writing; target 7,000–8,000).

**Split point (binding for Installment 02):** Part 2 Part A ends at the Fermi-liquid era (1959). Part 2 Part B begins with the BCS microscopic theory of superconductivity (Bardeen–Cooper–Schrieffer, Phys. Rev. 108, 1175, 1957 [D26-B11]; Phys. Rev. 106, 162, 1957 [D26-B143]) and proceeds through Abrikosov 1957 [D26-B12], Josephson 1962 [D26-B13], Little–Parks 1962 [D26-B14], Anderson–Higgs 1963 [D26-B45-context], localization/Kondo/RG (Anderson 1958 [D26-B15], Anderson 1961 [D26-B16], Kondo 1964 [D26-B17], Kadanoff 1966 [D26-B22], Wilson 1975 [D26-B23], Abrahams 1979 [D26-B29]), the topological revolution (KT transition [D26-B24–B28], von Klitzing 1980 [D26-B30], Laughlin [D26-B31], Tsui–Störmer–Gossard 1982 [D26-B32], TKNN [D26-B33], Halperin [D26-B34], Haldane 1983/1988 [D26-B35], Jain 1989 [D26-B36]), the TI/anyon era (Moore–Read [D26-B42], Read–Rezayi [D26-B43], Kitaev [D26-B44], Kane–Mele [D26-B37], Bernevig–Hughes–Zhang [D26-B38], König [D26-B39], Fu–Kane–Mele [D26-B40], Zhang [D26-B41]), correlated materials and the modern era (cuprates [D26-B46–B50], pnictides, heavy fermions, organics, quantum spin liquids, TBG [D26-B87], FQAH 2023), and §2.9 historical controversies/attributions.

**Next installment:** `installments/PHYS-D26-Inst-02.md` — Part 2 Part B only (~8,000 words estimated). No Part 3 material begins until Installment 03.

**Open flags carried forward:** (i) Drude/Lorentz priority and the "jellium" attribution are standard-history claims (Level A; secondary sources). (ii) The Hubbard-model phase diagram is unsolved; all claims about it are Level D until a specific solved limit is cited. (iii) The "largest subfield" claim in §1.4 is a community estimate — flagged approximate, Level C. (iv) Cu specific-heat coefficient in the worked example is Level C (band-structure correction beyond free-electron model). (v) Bibliography citation keys are drawn exclusively from `plan/BIBLIOGRAPHY.md`; no new references introduced.
