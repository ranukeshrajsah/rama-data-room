---
title: "PHYSICS DOMAIN 22 — PARTICLE PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D22-particle-physics/installments/PHYS-D22-Inst-01.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D22
department: "V — Quantum and Fundamental Physics"
domain_number: 22
domain_title: Particle Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "6,985 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 1 of 11 planned"
academic_level: "Graduate/research monograph; prerequisites stated per section"
prerequisite_knowledge: "Quantum mechanics (D20), special relativity (D16), quantum field theory"
---
# PHYSICS DOMAIN 22 — PARTICLE PHYSICS

```
DOCUMENT ID:            PHYS-D22
DEPARTMENT:             V — Quantum and Fundamental Physics
DOMAIN NUMBER:          22
DOMAIN TITLE:           Particle Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      6,985 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 1 of 11 planned
ACADEMIC LEVEL:         Graduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Quantum mechanics (D20), special relativity (D16), quantum field theory
                        basics (D21) for Parts 4–6; Parts 1–2 require only undergraduate physics
PRIMARY SUBJECTS:       Standard Model, quarks, leptons, gauge bosons, Higgs boson, QCD,
                        electroweak theory, flavor physics, neutrino oscillations, collider and
                        detector physics, beyond-Standard-Model searches
RELATED DOMAINS:        PHYS-D21 (QFT formalism), PHYS-D23 (nuclear), PHYS-D41 (experimental
                        method), PHYS-D45 (accelerators), PHYS-D48 (dark matter/energy),
                        PHYS-D33 (cosmology interfaces)
MATHEMATICAL REQUIREMENTS: Special relativity, quantum mechanics, group theory (SU(2), U(1),
                        SU(3)), perturbation theory; full QFT required from Part 4 onward
EXPERIMENTAL REQUIREMENTS: None assumed for Parts 1–2; detector methodology assumed from Part 8
PRIMARY SOURCES:        Original discovery papers (Thomson 1897; Rutherford 1911; Chadwick 1932;
                        Anderson 1932; Yukawa 1935; Fermi 1933–34; Gell-Mann/Zweig 1964; etc.)
SECONDARY SOURCES:      Particle Data Group Review of Particle Physics; Peierls; Pais;
                        Weinberg, The Discovery of Subatomic Particles; standard texts
KNOWN LIMITATIONS:      Installments 2–11 pending; Parts 2 (§§2.5–2.12) through 15 incomplete
NEXT INSTALLMENT:       PHYS-D22-Inst-02.md (Part 2 §§2.5–2.12: particle zoo, QFT foundations,
                        quarks, electroweak unification, third generation, neutrinos; then Part 3)
```

**Installment:** 01 · **Parts covered:** Part 1 (complete, §§1.1–1.6); Part 2 opening (§§2.1–2.4, 1895–1947) · **Evidence classification:** epistemic levels A–E per MASTER_DIRECTIVE §7, combined with source classes per STANDARDS_ADDENDUM S2; citations use [D22-Bnn] keys from `plan/BIBLIOGRAPHY.md`.

---

# PART 1 — INTRODUCTION, SCOPE AND DEFINITION


![PHYS-D22 Particle Physics: Bateman decay chain A→B→C (t½=1, 3 units)](assets/plots/decay_chain.png) <!-- asset:PHYS-D22-decay_chain.png -->
## 1.1 Formal definition

**Particle physics** is the branch of physics that investigates the elementary constituents of matter and radiation — quarks, leptons, gauge bosons, and the Higgs boson — together with the forces through which they interact, and the experimental programs of accelerators and detectors that probe them. Its object of study is not merely a catalog of "particles" in the everyday sense but the entire microscopic structure of physical reality: the quantum fields of which the observed particles are excitations, the gauge symmetries that organize those fields, the flavor structure that repeats across three generations, and the mechanism by which mass itself is generated.

The word *physics* derives from the Greek *phusis* (φύσις), "nature"; *particle* entered scientific Latin as *particula*, a diminutive of *pars* ("part"). In the nineteenth century the term acquired its modern physical sense through the kinetic theory of gases — where "particles" were molecules — and through the electron theory of matter; in the twentieth it came to denote the discrete, indivisible entities — electrons, protons, mesons, neutrinos — discovered one after another in cloud chambers, photographic emulsions, and bubble chambers. The discipline's modern self-designation, *high-energy physics*, reflects the experimental fact that the deepest structure of matter is revealed only by collisions of extremely energetic particles; *elementary particle physics* stresses the quest for constituents that are not themselves composite. The European tradition sometimes prefers *physics of elementary particles* (*physique des particules élémentaires*), a usage that reminds us the objects of study were historically identified precisely by their resistance to further division.

The qualifier *elementary* deserves scrutiny, because it is an empirical claim, not a definition. A particle is "elementary" when no experiment has resolved it into constituents — and history shows that this status can be revoked: the proton was "elementary" from 1919 to 1964, when it was found to be a bound state of quarks. The Standard Model's claim that quarks and leptons are elementary is thus a Level A statement *as of 2026* — verified to the energy scales probed (~TeV) — while remaining, in principle, an open experimental question at higher scales. This treatise will flag wherever "elementary" is asserted absolutely rather than operationally.

A terminological caution is required from the outset, since the discipline's central object is routinely misdescribed even in reputable sources. In the framework of quantum field theory — the mathematical language in which the entire modern edifice is written — a "particle" is the quantum of a field: an electron is an excitation of the electron field, a photon an excitation of the electromagnetic field. The particle is not a little ball inside the field; rather, the field is the fundamental object and the particle its detectable manifestation under the conditions of a given experiment (see PHYS-D21 for the formalism; this treatise uses it as a tool). This is not a semantic quibble: the apparent particle-like versus wave-like behavior of the same entities is one of the experimentally established facts of the theory, and the field description resolves what the classical "particle or wave" debate could not. Where this treatise writes "particle," it means "quantum of a field" unless stated otherwise; the distinction matters especially in Part 3.

Like every mature physical theory, particle physics is expressed most precisely in a specific unit system. Throughout this treatise, unless SI values are pedagogically necessary (cross-ref PHYS-D04), we use **natural units** ℏ = c = 1, in which masses, energies, and momenta all carry dimensions of energy and are measured in electronvolts (eV) and its multiples: keV, MeV, GeV, TeV. One eV is the energy gained by an electron accelerated through one volt — 1.602176634 × 10⁻¹⁹ J, now exact by SI definition (Level A; src: CODATA/BIPM via [D22-B47]). Conversion back to SI is a matter of multiplying masses by c² and lengths by ℏc ≈ 197.3269804 MeV·fm; this treatise flags every place where SI units are retained for clarity.

## 1.2 Objects of investigation

The discipline investigates four categories of entity, distinguished by their role in the theoretical structure:

1. **Matter fermions — quarks and leptons.** Fermions are particles with half-integer spin (spin-½ in all observed cases), obeying Fermi–Dirac statistics and the Pauli exclusion principle. They divide into **quarks** (up, down, charm, strange, top, bottom — always confined inside hadrons, never observed in isolation) and **leptons** (electron, muon, tau, and their associated neutrinos, which interact weakly and electromagnetically — or only weakly, in the neutrinos' case). The quarks and charged leptons carry electric charge; neutrinos are electrically neutral.
2. **Force carriers — gauge bosons.** Bosons have integer spin and mediate the fundamental interactions. The photon (γ) mediates electromagnetism; the W± and Z bosons mediate the weak interaction responsible for radioactive beta decay and neutrino processes; the eight gluons mediate the strong interaction that binds quarks into hadrons. (The graviton, the quantum of gravity, is gravitationally coupled to everything but is not part of the Standard Model; it is treated at the interface with PHYS-D46–D47.)
3. **The Higgs boson.** A single neutral scalar boson, discovered in 2012, the quantum of the field whose vacuum expectation value generates the masses of the W, Z, and all charged fermions through the Higgs mechanism.
4. **Composite hadrons — investigated as structure, not as elementary.** Protons, neutrons, pions, kaons, and the hundreds of other bound states of quarks and gluons are *not* elementary particles in the modern sense, but they are indispensable objects of the discipline: they are what early experiments actually detected, they are the probes with which quarks were discovered, and their spectroscopy and decays test the theory of the strong interaction (QCD) in its nonperturbative regime. Distinguishing elementary from composite is itself one of the discipline's central methodological achievements, and one of its recurring pitfalls (§1.4, Part 3).

Antiparticles accompany every entry in categories 1–3: for each particle there exists an antiparticle of equal mass, opposite charge where charge exists, and opposite internal quantum numbers. The positron (the electron's antiparticle) was discovered in 1932; the conceptual framework is developed in §2.4. Strictly, the gauge bosons are their own antiparticles (photon, Z, gluons) or form particle–antiparticle pairs (W⁺/W⁻); the Higgs is its own antiparticle. This self-conjugacy is not a detail: it is a direct consequence of the bosons' integer spin and neutral or paired charge assignments, and it constrains which interactions they can mediate.

A fifth category exists at the boundary of the discipline: **nuclei and exotic hadronic states** — hypernuclei, glueballs, tetraquark and pentaquark candidates. Some are SM-consistent bound states (Level A existence as states; Level C/D for their precise internal structure), some may signal physics beyond the SM. They are treated here only insofar as their existence bears on the elementary-particle question.

## 1.3 Central questions

The discipline's research program, stated as questions, comprises:

- **What is matter made of?** The answer developed through the twentieth century — quarks and leptons, organized in three generations — is empirically established to extraordinary precision (Level A for the content of the established sector; the question of whether more exists is Level C/D).
- **What are the forces between them?** Four interactions are known: strong, electromagnetic, weak, and gravitational. The first three are described by the Standard Model with quantitative precision unmatched by any theory in physics (Level A). Gravity resists unification with the others at accessible energies (open problem, Part 12).
- **Why these symmetries?** The gauge structure SU(3)×SU(2)×U(1) is not arbitrary: it predicts the existence and properties of the W, Z, and gluons, all subsequently observed. But *why* this particular symmetry — and why it breaks the way it does — has no established answer (Level C/D).
- **Why three generations?** The repetition of quark and lepton families with wildly different masses (the top quark is ~175 GeV; the electron 0.511 MeV — a ratio near 3 × 10⁵) is unexplained. The number three is empirical, not derived (Level A as fact; Level D as to explanation).
- **Why CP violation, and is it enough?** The weak interaction violates the combined charge-conjugation/parity symmetry CP; the observed amount in quark mixing is far too small to account for the matter–antimatter asymmetry of the universe (Level A for the measurement, Level D for cosmological implications).
- **What lies beyond the Standard Model?** Dark matter, neutrino masses, the hierarchy problem, and the strong CP problem all indicate — to different degrees of certainty — physics the Standard Model does not contain. As of the research cutoff (2026-11-24), no confirmed beyond-SM signal has been established at collider experiments (Level C: the absence of a discovery is itself a precisely measured result).
- **How do the parameters get their values?** Eighteen or so measured SM parameters — six quark masses, three charged-lepton masses, four CKM parameters, two neutrino mass differences and mixing parameters, the Higgs mass and self-coupling, and the strong coupling — are inputs to the theory, not outputs. Explaining their pattern (or lack thereof) is the flavor puzzle (Part 12).
- **What happened in the early universe?** Baryogenesis, dark matter relic density, and neutrino decoupling are cosmological questions whose answers depend on particle physics — and vice versa. The interface is treated at the boundary with PHYS-D33.

These questions share a common evidentiary standard, which is the discipline's defining methodological feature: a claim about a particle or interaction is established only when (i) a theoretical mechanism predicts it quantitatively, and (ii) a detector measures it with a stated uncertainty — and the two agree. The historical sections below show this standard being *invented*: the electron (charge quantization measured two ways), the nucleus (a scattering anomaly plus a Coulomb model), the positron (a theory prediction plus a cloud-chamber track), the pion (a range estimate plus an emulsion track). Each was a case where theory and experiment constrained each other; none was accepted on either alone.

## 1.4 Boundaries of the discipline

Particle physics is bounded on all sides by neighboring domains, and the boundary rulings adopted in the plan (and applied throughout this treatise) are:

- **PHYS-D21 (Quantum Field Theory)** owns the *formalism*: canonical and path-integral quantization, Feynman-rule derivation, renormalization proofs, anomalies, and effective field theory methods. D22 *uses* these tools; it does not re-derive them. Where D22 presents a Feynman amplitude, the derivation belongs to D21; the physical interpretation and comparison to data belong here.
- **PHYS-D23 (Nuclear Physics)** owns nuclear structure, reactions, and the many-body nuclear problem. D22 owns the nucleon's *quark* structure (parton distributions, spin, form factors) because those are SM-level questions; the nucleus as a bound nuclear system belongs to D23.
- **PHYS-D45 (Accelerators)** owns machine physics: magnets, RF systems, beam dynamics, lattice design. D22 treats accelerators and colliders only as interfaces — luminosity, center-of-mass energy, beam types — sufficient for an experimental physicist to understand what a given facility delivers.
- **PHYS-D41 (Experimental Method)** owns generic detector and statistics methodology. D22 treats particle-specific detectors (tracking, calorimetry, muon systems) and analyses at the level of how measurements are actually made, but defers general statistical theory to D41.
- **PHYS-D33 (Astrophysics/Cosmology)** owns relic cosmology, BBN, and the CMB. D22 treats dark matter *particle candidates* and detection interfaces; the cosmological abundance calculation is shared at the interface.
- **PHYS-D46–D48 (Frontiers)** own quantum gravity, string theory, and dark-sector cosmology proper. D22 covers only the low-energy phenomenology and experimental-search interface of beyond-SM ideas.

Within these boundaries, a discipline-defining tension persists: particle physics is simultaneously the most *theoretical* and most *experimental* branch of physics. Every claim about a particle property must trace either to a symmetry or conservation law derivable from the theory, or to a detector measurement with quoted uncertainty. This dual constraint is what makes the discipline's evidentiary standard the strictest in the corpus.

A second boundary is *energetic*: the discipline's reach is bounded below by the precision with which low-energy observables can be measured (where effective field theories take over) and above by the center-of-mass energies of current and planned accelerators (~13–14 TeV at the LHC; future facilities reaching ~100 TeV or precision-frontier energies at lower luminosity). Particles too heavy to be produced directly are nonetheless constrained indirectly — through their virtual contributions to precision observables — a technique that has constrained new physics at scales far above the collision energy itself (Part 10).

## 1.5 The Standard Model as organizing paradigm

The **Standard Model of particle physics** (SM) is the gauge theory with symmetry group SU(3)_C × SU(2)_L × U(1)_Y, acting on three generations of quarks and leptons plus one Higgs doublet. Its status as of 2026-11-24:

- It describes all confirmed particle-physics phenomena below the TeV scale with quantitative agreement, including measurements of unprecedented precision (Level A; src: [D22-B47] and the original experimental papers indexed in Part 13).
- Its most dramatic single confirmation was the 2012 discovery of the Higgs boson at a mass near 125 GeV by both the ATLAS and CMS collaborations at the LHC ([D22-B25]).
- It is *incomplete* in ways that are themselves measured facts: it contains no dark matter candidate, no mechanism for neutrino masses, no explanation for the baryon asymmetry, and no solution to the strong CP problem. These are Level A statements about what the theory lacks, even where the resolutions remain Level D/E.

The SM is thus best described as a **superseded-but-unreplaced paradigm**: every experiment designed to find physics beyond it has instead sharpened the SM's own parameters. This is not failure; it is how physics progresses — by narrowing the space of possible theories. The paradigm's specific successes deserve enumeration because they define what "Level A" means in this discipline: the W and Z bosons were *predicted* by the electroweak theory (masses ~80–91 GeV, neutral-current couplings) before their 1983 discovery [D22-B23]; the top quark's mass was predicted within a narrow range by precision electroweak fits years before its 1995 direct observation [D22-B24]; and the Higgs boson's existence was required by the consistency of the electroweak theory itself — its non-observation would have implied new physics at or below the weak scale, a possibility the 2012 discovery excluded [D22-B25]. A theory that predicts particles before they are seen, with the right masses, is operating at a level of empirical constraint unusual in any science.

The SM's known incompleteness is equally precisely catalogued: it has no candidate for dark matter (the cosmological evidence for non-baryonic dark matter is Level A; its particle identity is Level D/E); it gives neutrinos zero mass, contradicted by oscillation data (Level A for nonzero mass differences); it cannot generate the observed baryon asymmetry (Level A for the asymmetry's existence, Level D for mechanism); and it contains the strong CP problem — a measured smallness (neutron electric dipole moment bounds) with no explanation within the theory (Level A for the puzzle). These gaps are not embarrassment; they are the research program.

## 1.6 Branches, subdisciplines, and contemporary relevance

The discipline's internal structure, mapped in detail in the plan's hierarchical topic tree, comprises approximately these working areas:

1. **Electroweak and precision physics** — Z-pole observables, W mass, radiative corrections, oblique parameters.
2. **QCD** — perturbative (jets, factorization, PDFs) and nonperturbative (lattice QCD, confinement, spectroscopy).
3. **Flavor physics and CP violation** — CKM paradigm, rare decays, the status of B-physics anomalies.
4. **Neutrino physics** — oscillations, mass ordering, absolute mass, next-generation facilities.
5. **Collider and detector physics** — accelerators as interfaces, luminosity, detectors, triggers, statistics.
6. **Beyond-SM searches** — SUSY, extra dimensions, dark sectors, leptoquarks, axions, proton decay.
7. **Theoretical frontiers** — strong CP, hierarchy problem, flavor puzzle, neutrino mass mechanisms.

**Contemporary relevance (as of cutoff):** the field is in the HL-LHC preparation era, with the High-Luminosity LHC upgrade approved and the longer-term future-collider decision (FCC-ee/pp vs ILC vs muon collider class) pending; a global neutrino program (DUNE, JUNO, Hyper-Kamiokande) is under construction; and the flavor-anomaly program is in its resolution phase. Every major claim in this treatise about "current status" is date-stamped to the 2026-11-24 cutoff, because this field's frontier moves on the timescale of experimental results, not textbook editions.

The discipline also maintains a distinctive **international collaboration culture**: the largest experiments (ATLAS, CMS) involve ~3,000 authors each from dozens of countries, and authorship is granted to all collaborators rather than to individuals — a structure whose implications for scientific credit and evaluation are themselves a subject of study (Part 14). The Particle Data Group's Review of Particle Physics [D22-B47] functions as the field's canonical data archive, and living reviews (PDG, HFLAV, FLAG, NuFIT [D22-B49–B51]) serve as the continuously updated interface between raw results and the SM parameter set used throughout this treatise.

---

# PART 2 — COMPLETE HISTORICAL DEVELOPMENT
*(Opening sections §§2.1–2.4; §§2.5–2.12 continue in Installment 2.)*

## 2.1 Prehistory: radiation, the vacuum, and the birth of the field (1895–1903)

Particle physics begins not with a theory of particles but with the discovery that matter spontaneously emits invisible radiation. The sequence is precisely datable:

- **1895** — Wilhelm Röntgen discovers X-rays: radiation that passes through flesh, exposes photographic plates, and ionizes air, produced by cathode-ray tubes [context; Level A historical; src: B55].
- **1896** — Henri Becquerel finds that uranium salts fog photographic plates *in the dark*, without any external excitation — spontaneous radioactivity [D22-B2]. His original experiment had aimed to test whether uranium emitted X-rays after sunlight exposure (phosphorescence); overcast weather forced him to leave the salts in a drawer, and the plates still fogged — an accident that revealed a phenomenon independent of light.
- **1898** — Marie and Pierre Curie coin the term *radioactivity* and isolate polonium and radium, establishing that radioactivity is an atomic property, not a molecular one — a profound claim, since it implies atoms themselves are not indivisible. Their laborious chemical fractionation of tons of pitchblende yielded the first intense radioactive sources, the fuel of every experiment that followed.
- **1899–1903** — Rutherford classifies the emitted radiations by penetrating power into α (easily stopped, positive), β (more penetrating, negative), and γ (most penetrating, neutral) [context; Level A; src: B55]. Rutherford's 1899 identification of α-particles as helium nuclei — shown by their charge-to-mass ratio and their ability to produce helium gas when stopped — was the first identification of one element's nucleus inside another's radiation, an early hint that nuclear transmutation was possible.

The conceptual shock was double. First, atoms are *not* eternal and indivisible — they transform, emitting energy and particles. Second, the vacuum itself became an instrument: the cathode-ray tube, an evacuated glass bulb with electrodes, was simultaneously the accelerator, the detector, and the object of study. Almost every foundational experiment of the discipline through the 1930s used some variant of this apparatus — a fact whose significance cannot be overstated. The vacuum tube is particle physics' founding technology, the ancestor of every collider and detector.

Two methodological points deserve emphasis. First, **radioactivity provided the first radioactive sources**, and the Curies' laborious fractionation of pitchblende yielded radium sources orders of magnitude stronger than uranium — enabling the precision α-scattering experiments of §2.3. Second, the early observers developed the discipline's characteristic experimental vocabulary almost immediately: tracks in cloud chambers and photographic emulsions *are* the particles made visible, and the art of distinguishing real tracks from artifacts (the "ghost tracks" problem) was the first instance of what would become background rejection in every modern analysis (Part 8).

**Figure 2.1 (planned schematic, described here per §11 of the directive).** *Schematic of the Geiger–Marsden scattering geometry, 1909–1911:* a radioactive α-source (Ra/Rn) collimated through a lead slit directs a narrow beam of ~5 MeV α-particles at a thin gold foil; a movable zinc-sulfide scintillation screen + microscope detects scattered α's at angle θ relative to the incident direction. Surrounding the foil, concentric circles mark θ = 0° (transmitted beam), 90°, and 180° (backscattered toward the source). The figure's pedagogical point: Rutherford's collaborators could rotate the detector through essentially any angle, including backward — an experimental degree of freedom that made the 180° result possible. [Level A; src: B3, B55]

## 2.2 The electron: Thomson, the oil drop, and Lorentz's electron theory (1897–1906)

**J. J. Thomson's 1897 cathode-ray experiments** established that cathode rays are streams of charged particles, not an ether disturbance: he measured their deflection in electric and magnetic fields and extracted the charge-to-mass ratio e/m ≈ 1.76 × 10¹¹ C·kg⁻¹ — within 1% of the modern value — and showed this ratio is the same for cathode rays from different gases, proving the particles are a universal constituent of matter, which he called "corpuscles" [D22-B1]. Thomson's model of the atom — the "plum-pudding" picture in which corpuscles are embedded in a diffuse positive sphere — was a first quantitative atomic model, wrong in detail but correct that atoms contain light negative constituents.

**The electron's charge** was measured by Robert Millikan and Harvey Fletcher in the oil-drop experiment (1909–1913): micron-scale oil droplets suspended in an electric field between charged plates; balancing gravity against the electric force yields the charge on each drop as an integer multiple of a single elementary charge [context; Level A; src: B47]. The method deserves one sentence of mechanics, since it is the discipline's first precision measurement: a droplet of radius r and density ρ experiences weight (4π/3)r³ρg downward and electric force qE upward (with buoyancy correction); adjusting the field until the drop hovers gives q directly, and repeated measurements on many drops show q is always an integer multiple of one unit. Millikan's reported value 1.592 × 10⁻¹⁹ C agrees with the modern exact value 1.602176634 × 10⁻¹⁹ C within 1% — remarkable given that the modern value is now *defined* exactly via the elementary charge's role in fixing the ampere. Combined with Thomson's e/m, this gives the electron mass m_e = 9.1093837 × 10⁻³¹ kg (Level A; src: B47). **Worked example (unit check):** with e = 1.602176634 × 10⁻¹⁹ C and e/m = 1.75882001076 × 10¹¹ C·kg⁻¹, m_e = e/(e/m) = 9.109 × 10⁻³¹ kg; converting via E = mc² gives 0.510999 MeV — the electron rest energy used throughout this treatise. The three numbers are not independent; the internal consistency of this chain is itself a check on the experimental method.

**Hendrik Lorentz** supplied the theoretical framework: the electron theory of matter (electron as the sole carrier of charge, embedded in the ether) plus his analysis of the Zeeman effect (1896), which correctly explained the splitting of spectral lines in magnetic fields by the electron's orbital motion — the first quantitative use of the electron concept beyond cathode rays [context; Level A; src: B55]. Lorentz's contractile electron — an electron whose dimensions change with velocity to preserve the appearance of the ether — was already gesturing toward relativistic ideas a decade before Einstein, though Lorentz himself resisted interpreting his formulas physically in the Einsteinian sense until late in life. His electrodynamics was superseded by special relativity (D16), but his electron theory was the direct ancestor of the modern view of matter as a collection of quantized charges and fields. Lorentz also supplied the mathematical machinery — the Lorentz transformations he derived independently of Einstein — that the electron's relativistic quantum theory would require when Dirac wrote his equation two decades later (§2.4).

By 1910 the situation was: a known light, negatively charged, universal particle (electron); a heavy positive carrier embedded in atoms (thomson's diffuse positive "pudding"); radioactivity as an unsolved atomic process; and no theory connecting them. The crisis that resolved this — the discovery of the nucleus — is the single most consequential experiment in the discipline's history.

The electron's discovery also established a pattern the discipline still follows: the first evidence for a new particle is almost always a *deflection or a track* — a measurable response of matter to something invisible — and the particle's identity is fixed only when several independent measurements (charge, mass, spin, interactions) converge on a unique assignment. Thomson's e/m, Millikan's e, and later the electron's spin and magnetic moment (measured via the Zeeman and Stern–Gerlach effects) each added a constraint; it took decades before the electron was fully characterized. The modern analogue is the Higgs boson: discovered in 2012 by two decay channels, but its spin-0 nature, couplings, and self-interaction required a decade of precision measurements to establish.

## 2.3 Radioactivity and the nucleus: Rutherford, the proton, and the neutron (1911–1932)

**Ernest Rutherford's nuclear atom (1911)** emerged from the Geiger–Marsden α-scattering experiments at Manchester. Rutherford's group fired α-particles (helium nuclei, ~5 MeV) from radioactive sources at metal foils and counted scintillations at various angles. Thomson's model predicted only small-angle scattering: a diffuse positive charge would deflect α's by at most a degree or so. Instead, ~1 in 8000 α's directed at a gold foil were deflected through angles greater than 90° — some straight back [D22-B3].

**Worked example — Rutherford scattering estimate (Level A method; numbers approximate).** Treat the α-particle (charge +2e) and a gold nucleus (charge +Ze, Z = 79) as point charges. Head-on, the α stops where kinetic energy equals Coulomb potential energy:

  d = (1/4πε₀) · (2e)(Ze) / E_α

Using k·e² = e²/4πε₀ = 1.44 MeV·fm: d = (2 × 79 × 1.44 MeV·fm) / 5 MeV ≈ 45.5 fm. An α with impact parameter b ≤ d is scattered through ≥90°. The geometric fraction of a beam intercepted by "nuclear" targets is σ/R² where σ = πd² and R ≈ atomic radius ≈ 1.4 × 10⁵ fm (gold atomic radius ~0.135 nm): fraction ≈ (d/R)² ≈ (45.5/135000)² ≈ 1.1 × 10⁻⁷ per atom-layer. For a foil of areal density n·x ≈ 6 × 10¹⁸ atoms/cm², the backscatter probability ≈ n·x·πd² ≈ 6 × 10¹⁸ × 6.5 × 10⁻²³ cm² ≈ 4 × 10⁻⁴ ≈ 1 in 2500 — the correct order of magnitude versus Geiger–Marsden's ~1 in 8000 (the residual factor reflects foil thickness, detector geometry, and multiple scattering). The unit check is clean: d comes out in fm, σ in cm² after converting 1 fm = 10⁻¹³ cm. **The point:** the α's saw a *pointlike* massive charge occupying a region ~10⁴ times smaller than the atom — the nucleus — containing essentially all the atom's mass and positive charge.

Rutherford's interpretation [D22-B3] inverted Thomson's picture: the atom is mostly empty space, its mass and positive charge concentrated in a nucleus of radius ~10⁻¹⁵ m (later measured ~few fm), with electrons orbiting at ~10⁻¹⁰ m. This was not a minor correction but a new ontology: matter is mostly void.

Rutherford then supplied the *quantitative* theory: treating the α and nucleus as point charges, he derived the scattering law — the number of α's scattered through angle θ is proportional to cot⁴(θ/2), the famous **Rutherford scattering formula** — which fit the Geiger–Marsden data over the full angular range from ~5° to 150° and became one of the most precisely verified formulas in early physics (Geiger and Marsden's later measurements, and Nagaoka's earlier planetary-model speculation, bracketed the result). The formula's success did double duty: it confirmed the pointlike nucleus *and* validated the Coulomb law at distances ~10⁻¹³ cm — a distance scale no laboratory probe had previously reached. Rutherford's 1911 paper is thus the discipline's archetype of what a decisive experiment looks like: a single unexpected result (large-angle scattering) plus a simple quantitative model (Coulomb repulsion from a point charge) plus a prediction (the cot⁴ law) that was subsequently confirmed across orders of magnitude in angle.

The apparatus itself seeded the discipline's detector lineage. Hans Geiger — Rutherford's student — invented the Geiger counter (1913, improved by Geiger and Müller 1928 into the GM tube), the first electronic device for counting individual ionizing particles; Rutherford's students also developed the scintillation screen and microscope for visual α-counting used in the scattering experiments. Every subsequent detector — cloud chamber (Wilson, 1911–12), the bubble chamber, the spark chamber, multiwire proportional chambers [D22-B27], silicon trackers, and the ATLAS/CMS inner detectors of today — descends from this Manchester tradition of making single particles visible and countable. Part 8 treats this lineage in full; the point here is that the *instrument* and the *discovery* were inseparable from the beginning.

**The proton (1919–1920).** Rutherford then showed that α-particles could "disintegrate" nitrogen nuclei, emitting hydrogen nuclei — which he identified as the fundamental positive particle, naming it the **proton** in his 1920 Bakerian lecture [context; Level A historical; src: B55]. This was the first artificial nuclear transmutation — matter changed into other matter by human agency — and it demonstrated that the nucleus itself is a composite object capable of rearrangement. The nuclear atom now had two constituents: protons (mass ~1836 m_e) and, after Chadwick, neutrons.

**The β-decay puzzle.** Parallel to the scattering program, a different anomaly accumulated: β-radioactive nuclei emit electrons (β⁻) with a *continuous* energy spectrum, not the discrete lines expected if the decay were a two-body process of a nucleus → daughter + electron. Energy and momentum appeared not to be conserved — a direct challenge to the most sacred laws of physics. Pauli's 1930 proposal of an unseen, nearly massless neutral particle carrying away the missing energy and momentum (§2.4 develops this; neutrino history proper is §2.11) resolved the kinematics but postponed the dynamical question: *what force drives β-decay?* Fermi's answer — a contact four-fermion interaction — is treated in §2.6 of the next installment. The β-puzzle is historically important here because it demonstrates that the discipline's deepest problems were posed by anomalies in *existing* nuclei before any accelerator existed.

**Isotopes and the neutron controversy (1913–1932).** Soddy and Fajans's displacement rules (1913) and Soddy's coining of *isotope* explained why chemically identical elements had different atomic masses: same nuclear charge, different neutron content — a hypothesis requiring the neutron's existence before it was found. In 1930 Bothe and Becker observed penetrating radiation from beryllium bombarded by α's; in 1932 the Joliot–Curie laboratory interpreted it as a neutral proton-like particle ("the neutron"), but their mass estimate was wrong [context; Level A; src: B55]. **James Chadwick** correctly identified the radiation as a neutral particle of mass ≈ proton, distinct from both proton and photon, in a paper whose clarity and speed won him the 1935 Nobel Prize [D22-B4]. The decisive evidence was kinematic: Chadwick used the recoil energies of protons and other nuclei struck by the mysterious radiation to solve for the projectile's mass, obtaining ≈ 1 atomic mass unit — a proton-like mass but with zero charge. The neutron completed the nuclear inventory: nucleus = protons + neutrons; atom = nucleus + electrons; radioactivity = nuclear transmutation.

**The energy scale of the new physics.** A quantitative note fixes the era's scale. α-particles from natural radioactivity carry ~5 MeV; the nuclear binding energies and level spacings probed are ~MeV; the electron rest energy is 0.511 MeV. The entire pre-accelerator discipline operated in the MeV regime, reached by *natural* sources — radioactive decays and cosmic rays. This is why the neutron, positron, and muon were all cosmic-ray or radioactive-source discoveries: nature had already built the first particle accelerators, and their "beams" were the very radiations the field was trying to understand. The transition to *artificial* acceleration — Cockcroft and Walton's 1932 voltage multiplier producing the first human-made nuclear disintegration at ~700 keV, and Lawrence's cyclotron reaching MeV energies by 1939 — marks the boundary between the cosmic-ray era and the accelerator era, whose full story is Part 8 of this treatise.

By 1932 the particle inventory stood at: electron, proton, neutron, positron (discovered the same year, §2.4), photon, and the neutrino (hypothesized, §2.4). The stage was set for the theory that would organize them — and for the crisis of proliferation that followed.

**What had been established by 1932, stated precisely.** Three foundational results deserve their Level A status recorded explicitly: (i) the electron is a universal, indivisible constituent of all atoms with a precisely measured charge and mass; (ii) the atom's mass and positive charge are concentrated in a nucleus ~10⁴–10⁵ times smaller than the atom, itself composed of protons and neutrons; (iii) radioactivity is nuclear transmutation, a process converting one element into another by emitting α, β, or γ radiation. Each of these was a *revolutionary* claim in 1911–1932 — overturning the indivisibility of atoms, the uniformity of matter, and the conservation of elements — and each is now so thoroughly verified that it anchors every subsequent result in the discipline. The pattern is worth noting for Part 14: particle physics advances by *overturning* seemingly secure facts, and its evidentiary culture (require both a mechanism and a measurement) is what made those overturnings credible rather than merely speculative.

## 2.4 Antimatter, the muon, and Yukawa's meson (1928–1947)

**Dirac's equation and the positron (1928–1932).** Paul Dirac's relativistic wave equation for the electron (1928), required by the marriage of quantum mechanics and special relativity, had a striking feature: it admitted *negative-energy* solutions — an unavoidable consequence of E² = p²c² + m²c⁴ having two roots, not a defect of Dirac's specific ansatz. Dirac's 1930 "hole theory" reinterpreted the vacuum as a filled sea of negative-energy states, whose holes behave as positive-energy particles of positive charge — antiparticles [context; Level A historical; src: B55]. The modern quantum-field-theoretic reading, which Part 4 develops, is cleaner: the equation's positive- and negative-frequency solutions correspond to particles and antiparticles respectively, and no infinite filled sea is needed — hole theory was a stepping stone, not the final ontology. **Carl Anderson** confirmed the prediction in 1932: a cloud-chamber track of cosmic-ray origin curved the "wrong way" in a magnetic field — a positive electron, which he named the **positron** [D22-B5]. Its mass and lifetime matched the electron's; it annihilates with electrons into photons (e⁺e⁻ → γγ). Antimatter was real, and Dirac's equation — reinterpreted in quantum field theory as predicting antiparticles for every particle — became the template of the discipline.

**The muon: an unexpected particle (1936–1937).** Anderson and Neddermeyer found another penetrating cosmic-ray particle, later measured at ~207 electron masses — too heavy to be an electron, too light and too weakly interacting to be a proton [D22-B6]. The decisive measurement was its *range and ionization*: it penetrated matter like a heavy particle but interacted too weakly to be a Yukawa meson — a discrimination enabled by its lifetime (~2.2 μs in its rest frame, corresponding to cτ ≈ 660 m; relativistic time dilation at cosmic-ray energies stretches this to kilometers in the lab frame). Rabi's famous quip — "Who ordered that?" — captures the historical mood: the muon appeared with no theoretical mandate. We now understand it as the second-generation charged lepton, but that understanding required the flavor/generation structure of §2.5–2.7 (later installments). For 1937 it was simply *another* particle — and it was the first clear evidence that the particle inventory contained structure beyond "matter constituents + force carriers."

**Yukawa's meson theory (1935).** Hideki Yukawa proposed that the strong nuclear force — holding protons and neutrons together against electrostatic repulsion — is mediated by a massive boson, the **meson** (from Greek *mesos*, "middle," for its intermediate mass) [D22-B7]. The range of a force mediated by a particle of mass m is set by its Compton wavelength ℏ/mc; nuclear forces act over ~10⁻¹³ cm, implying a mediator of mass ~200–300 electron masses — tantalizingly close to Anderson's 1937 muon. **Worked estimate (order-of-magnitude, Level A):** setting ℏc/mc² ≈ 1 fm gives m ≈ ℏc/(1 fm) ≈ 197 MeV ≈ 386 m_e — within a factor of ~1.5 of the actual pion mass (~140 MeV); the crude estimate brackets the right ballpark because the strong interaction's true range is set by confinement dynamics, not a single Compton wavelength. For a decade the muon was misidentified as Yukawa's meson, until experiments showed it interacted too weakly and decayed too slowly. **The true Yukawa meson — the pion — was found in 1947** by Cecil Powell's group (Lattes, Powell, Occhialini) in photographic emulsions exposed to cosmic rays at high altitude [context; Level A; src: B55]. Charged pions (π±, mass ~140 MeV, i.e., ~273 m_e) and the neutral pion (π⁰, ~135 MeV, found 1950 via π⁰ → γγ) were identified within a few years. The discovery method itself is worth a sentence, because it inaugurated the discipline's other great detector technology: **photographic emulsion** — layers of silver-halide emulsion in which charged particles leave developed silver trails, providing three-dimensional track reconstruction with micrometer precision. Powell's group flew emulsions on balloon flights to high altitude (minimizing atmospheric absorption of the short-lived pions) and developed a worldwide emulsion-scanning network; the technique later became the basis of neutrino experiments (the discovery of the muon neutrino in 1962 used the same method) and remains in use today for short-lived-particle and cosmic-ray studies. Charged pions decay predominantly to muons (π± → μ± ν_μ, lifetime ~26 ns); the pion thus explained *both* the strong force's range *and* the muon's origin — the muon is the pion's decay product, which is why it was found in the same cosmic-ray showers and why the confusion persisted. Yukawa received the 1949 Nobel Prize.

**The conceptual legacy of §2.4 is threefold.** First, *antimatter* became a prediction of relativistic quantum theory, not an anomaly. Second, the *meson* established the paradigm that forces are mediated by particles — the conceptual seed of gauge theory. Third, the muon-versus-pion confusion demonstrated a methodological lesson the discipline still lives by: *similar mass does not imply same identity; interaction strength and decay modes are the discriminating observables.* This episode is the historical prototype for every particle-identification problem since, from the τ lepton to the Higgs.

**The inventory at the end of 1947.** For completeness, the established particle list as the meson era closed: matter fermions — electron, muon (two charged leptons; neutrinos hypothesized but unconfirmed), proton and neutron (the nuclear constituents); force carriers — photon (QED, unification pending), the Yukawa pion (strong force, now understood as a *composite* meson, not elementary); the positron; and the neutrino hypothesis awaiting detection (Reines–Cowan, 1956). Notably absent: any quark, any electroweak boson, any Higgs, any third generation. The strong interaction remained described only by Yukawa's phenomenological meson exchange — a theory of the force between *nucleons*, with no account of why the pion itself exists or what it is made of. The next installment opens with the crisis this situation produced: the particle zoo of the 1950s–70s, the eightfold way, and the quark hypothesis that reinterpreted *all* hadrons — including the pion — as quark composites.

---

*Installment 1 ends at §2.4 (1947, the meson era). Installment 2 continues Part 2: §2.5 (the particle zoo and the crisis of proliferation), §2.6 (QFT foundations: QED, renormalization, Fermi weak theory), §2.7–2.12 (quarks through oscillations and historical controversies), then Part 3 (Fundamental Concepts and Terminology).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    V — Quantum and Fundamental Physics
CURRENT DOMAIN:        22 — Particle Physics
CURRENT DOCUMENT ID:   PHYS-D22
CURRENT PART:          2 (historical development, through §2.4)
CURRENT CHAPTER:       Ch. 1–2 (Parts 1–2 opening)
COMPLETED SECTIONS:    Part 1 complete (§§1.1–1.6); Part 2 §§2.1–2.4
                       (1895 radiation → electron → nucleus → proton/neutron →
                       positron → muon → Yukawa meson → pion 1947)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 2 §§2.5–2.12; Parts 3–15 (see plan/TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~7,000 of 80,000 target (~9%)
SOURCES CONSULTED:     B1–B12 (primary discovery papers), B30–B36 (texts),
                       B47–B52 (PDG/living reviews), B53–B55 (histories);
                       CODATA constants via B47
EQUATIONS DOCUMENTED:  Rutherford head-on distance d = k·(2e)(Ze)/E_α (worked example);
                       e/m → m_e unit check; Compton-range estimate ℏ/mc ~ 10⁻¹³ cm
                       for Yukawa meson (verbal); natural-units convention fixed
IMPORTANT CONCEPTS ESTABLISHED: particle-as-field-quantum caveat; natural units
                       (ℏ=c=1, eV); quark/lepton/boson/Higgs taxonomy; hadrons as
                       composite probes; four forces; SM paradigm status; three
                       generations; CP violation; BSM open problems; discipline
                       boundaries vs D21/D23/D41/D45/D46–48; plum-pudding vs
                       nuclear atom; isotopes; positron/antimatter; meson-mediated
                       force paradigm; muon≠pion identification lesson
CROSS-REFERENCES CREATED: PHYS-D21 (QFT formalism boundary), PHYS-D04 (units),
                       PHYS-D16 (relativity), PHYS-D23/D45/D41/D33/D46–48 (boundaries)
UNRESOLVED RESEARCH QUESTIONS: none blocking; §2.5–2.6 scope (particle zoo, QFT
                       foundations incl. Fermi weak theory) assigned to Inst-02 —
                       NOTE: this deviates slightly from TOC's "2a/2b" split label
                       (TOC Inst-01 said "1897–1935" but §2.4 extends to pion 1947);
                       Inst-02 should cover §§2.5–2.12 + Part 3 per its ~17,200-word
                       allocation.
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D22-Inst-02.md — Part 2 §§2.5–2.12
                       (particle zoo V-particles/strangeness/τ; QFT foundations:
                       QED, divergences, renormalization Tomonaga/Schwinger/Feynman/
                       Dyson, Fermi 1933–34; Eightfold Way & quarks Gell-Mann/Zweig
                       1964 + color; parton model/Bjorken scaling/asymptotic freedom;
                       electroweak Glashow/Weinberg/Salam/'t Hooft–Veltman/W/Z 1983;
                       third generation/top 1995/Higgs 2012; neutrino history Pauli→
                       Reines–Cowan→Super-K→SNO→KamLAND→accelerator; controversies:
                       parity 1956–57, CP 1964, quark-reality debate, priority)
                       then Part 3 (Fundamental Concepts & Terminology, §§3.1–3.11).
```
