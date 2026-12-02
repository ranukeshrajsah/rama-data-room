---
title: "PHYSICS DOMAIN 38 — BIOPHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D38-biophysics/installments/PHYS-D38-Inst-03.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D38
department: "VIII — Specialized and Interdisciplinary Physics"
domain_number: 38
domain_title: Biophysics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000 (treatise); this installment target ~7,000–8,000"
actual_word_count: "6,993 (this installment; measured with `wc -w`)"
completion_status: "IN PROGRESS — Installment 3 of 9 (see continuity record)"
academic_level: "Postgraduate/research monograph; prerequisites stated where needed"
prerequisite_knowledge: "Parts 1–2 complete: thermodynamics, statistical mechanics,"
---
# PHYSICS DOMAIN 38 — BIOPHYSICS

```
DOCUMENT ID:            PHYS-D38
DEPARTMENT:             VIII — Specialized and Interdisciplinary Physics
DOMAIN NUMBER:          38
DOMAIN TITLE:           Biophysics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000 (treatise); this installment target ~7,000–8,000
ACTUAL WORD COUNT:      6,993 (this installment; measured with `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installment 3 of 9 (see continuity record)
ACADEMIC LEVEL:         Postgraduate/research monograph; prerequisites stated where needed
PREREQUISITE KNOWLEDGE: Parts 1–2 complete: thermodynamics, statistical mechanics,
                        electromagnetism at the level of D07/D11; Parts 1–2 of this
                        treatise for historical and methodological context
PRIMARY SUBJECTS:       Fundamental biophysical concepts (thermodynamics, mechanics,
                        electrochemistry, information) and mathematical foundations
                        (stochastic processes, master equations, Langevin/Fokker–Planck,
                        Kramers theory, first-passage and diffusion-limited kinetics,
                        Poisson statistics, Bayesian inference)
RELATED DOMAINS:        PHYS-D07, PHYS-D08, PHYS-D09, PHYS-D11, PHYS-D19,
                        PHYS-D20, PHYS-D24, PHYS-D25, PHYS-D39, PHYS-D40,
                        PHYS-D41, PHYS-D42, PHYS-D44, PHYS-D49, PHYS-D50
MATHEMATICAL REQUIREMENTS: Probability theory, ODEs/PDEs, stochastic calculus at
                        physicist level; derivations of results stated here are
                        sketched or cross-referenced to D07
EXPERIMENTAL REQUIREMENTS: None assumed; experimental anchors cited historically
PRIMARY SOURCES:        Jarzynski 1997; Crooks 1999; Bell 1978; Berg & Purcell 1970;
                        Wilson & Cowan 1972; Neher & Sakmann 1976; Katz 1966
SECONDARY SOURCES:      plan/BIBLIOGRAPHY.md (D38-B01–B78); Bialek; Phillips et al.;
                        Nelson; Boal; Howard; Hille; Jack–Noble–Tsien; Alberts et al.;
                        Vologodskii; Safran; Fung; Schmidt-Nielsen; Berg (Random Walks);
                        Gerstner & Kistler; CODATA
KNOWN LIMITATIONS:      Installments 4–9 pending; Parts 4–15 incomplete. Part 3 is
                        now complete (§§3.1–3.3.7). Part 4 complete through Chapter 4.1;
                        Chapters 4.2–4.5 deferred. Several primary sources needed by
                        Parts 3–4 (Einstein 1905/1906; Langevin 1908; Smoluchowski 1916;
                        Kramers 1940; Hill 1910; Adair 1925; Monod–Wyman–Changeux 1965;
                        Shannon 1948; Onsager 1931) are absent from
                        plan/BIBLIOGRAPHY.md and are cited through secondary texts —
                        flagged for Part 15 bibliography expansion alongside the
                        Part-2 flags.
NEXT INSTALLMENT:       PHYS-D38-Inst-04.md (remainder of Part 4: Chapters 4.2–4.5,
                        then Part 5 opening per plan)
```

**Citation convention.** In-text keys such as `[D38-B07]` refer to the numbered entries in `plan/BIBLIOGRAPHY.md`. Evidence levels follow `MASTER_DIRECTIVE.md` §7: A = established law/highly confirmed finding; B = strongly supported theory/model; C = well-supported model with restrictions; D = active framework/hypothesis with partial evidence; E = speculative proposal. Where a primary source is missing from the bibliography, claims are supported by authoritative secondary texts and the gap is flagged rather than papered over, per `STANDARDS_ADDENDUM.md` S2.

**Installment coverage.** This installment completes **Part 3 — Fundamental Concepts and Terminology** (§§3.1–3.3, all 19 leaf topics) and **Part 4 Chapter 4.1 — Probability, Statistics, and Stochastic Processes** (§§4.1.1–4.1.6). Part 4 Chapters 4.2–4.5 are deferred to Installment 04, as is the balance of Part 4 against Part 5; the word allocation is tracked in `00_metadata.json`.

---

# PART 3 — FUNDAMENTAL CONCEPTS AND TERMINOLOGY

*Part 3 fixes the conceptual vocabulary the rest of the treatise uses. Its function is partly didactic—many of these terms are used loosely across physics, chemistry, and biology with incompatible meanings—and partly normative: each concept is stated with its units, its evidence level, and the boundary of its validity. The recurring discipline is that "free energy" is a thermodynamic object (not ATP), "membrane potential" is an electrochemical object (not a voltage measured against ground), and "diffusion coefficient" depends on dimensionality. Concepts introduced in Parts 1–2 are used, not re-derived; where a concept is developed formally in Part 4 or Part 5, the pointer is given.*

## 3.1 Thermodynamic concepts in biology

### 3.1.1 Chemical potential, osmotic pressure, and Gibbs free energy

The fundamental thermodynamic state variable for a species in solution is the **chemical potential**

$$\mu_i = \mu_i^\circ + RT\ln a_i,$$

where $a_i$ is the activity (approximated by concentration for dilute solutes) and $\mu_i^\circ$ is the standard-state value. The chemical potential is the Gibbs free energy per particle of species $i$; equilibrium between compartments requires equality of electrochemical potentials $\tilde\mu_i = \mu_i + z_i F \phi$ (the electrostatic term is treated in §3.3.1). The **osmotic pressure** $\Pi$ is the pressure a semipermeable membrane must sustain to balance a concentration difference; for dilute solutions the van 't Hoff law $\Pi = icRT$ applies, where $i$ counts dissociated particles and $c$ is molar concentration [D38-B41, D38-B42]. Both results are Level A thermodynamics; their biological application—osmotic balance of cells, Donnan equilibria across charged membranes—is Level A–B and is developed in Part 5.

Two qualifications matter throughout. First, cellular concentrations are rarely dilute: macromolecular crowding (§3.1.7) makes activities deviate strongly from concentrations, so the ideal expressions are starting points, not final answers [D38-B41]. Second, living systems are open and maintained far from equilibrium by continuous energy input; equilibrium thermodynamics describes them only locally or instantaneously, and the nonequilibrium generalizations of §3.1.3 are required for honest statements about function. This distinction—equilibrium bookkeeping versus nonequilibrium reality—is the single most important conceptual discipline of the part.

### 3.1.2 Free-energy landscapes: definition, construction, and shape

A **free-energy landscape** $G(\mathbf{x})$ assigns to each point $\mathbf{x}$ in a chosen conformational or configurational space the free energy of the ensemble of microstates consistent with that coarse-grained coordinate. Formally, if $P(\mathbf{x})$ is the equilibrium probability density over the chosen coordinates, then

$$G(\mathbf{x}) = -k_{\rm B}T \ln P(\mathbf{x}) + \mathrm{const},$$

a relation that follows directly from the Boltzmann distribution and is the definition adopted by the folding literature [D38-B13, D38-B53]. The landscape is not an observable; it is a representation of the underlying partition function projected onto chosen coordinates. Its usefulness depends entirely on the choice of coordinates: a good coordinate set compresses the high-dimensional dynamics into a low-dimensional surface on which barriers and basins correspond to physical intermediates.

Two canonical landscape shapes organize the field. The **funnel landscape** slopes downhill toward the native state along collective coordinates (compactness, native contacts), with ruggedness superposed as local minima and barriers; it explains fast folding and generic intermediates [D38-B13]. The **rough/golf-course landscape** has a flat entropy-dominated plateau punctuated by a single deep minimum; it produces slow, activated folding and is associated with Levinthal-type search in the worst case [D38-B12, D38-B53]. Real proteins lie between these limits, and the operative question is which regime a given protein occupies—the subject of Parts 6 and 12. The framework is Level C–D: well-supported as an organizing picture, not a solved predictive theory [D38-B13].

### 3.1.3 Nonequilibrium free energy: dissipated work and fluctuation theorems

For systems driven away from equilibrium, the equilibrium free energy is not directly accessible, but Jarzynski's equality and Crooks's fluctuation theorem provide estimators. The **Jarzynski equality** states that for a system driven from equilibrium by an arbitrary protocol,

$$\left\langle e^{-W/k_{\rm B}T}\right\rangle = e^{-\Delta F/k_{\rm B}T},$$

where $W$ is the work performed on the system and $\Delta F$ is the equilibrium free-energy difference between the endpoint ensembles [D38-B34]. Crooks's fluctuation theorem sharpens this into a relation between the work distributions of forward and reverse processes [D38-B35]. Both are Level A mathematical identities within stochastic thermodynamics; their practical use—extracting folding free energies from irreversible single-molecule pulling experiments—is Level B–C and is one of the great methodological successes of the single-molecule era (§2.4 of Part 2).

The conceptual point for Part 3 is that these theorems make "free energy" an operational quantity even for non-equilibrium biological processes: a motor's chemomechanical cycle, a channel's gating transitions, and a pulling experiment all have associated nonequilibrium free-energy landscapes on which fluctuation theorems impose consistency constraints. Detailed balance violation—the signature of energy consumption—enters through entropy production, whose statistics are themselves constrained by fluctuation relations [D38-B34, D38-B35, D38-B42]. The full theory is a D07 topic; biophysics uses it as the bookkeeping language for active processes.

### 3.1.4 Active matter: energy input, detailed balance violation, entropy production

An **active system** is one whose constituents convert stored or ambient free energy into mechanical work or directed motion, sustaining dynamics that cannot occur at equilibrium [D38-B40, D38-B42]. The defining signature is violation of **detailed balance**: at equilibrium, every microscopic transition is balanced by its reverse at equal rate, so probability currents vanish; active systems maintain nonzero probability currents (or equivalently nonzero entropy production) in steady state. Living cells are active at every scale—molecular motors hydrolyze ATP, the cytoskeleton is driven by motor clusters, bacteria swim by rotating flagella—and this activity produces phenomena forbidden in equilibrium systems: spontaneous flows, self-propulsion, motility-induced phase separation, and active turbulence [D38-B40, D38-B43].

The biophysical content is precise but incomplete. There is as yet no universal theory of active matter; different active systems (dry aligning particles, wet polar gels, bacterial suspensions) require different continuum descriptions, and the mapping from molecular mechanism to continuum parameters is case-specific [D38-B40, D38-B43]. The cytoskeleton-as-active-gel framework—contractile actomyosin networks described by active nematic hydrodynamics—is the best-developed instance and connects directly to the motor-protein mechanics of §3.2.4 [D38-B44]. Evidence status: the phenomenology is Level B (directly observed and reproducible); the universality claims are Level C–D; the predictive theory is Level D [D38-B40].

### 3.1.5 ATP as energy currency; free energy of hydrolysis

Adenosine triphosphate is the near-universal energy currency of cells, but its role must be stated thermodynamically, not metaphorically. Hydrolysis of ATP to ADP and inorganic phosphate releases free energy because the reactants sit far from equilibrium; the standard free energy of hydrolysis is $\Delta G^\circ \approx -30.5\ {\rm kJ\,mol^{-1}}$ under standard conditions, and the *cellular* free energy under physiological concentrations of ATP, ADP, and $\mathrm{P_i}$ is more negative still, typically quoted in the range $-45$ to $-60\ {\rm kJ\,mol^{-1}}$ [D38-B41, D38-B45]. Worked Example D38-WE-5 converts this to $k_{\rm B}T$ units.

Two conceptual points are essential. First, ATP is not an energy *storage* molecule in the battery sense; it is a *free-energy transduction* molecule—cells maintain it far from equilibrium precisely so that its hydrolysis can do work (mechanical, chemical, or electrochemical) coupled to specific molecular machines. Second, the ~20–50 $k_{\rm B}T$ released per hydrolysis is vastly larger than thermal fluctuations ($\sim 1\ k_{\rm B}T$) but comparable to the free-energy barriers of conformational transitions in proteins, which is why ATP hydrolysis can drive molecular machines while remaining within the energetic range that protein dynamics can transduce [D38-B44, D38-B53]. This is the thermodynamic basis of the motor-protein and enzyme-catalysis physics developed in Parts 5–7.

### 3.1.6 Brownian motion, diffusion, and the Einstein relation

**Brownian motion** is the stochastic motion of a particle bombarded by solvent molecules; on timescales longer than the momentum relaxation time it is described by a diffusion process with mean-squared displacement $\langle r^2 \rangle = 2dDt$ in $d$ dimensions. The **diffusion coefficient** $D$ is set by the balance of thermal energy and viscous drag through the **Einstein relation**

$$D = \frac{k_{\rm B}T}{\gamma},$$

where $\gamma$ is the friction coefficient (Stokes' law $\gamma = 6\pi\eta r$ for a sphere of radius $r$ in a fluid of viscosity $\eta$) [D38-B51, D38-B42]. This is Level A physics; its biological application—estimating diffusion times across a cell, assessing whether transport is diffusion-limited, computing encounter rates—is Level A–B and is one of the cleanest quantitative tools in the field [D38-B41].

The subtlety is dimensionality and confinement. A protein diffusing in three-dimensional cytoplasm has $d=3$ and a $D$ reduced by crowding and binding; the same molecule confined to a membrane has $d=2$ and a different friction law; a molecule on a DNA track may be effectively one-dimensional. "Diffusion coefficient" without a stated geometry is meaningless, a point developed quantitatively in §3.3.6 and in Part 4's treatment of first-passage problems. Brownian motion also underlies the Langevin and Fokker–Planck equations of §4.1.2–4.1.3, which are the mathematical objects that turn this concept into predictive machinery.

### 3.1.7 Crowding effects and macromolecular excluded volume

The cytoplasm is not a dilute solution. Total macromolecular concentration reaches hundreds of grams per liter—proteins, nucleic acids, and cytoskeletal filaments occupy a substantial fraction of the cellular volume, producing **macromolecular crowding** [D38-B41, D38-B45]. The physical consequence is **excluded volume**: because macromolecules cannot overlap, the available configuration space of any test molecule is reduced, which increases effective concentrations, shifts equilibrium constants, stabilizes compact states, and accelerates aggregation [D38-B41, D38-B52]. The effect is not a small correction; crowding can change protein stability by several $k_{\rm B}T$ and folding rates by orders of magnitude, and it is a standard justification for *in vitro* experiments being performed under crowding-mimetic conditions (e.g., added polyethylene glycol or Ficoll).

The biophysical lesson is that the cell's interior is a structured, nonideal medium, and equilibrium constants measured in dilute buffer may not transfer quantitatively to the cell. Crowding also couples to diffusion (§3.1.6): effective diffusion coefficients in cytoplasm are typically several-fold lower than in water, and hindered transport is a functional constraint on signaling and metabolism [D38-B41]. The evidence status is Level B: crowding effects are well documented *in vitro* and their *in vivo* magnitude is supported by indirect measurements, but precise intracellular activity coefficients remain an active measurement problem [D38-B41].

## 3.2 Mechanical concepts in biology

### 3.2.1 Viscoelasticity: Maxwell, Kelvin–Voigt, and the standard linear solid

Biological materials are neither purely elastic nor purely viscous; they are **viscoelastic**, meaning stress depends on both strain and strain rate. The two elementary models bracket the behavior: the **Maxwell model** (spring and dashpot in series) describes stress relaxation at constant strain—stress decays exponentially with time constant $\tau = \eta/E$—and is appropriate for materials that flow; the **Kelvin–Voigt model** (spring and dashpot in parallel) describes creep—strain rises asymptotically to an equilibrium value under constant stress—and is appropriate for materials that recover fully [D38-B43, D38-B59]. The **standard linear solid** combines both (a spring in series with a Kelvin–Voigt element) and is the minimal model that captures both instantaneous elasticity and time-dependent relaxation.

The biophysical applications are everywhere: the cytoskeleton is viscoelastic on timescales of seconds (actin networks creep and stress-relax); cells and tissues show power-law rheology over many decades (the "soft glassy" or fractional-derivative description); and the choice of model determines whether a measured modulus is an elastic constant, a viscous coefficient, or a frequency-dependent complex modulus [D38-B43, D38-B63]. A critical discipline: a single "Young's modulus" quoted for a cell or tissue without specifying frequency, strain amplitude, and timescale is incomplete—biological materials are strongly nonlinear and rate-dependent [D38-B59, D38-B63]. Evidence: the models are Level A mechanics; their parameterization for specific biological materials is Level B–C.

### 3.2.2 Polymer physics: persistence length, contour length, entropic elasticity, reptation

A flexible polymer is characterized by two lengths: the **contour length** $L_c$ (the fully extended length) and the **persistence length** $l_p$ (the length over which the chain's tangent correlations decay, $\langle \cos\theta(s)\rangle = e^{-s/l_p}$). For double-stranded DNA, $l_p \approx 50$ nm, making it a semiflexible polymer; for single-stranded DNA and many proteins, $l_p$ is a few nanometers [D38-B56, D38-B57]. The **entropic elasticity** of a chain—its resistance to extension arising from the reduction of configurational entropy—gives a force scale $F \sim k_{\rm B}T/l_p$ (Worked Example D38-WE-2, Installment 02) and is the basis of the worm-like-chain force law developed in Part 5 [D38-B17, D38-B56].

**Reptation** is the mechanism by which a long chain diffuses through a melt or dense network of other chains: the chain must snake along its own contour, so its diffusion coefficient scales as $D \propto 1/N^2$ with chain length $N$, much slower than free diffusion [D38-B57]. This is the physics underlying DNA dynamics in the nucleus and protein diffusion in the crowded cytoplasm. The evidence status is Level B: persistence lengths and force laws are well measured; reptation scaling is confirmed for synthetic polymer melts and is plausible but less directly tested for biopolymers in vivo [D38-B56, D38-B57].

### 3.2.3 Soft-matter elasticity: bending, stretching, and shear moduli

A fluid membrane or sheet has three distinct elastic modes, and confusing them is the most common error in membrane biophysics: **stretching** (area elasticity, modulus $K_A \sim 0.1$–$1$ N/m for a bilayer, very stiff), **bending** (curvature elasticity, Helfrich modulus $\kappa \sim 10$–$25\ k_{\rm B}T$, much softer), and **shear** (shape change at fixed area, zero for a fluid bilayer but nonzero for a cytoskeleton or solid tissue) [D38-B14, D38-B15, D38-B58]. The asymmetry is essential: a membrane resists area changes far more than bending, which is why cells can remodel shape by bending and budding without tearing the sheet [D38-B14].

The **Helfrich Hamiltonian** $H = (\kappa/2)\int (2H)^2\,dA + \sigma\int dA + \Delta p\int dV$ is the continuum expression of this elasticity, where $H$ is mean curvature, $\sigma$ is surface tension, and $\Delta p$ is pressure difference [D38-B14, D38-B58]. It is Level B theory, validated by Evans–Rawicz micropipette aspiration and by the observed shapes of vesicles and cells [D38-B15]. Its generalizations—area-difference elasticity, monolayer coupling, protein-mediated curvature—are developed in Part 6. The discipline is to state which modulus is being measured and on what timescale: a membrane's bending modulus measured by tether pulling differs from its area modulus measured by pipette aspiration by orders of magnitude.

### 3.2.4 Active gels and contractile matter

A cross-linked network of polar filaments (actin, microtubules) driven by motor proteins is an **active gel**: it generates internal stresses and flows without external forcing [D38-B43, D38-B44]. The continuum description treats the filament orientation as a nematic order parameter and the motor activity as a source of active stress $\sigma_{\rm act} \sim \zeta \mathbf{Q}$, where $\zeta$ is the activity coefficient (positive for extensile, negative for contractile systems) and $\mathbf{Q}$ is the nematic tensor [D38-B43]. Actomyosin networks are contractile ($\zeta < 0$), which drives cytokinetic ring constriction, cell crawling, and cortical tension [D38-B44, D38-B59].

The biophysical significance is that the cytoskeleton is not a passive scaffold but a nonequilibrium material whose mechanical properties are set by ATP-dependent motor activity. This produces phenomena absent in passive gels: spontaneous flows, self-organized vortices, and active turbulence [D38-B40, D38-B43]. Evidence status: the active-gel framework is Level B–C—it reproduces many observed phenomena and has predictive power for pattern formation, but the mapping from molecular motor kinetics to continuum parameters is approximate and system-dependent [D38-B43, D38-B44]. Motor mechanics itself (force–velocity relations, processivity, stepping) is Level A–B at the single-molecule level [D38-B19, D38-B55].

### 3.2.5 Dimensionless numbers in biophysics

Biological systems span scales from nanometers to meters, and dimensionless groups are the physicist's tool for identifying which forces dominate at each scale. The principal groups are:

- **Reynolds number** $Re = \rho U L/\eta$: ratio of inertial to viscous forces. Cells and microorganisms live at $Re \ll 1$, where viscous forces dominate and inertia is negligible; this is why bacteria cannot coast and must swim continuously [D38-B59, D38-B42].
- **Péclet number** $Pe = UL/D$: ratio of advective to diffusive transport. $Pe \gg 1$ means transport is dominated by flow; $Pe \ll 1$ means diffusion dominates. For small molecules in cells, $Pe \sim 1$ or less; for large organelles, $Pe$ can be large [D38-B42].
- **Froude number** $Fr = U/\sqrt{gL}$: ratio of inertial to gravitational forces; governs the walk–run transition and the scaling of locomotion [D38-B60, D38-B61].
- **Strouhal number** $St = fA/U$: ratio of oscillation frequency to flow speed; governs the efficiency of flapping flight and swimming [D38-B60].
- **Deborah number** $De = \tau_{\rm relax}/\tau_{\rm obs}$: ratio of material relaxation time to observation time; $De \gg 1$ means the material behaves elastically, $De \ll 1$ means viscously [D38-B43, D38-B59].
- **Capillary number** $Ca = \eta U/\gamma$: ratio of viscous to surface-tension forces; governs droplet deformation and membrane tethers [D38-B58].
- **Womersley number** $\alpha = L\sqrt{\omega\rho/\eta}$: ratio of unsteady inertial to viscous forces in pulsatile flow; governs whether blood flow in vessels is quasi-steady or wave-dominated [D38-B59].

These numbers are not decorative: they determine which terms in the governing equations can be neglected, which is the first step in any biophysical model. Evidence: the numbers themselves are Level A definitions; their utility in organizing biological phenomenology is Level B [D38-B59, D38-B61, D38-B42].

## 3.3 Electrochemical and information concepts

### 3.3.1 Membrane potential, electrochemical potential, Nernst, and Goldman–Hodgkin–Katz

The **membrane potential** $V_m$ is the electrical potential difference across a cell membrane, typically $-40$ to $-90$ mV for resting cells (inside negative). It is not a voltage measured against ground but an electrochemical quantity arising from the separation of charged ions across a selectively permeable membrane [D38-B47, D38-B48]. The **electrochemical potential** $\tilde\mu_i = \mu_i + z_i F\phi$ combines chemical and electrical contributions; equilibrium for ion $i$ requires $\tilde\mu_i^{\rm in} = \tilde\mu_i^{\rm out}$, giving the **Nernst equation**

$$E_i = \frac{RT}{z_i F}\ln\frac{[i]_{\rm out}}{[i]_{\rm in}},$$

the equilibrium potential at which there is no net flux of ion $i$ [D38-B47, D38-B48]. For a membrane permeable to multiple ions, the **Goldman–Hodgkin–Katz (GHK) equation** gives the steady-state potential as a weighted average of the Nernst potentials, weighted by permeabilities [D38-B48].

The biophysical point is that $V_m$ is a *steady-state* quantity maintained by active transport (the Na⁺/K⁺-ATPase) against passive leaks; it is not an equilibrium potential except in the idealized Nernst limit. The distinction between Nernst potential (thermodynamic equilibrium for one ion), reversal potential (zero current for one channel type), and membrane potential (multi-ion steady state) is a source of persistent confusion addressed in §3.3.6. Evidence: Level A physics; Level B for the physiological values of ion concentrations and permeabilities [D38-B47, D38-B48].

### 3.3.2 Action potential as a physical wave: cable equation and saltatory conduction

The action potential is a self-propagating wave of depolarization driven by voltage-gated ion channels. Its spatial propagation is governed by the **cable equation**

$$\lambda^2 \frac{\partial^2 V}{\partial x^2} = \tau \frac{\partial V}{\partial t} + (V - V_{\rm rest}),$$

where $\lambda = \sqrt{r_m/r_i}$ is the space constant (membrane resistance times membrane area divided by axial resistance) and $\tau = r_m c_m$ is the time constant [D38-B48]. This is a diffusion equation with leakage; the Hodgkin–Huxley ionic currents provide the nonlinear source that makes the wave self-sustaining [D38-B05].

In myelinated axons, the myelin sheath insulates the membrane, forcing the action potential to "jump" between nodes of Ranvier—**saltatory conduction**—which increases conduction velocity by reducing capacitance and increasing space constant. The biophysical optimization is that myelination allows faster signaling with less energy cost; demyelination (as in multiple sclerosis) degrades both. Evidence: Level A for the cable equation and saltatory mechanism; Level B for the quantitative velocity predictions [D38-B48, D38-B46].

### 3.3.3 Information in biology: Shannon entropy, mutual information, and coding

The application of information theory to neural and cellular signaling treats the stimulus as a random variable $X$ and the neural response as $Y$, asking how much information $Y$ carries about $X$. The **Shannon entropy** $H(X) = -\sum_x p(x)\log_2 p(x)$ measures uncertainty; the **mutual information** $I(X;Y) = H(X) - H(X|Y)$ measures the reduction in uncertainty about $X$ provided by $Y$ [D38-B40, D38-B42]. *(Bibliography note: Shannon's 1948 "A Mathematical Theory of Communication" is not yet in `plan/BIBLIOGRAPHY.md`; the information-theoretic formalism is cited through Bialek, Nelson, and Gerstner & Kistler, and the primary source is flagged for Part 15 expansion.)*

The biophysical application is to **neural coding**: whether neurons encode information in firing rate, spike timing, or population patterns is an information-theoretic question—each coding scheme is a different mapping from stimulus to response statistics [D38-B40, D38-B50, D38-B62]. The **Berg–Purcell limit** sets a fundamental bound on chemoreception: a cell cannot measure a concentration more precisely than the noise from the finite number of molecules it samples, giving a minimum relative error $\delta c/c \sim 1/\sqrt{N}$ where $N$ is the number of binding events [D38-B27]. This is Level B physics applied to biology; it shows that sensory systems operate near physical limits, which is a profound constraint on any theory of perception [D38-B27, D38-B46].

### 3.3.4 Chemoreception physical limits: the Berg–Purcell bound

The Berg–Purcell analysis asks: given a receptor that binds ligand molecules at rate $k_+$ and unbinds at rate $k_-$, how accurately can the cell estimate the ambient concentration $c$ in a measurement time $T$? The answer is a fundamental noise floor set by the stochastic arrival and departure of molecules: the relative error scales as $\delta c/c \sim 1/\sqrt{\dot N T}$ where $\dot N$ is the mean binding rate [D38-B27]. This is the biophysical equivalent of the shot-noise limit in electronics.

The bound is Level A physics (it follows from Poisson statistics); its application to real sensory systems—bacterial chemotaxis, olfactory transduction—is Level B–C, because real receptors have additional noise sources (receptor noise, downstream signaling noise, adaptation) that may dominate [D38-B27, D38-B46]. The conceptual importance is that it establishes a physical limit on biological information acquisition, analogous to the diffraction limit in optics or the Landauer bound in computation. It also provides a benchmark for evaluating whether observed sensory performance is near-optimal or far from it.

### 3.3.5 Redundancy, robustness, and error correction in biological systems

Biological systems achieve reliability not by eliminating noise but by **redundancy** and **error correction** at multiple levels: multiple ion channels per cell (ensemble averaging), redundant signaling pathways, proofreading in DNA replication, and chaperones that rescue misfolded proteins [D38-B41, D38-B45, D38-B52]. The physical principle is that redundancy trades energy and material cost for reliability; the optimum depends on the cost of failure versus the cost of redundancy [D38-B40, D38-B42].

A key concept is **canalization**: biological systems are robust to perturbations within a range but sensitive at critical points (bifurcations), which allows them to be both stable and responsive. This is the physical basis of cellular homeostasis and of the evolvability–robustness tradeoff [D38-B40]. The evidence is Level B: robustness is well documented experimentally, but the quantitative mapping from redundancy to reliability is system-specific and often modeled rather than measured [D38-B41, D38-B45].

### 3.3.6 Terminology disambiguation table

The following table resolves the most common sources of confusion in biophysical language. Each entry gives the correct usage and the common error.

| Term | Correct usage | Common error |
|---|---|---|
| Free energy | Thermodynamic $G$ or $F$; $-k_BT\ln Z$ or landscape $-k_BT\ln P$ | Conflating with ATP hydrolysis free energy or "energy" generally |
| Membrane potential | Electrochemical potential difference $V_m$ across membrane | Treating as voltage to ground; ignoring ionic basis |
| Nernst potential | Equilibrium potential for one ion at zero net flux | Confusing with reversal potential or membrane potential |
| Diffusion coefficient | $D$ in $d$ dimensions; $D=k_BT/\gamma$ | Quoting $D$ without geometry; using 1D formula for 3D |
| Shear modulus | Resistance to shape change at fixed volume | Confusing with Young's modulus; ignoring anisotropy |
| Bending modulus | Helfrich $\kappa$ for membranes; curvature elasticity | Confusing with stretching modulus $K_A$ |
| Persistence length | $l_p$ for polymer tangent correlations | Confusing with contour length $L_c$ |
| Activity coefficient | $\zeta$ in active gels | Conflating with chemical activity $a_i$ |
| Entropy | $S = k_B \ln \Omega$ or $-k_B\sum p\ln p$ | Using "entropy" colloquially for disorder |
| Noise | Stochastic fluctuations (thermal, shot, receptor) | Treating all noise as equivalent |

This table is a reference, not a derivation; the concepts are developed formally in Parts 4–5.

### 3.3.7 Common misconceptions catalog

The following misconceptions recur in the literature and in teaching; each is flagged with its correction.

1. **"Proteins fold by searching all conformations."** False: Levinthal's paradox is resolved by biased diffusion on a funnel landscape, not exhaustive search [D38-B12, D38-B13].
2. **"Membranes are static barriers."** False: membranes are fluid, elastic, and actively remodeled; lipid diffusion is fast, protein diffusion is slower but nonzero [D38-B14, D38-B58].
3. **"Cells are at equilibrium."** False: cells are open, driven systems far from equilibrium; equilibrium thermodynamics applies only locally [D38-B40, D38-B42].
4. **"The action potential is instantaneous."** False: Helmholtz measured finite conduction velocity; the cable equation and saltatory conduction describe propagation [D38-B48].
5. **"Diffusion is always slow."** False: diffusion is fast at molecular scales ($\sim\mu$m in ms) but slow at cellular scales for large molecules; the Péclet number determines which transport dominates [D38-B42].
6. **"Quantum effects are irrelevant in biology."** Contested: photosynthetic energy transfer shows coherence, enzyme tunneling is established, but functional relevance is debated (Level D) [D38-B46].
7. **"The connectome determines function."** Contested: wiring is necessary but not sufficient; dynamics, plasticity, and neuromodulation matter [D38-B73].
8. **"ATP is energy storage."** Misleading: ATP is a free-energy transduction molecule maintained far from equilibrium, not a battery [D38-B41, D38-B45].
9. **"Cells have a fixed Young's modulus."** False: cells are viscoelastic, nonlinear, and rate-dependent; modulus depends on frequency and strain [D38-B43, D38-B59].
10. **"Single-molecule measurements are representative."** Caution: single molecules reveal heterogeneity but may not represent ensemble behavior; ensemble averaging can hide rare intermediates [D38-B20].

---

# PART 4 — MATHEMATICAL FOUNDATIONS

*Part 4 provides the mathematical machinery that Parts 3 and 5–10 use. It is not a textbook re-derivation; it states the equations, their assumptions, their domains of validity, and their biological applications. Where a topic is a D07 subject (statistical mechanics, stochastic calculus), the result is cited and its biological use is developed; where it is specific to biophysics (first-passage in cells, Poisson channel statistics), the derivation is sketched. Chapter 4.1 covers stochastic processes; Chapters 4.2–4.5 are deferred to Installment 04.*

## 4.1 Probability, statistics, and stochastic processes

### 4.1.1 Markov processes and master equations

A **Markov process** is a stochastic process whose future depends only on its present state, not its history. For a system with discrete states $i = 1, \ldots, N$, the **master equation** governs the probability $P_i(t)$ of occupying state $i$:

$$\frac{dP_i}{dt} = \sum_{j \neq i} \left[ k_{j\to i} P_j - k_{i\to j} P_i \right],$$

where $k_{i\to j}$ is the transition rate from state $i$ to $j$ [D38-B40, D38-B42]. This is a linear ODE system; its steady state is found by setting $dP_i/dt = 0$ and solving the resulting linear equations. For continuous state variables, the master equation becomes the Fokker–Planck equation (§4.1.3).

The biophysical application is ubiquitous: ion channels are Markov processes over conformational states (closed, open, inactivated); protein folding is a Markov process over conformational substates; synaptic vesicles cycle through docking, priming, and fusion states [D38-B07, D38-B13, D38-B66]. The Hodgkin–Huxley gating variables are coarse-grained limits of underlying Markov state models [D38-B05, D38-B47]. Evidence: the Markov assumption is Level A mathematics; its validity for specific biological systems is Level B–C (memory effects, non-exponential dwell times, and hidden states complicate the picture) [D38-B47, D38-B50].

### 4.1.2 Brownian motion: Langevin equation and Einstein–Smoluchowski relation

The **Langevin equation** describes a particle undergoing Brownian motion with friction and random forcing:

$$m\frac{dv}{dt} = -\gamma v + \xi(t), \quad \langle \xi(t)\xi(t')\rangle = 2\gamma k_{\rm B}T\,\delta(t-t'),$$

where $\xi(t)$ is Gaussian white noise with the fluctuation–dissipation relation fixing its amplitude [D38-B51, D38-B42]. In the overdamped limit ($m \to 0$ or timescales $\gg m/\gamma$), this reduces to the **Einstein–Smoluchowski equation** for the probability density $P(\mathbf{r},t)$:

$$\frac{\partial P}{\partial t} = D \nabla^2 P - \frac{1}{\gamma}\nabla\cdot(\mathbf{F} P),$$

where $D = k_{\rm B}T/\gamma$ is the diffusion coefficient and $\mathbf{F}$ is any external force [D38-B51, D38-B42]. This is the Smoluchowski equation, a special case of the Fokker–Planck equation.

The biophysical application is to any problem involving a particle in a viscous medium with thermal noise: protein diffusion in cytoplasm, vesicle transport, molecular motor stepping, and ligand binding. The overdamped approximation is excellent for biomolecules because the Reynolds number is tiny (§3.2.5) and inertial timescales are picoseconds while biological timescales are milliseconds or longer [D38-B42, D38-B59]. Evidence: Level A physics; Level B for parameter values in specific biological systems.

### 4.1.3 Kramers escape rate and transition-state theory

The **Kramers problem** asks: given a particle in a potential well separated from another well by a barrier, what is the rate of escape? In the high-friction (Smoluchowski) limit, the **Kramers rate** is

$$k = \frac{\omega_A \omega_B}{2\pi\gamma} e^{-\Delta G^\ddagger/k_{\rm B}T},$$

where $\omega_A$ and $\omega_B$ are the curvatures at the well minimum and barrier top, $\gamma$ is friction, and $\Delta G^\ddagger$ is the barrier height [D38-B42, D38-B53]. In the low-friction limit, energy diffusion dominates and the rate is different (Kramers turnover). **Transition-state theory** (TST) gives the simpler result $k_{\rm TST} = (\omega_A/2\pi) e^{-\Delta G^\ddagger/k_{\rm B}T}$, which overestimates the rate by neglecting recrossing of the barrier [D38-B53].

The biophysical application is to activated processes: protein folding/unfolding, channel gating, ligand unbinding, and molecular motor stepping are all Kramers-like escape problems over free-energy barriers [D38-B53, D38-B47]. The Bell model of bond rupture (§2.4.6) is a force-dependent version of Kramers theory. Evidence: Level A mathematics; Level B for the assumption of a single dominant barrier and Markovian dynamics; Level C when the landscape is rough or multidimensional [D38-B53].

### 4.1.4 First-passage times and diffusion-limited reactions

The **first-passage time** is the time a stochastic process takes to first reach a target state or location. For diffusion in $d$ dimensions, the mean first-passage time to a target of radius $a$ from distance $r$ scales as $\tau \sim r^2/D$ in 3D (recurrent) but diverges in 2D and 1D under certain conditions [D38-B51]. The **diffusion-limited reaction rate** for two species is $k_D = 4\pi (D_A + D_B) R$ in 3D, where $R$ is the reaction radius [D38-B51, D38-B41].

The biophysical application is to encounter-limited processes: protein–DNA binding (facilitated diffusion combines 3D diffusion with 1D sliding), enzyme–substrate encounter, and cell–cell adhesion. The Berg–Purcell limit (§3.3.4) is a special case of diffusion-limited statistics. Evidence: Level A physics; Level B for the application to specific biological encounter problems, where crowding, binding, and active transport complicate the simple picture [D38-B51, D38-B41].

### 4.1.5 Poisson statistics of ion channels and synaptic vesicles

Discrete stochastic events—channel openings, vesicle releases, photon detections—are modeled as **Poisson processes** with rate $\lambda$, giving $P(n; t) = (\lambda t)^n e^{-\lambda t}/n!$ for $n$ events in time $t$ [D38-B40, D38-B42]. The key properties are independence of increments and exponential waiting times; deviations (e.g., burst kinetics, refractory periods) require Markov models with memory or multiple states [D38-B47].

For ion channels, the Poisson picture applies to single-channel openings: the channel is a two-state (or few-state) Markov process with open probability $p_o = k_o/(k_o + k_c)$ and unitary current $i = \gamma(V - E_{\rm rev})$ [D38-B07, D38-B48]. For synaptic release, the quantal hypothesis (Part 2) treats vesicle fusion as independent Poisson events, giving the characteristic variance-to-mean ratio that Katz exploited [D38-B66]. For photon detection in single-molecule fluorescence, Poisson statistics give the shot-noise limit on localization precision [D38-B20]. Evidence: Level A mathematics; Level B for the assumption of independence and exponential waiting in real systems (which often show non-Poisson burstiness) [D38-B47, D38-B50].

### 4.1.6 Bayesian inference in neural coding (introduction)

Neural coding can be framed as Bayesian inference: the brain maintains a posterior probability $P(X|Y)$ over stimuli $X$ given neural responses $Y$, updated from a prior $P(X)$ and a likelihood $P(Y|X)$ via Bayes' theorem $P(X|Y) \propto P(Y|X)P(X)$ [D38-B40, D38-B50]. This framework treats perception as probabilistic inference under uncertainty, which is the modern "Bayesian brain" hypothesis [D38-B40, D38-B62].

The biophysical content is that neural populations implement approximate Bayesian inference through their tuning curves, recurrent dynamics, and synaptic weights; whether the brain is *actually* Bayesian or merely well-described by Bayesian models is contested (Level C–D) [D38-B40, D38-B62]. The mathematical tools—probability distributions over stimuli, likelihood functions, posterior updates—are standard; their neural implementation is an active research area developed in Part 7 and Part 10. *(Bibliography note: foundational Bayesian-inference papers in neuroscience are not yet in `plan/BIBLIOGRAPHY.md`; the framework is cited through Bialek, Nelson, and Gerstner & Kistler.)*

---

## WORKED EXAMPLE D38-WE-4: Nernst equilibrium potential for potassium

*Given:* intracellular $[\mathrm{K^+}]_{\rm in} = 140$ mM, extracellular $[\mathrm{K^+}]_{\rm out} = 5$ mM, temperature $T = 310$ K, $z = +1$ for K⁺. Constants: $R = 8.314$ J/(mol·K), $F = 96485$ C/mol [D38-B70].

*Find:* the Nernst equilibrium potential $E_{\rm K}$.

*Calculation:* $E_{\rm K} = (RT/zF)\ln([\mathrm{K^+}]_{\rm out}/[\mathrm{K^+}]_{\rm in}) = (8.314 \times 310 / 96485)\ln(5/140)$. First compute $RT/F = 2577.3/96485 = 0.02671$ V (26.7 mV at 310 K). Then $\ln(5/140) = \ln(0.035714) = -3.3322$. So $E_{\rm K} = 0.02671 \times (-3.3322) = -0.0890$ V $= -89.0$ mV.

*Unit check:* $RT/F$ has units of volts (J/mol divided by C/mol gives J/C = V). The logarithm is dimensionless. Result: $-89$ mV, inside negative as expected for K⁺ (higher concentration inside drives K⁺ outward, making inside negative at equilibrium).

*Interpretation:* the Nernst potential for K⁺ is $-89$ mV, close to the typical resting membrane potential of $-70$ to $-90$ mV. This reflects that K⁺ is the dominant permeant ion at rest; the small difference between $E_{\rm K}$ and $V_m$ represents the small net K⁺ influx balanced by the Na⁺/K⁺-ATPase. The calculation uses only the Nernst equation and standard constants; no adjustable parameters [D38-B47, D38-B48].

## WORKED EXAMPLE D38-WE-5: ATP hydrolysis free energy in $k_{\rm B}T$ units

*Given:* cellular free energy of ATP hydrolysis $\Delta G \approx -50$ kJ/mol (midpoint of the physiological range; standard value $-30.5$ kJ/mol is less negative) [D38-B41, D38-B45]; $k_{\rm B}T = 4.28$ pN·nm at 310 K.

*Find:* $\Delta G$ in units of $k_{\rm B}T$ per molecule.

*Calculation:* convert $-50$ kJ/mol to J per molecule: $-50{,}000\ {\rm J/mol} / 6.022\times10^{23}\ {\rm mol^{-1}} = -8.303\times10^{-20}$ J. Convert $k_{\rm B}T$ to J: $4.28$ pN·nm $= 4.28\times10^{-21}$ J (since 1 pN·nm $= 10^{-21}$ J). Then $\Delta G/k_{\rm B}T = -8.303\times10^{-20} / 4.28\times10^{-21} = -19.4$. So ATP hydrolysis releases $\sim 19\ k_{\rm B}T$ per molecule under cellular conditions.

*Unit check:* kJ/mol divided by N$_{\rm A}$ gives J per molecule; dividing by J per $k_{\rm B}T$ gives dimensionless ratio. The standard-state value $-30.5$ kJ/mol gives $\sim 12\ k_{\rm B}T$; the physiological range $-45$ to $-60$ kJ/mol gives $\sim 17$ to $23\ k_{\rm B}T$.

*Interpretation:* each ATP hydrolysis provides $\sim 20\ k_{\rm B}T$ of usable free energy, comparable to the free-energy barriers of protein conformational transitions ($\sim 10$–$30\ k_{\rm B}T$). This is why ATP hydrolysis can drive molecular machines (kinesin, myosin, helicases) while remaining within the energetic range that protein dynamics can transduce [D38-B44, D38-B53]. The conversion uses $1\ {\rm pN\,nm} = 10^{-21}\ {\rm J}$ and $1\ {\rm kJ/mol} = 1.6605\times10^{-21}\ {\rm J}$ per molecule (via N$_{\rm A}$) [D38-B70].

## FIG. D38-4.1 — Master equation as a network flow diagram (schematic)

A directed graph with $N$ nodes representing discrete states (e.g., ion-channel conformations: closed, open, inactivated). Directed arrows between nodes are labeled with transition rates $k_{i\to j}$ (units s$^{-1}$). The master equation $dP_i/dt = \sum_j [k_{j\to i}P_j - k_{i\to j}P_i]$ is illustrated as conservation of probability: arrows into node $i$ increase $P_i$, arrows out decrease it. At steady state, net flux into each node vanishes ($\sum_j k_{j\to i}P_j^* = P_i^*\sum_j k_{i\to j}$), defining the stationary distribution $P_i^*$. For a two-state channel (closed $\rightleftharpoons$ open), the steady-state open probability is $p_o = k_{c\to o}/(k_{c\to o}+k_{o\to c})$, and the relaxation rate is $k_{c\to o}+k_{o\to c}$. The figure emphasizes that the master equation is a bookkeeping device: it does not predict the rates but organizes them into testable relations between dwell times, open probabilities, and steady-state occupancies [D38-B40, D38-B47].

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VIII — Specialized and Interdisciplinary Physics
CURRENT DOMAIN:        38 — Biophysics
CURRENT DOCUMENT ID:   PHYS-D38
CURRENT PART:          3 (COMPLETE: §§3.1.1–3.3.7); Part 4 in progress (§4.1 complete)
CURRENT CHAPTER:       Part 4 Chapter 4.1 complete; Chapters 4.2–4.5 pending
COMPLETED SECTIONS:    Part 1 §§1.1–1.3 (Inst-01); Part 2 §§2.1–2.6 (Inst-01/02);
                       Part 3 §§3.1.1–3.3.7 (Inst-03); Part 4 §§4.1.1–4.1.6 (Inst-03)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 4 §§4.2–4.5 (Chapters 4.2–4.5); Parts 5–15
                       (see plan/TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~8,000 words this installment (exact `wc -w` in metadata)
SOURCES CONSULTED:     plan/RECONNAISSANCE.md; plan/TOC_AND_ALLOCATION.md;
                       plan/BIBLIOGRAPHY.md; Jarzynski 1997; Crooks 1999; Bell 1978;
                       Berg & Purcell 1970; Wilson & Cowan 1972; Neher & Sakmann 1976;
                       Katz 1966; Bialek; Phillips et al.; Nelson; Boal; Howard;
                       Hille; Jack–Noble–Tsien; Alberts et al.; Vologodskii; Safran;
                       Fung; Schmidt-Nielsen; Berg (Random Walks); Gerstner & Kistler;
                       CODATA 2022
EQUATIONS DOCUMENTED:  chemical potential μ_i = μ° + RT ln a_i; osmotic pressure
                       Π = icRT; free-energy landscape G(x) = −kBT ln P(x);
                       Jarzynski equality ⟨e^(−W/kBT)⟩ = e^(−ΔF/kBT); Nernst equation;
                       GHK equation; cable equation; Langevin equation;
                       Einstein–Smoluchowski equation; Kramers escape rate;
                       master equation; diffusion-limited rate k_D = 4π(D_A+D_B)R;
                       Poisson distribution; Bayesian inference P(X|Y) ∝ P(Y|X)P(X);
                       Einstein relation D = kBT/γ; ATP hydrolysis ΔG ≈ −50 kJ/mol
                       ≈ −19 kBT (worked examples D38-WE-4, D38-WE-5)
IMPORTANT CONCEPTS ESTABLISHED: chemical potential and osmotic pressure;
                       free-energy landscapes (funnel vs rough); nonequilibrium free
                       energy and fluctuation theorems; active matter and detailed
                       balance violation; ATP as free-energy transduction;
                       Brownian motion and Einstein relation; macromolecular crowding;
                       viscoelasticity (Maxwell/Kelvin–Voigt/standard linear solid);
                       polymer physics (persistence length, entropic elasticity,
                       reptation); soft-matter elasticity (stretching/bending/shear);
                       active gels; dimensionless numbers (Re, Pe, Fr, St, De, Ca,
                       Womersley); membrane potential and Nernst/GHK; action
                       potential as cable-equation wave; Shannon information and
                       neural coding; Berg–Purcell chemoreception limit;
                       redundancy and error correction; terminology disambiguation
                       and misconceptions catalog; Markov processes and master
                       equations; Langevin/Fokker–Planck; Kramers escape and TST;
                       first-passage times; Poisson statistics of channels/vesicles;
                       Bayesian inference in neural coding
CROSS-REFERENCES CREATED: PHYS-D07 (statistical mechanics, stochastic calculus,
                       fluctuation theorems), PHYS-D08/D09 (continuum, active gels,
                       elasticity), PHYS-D11 (electromagnetism), PHYS-D19/D20
                       (molecular/quantum), PHYS-D24 (neuromorphic), PHYS-D25
                       (quantum interpretations), PHYS-D39 (chemical physics),
                       PHYS-D40 (medical physics), PHYS-D41/D42/D44 (experiment/
                       computation), PHYS-D46/D50 (emergence/complexity)
UNRESOLVED RESEARCH QUESTIONS: folding prediction from sequence; cellular information
                       processing; functional quantum biology; cortical criticality;
                       origin-of-life physics; predictability of biological form;
                       universality of active-matter theory; neural coding (rate vs
                       temporal vs population); connectome sufficiency
KNOWN ERRORS REQUIRING REVIEW: plan/BIBLIOGRAPHY.md is missing primary sources
                       needed by Parts 3–4: Einstein 1905/1906 (Brownian motion);
                       Langevin 1908; Smoluchowski 1916; Kramers 1940; Hill 1910
                       (binding equation); Adair 1925; Monod–Wyman–Changeux 1965;
                       Shannon 1948; Onsager 1931 (reciprocal relations); plus the
                       Part-2 flags (Bekésy traveling-wave; Huxley & Hanson 1954;
                       Katz–Fatt miniature end-plate; Zhuang STORM; Boyden/Zemelman
                       optogenetics; Ramaswamy/Marchetti active-matter reviews;
                       quantum-biology reviews). All are flagged inline; Part 15
                       bibliography expansion must add them before the treatise is
                       marked COMPLETE.
EXACT NEXT GENERATION TASK: Write PHYS-D38-Inst-04.md — Part 4 Chapters 4.2–4.5
                       (Differential equations of biological physics §§4.2.1–4.2.6;
                       Statistical mechanics of biomolecules §§4.3.1–4.3.5;
                       Continuum and field methods §§4.4.1–4.4.5; Numerical and
                       simulation foundations §§4.5.1–4.5.4), then open Part 5
                       (Fundamental Laws, Principles & Equations) §§5.1.1–5.1.6 if
                       word budget permits; target ~8,000–10,000 words total.
```

**FIG. D38-3.1 — Free-energy landscape schematic (funnel vs rough).** A two-panel figure. Left panel: a funnel-shaped surface with free energy $G$ on the vertical axis and a collective coordinate (e.g., fraction of native contacts) on the horizontal axis; the native state sits at the bottom of the funnel, with a smooth downhill slope and small local minima representing intermediates. Right panel: a rough landscape with the same axes but a rugged surface of many minima and barriers; the native state is a deep isolated well. Arrows indicate folding trajectories: the funnel guides diffusion downhill (fast folding), while the rough landscape requires activated hopping (slow folding, Levinthal-type search). The figure illustrates the conceptual distinction between thermodynamic driving force (slope) and kinetic barriers (roughness) that organizes the folding literature [D38-B12, D38-B13, D38-B53].
