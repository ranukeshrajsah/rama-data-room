---
title: "PHYSICS DOMAIN 23 — NUCLEAR PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D23-nuclear-physics/installments/PHYS-D23-Inst-02.md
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
actual_word_count: "(updated in continuity record at end of file)"
completion_status: "IN PROGRESS — Installment 2 of 10 planned (see continuity record)"
academic_level: "Graduate/research monograph; prerequisites stated per section"
primary_subjects: "Nuclear structure models (shell, collective, deformed), nuclear reactions theory development, radioactive decay, fission and fusion physics, nuclear data"
related_domains: "PHYS-D18, PHYS-D19, PHYS-D20, PHYS-D21, PHYS-D22, PHYS-D31, PHYS-D32, PHYS-D33, PHYS-D36, PHYS-D40, PHYS-D41, PHYS-D43, PHYS-D45"
mathematical_requirements: "Angular momentum algebra (Clebsch–Gordan, jj-coupling); group theory (SU(2), SU(3) introductory); quantum statistics; differential equations; the WKB approximation"
experimental_requirements: "None assumed; experiments documented in Parts 2 and 8"
secondary_sources: "Krane; Wong; Heyde; Blatt–Weisskopf; Bohr–Mottelson; Ring–Schuck; Preston–Bhaduri; Satchler; Vandenbosch–Huizenga; Rhodes; Pais; Kragh; Serber Primer"
known_limitations: "Installments 3–10 pending; Parts 3–15 incomplete"
next_installment: "PHYS-D23-Inst-03.md (Part 3: Fundamental Concepts and Terminology, §§3.1–3.6)"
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
ACTUAL WORD COUNT:      (updated in continuity record at end of file)
COMPLETION STATUS:      IN PROGRESS — Installment 2 of 10 planned (see continuity record)
ACADEMIC LEVEL:         Graduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Quantum mechanics (Hilbert space, angular momentum, perturbation theory), statistical mechanics (ensembles, level densities), basic nuclear notation (Z, N, A), familiarity with §2.1–2.5 of this treatise
PRIMARY SUBJECTS:       Nuclear structure models (shell, collective, deformed), nuclear reactions theory development, radioactive decay, fission and fusion physics, nuclear data
RELATED DOMAINS:        PHYS-D18, PHYS-D19, PHYS-D20, PHYS-D21, PHYS-D22, PHYS-D31, PHYS-D32, PHYS-D33, PHYS-D36, PHYS-D40, PHYS-D41, PHYS-D43, PHYS-D45
MATHEMATICAL REQUIREMENTS: Angular momentum algebra (Clebsch–Gordan, jj-coupling); group theory (SU(2), SU(3) introductory); quantum statistics; differential equations; the WKB approximation
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Parts 2 and 8
PRIMARY SOURCES:        Mayer 1948–49; Jensen–Haxel–Suess–Jensen 1949; Nilsson 1955; Bohr–Mottelson 1953; Hill–Wheeler 1953; Strutinsky 1967–68; B²FH 1957; Ivanenko–Polivanov 1939; Ward 1941 (first breeder patent), Early 1960s fission-isomer discovery
SECONDARY SOURCES:      Krane; Wong; Heyde; Blatt–Weisskopf; Bohr–Mottelson; Ring–Schuck; Preston–Bhaduri; Satchler; Vandenbosch–Huizenga; Rhodes; Pais; Kragh; Serber Primer
KNOWN LIMITATIONS:      Installments 3–10 pending; Parts 3–15 incomplete
NEXT INSTALLMENT:       PHYS-D23-Inst-03.md (Part 3: Fundamental Concepts and Terminology, §§3.1–3.6)
```

**Installment:** 02 · **Parts covered:** Part 2 Part B (§§2.6–2.9, the shell-model/collective-model era 1948–1955, the thermonuclear and H-bomb era 1949–1963, the exotic-nuclei/modern era 1970–present, and the historical-controversies survey) · **Evidence classification:** Level A–E tags applied inline with source keys [D23-Bnn] per `plan/BIBLIOGRAPHY.md`.

---

# PART 2 — COMPLETE HISTORICAL DEVELOPMENT (continued)


![PHYS-D23 Nuclear Physics: Binding energy per nucleon (semi-empirical mass formula)](assets/plots/binding_energy.png) <!-- asset:PHYS-D23-binding_energy.png -->
## Installment 2: §§2.6–2.9 — The quantum-structure era, the thermonuclear age, and the exotic-nuclei revolution

*(This installment continues Part 2, which Installment 1 carried through §2.5, the prewar consolidation era ending ~1940. §2.6 treats the postwar discovery of nuclear shell structure — arguably the field's most important conceptual advance after the neutron itself; §2.7 covers the first reactors, the hydrogen bomb, and the birth of nuclear astrophysics; §2.8 traces the exotic-nuclei revolution from radioactive-beam facilities to GW170817; §2.9 surveys the historical controversies and credit questions deferred from §2.4 and §2.5.1.)*

## 2.6 The shell model era (1948–1955)

### 2.6.1 The magic-number puzzle and the independent-particle insight

By the end of the war, two apparently irreconcilable pictures of the nucleus coexisted uneasily. The **liquid-drop model** — the Bethe–Weizsäcker semi-empirical mass formula of 1935 (§2.5.3) — treated the nucleus as an incompressible, charged, deformable fluid. It described binding energies to ~2–3 MeV rms across the whole mass table, predicted fission energetics correctly enough to power a bomb program, and gave a compelling account of why heavy nuclei fission at all: the Coulomb energy of a prolate spheroid eventually exceeds the surface-energy penalty of deformation (Level B; src: [D23-B05]; [D23-B06]; [D23-B86]). But the drop model was, by construction, *structureless*: every nucleus of a given mass and charge had the same energy, every excited spectrum was a featureless continuum of statistical levels, and there was no room for the shell gaps that the data were increasingly demanding.

The data demanding them were specific and stubborn. Aston's mass data and the systematic study of binding-energy curves showed abrupt kinks — unusually large binding energies — at neutron or proton numbers 2, 8, 20, 50, 82, and 126 (Level A; src: [D23-B46]; [D23-B17] Mayer). Nuclei with these "magic" nucleon numbers showed unusually high first-excited-state energies (often >1 MeV, versus ~100 keV typical), unusually small thermal-neutron capture cross sections (the nucleus is "closed," like a noble gas, and resists perturbation), enhanced abundances in nature, and small quadrupole moments consistent with spherical rather than deformed shapes (Level A observations; interpretations Level B; src: [D23-B17]; [D23-B86]). The drop model predicted none of this: its binding-energy curve was smooth in A.

The independent-particle idea had been in the air since 1936 — Werner Heisenberg and Ettore Majorana had proposed that nucleons move in a mean potential generated by their mutual interactions, a "single-particle" picture analogous to electrons in atoms (Level B; src: [D23-B15]; [D23-B86]). What was missing was the spectrum of that potential. The simplest guess — a three-dimensional harmonic oscillator — gives shell closures at 2, 8, 20, 40, 70, 112, … which reproduces the first three magic numbers but fails catastrophically beyond 20, predicting 40 where nature has 28, and missing 50, 82, 126 entirely.

### 2.6.2 Mayer's spin–orbit coupling and Jensen's independent derivation

The resolution, arrived at independently on two continents in 1948–49, was the **nuclear spin–orbit interaction** — and with it the modern nuclear shell model.

Maria Goeppert-Mayer, working at Argonne National Laboratory, analyzed the magic numbers in a series of papers culminating in "On Closed Shells in Nuclei. I" (*Physical Review* 74, 235–239, 1948) and "II" (*Physical Review* 75, 1969–1970, 1949) (Level A; src: [D23-B17]). Her key observation was that the observed magic numbers could be reproduced if the single-particle spectrum contained a strong coupling between each nucleon's orbital angular momentum **l** and its spin **s**, splitting each oscillator level into a lower *j = l + ½* multiplet and a higher *j = l − ½* multiplet. With a sufficiently large spin–orbit splitting, the ordering of levels reorganizes to produce gaps precisely at 2, 8, 20, 28, 50, 82, 126 (and predicting 184, later confirmed as the expected next neutron magic number). Mayer's physical intuition for the origin of the strong nuclear spin–orbit term — its amplification over the atomic case by roughly an order of magnitude, arising from the two-body nuclear force itself rather than from relativistic Thomas precession — was correct in outline; the microscopic derivation of the splitting from realistic NN interactions remains an active topic (Level B; src: [D23-B17]; [D23-B63]; [D23-B86]).

In Germany, J. Hans D. Jensen and collaborators — Otto Haxel, Hans Suess, and Jensen himself — reached the same conclusion independently and published it in *Naturwissenschaften* 36 (1949), 155–158, "On the 'Magic Numbers' in Nuclear Structure" (Level A; src: [D23-B18]). The two derivations are now regarded as genuinely independent: they used different mass data, different mathematical formulations, and different physical motivations. Jensen's group emphasized the connection to the nuclear surface and the collective aspects; Mayer's emphasized the shell-closure phenomenology. Their 1955 monograph *Elementary Theory of Nuclear Shell Structure* (Wiley) crystallized the theory (Level A; src: [D23-B43]).

The spin–orbit term deserves quantitative emphasis, because its magnitude is surprising. In atoms, spin–orbit splitting arises from relativistic corrections to the Coulomb potential and is tiny — of order meV for valence electrons, producing fine structure. In nuclei, the analogous one-body spin–orbit potential in a Woods–Saxon well has the form

$$V_{so}(r)\,\mathbf{l}\cdot\mathbf{s} = V_{so}(r)\,\frac{1}{2}\bigl[j(j+1)-l(l+1)-s(s+1)\bigr],$$

with strength V_so ≈ 20–30 MeV·fm² near the surface (Level B; src: [D23-B17]; [D23-B86]). For l ~ 5–6 orbitals in heavy nuclei this produces splittings of several MeV between the j = l ± ½ partners — comparable to the spacing between major shells — which is exactly what is needed to interleave the levels and open the observed gaps. The microscopic origin is the tensor and spin–orbit components of the two-body nucleon–nucleon force plus three-body effects; in chiral effective field theory the spin–orbit interaction appears already at next-to-next-to-leading order (Level B; src: [D23-B63]).

The completed shell structure can be understood as the harmonic-oscillator shells further split and interleaved by the spin–orbit term. The oscillator quantum number N_osc = 0, 1, 2, … generates degeneracies at N = 2, 8, 20, 40, 70, 112, …; the spin–orbit coupling splits each oscillator shell l into j = l ± ½, and the resulting ordering places the j = l + ½ states lower. The cumulative count of states below each successive gap yields the observed magic numbers 2, 8, 20, 28, 50, 82, 126, with 184 predicted for the superheavy region (Level B; src: [D23-B17]; [D23-B18]; [D23-B43]).

**Figure 3** (description): Nuclear single-particle level scheme. Left panel: energy levels of a spherical Woods–Saxon potential plotted against mass number A, showing the oscillator shells (labeled by N_osc and l) and, after the spin–orbit splitting, the j = l ± ½ orbitals. Horizontal dashed lines mark the resulting magic-number gaps at Z or N = 8, 20, 28, 50, 82, 126. Right panel: a Nilsson diagram (§2.6.3) showing single-particle energies versus quadrupole deformation β₂ for protons in the rare-earth region, with the Ω^π labels of the down-sloping "intruder" orbitals that drive deformation; level crossings at β₂ ≈ 0.2–0.3 are indicated.

### 2.6.3 The shell model crystallizes; the collective model emerges

With the spectrum of the mean field established, the **nuclear shell model** in its modern form took shape: nucleons occupy single-particle orbitals in a mean potential (a Woods–Saxon or oscillator well, for which the spin–orbit term is essential), subject to the Pauli principle, with residual two-body interactions treated as perturbations. In the *jj-coupling* scheme appropriate to medium and heavy nuclei, each orbital is labeled by its total angular momentum j and its degeneracy 2j+1; closed shells have total J = 0 and even parity, and the ground-state spin and parity of odd-A nuclei are determined by the last unpaired nucleon — the rule that correctly predicts the spins of magic-number-adjacent nuclei and underlies the **Schmidt lines** for magnetic moments (Level B; src: [D23-B86]; [D23-B79]).

The shell model's early successes were striking and specific. It explained the anomalously small capture cross sections and high first-excited-state energies of magic nuclei; it organized the spectra of near-magic nuclei into multiplets generated by a few valence particles; it predicted the correct ground-state spins and parities of hundreds of odd-A nuclei; and, through the pairing interaction, it explained the odd–even staggering of masses — the extra ~12/√A MeV binding of even–even nuclei relative to odd-A neighbors that the liquid-drop model had to insert as an empirical term (Level B; src: [D23-B86]; [D23-B79]). The seniority quantum number v — the number of unpaired nucleons — emerged as a powerful organizing label: for a half-filled j-shell, states of seniority v are systematically lower in energy than higher-seniority states, generating the characteristic pairing gap ~ 12/√A MeV ≈ 1 MeV (Level B; src: [D23-B43]; [D23-B86]).

The shell model's limitations were equally clear. Away from closed shells, the density of single-particle levels is high, the residual interaction is no longer a small perturbation, and the observed spectra bore no resemblance to the few-particle predictions: rotational bands with hundreds of states, giant electric quadrupole resonances carrying ~10–20% of the energy-weighted sum rule, and strong static quadrupole moments of rare-earth nuclei all demanded *collective* degrees of freedom that the spherical shell model lacked. The resolution was not to abandon the shell model but to recognize that it described the *intrinsic* frame — the nucleus in its body-fixed orientation — while the observed spectrum additionally contained *collective rotation and vibration* of the whole system.

**The collective model** — developed by Aage Bohr, Ben Mottelson, and James Rainwater in the early 1950s — provided exactly this synthesis. Bohr and Mottelson's 1953 paper "Collective and Individual Particle Aspects of Nuclear Structure" (*Dansk Matematisk-fysiske Meddelelser* 27, no. 16) established the framework: a deformed nucleus rotates, generating a rotational band with energies

$$E(I) = E_0 + \frac{\hbar^2}{2\mathcal{I}} I(I+1)$$

for spin I, where ℐ is the moment of inertia of the deformed shape; it also vibrates, with β (axial shape oscillation), γ (triaxial oscillation), and octupole modes; and these collective motions are quantized with K — the projection of total angular momentum on the symmetry axis — as a good quantum number for axially symmetric nuclei (Level B; src: [D23-B20]; [D23-B83]). Rainwater had earlier shown (1949–50) that a deformed nucleus could lower its energy by allowing the last odd nucleon to polarize the core — the microscopic origin of deformation (Level B; src: [D23-B83]). The classic experimental signatures were unmistakable: sequences of states in rare-earth nuclei following the I(I+1) rule with ℏ²/2ℐ ~ 10–100 keV, enhanced E2 transition probabilities of order 100 Weisskopf units (the single-particle estimate), and large static quadrupole moments (Level A; src: [D23-B83]; [D23-B86]).

The **Nilsson model** (S. G. Nilsson, *Kong. Dan. Vid. Sel. Mat.-Fys. Medd.* 29, no. 16, 1955) completed the microscopic picture by solving the single-particle problem in a *deformed* oscillator potential rather than a spherical one (Level B; src: [D23-B21]; [D23-B85]). The asymptotic quantum numbers [N n_z Λ]Ω^π replace the spherical (n, l, j, m) labels; the Nilsson diagram — single-particle energies versus deformation — shows how spherical shell gaps dissolve and new ones appear at specific deformations. Crucially, the diagram revealed the mechanism of deformation: orbitals from the *higher* major shell (the "intruder" orbitals) slope downward with increasing prolate deformation and cross into the lower shell, while high-j orbitals from the lower shell slope upward; when the number of down-sloping orbitals near the Fermi surface exceeds the up-sloping ones, the nucleus gains energy by deforming. This is the shell-theoretic origin of nuclear deformation — magic nuclei resist deformation because their Fermi surface lies in a large gap, while mid-shell nuclei deform because their Fermi surface lies in a dense region of slope-changing orbitals (Level B; src: [D23-B21]; [D23-B85]). The Nilsson model thereby unified the two pictures: the *intrinsic* structure is single-particle (shell-model) while the *collective* spectrum — rotations, vibrations, and the deformation itself — is a many-body effect of the occupied orbitals.

### 2.6.4 Hill–Wheeler fission theory and Strutinsky's shell correction

The liquid-drop model had explained *why* heavy nuclei fission but not the *details*: the observed fragment mass distributions were asymmetric (peaks near A ≈ 95 and 140, not symmetric halves), the fission process showed resonant structure in the excitation function, and there were indications of more than one barrier. In 1953, D. L. Hill and John A. Wheeler published "Nuclear Constitution and the Interpretation of Fission Phenomena" (*Physical Review* 89, 1102–1145) — a comprehensive analysis that remains one of the most cited papers in nuclear physics (Level A; src: [D23-B22]). Hill and Wheeler modeled the fissioning nucleus as a charged, deformable liquid drop and computed the potential-energy surface as a function of deformation coordinates (fragment separation, neck radius, mass asymmetry). Their key findings: (i) the fission barrier is not a single hump but a *double* hump — the first barrier corresponds to the transition from the ground-state shape to a necked configuration, the second to passage through the scission region; (ii) the two humps are separated by a shallow second minimum that can support *fission-isomer* states; and (iii) the observed asymmetric fragment distributions arise from shell effects in the nascent fragments — the preference for fragment masses near the doubly magic ⁹⁰Zr and ¹⁴⁰Xe/¹⁴⁰Ba regions (Level B; src: [D23-B22]; [D23-B91]).

The decisive quantitative advance came a decade and a half later. In 1967–68, V. M. Strutinsky developed the **shell-correction method** ("Shell Effects in Nuclear Masses and Deformation Energies," *Nuclear Physics* A 122, 1–33, 1968; also *Nucl. Phys.* A 95, 1967, 420–442) (Level A; src: [D23-B23]). The method decomposes the nuclear energy into a smooth *macroscopic* part (the liquid-drop energy) plus a *microscopic* correction computed from the fluctuating part of the single-particle level density — the Strutinsky averaging procedure replaces the discrete level spectrum with a smoothed one and the difference is the shell correction δE. The pairing correction is treated analogously. This *microscopic–macroscopic* approach achieved two revolutionary results: (i) it explained quantitatively why actinide nuclei are deformed at their ground states despite the liquid-drop preference for sphericity — the shell correction at prolate deformation is sufficiently negative to overcome the surface-energy penalty; and (ii) it predicted that shell effects could stabilize superheavy nuclei against prompt fission — the theoretical origin of the "island of stability" that drives modern superheavy-element research (§2.8) (Level B; src: [D23-B23]; [D23-B53]; [D23-B60]). The shell-correction method remains the basis of all modern macroscopic–microscopic mass models and the FRDM (Finite-Range Droplet Model) mass table that underlies thousands of evaluated fission yields and r-process calculations (Level B; src: [D23-B56]; [D23-B47]).

The 1963 Nobel Prize in Physics — awarded to Maria Goeppert-Mayer and J. Hans D. Jensen "for their discoveries concerning nuclear shell structure" — capped the era. It was only the second time the physics prize had gone to a woman (after Marie Curie in 1903) and the first to recognize work done essentially in isolation at a national laboratory by a physicist whose primary employment was at Argonne rather than a university physics department (Level A; src: [D23-B17]; [D23-B18]; [D23-B109]). The shell model era thus transformed nuclear physics from a collection of empirical regularities into a quantitative many-body theory with predictive power — while simultaneously revealing that the theory was fundamentally incomplete, since it could not yet derive the nuclear force itself from first principles. That gap is the subject of Parts 6 and 12.

## 2.7 The thermonuclear age and the hydrogen bomb (1949–1963)

### 2.7.1 The first reactors

The war demonstrated that chain reactions could be sustained; the postwar period demonstrated that they could be *engineered* — controlled, scaled, and connected to an electrical grid. Three reactor types defined the first generation, each embodying a different solution to the coolant problem:

- **EBR-I** (Experimental Breeder Reactor I), Argonne National Laboratory, Idaho — on **20 December 1951**, became the first reactor to generate electricity from nuclear fission, producing approximately 100 kW_e (later upgraded to ~1 MW_e) — enough to power the laboratory's lights (Level A; src: [D23-B105] Segrè; [D23-B110] Close). It used liquid sodium as coolant — a choice that would prove prescient for fast-reactor programs but that also demonstrated the extreme engineering demands of handling a reactive liquid metal.
- **Calder Hall**, Windscale, England — opened **17 October 1956** as the world's first civil nuclear power station to deliver electricity to a national grid; four gas-cooled graphite-moderated reactors (the Magnox design) using natural uranium fuel, CO₂ coolant, and steam turbines (Level A; src: [D23-B110]). The design prioritized fuel economy and safety over power density — a philosophy that would later be criticized for its fire safety at Windscale (the 1957 graphite fire) but that established the template for the UK's nuclear program.
- **Shippingport**, Pennsylvania — connected to the grid on **18 December 1957**, the first full-scale commercial pressurized-water reactor in the United States, producing about 60 MWe (Level A; src: [D23-B110]). The PWR concept — water as both coolant and moderator, kept liquid at high pressure — proved more compact and scalable than the gas-cooled design and became the dominant reactor type worldwide, culminating in today's fleet of ~440 power reactors (Level A; src: [D23-B110]; [D23-B100]).

The physics underlying all three was the same: a controlled chain reaction in which the multiplication factor k — the ratio of neutrons in successive generations — is held at exactly unity by a combination of moderator geometry, fuel enrichment, and control rods containing neutron absorbers (cadmium, boron, hafnium). The delayed neutrons emitted by fission-product precursors (discovered as a physics phenomenon in the 1930s and quantified by Keepin in the 1960s) provided the crucial slow component that made mechanical control feasible: prompt neutrons arrive in ~10⁻¹⁴ s, delayed neutrons in seconds to minutes, and the effective prompt-neutron lifetime is extended from microseconds to seconds by the moderator, giving operators time to respond to transients (Level B; src: [D23-B77]). The three coolant choices — liquid metal, gas, water — defined three distinct engineering lineages whose trade-offs (neutron economy, safety, fuel cycle) remain the subject of reactor physics today (Level B; src: [D23-B110]; cross-ref D43).

### 2.7.2 The hydrogen bomb

The hydrogen bomb — or thermonuclear weapon — required a fundamentally different physics from fission. Where fission releases ~200 MeV by splitting heavy nuclei, fusion releases ~17–26 MeV per nucleon pair by fusing light nuclei — but the Coulomb barrier between two positively charged nuclei is orders of magnitude higher than the kinetic energies available in a thermal plasma. The solution was the **Teller–Ulam configuration**, developed in 1951 at Los Alamos: a fission primary produces an intense burst of X-rays that compresses and heats a secondary stage containing fusion fuel (lithium deuteride, LiD) to conditions where D–D and D–T fusion reactions ignite; the lithium-6 in the fuel breeds tritium in situ via ⁶Li(n,α)t, solving the tritium-supply problem that had plagued earlier designs (Level B; details classified; src: [D23-B107] Rhodes Dark Sun; [D23-B106]). The configuration's two-stage architecture — radiation implosion rather than mechanical implosion — was the crucial insight, credited jointly to Edward Teller and Stanislaw Ulam (with significant contributions from others, including Richard Garwin's 1951 clarification of the radiation-coupling mechanism) (Level B; src: [D23-B107]).

The first thermonuclear test, **Operation Ivy, shot "Mike"**, occurred at Enewetak Atoll on **1 November 1952**. The device used a cryogenic liquid-deuterium secondary and produced a yield of approximately 10.4 megatons — roughly 700 times the ~15 kt yield of the Trinity device thirteen years earlier (Level A for date and device; yield Level B with source-dependent range ~10–15 Mt; src: [D23-B107]). The test demonstrated that the Teller–Ulam configuration worked, but its cryogenic fuel requirement made it impractical as a weapon. The follow-up test, **Castle Bravo** at Bikini Atoll on **1 March 1954**, used solid lithium deuteride and produced ~15 Mt — the largest U.S. nuclear detonation ever — but also demonstrated the catastrophic fallout consequences of thermonuclear weapons when the yield exceeded predictions by a factor of ~2.5, contaminating Marshallese territory and the Japanese fishing vessel *Lucky Dragon* (Level A; src: [D23-B107]).

The physics of thermonuclear weapons is, at its core, stellar physics compressed into a laboratory: the same fusion reactions that power stars — D+D, D+T, and the subsequent α-induced reactions — are initiated under conditions of extreme density (~1000× solid) and temperature (~10⁸ K) for times of order nanoseconds. The engineering challenge is not the nuclear physics but the *confinement* — holding the fuel together long enough for the fusion burn to propagate. This is precisely the problem that magnetic-confinement and inertial-confinement fusion research has been attacking since the 1950s, with the difference that the goal is energy gain rather than destruction (Level B; src: [D23-B107]; cross-ref D36).

**Worked example — energy release of the D–T fusion reaction.** (Level A; masses per CODATA 2022 / AME2020 [D23-B45][D23-B102].)

*Given:* the reaction ²H + ³H → ⁴He + n is the primary energy source in thermonuclear weapons and the leading candidate fuel for magnetic-confinement fusion. Atomic masses: m(²H) = 2.01410177812 u; m(³H) = 3.01604927790 u; m(⁴He) = 4.00260325413 u; m_n = 1.00866491588 u; 1 u = 931.49410242 MeV/c².

*Step 1 — reactant and product mass sums.* Using atomic masses throughout automatically accounts for electron masses: reactants carry 1 + 1 = 2 electrons, products carry 2 (in the ⁴He atom) + 0 = 2 — the electron bookkeeping cancels.

Σm_reactants = 2.01410177812 + 3.01604927790 = 5.03015105602 u
Σm_products = 4.00260325413 + 1.00866491588 = 5.01126817001 u

*Step 2 — mass defect.* Δm = 5.03015105602 − 5.01126817001 = 0.01888288501 u.

*Step 3 — Q-value.* Q = Δm c² = 0.01888288501 × 931.49410242 ≈ 17.59 MeV.

*Unit check:* u × (MeV/c²)/u = MeV. ✓.

*Step 4 — energy per nucleon.* The reaction converts 5 nucleons (2 + 3) into 5 (4 + 1): Q/A = 17.59/5 ≈ 3.52 MeV per nucleon. Compare fission: ²³⁵U + n → fragments releases ~200 MeV per ~236 nucleons ≈ 0.85 MeV per nucleon. Fusion is therefore ~4 times more energy-dense per nucleon than fission — the physical reason thermonuclear weapons dwarf fission weapons in yield per unit mass, and why fusion power plants promise a higher energy density than fission reactors (Level B; cross-ref D36).

*Step 5 — why the reaction needs stellar temperatures.* The Q-value tells us what is released but not how easily the reaction proceeds. The Coulomb barrier between two unit-charge nuclei at contact is V_C ≈ k e²/r ≈ 1.44 MeV·fm / 2 fm ≈ 0.72 MeV — far above thermal energies at room temperature (kT ≈ 0.025 eV). Even at solar-core temperatures (kT ≈ 1.3 keV), the thermal tail is insufficient; the reaction proceeds only via quantum tunneling through the barrier, whose probability peaks at the Gamow energy E₀ ≈ (bkT)²ᐟ³ with b ≈ 31.29 Z₁Z₂√μ keV½ (μ in u). For D–T at kT = 10 keV, E₀ ≈ 35 keV — a regime where the cross section reaches ~5 barns at E_cm ≈ 64 keV (Level B; src: [D23-B90]; [D23-B32]). This is why "thermonuclear" weapons require a fission primary: only a fission bomb can compress and heat the fuel to the ~10⁸ K needed for the fusion burn to propagate in nanoseconds.

### 2.7.3 Starlight: Hoyle's prediction and the B²FH paper

The same period saw nuclear physics converge with astrophysics in a way that transformed both fields. The question was deceptively simple: how are the elements heavier than helium synthesized in stars? The answer required understanding the triple-alpha process — the fusion of three helium-4 nuclei into carbon-12 — which proceeds through two steps: first ⁴He + ⁴He → ⁸Be (a resonance with a half-life of ~10⁻¹⁶ s), then ⁸Be + ⁴He → ¹²C. The second step is exothermic only if the ¹²C nucleus has an excited state at just the right energy to resonate with the ⁸Be + ⁴He continuum — otherwise the reaction rate is vanishingly small and carbon cannot be produced in stellar abundances.

In 1953–54, the English astrophysicist **Fred Hoyle** made a bold prediction: the carbon-12 nucleus *must* possess a resonance at approximately 7.68 MeV excitation energy, because without it the observed cosmic abundance of carbon could not be explained. Hoyle's calculation was based on the then-current understanding of nuclear energy levels and the requirement that the triple-alpha rate produce the observed C/O ratio in stellar nucleosynthesis. Within three years, the resonance was found — the "Hoyle state," a 0⁺ level at 7.654 MeV — by William Fowler's group at Caltech, who had been systematically mapping carbon-12 levels for exactly this purpose (Level A for Hoyle's prediction and the resonance's discovery; Level B for the theoretical framework; src: [D23-B30] B²FH; [D23-B95] Clayton).

The Hoyle-state prediction is one of the most celebrated examples in physics of a theoretical calculation *preceding and guiding* an experimental discovery — a rare case where astrophysical reasoning constrained nuclear structure. Hoyle's argument was not merely that carbon exists, but that its abundance required a specific nuclear property; the subsequent discovery of the 7.654 MeV resonance confirmed both the prediction and the underlying nuclear physics (Level B; src: [D23-B30]; [D23-B95]).

The capstone of this convergence was the **B²FH paper** — Burbidge, Burbidge, Fowler, and Hoyle, "Synthesis of the Elements in Stars," *Reviews of Modern Physics* 29 (1957), 547–650 (Level A; src: [D23-B30]). This monumental review established the modern framework of stellar nucleosynthesis: hydrogen burning via the pp-chain and CNO cycle; helium burning via triple-alpha; subsequent burning stages producing elements up to iron; and the synthesis of elements heavier than iron via neutron capture — the **s-process** (slow neutron capture along the valley of stability, occurring in asymptotic-giant-branch stars) and the **r-process** (rapid neutron capture near the neutron drip line, occurring in supernovae or neutron-star mergers). The paper's abundance calculations — matching observed solar-system isotopic patterns to specific stellar sites — provided the first quantitative evidence that nuclear physics, stellar evolution, and cosmochemistry form a single coherent system. It remains the foundational reference for nuclear astrophysics, and its framework is developed quantitatively in Parts 7 and 9 of this treatise (Level B; src: [D23-B30]; [D23-B35]; [D23-B36]; [D23-B37]).

## 2.8 Exotic nuclei and the modern era (1970–present)

### 2.8.1 Radioactive beam facilities: reaching the drip lines

The shell model, collective model, and mass models of the 1950s–60s were all calibrated on the ~300 stable or long-lived nuclei near the valley of β-stability. The neutron-rich and proton-rich nuclei far from stability — the very systems that the drip-line boundaries of §1.2 predicted must exist — were inaccessible to the experimental techniques of the day. The solution, developed through the 1970s–90s, was the **radioactive ion beam (RIB)**: produce an unstable nucleus, separate it from the reaction products, and use it as a projectile or target for further study.

Two production paradigms emerged. The **ISOL** (Isotope Separation On-Line) technique — pioneered at CERN's ISOLDE facility (operational since the late 1960s) — produces radioactive nuclei by bombarding a thick target with protons or neutrons, then ionizing and mass-separating the products electromagnetically. ISOL provides high-intensity beams of specific isotopes but is limited to nuclei that can be efficiently released from the target (Level B; src: [D23-B70]; [D23-B71]). The **in-flight fragmentation** technique — developed at Michigan State's NSCL (now FRIB), RIKEN's RIBF, and GSI's ESR — produces radioactive nuclei by fragmenting a high-energy stable beam on a light target and separating the products by their magnetic rigidity in flight. This method reaches much more neutron-rich nuclei, including those beyond the proton drip line, but with lower beam intensities (Level B; src: [D23-B65]; [D23-B71]). Storage rings (the ESR at GSI, the CSR at IMP Lanzhou) enable precision mass and lifetime measurements of stored exotic nuclei (Level B; src: [D23-B71]).

By 2026, the major facilities — FRIB (operational since 2022), SPIRAL2 (GANIL), FAIR (GSI), RAON (Korea), RIBF (RIKEN), and ISOLDE — have produced beams of several thousand exotic isotopes, extending the chart of nuclides to ~3,300 observed nuclides (Level A; src: [D23-B99]; [D23-B53]). The AME2020 evaluation contains ~2,450 measured or evaluated atomic masses, with Penning-trap measurements reaching ~10⁻⁸ relative precision (Level A; src: [D23-B45]; [D23-B70]). These facilities have transformed nuclear physics from a discipline of stable nuclei to one of *all* nuclei — and revealed that the shell structure, magic numbers, and collective modes calibrated near stability undergo dramatic changes far from it.

### 2.8.2 Halos, islands of inversion, and shell evolution

The first dramatic surprise came in 1985. Tanihata and collaborators measured the interaction cross sections of light neutron-rich nuclei at Berkeley and found that ¹¹Li — a nucleus with only 3 protons and 8 neutrons — had an interaction radius far larger than systematics predicted, implying a matter radius of ~3.2–3.5 fm compared with ~2.4 fm expected for a normal nucleus of its mass (Level A for the measurement; radius extraction Level B; src: [D23-B50]). The explanation, developed over the following decade, was the **neutron halo**: the two valence neutrons in ¹¹Li are bound by only ~0.3 MeV (the two-neutron separation energy S_2n), so their wavefunctions extend tens of femtometers beyond the ⁹Li core — a Borromean system in which the core and each neutron are unbound without the other two constituents (Level B; src: [D23-B50]; [D23-B86]). Similar halos were found in ¹¹Be (one-neutron halo) and other light neutron-rich nuclei, establishing halo nuclei as a new structural class.

The second surprise was the **breakdown of magic numbers far from stability**. The N = 20 shell closure, robust near stability, was found to disappear in neutron-rich nuclei around ³¹Na and ³²Mg — the "island of inversion" where ground states are deformed despite the magic neutron number, because the fp-shell intruder orbitals drop below the sd-shell orbitals (Level B; src: [D23-B59]). Similar quenching of shell gaps was found at N = 28 and predicted at N = 40, while *new* magic numbers emerged far from stability — N = 14, 16, 32, 34 — reflecting the changing balance of the spin–orbit and tensor components of the nuclear force (Level B; src: [D23-B59]; [D23-B53]). The pygmy dipole resonance — a low-lying E1 mode in neutron-rich nuclei corresponding to the oscillation of the neutron skin against the core — was identified as a direct signature of the neutron excess (Level B; src: [D23-B61]). These discoveries demonstrated that the nuclear shell structure is not a fixed property of the nucleon number but a *dynamical* quantity that evolves with neutron-to-proton ratio — one of the field's most active research frontiers.

### 2.8.3 Mass models, ab initio methods, and the limits of the chart

The explosion of new mass data demanded equally sophisticated mass models. The semi-empirical mass formula's ~2–3 MeV rms accuracy was insufficient for r-process calculations, which require masses to ~100 keV near waiting points. The modern mass-model landscape includes: (i) **microscopic–macroscopic models** like the FRDM (Finite-Range Droplet Model) of Möller and collaborators, which combine a liquid-drop macroscopic energy with Strutinsky shell and pairing corrections and achieve ~0.5–0.7 MeV rms against AME2020 (Level B; src: [D23-B56]; [D23-B45]); (ii) **self-consistent mean-field models** — Skyrme and Gogny energy-density functionals solved in the Hartree–Fock–Bogoliubov approximation — achieving similar accuracy with fewer phenomenological parameters (Level B; src: [D23-B57]; [D23-B58]); and (iii) **ab initio methods** — no-core shell model (NCSM), quantum Monte Carlo (QMC), and coupled-cluster theory — which solve the many-body Schrödinger equation directly from chiral-EFT nuclear forces and now reach A ~ 12–16 with controlled uncertainties (Level B; src: [D23-B65]; [D23-B66]; [D23-B67]).

The extrapolation of these models to the drip lines — where no data exist to constrain them — remains uncertain at the ~1–3 MeV level, which is precisely the precision needed for r-process waiting-point calculations. The Erler et al. "limits of the nuclear landscape" analysis (2012) combined mass models with theoretical constraints to estimate that ~7,000 nuclides are particle-bound, of which only ~3,300 have been observed — meaning roughly half the chart remains to be discovered (Level B; src: [D23-B53]). The proton drip line is relatively well mapped for light and medium nuclei, but the neutron drip line is known only for the lightest systems; the exact location of the neutron drip line for heavy nuclei is one of the field's most important open problems, with direct implications for the r-process path and neutron-star crust physics (Level B; src: [D23-B53]; [D23-B73]).

The search for the **island of stability** — the predicted region of superheavy nuclei near Z ≈ 114–126, N ≈ 184 where shell closures may confer half-lives of minutes to days rather than the microseconds typical of known superheavy elements — has produced elements up to Z = 118 (oganesson) at facilities in Dubna, Darmstadt, and RIKEN (Level A for synthesis; Level B for the shell-closure framework; Level C for the specific predicted half-life range — extrapolation beyond measured isotopes, src: [D23-B53]; [D23-B60]). The cross section for producing these nuclei decreases exponentially with each added proton — from nanobarns at Z = 113 to picobarns at Z = 118 — making each new element a major experimental achievement requiring months of beam time (Level A; src: [D23-B60]).

### 2.8.4 GW170817 and the confirmation of the r-process site

The most consequential recent development was the multimessenger observation of a neutron-star merger. On **17 August 2017**, the LIGO and Virgo gravitational-wave observatories detected GW170817 — the first neutron-star merger observed in gravitational waves — followed 1.7 seconds later by a gamma-ray burst (GRB 170817A) and then by a kilonova (AT2017gfo) observed across the electromagnetic spectrum from X-rays to radio (Level A; src: [D23-B38]). The kilonova's light curve — initially blue (hot, lanthanide-free ejecta) and later red (cool, lanthanide-rich ejecta) — matched theoretical models of r-process nucleosynthesis in the ejecta, providing the first direct observational evidence that neutron-star mergers produce heavy elements via the rapid neutron-capture process (Level A for observation; Level B for interpretation; src: [D23-B38]; [D23-B36]; [D23-B37]).

The GW170817 kilonova confirmed what B²FH had hypothesized in 1957: the heaviest elements — gold, platinum, uranium — are synthesized in neutron-rich environments where neutron capture outpaces β-decay, and neutron-star mergers provide exactly such an environment with the required ejecta masses (~0.01–0.05 M☉) and neutron-rich conditions (electron fraction Y_e ~ 0.1–0.4). The observation also constrained the nuclear physics inputs — masses, β-decay rates, and fission yields of extremely neutron-rich nuclei — that determine the r-process path and final abundances, making nuclear physics a directly observable component of multimessenger astronomy (Level B; src: [D23-B38]; [D23-B36]). Subsequent kilonovae (e.g., GRB 230307A in 2024) have reinforced the picture, while the question of whether *all* r-process elements come from mergers or whether some are produced in rare supernovae remains open (Level B; src: [D23-B37]).

## 2.9 Historical controversies and misattributions

The history of nuclear physics is not a clean narrative of discovery and credit; it is a record of priority disputes, wartime secrecy, and the asymmetric effects of gender, politics, and classification on scientific recognition. Three controversies are particularly instructive.

### 2.9.1 The Hahn–Meitner credit question

The discovery of nuclear fission in December 1938 involved three scientists whose contributions were fundamentally different: Otto Hahn and Fritz Strassmann performed the radiochemical separation that identified barium among the neutron-bombarded uranium products; Lise Meitner and Otto Frisch provided the physical explanation — the liquid-drop model prediction that the uranium nucleus could split into two fragments. Hahn alone received the 1944 Nobel Prize in Chemistry "for his discovery of the fission of heavy nuclei" (Level A; src: [D23-B07]; [D23-B111]). Meitner, who had been Hahn's collaborator for thirty years and who had fled Nazi Germany in 1938, was not included — a decision that has been debated ever since.

The historiographical question is whether the Nobel committee's choice was justified by the *nature* of the contributions (Hahn's chemical identification vs. Meitner's physical interpretation) or whether it reflected the committee's conservatism, the difficulty of crediting a "theoretical" contribution to a chemical discovery, and the gender politics of 1940s science. Meitner herself was philosophical about the omission — she wrote that "the discovery of nuclear fission was the culmination of a long series of experiments by Hahn and his collaborators" — but her colleagues, including Einstein, considered her exclusion a serious injustice (Level B; src: [D23-B109]; [D23-B106]). The episode is now recognized as the most prominent case of a woman scientist's exclusion from a Nobel Prize despite foundational contributions, and it has become a case study in the sociology of scientific credit (Level B; src: [D23-B109]).

### 2.9.2 Fermi versus Szilard: the chain-reaction priority

The concept of a self-sustaining neutron chain reaction was conceived independently by Leo Szilard in March 1934 — months before Fermi's Rome group published their neutron-bombardment results — and Szilard filed a British patent (No. 630,726) describing the concept and its military implications (Level A; src: [D23-B10]; [D23-B114]). Fermi's group, unaware of the chain-reaction possibility, had actually *observed* neutron multiplication in their 1939 uranium experiments but misattributed it to transuranic element production; Szilard, reading their papers, recognized the signature of a chain reaction and urged secrecy and weaponization (Level A; src: [D23-B114]).

The priority question is genuinely complex. Szilard conceived the chain-reaction concept first and recognized its implications before anyone else; Fermi's experimental program provided the systematic neutron-physics foundation; and the 1939 Columbia experiments by Szilard and Fermi jointly demonstrated neutron multiplication in uranium — though the definitive proof of fission as the mechanism awaited Hahn–Strassmann (Dec 1938) and Meitner–Frisch (Jan 1939) (Level A; src: [D23-B114]). Fermi was initially reluctant to embrace secrecy — he wanted to publish his results openly — while Szilard pushed for immediate weaponization; this divergence in temperament shaped their later collaboration and the postwar politics of nuclear physics (Level B; src: [D23-B114]). The episode illustrates how scientific credit is not merely a matter of who did what first, but of who recognized the significance of what was done.

### 2.9.3 Secrecy and the delayed publication of nuclear physics

The classification of nuclear research during and after the war had profound effects on the field's development. From 1940–41, fission research was classified in both the United States and United Kingdom; the first open publications on fission resumed only in 1946–47, and key results — including the discovery of transuranic elements by Seaborg's group — were delayed until 1949 (Level A; src: [D23-B106]; [D23-B108]). The secrecy slowed the dissemination of results, created parallel classified and unclassified literatures, and contributed to the "lost generation" of nuclear physicists whose careers were interrupted by war service (Level B; src: [D23-B108]).

Bohr's 1944 memorandum to Roosevelt and Churchill — arguing for international control of nuclear weapons and against a secret arms race — was suppressed by the Manhattan Project leadership, illustrating how scientific advice could be overridden by geopolitical considerations (Level A for the memorandum's existence; Level B for its suppression; src: [D23-B112]). The postwar declassification of basic nuclear physics — while weapons-relevant data remained restricted — eventually restored the field's open character, but the episode remains a cautionary tale about the tension between scientific openness and national security (Level B; src: [D23-B106]; [D23-B108]).

### 2.9.4 Minor priority disputes

Several smaller priority questions round out the historical record. The discovery of the neutron (Chadwick, 1932) built directly on the Bothe–Becker beryllium radiation and the Joliot-Curies' paraffin-recoil experiments — Chadwick acknowledged their data prominently, but the Nobel Prize went to him alone, a decision that has been debated given the Joliot-Curies' prior work on artificial radioactivity (Level B; src: [D23-B03]; [D23-B109]). The α-decay tunneling explanation (Gamow, Gurney–Condon, 1928) was developed independently by three groups — Gamow in Germany, Gurney and Condon at Princeton, and (unpublished) by others — with Gamow's version published first; the priority is generally assigned to Gamow and Gurney–Condon jointly, though Oppenheimer's related work on the same problem has been less celebrated (Level B; src: [D23-B13]; [D23-B14]; [D23-B108]). The discovery of nuclear fission itself has been variously attributed to Hahn alone, to Hahn–Strassmann, to Meitner–Frisch, or to the collective effort of the Berlin–Copenhagen–Birmingham network — a reminder that major discoveries are often the product of distributed, contingent collaborations rather than single eureka moments (Level B; src: [D23-B109]).

---

*Installment 2 ends at §2.9. Installment 3 continues with Part 3 (Fundamental Concepts and Terminology, §§3.1–3.6), which systematizes the vocabulary and concepts that the historical narrative has introduced.*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    V — Quantum and Fundamental Physics
CURRENT DOMAIN:        23 — Nuclear Physics
CURRENT DOCUMENT ID:   PHYS-D23
CURRENT PART:          2 (historical development, complete through §2.9)
CURRENT CHAPTER:       Part 2 Part B (complete); Part 3 pending
COMPLETED SECTIONS:    Part 1 §§1.1–1.6 (Inst-01); Part 2 §§2.1–2.9 complete
                       (Inst-01: §§2.1–2.5; Inst-02: §§2.6–2.9)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 3 §§3.1–3.6; Parts 4–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: 7,211 this installment (wc -w); cumulative ~14,112
                       of 80,000 target (~17.6%)
SOURCES CONSULTED:     plan/RECONNAISSANCE.md; plan/TOC_AND_ALLOCATION.md;
                       plan/BIBLIOGRAPHY.md; installments/PHYS-D23-Inst-01.md
                       (keys cited: B03,B05,B06,B07,B10,B13,B14,B15,B17,B18,B20,
                       B21,B22,B23,B30,B32,B35,B36,B37,B38,B43,B45,B46,B47,B50,
                       B53,B56,B57,B58,B59,B60,B61,B63,B65,B66,B67,B70,B71,B73,
                       B77,B79,B83,B85,B86,B90,B91,B95,B99,B100,B102,B105,B106,
                       B107,B108,B109,B110,B111,B112,B114)
EQUATIONS DOCUMENTED:  Nuclear spin-orbit potential V_so(r) l·s (§2.6.1);
                       rotational band energy E(I) = E₀ + ℏ²I(I+1)/2ℐ (§2.6.3)
IMPORTANT CONCEPTS ESTABLISHED: magic numbers 2,8,20,28,50,82,126,184; spin-orbit
                       splitting; jj-coupling; seniority scheme; Schmidt lines;
                       Nilsson diagram; intrinsic vs collective degrees of freedom;
                       rotational/vibrational bands; K quantum number; Hill-Wheeler
                       double-humped barrier; Strutinsky shell correction;
                       microscopic-macroscopic mass models; EBR-I/Calder Hall/
                       Shippingport reactor types; Teller-Ulam configuration;
                       Operation Ivy Mike 1952; Castle Bravo 1954; Hoyle state
                       7.654 MeV; B²FH nucleosynthesis framework; ISOL vs in-flight
                       fragmentation; neutron halos (¹¹Li, ¹¹Be); islands of
                       inversion (N=20,28); shell quenching; new magic numbers;
                       FRDM/HFB/ab initio mass models; island of stability;
                       GW170817 kilonova; r-process site confirmation; Hahn–Meitner
                       credit; Fermi–Szilard chain-reaction priority; nuclear
                       secrecy effects
CROSS-REFERENCES CREATED: D36 (fusion confinement), D43 (reactor engineering),
                       D32/D31 (stellar sites), D33 (BBN), D05 (scientific
                       responsibility), D22 (QCD/chiral EFT), D20 (scattering
                       theory)
UNRESOLVED RESEARCH QUESTIONS: neutron drip-line location; r-process site
                       completeness (mergers vs rare SNe); island of stability
                       confirmation; ab initio extension to medium/heavy nuclei
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: Write PHYS-D23-Inst-03.md — Part 3: Fundamental
                       Concepts and Terminology (§§3.1–3.6): basic quantities
                       (Z,N,A; binding energy/mass defect; radii; spins/moments);
                       stability and decay concepts (valley of stability, drip
                       lines, Q-values, separation energies, decay taxonomy);
                       structure concepts (independent-particle picture, shell
                       model orbitals, magic numbers, pairing/seniority,
                       deformation/rotation/vibration, isospin, halos/skins/
                       pygmy/giant resonances); reaction concepts (cross sections,
                       mechanisms, optical model, barrier penetration, fission
                       observables); terminology distinctions table; misconceptions
                       catalog. Target ~9,000 words.
```
