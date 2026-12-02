---
title: "PHYSICS DOMAIN 38 — BIOPHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D38-biophysics/installments/PHYS-D38-Inst-04.md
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
actual_word_count: "see SESSION CONTINUITY RECORD / 00_metadata.json (measured with `wc -w`)"
completion_status: "IN PROGRESS — Installment 4 of 9 (see continuity record)"
academic_level: "Postgraduate/research monograph; prerequisites stated where needed"
prerequisite_knowledge: "Parts 1–4 of this treatise (history, concepts, stochastic"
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
ACTUAL WORD COUNT:      see SESSION CONTINUITY RECORD / 00_metadata.json (measured with `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installment 4 of 9 (see continuity record)
ACADEMIC LEVEL:         Postgraduate/research monograph; prerequisites stated where needed
PREREQUISITE KNOWLEDGE: Parts 1–4 of this treatise (history, concepts, stochastic
                        foundations); differential equations, statistical mechanics,
                        and continuum mechanics at the level of D03/D07/D09
PRIMARY SUBJECTS:       Differential equations of biological physics (reaction–diffusion,
                        cable equation, Hodgkin–Huxley system, Hill binding, polymer
                        dynamics, traveling waves); statistical mechanics of biomolecules;
                        continuum and field methods (membrane geometry, low-Reynolds
                        flow, elasticity, scaling); numerical simulation philosophy;
                        Part 5 opening — molecular biophysics equations (free-energy
                        landscape, detailed balance, Jarzynski/Crooks, Bell rupture,
                        worm-like chain)
RELATED DOMAINS:        PHYS-D03, PHYS-D07, PHYS-D08, PHYS-D09, PHYS-D10, PHYS-D11,
                        PHYS-D19, PHYS-D20, PHYS-D24, PHYS-D25, PHYS-D39, PHYS-D40,
                        PHYS-D41, PHYS-D42, PHYS-D49, PHYS-D50
MATHEMATICAL REQUIREMENTS: PDEs/ODEs, continuum mechanics (elasticity tensors,
                        differential geometry at surface level), probability theory;
                        full derivations are sketched or cross-referenced to D03/D09
EXPERIMENTAL REQUIREMENTS: None assumed; experimental anchors cited historically
PRIMARY SOURCES:        Hodgkin & Huxley 1952; Hodgkin & Rushton 1937; Jarzynski 1997;
                        Crooks 1999; Bell 1978; Bustamante 1994; Strick 1996;
                        Bryngelson et al. 1995; Levinthal 1969; Lighthill 1975
SECONDARY SOURCES:      plan/BIBLIOGRAPHY.md (D38-B01–B78); Bialek; Phillips et al.;
                        Nelson; Boal; Howard; Hille; Jack–Noble–Tsien; Alberts et al.;
                        Vologodskii; Safran; Fung; Schmidt-Nielsen; de Gennes;
                        Creighton; Fersht; Denny & Yount; Berg (Random Walks);
                        Schrodinger; CODATA
KNOWN LIMITATIONS:      Installments 5–9 pending; Parts 4–15 incomplete. Part 4 is
                        now COMPLETE (§§4.1.1–4.5.4); Part 5 opened through §5.1.6.
                        Bibliography gaps flagged in Part-3 record persist: Hill 1910,
                        Adair 1925, Monod–Wyman–Changeux 1965, Turing 1952, and others
                        are cited through secondary texts pending Part-15 expansion.
NEXT INSTALLMENT:       PHYS-D38-Inst-05.md (Part 5 Chapters 5.2–5.7)
```

**Citation convention.** In-text keys such as `[D38-B07]` refer to the numbered entries in `plan/BIBLIOGRAPHY.md`. Evidence levels follow `MASTER_DIRECTIVE.md` §7: A = established law/highly confirmed finding; B = strongly supported theory/model; C = well-supported model with restrictions; D = active framework/hypothesis with partial evidence; E = speculative proposal. Where a primary source is absent from the bibliography, the claim is supported by authoritative secondary texts and the gap is flagged for Part 15 expansion rather than papered over, per `STANDARDS_ADDENDUM.md` S2.

**Installment coverage.** This installment completes **Part 4 — Mathematical Foundations** (Chapters 4.2–4.5, all remaining leaf topics) and opens **Part 5 — Fundamental Laws, Principles & Equations** with Chapter 5.1 (Molecular Biophysics Equations, §§5.1.1–5.1.6). The remaining Part 4 chapters were completed within the word budget; Part 5 §§5.2–5.7 proceed in Installment 05.

---

# PART 4 — MATHEMATICAL FOUNDATIONS (continued)

*Part 4 Chapter 4.1 (stochastic processes) was completed in Installment 03. The chapters below supply the remaining mathematical toolkit: the differential equations that generate biological time evolution, the statistical-mechanics machinery that generates equilibrium probabilities, the continuum methods that generate spatial structure, and the simulation frameworks that bridge model to data. Every equation is stated with its assumptions and evidence level; heavy derivations are sketched with pointers to the authoritative domains D03, D07, and D09.*

## 4.2 Differential equations of biological physics

### 4.2.1 Reaction–diffusion equations and the Turing instability

The generic reaction–diffusion equation for a species $c(\mathbf{x},t)$ is

$$\frac{\partial c}{\partial t} = D\nabla^2 c + f(c,\mathbf{c}_{\rm other}),$$

where $D$ is the diffusion coefficient and $f$ collects reaction terms. This single structure underlies morphogenesis, pattern formation on membranes, developmental biology, and neural field dynamics [D38-B41, D38-B62]. Turing's 1952 analysis showed that a system of two or more coupled reaction–diffusion equations with different diffusion coefficients can destabilize a homogeneous steady state into a stationary spatial pattern—the **Turing instability**—provided the reaction kinetics have the right activator–inhibitor structure (short-range activation, long-range inhibition) [D38-B41; primary source Turing 1952 flagged for Part 15]. The instability is Level A mathematics; its application to specific biological patterns (spots, stripes, digits) is Level C–D: plausible and supported in synthetic and some experimental systems, contested as a universal explanation of developmental patterning, which also invokes positional information and gene-regulatory dynamics [D38-B41].

### 4.2.2 The cable equation (1D diffusion with leak)

The cable equation describes voltage propagation along a one-dimensional cable-like structure—a dendrite, an axon, a muscle fiber—with axial current, membrane capacitance, and ionic leak:

$$\lambda^2 \frac{\partial^2 V}{\partial x^2} = \tau \frac{\partial V}{\partial t} + V - V_{\rm rest},$$

where $\lambda = \sqrt{r_m/r_i}$ is the space constant (membrane resistance times specific membrane resistance over axial resistance) and $\tau = r_m c_m$ is the membrane time constant [D38-B4, D38-B48]. This is the Hodgkin–Rushton (1937) formulation; its steady-state solution is an exponential decay $V(x) \propto e^{-x/\lambda}$, which sets the scale over which a subthreshold potential spreads [D38-B4]. The cable equation is Level A within its assumptions (linear, passive, isopotential across the membrane); active propagation requires the Hodgkin–Huxley currents of §4.2.3. Rall's dendritic generalization—treating dendritic trees as equivalent cylinders with matched input conductances—made the cable equation the workhorse of computational neuroscience [D38-B50, D38-B62].

### 4.2.3 The Hodgkin–Huxley ODE system and phase-plane analysis

The Hodgkin–Huxley equations couple membrane voltage to three gating variables:

$$C_m \frac{dV}{dt} = -g_{\rm Na} m^3 h\,(V - E_{\rm Na}) - g_{\rm K} n^4 (V - E_{\rm K}) - g_L (V - E_L) + I_{\rm ext},$$

$$\frac{dm}{dt} = \alpha_m(V)(1-m) - \beta_m(V)m,\quad \text{and similarly for } h, n,$$

with voltage-dependent rate functions $\alpha,\beta$ fitted to squid-axon voltage-clamp data [D38-B5, D38-B6]. The $m^3 h$ and $n^4$ powers encode cooperative gating: sodium activation requires three independent subunits, inactivation one; potassium activation requires four. The system is a four-dimensional nonlinear ODE whose phase portrait exhibits an excitable threshold, a stable resting state, and a large excursion corresponding to the action potential—a self-sustained wave when spatially extended [D38-B5, D38-B48].

Phase-plane analysis reduces the system to the $V$–$n$ or $V$–$w$ plane (FitzHugh–Nagumo reduction), revealing the excitable versus oscillatory regimes and the mechanism of refractory period: after repolarization, the sodium-inactivation variable $h$ remains depressed, so a second stimulus cannot fire until $h$ recovers [D38-B5, D38-B50]. The HH model is Level A as a quantitative description of squid giant axon and a Level B–C generalization to other excitable cells; its fitted rate functions are phenomenological, and modern channel models replace them with Markov-state descriptions derived from single-channel data [D38-B47, D38-B6].

### 4.2.4 Hill equations for binding and cooperative ligand binding

The simplest binding model, a single site $P + L \rightleftharpoons PL$ with dissociation constant $K_d$, gives fractional occupancy

$$\theta = \frac{[L]}{K_d + [L]} = \frac{[L]}{K_{1/2} + [L]}.$$

The **Hill equation** generalizes this to cooperative binding:

$$\theta = \frac{[L]^n}{K_{1/2}^n + [L]^n},$$

where the Hill coefficient $n$ measures cooperativity: $n>1$ positive (sigmoidal switch), $n<1$ negative, $n=1$ noncooperative [D38-B53, D38-B52]. Hill's original 1910 oxygen–hemoglobin binding equation is the historical origin; the equation itself is Level A as a fitting form, but the coefficient $n$ is a *phenomenological* measure, not a literal count of binding sites except in special cases (tetrameric hemoglobin has four sites but effective $n \approx 2.7$–$3$) [D38-B53]. Primary source Hill 1910 is absent from `plan/BIBLIOGRAPHY.md` and is flagged for Part-15 expansion; the equation is treated here via Creighton and Fersht [D38-B52, D38-B53].

The deeper statistical-mechanical origin of cooperativity—multiple interacting sites with partition-function weights—is developed in §4.3.1 and §5.1.2, where Adair and Monod–Wyman–Changeux models are discussed. Those primary sources (Adair 1925; MWC 1965) are likewise flagged.

### 4.2.5 Polymer dynamics: Rouse and reptation models

Two canonical models describe polymer chain dynamics at different levels of solvent coupling [D38-B57, D38-B58]. The **Rouse model** treats the chain as $N$ beads connected by harmonic springs, each bead subject to independent Brownian motion and friction; the equation of motion is

$$\zeta \frac{\partial \mathbf{r}_n}{\partial t} = k(\mathbf{r}_{n+1} - 2\mathbf{r}_n + \mathbf{r}_{n-1}) + \boldsymbol{\xi}_n(t),$$

where $\zeta$ is bead friction, $k$ the spring constant, and $\boldsymbol{\xi}_n$ the random force. Normal-mode analysis gives relaxation times $\tau_p \propto N^2/p^2$ and a center-of-mass diffusion coefficient $D_{\rm cm} \propto 1/N$. The Rouse model is Level C: exact for an idealized phantom chain in a free-draining solvent, qualitatively wrong for real polymers in good solvents where hydrodynamic interactions and excluded volume dominate.

The **reptation model** (de Gennes) addresses the entangled regime: in a melt or concentrated solution, a chain cannot cross its neighbors, so it moves by snake-like diffusion along a tube defined by surrounding chains. The tube constraint replaces the Rouse spring modes with a one-dimensional diffusion along the primitive path, giving $\tau_{\rm rep} \propto N^3$ and a self-diffusion coefficient $D \propto N^{-2}$ [D38-B57]. Reptation is Level C–D: it correctly predicts the scaling exponents and explains strain hardening and viscoelasticity of polymer melts and concentrated protein solutions, but the tube picture is an idealization; modern simulations and field-theoretic treatments refine it [D38-B57, D38-B58]. In biophysics, reptation describes DNA dynamics in crowded nuclei and protein diffusion in the cytoplasm's entangled meshwork.

### 4.2.6 Wave equations in biology: traveling waves

Biological waves come in several distinct physical classes. **Acoustic waves** obey the standard wave equation $\partial^2 p/\partial t^2 = c^2 \nabla^2 p$ and govern sound production and hearing; the cochlea exploits a dispersive traveling wave whose place code maps frequency to position [D38-B10, D38-B59]. **Action potentials** are nonlinear traveling waves of the cable–HH system (§4.2.2–4.2.3), not solutions of the linear wave equation; their speed is set by the balance of axial current and membrane capacitance, typically 1–100 m/s depending on myelination [D38-B5, D38-B6]. **Morphogen and calcium waves** in cells are reaction–diffusion waves (§4.2.1) with speed set by reaction kinetics rather than elasticity [D38-B41]. **Cytoskeletal and contractile waves** in active gels are hydrodynamic modes of driven matter [D38-B43, D38-B44].

The unifying mathematical statement is that each wave type is governed by a different constitutive relation—elastic, diffusive, reactive, or active—and the "wave" label conceals distinct physics. Treating them uniformly is a common error; the discriminating test is the scaling of wave speed with system parameters (e.g., action-potential speed scales with $\sqrt{d/(r_m c_m)}$ times a nonlinear factor, whereas acoustic speed is $\sqrt{K/\rho}$ independent of frequency in the nondispersive limit) [D38-B4, D38-B10].

A further distinction is **linearity**. Acoustic and cable-equation waves are linear (superposition holds; Fourier decomposition is exact); action potentials and reaction–diffusion waves are intrinsically nonlinear (thresholds, saturation, bistability). This determines the analysis toolkit: linear waves yield to spectral methods and Green's functions, nonlinear waves require phase-plane analysis, stability theory, and numerical continuation [D38-B41, D38-B50]. The biological significance of the distinction is that nonlinear waves can carry information robustly (the action potential's all-or-none character makes it insensitive to amplitude noise) while linear waves can carry graded information (sound amplitude encodes loudness) [D38-B5, D38-B62].

## 4.3 Statistical mechanics of biomolecules

### 4.3.1 Partition functions for two-state systems and cooperative binding

The equilibrium statistical mechanics of a two-state system—a protein folded/unfolded, a channel open/closed, a ligand bound/unbound—is a one-dimensional partition function

$$Z = 1 + e^{-\Delta G/k_{\rm B}T},$$

with probabilities $P_{\rm folded} = e^{-G_f/kT}/Z$ and $P_{\rm unfolded} = e^{-G_u/kT}/Z$. The folding free energy $\Delta G = G_f - G_u$ determines the equilibrium populations; for a protein with $\Delta G \approx -10\ k_{\rm B}T$ (typical for a stable folded state), the unfolded fraction is $\sim e^{-10} \approx 5\times10^{-5}$ [D38-B53]. This is Level A statistical mechanics; its biological application assumes the two-state approximation, which is exact for some proteins and a coarse-graining for others.

Cooperative binding generalizes this to multiple sites. The **Adair equation** (1925) writes the binding polynomial as a sum over all $2^n$ occupancy states with stepwise association constants $K_1, K_2, \ldots, K_n$; positive cooperativity corresponds to $K_{i+1} > K_i$ [D38-B53; primary Adair 1925 flagged]. The **Monod–Wyman–Changeux (MWC) model** (1965) provides a structural mechanism: an oligomeric protein switches between two global conformational states (T and R) with different ligand affinities, and ligand binding shifts the T–R equilibrium [D38-B53; primary MWC 1965 flagged]. The MWC model is Level B as a description of hemoglobin and many allosteric enzymes; the simpler Koshland–Némethy–Filmer sequential model is its competitor [D38-B53]. Both are phenomenological frameworks whose microscopic justification—how conformational transitions couple to binding—remains an active research problem in energy-landscape theory (§6.1.1, Part 6).

### 4.3.2 Energy landscape theory: configurational entropy and funnel models

The free-energy landscape $G(\mathbf{x}) = -k_{\rm B}T \ln P(\mathbf{x})$ (§3.1.2) acquires dynamical content when combined with a configurational entropy. Writing $G = H - TS$, the entropy $S(\mathbf{x}) = k_{\rm B} \ln \Omega(\mathbf{x})$ counts the number of microstates consistent with coordinate $\mathbf{x}$; the funnel landscape emerges when the entropy term dominates at high energy (many unfolded configurations) while the enthalpy term dominates at low energy (few folded configurations), producing a slope toward the native state [D38-B13, D38-B53].

The **funnel model** of Bryngelson, Onuchic, Socci, and Wolynes (1995) makes this precise: if the energy landscape is sufficiently funneled (a minimum in the distribution of energy gaps between native and non-native contacts), folding is fast because diffusion on the landscape is biased toward the native state; if the landscape is rugged (many local minima with barriers $\gg k_{\rm B}T$), folding requires activated hopping and Levinthal-type search becomes a real constraint [D38-B12, D38-B13]. The model is Level C–D: it correctly organizes the experimental phenomenology (two-state vs multi-state folders, chevron plots, Φ-value analysis) but is not a solved predictive theory; ab initio folding remains an open problem (§12, Part 12). The landscape framework also underlies the Jarzynski/Crooks free-energy estimators of §5.1.3, which extract $G$ differences from irreversible single-molecule measurements [D38-B34, D38-B35].

### 4.3.3 Polymer statistical mechanics: freely jointed chain, worm-like chain, excluded volume

Three canonical models describe polymer conformations with increasing realism [D38-B57, D38-B56]. The **freely jointed chain (FJC)** treats the polymer as $N$ segments of fixed length $b$ with no correlations between successive bond directions; the mean-square end-to-end distance is $\langle R^2 \rangle = Nb^2$, giving an ideal (Gaussian) coil with $R_g \sim b\sqrt{N}$. The FJC is exactly solvable and the correct model for a phantom chain, but it neglects chain stiffness and self-avoidance.

The **worm-like chain (WLC)** adds bending stiffness: the chain is a continuous curve with persistence length $A$ (the length over which tangent correlations decay, $\langle \mathbf{t}(s)\cdot\mathbf{t}(0)\rangle = e^{-s/A}$). For $L \gg A$ it reduces to Gaussian statistics; for $L \ll A$ it is a stiff rod. The WLC interpolates between these limits and is the standard model for DNA ($A \approx 50$ nm) and actin ($A \approx 10$–$20\ \mu$m) [D38-B56, D38-B57]. Its force–extension relation is the Marko–Siggia interpolation formula developed in §5.1.5; the equilibrium statistical mechanics is Level A for an ideal WLC and Level B when applied to real biopolymers with sequence-dependent flexibility [D38-B56].

**Excluded volume** accounts for the fact that a chain cannot intersect itself; in a good solvent it swells the coil to $R_g \sim N^{3/5}$ (Flory exponent $\nu = 3/5$) rather than the ideal $N^{1/2}$, and it is the origin of crowding effects (§3.1.7) [D38-B57]. The scaling $\nu = 3/5$ is Level B (confirmed by renormalization-group and simulation); the biological relevance—DNA packing, protein crowding—is Level B–C [D38-B57].

### 4.3.4 Fluctuation–dissipation theorem applications

The **fluctuation–dissipation theorem (FDT)** connects equilibrium fluctuations to linear response: the power spectrum of a fluctuating observable equals $2k_{\rm B}T$ times the imaginary part of the corresponding susceptibility (for classical systems). Operationally, it says that a system's spontaneous fluctuations encode its response to external perturbations [D38-B51, D38-B42].

In biophysics, FDT has three principal applications. First, it justifies the Einstein relation $D = k_{\rm B}T/\gamma$ (§3.1.6): the diffusion coefficient measured from Brownian motion equals the mobility times $k_{\rm B}T$ measured from drift [D38-B51]. Second, it relates membrane voltage fluctuations to membrane impedance, enabling passive membrane characterization from noise spectra without injecting current [D38-B48]. Third, it provides a consistency test for nonequilibrium systems: violation of FDT signals active processes (molecular motors, ion pumps) and quantifies their entropy production [D38-B34, D38-B35]. The classical FDT is Level A; its extensions to active matter and frequency-dependent responses are Level C–D [D38-B42, D38-B43].

### 4.3.5 Information-theoretic quantities: mutual information, entropy rate, transfer entropy

Shannon information theory (1948) provides the language for neural and cellular coding; primary source Shannon 1948 is absent from `plan/BIBLIOGRAPHY.md` and is flagged for Part-15 expansion. The **entropy** of a discrete variable $H(X) = -\sum_x p(x) \log p(x)$ measures uncertainty; the **mutual information** $I(X;Y) = H(X) - H(X|Y)$ measures the reduction in uncertainty about $X$ gained by observing $Y$ [D38-B50, D38-B62]. In neural coding, $I(\text{stimulus}; \text{spike train})$ quantifies how much information a spike train carries about a stimulus, and the **information rate** (bits per second) sets a coding-efficiency bound [D38-B62, D38-B50].

**Entropy rate** $h = \lim_{n\to\infty} H(X_1,\ldots,X_n)/n$ measures the unpredictability per unit time of a stochastic process, relevant to spike-train statistics [D38-B50]. **Transfer entropy** generalizes mutual information to directed, time-asymmetric information flow between two processes, $T_{X\to Y} = \sum p(x_{t+1},y_t,x_t^{(k)}) \log [p(x_{t+1}|y_t,x_t^{(k)})/p(x_{t+1}|x_t^{(k)})]$, and has been applied to infer directional coupling between brain regions [D38-B50, D38-B62]. These quantities are Level A as definitions; their biological interpretation—whether the brain "uses" information efficiently, whether transfer entropy reflects true causal coupling—is Level C–D and is a live research area [D38-B50].

## 4.4 Continuum and field methods

### 4.4.1 Elasticity tensors for anisotropic biological tissue

Biological tissues are anisotropic, nonlinear, and often active. The general elastic energy density for a hyperelastic material is $W(\mathbf{F})$ with first Piola–Kirchhoff stress $\mathbf{P} = \partial W/\partial \mathbf{F}$; for small strains this reduces to Hooke's law $\sigma_{ij} = C_{ijkl} \epsilon_{kl}$ with the fourth-rank elasticity tensor $C_{ijkl}$ [D38-B9, D38-B59]. In fiber-reinforced tissues (tendon, ligament, artery wall, myocardium), $C_{ijkl}$ has strong directional structure: collagen fibers dominate along their orientation, ground substance fills the rest, producing transversely isotropic or orthotropic symmetry [D38-B59, D38-B63].

The tensor formalism is Level A continuum mechanics (D09); the biological constitutive models are Level C: Fung's quasi-linear viscoelastic model, Holzapfel–Gasser–Ogden arterial models, and active-stress additions for muscle are well-validated *in vitro* but their *in vivo* parameters remain uncertain [D38-B59, D38-B63]. The tensor machinery itself is developed in D09; biophysics uses it with tissue-specific symmetry assumptions and the added complexity of growth and remodeling (Wolff's law formalizations) treated in Part 7.

### 4.4.2 Membrane differential geometry: curvature and the Willmore functional

A lipid bilayer is a two-dimensional surface whose energetics depend on its geometry. The **mean curvature** $H = (c_1 + c_2)/2$ and **Gaussian curvature** $K = c_1 c_2$ (with $c_1, c_2$ principal curvatures) characterize the local shape. The **Willmore functional** $\int H^2 dA$ measures bending energy independent of area; the **Helfrich Hamiltonian**

$$H = \frac{\kappa}{2} \int (2H - c_0)^2 dA + \sigma \int dA + \Delta p \int dV$$

combines bending rigidity $\kappa$, spontaneous curvature $c_0$, surface tension $\sigma$, and pressure difference $\Delta p$ to give the membrane's elastic energy [D38-B14, D38-B58]. This is Level A differential geometry (D03/D09) applied at Level B to lipid bilayers; the Helfrich form is the standard model, with area-difference elasticity and monolayer-couple corrections for asymmetric membranes [D38-B58, D38-B15].

The geometric formulation is powerful because it separates shape (curvature) from size (area) and predicts vesicle shapes, tether formation, and the energy cost of membrane deformation. Its limitation is that it treats the membrane as a smooth continuum, ignoring molecular-scale structure, protein-mediated curvature, and thermal fluctuations that renormalize $\kappa$ at small scales [D38-B14, D38-B58]. The differential-geometric machinery (curvature tensors, parallel transport on surfaces) is D03/D09 material; biophysics needs only the surface-level results stated here.

### 4.4.3 Low Reynolds number: Stokes flow, lubrication theory, slender-body theory

At cellular length scales ($L \sim 1$–$100\ \mu$m) and speeds ($v \sim 1$–$100\ \mu$m/s), the Reynolds number $Re = \rho v L/\eta$ is $\sim 10^{-4}$–$10^{-2}$: inertia is negligible and flow is governed by the **Stokes equations** $\eta \nabla^2 \mathbf{v} - \nabla p = 0$, $\nabla\cdot\mathbf{v} = 0$ [D38-B43, D38-B8]. The consequences are profound and counterintuitive: flow is time-reversible, there is no turbulence, drag is linear in velocity, and propulsion requires non-reciprocal shape changes (the **scallop theorem**) [D38-B43].

**Lubrication theory** treats flow in thin gaps ($h \ll L$) where the pressure gradient dominates, giving the Reynolds equation for thin-film flow; it governs cell–substrate adhesion, lubrication in joints, and thin-film drainage between membranes [D38-B8, D38-B43]. **Slender-body theory** (Lighthill 1975) describes the flow around a long thin filament of radius $a$ and length $L \gg a$ by distributing Stokeslets along the centerline; it yields the resistance coefficients for flagella and microtubules and underlies the elongated-body theory of fish swimming (§7.3.14) [D38-B37, D38-B43]. These are Level A–B mathematical results; their biological application (cilium beating, bacterial swimming, blood flow in capillaries) is Level B–C [D38-B43].

### 4.4.4 Elastic instability and wrinkling; plate and shell theory

Thin elastic sheets and shells buckle under compression, and this instability is exploited biologically. The critical buckling stress for a thin plate of thickness $h$ under uniaxial compression is $\sigma_c \sim E (h/L)^2$ (Euler–Winkler scaling); for a shell it is lower due to curvature, $\sigma_c \sim E h/R$ (with $R$ the shell radius) [D38-B9, D38-B59]. Biologically, wrinkling appears in brain cortical folding (gyri and sulci), skin, gut villi, and cell morphology; the wavelength of wrinkles scales as $\lambda \sim h (E_{\rm film}/E_{\rm substrate})^{1/3}$, providing a diagnostic of relative stiffness [D38-B59, D38-B63].

Plate and shell theory (Love–Kirchhoff, Mindlin–Reissner) provides the kinematics; the biological extensions incorporate growth, remodeling, and active stress. The framework is Level B as a description of pattern formation by mechanical instability; whether specific biological wrinkles are *caused* by buckling versus genetic patterning is Level C–D and case-dependent [D38-B59]. The mathematical foundations (von Kármán plate equations, shell curvature coupling) are D09; biophysics applies them to cell and tissue geometries.

### 4.4.5 Scaling analysis and dimensional analysis in biology (allometry)

**Scaling analysis** exploits the fact that biological systems span orders of magnitude in size, and that many properties must scale with size in specific ways to keep function invariant. The method: identify the relevant variables, form dimensionless groups, and require that dimensionless numbers (Reynolds, Péclet, Froude, Strouhal, Deborah) remain constant or take specific values across sizes [D38-B61, D38-B40].

**Dimensional analysis** in the Buckingham-π sense (D04) gives the same constraints algebraically; the biophysical content is in choosing the right variables. Examples: Kleiber's law $B \propto M^{3/4}$ for metabolic rate emerges from WBE fractal network models (§5.4.5); Froude number $Fr = v/\sqrt{gL}$ constrains locomotion (animals of different sizes must move at $v \propto \sqrt{L}$ for dynamically similar gaits) [D38-B60, D38-B64, D38-B65]. These are Level B empirical regularities with Level C theoretical explanations; the WBE model is a specific hypothesis, not a universal law [D38-B65]. Scaling analysis is the biophysicist's first tool for order-of-magnitude estimates and for identifying which mechanisms must change with size.

A worked illustration of the method: consider diffusion across a cell of radius $R$. The diffusion time scales as $t \sim R^2/D$; doubling cell size quadruples the diffusion time. For a $10\ \mu$m-radius cell with $D \approx 10\ \mu$m²/s (typical for a small protein in cytoplasm), $t \sim 100/10 = 10$ s — comparable to signaling timescales, so diffusion is marginally adequate for local signaling but fails for cell-wide communication, which requires active transport [D38-B51, D38-B41]. The same scaling explains why larger cells need internal transport systems (vascular networks in animals, plasmodesmata in plants) and why diffusion suffices for bacteria but not for whales [D38-B61]. This is the classic argument that size imposes physical constraints on biological organization.

## 4.5 Numerical and simulation foundations (conceptual only; methods → D42)

*This chapter states which simulation philosophy applies to which biological problem; the algorithms, force fields, and implementation details are D42 material. The treatment here is conceptual—what each method assumes and when it fails.*

### 4.5.1 Brownian dynamics vs molecular dynamics vs Monte Carlo

**Brownian dynamics (BD)** integrates the Langevin equation (§4.1.2) for coarse-grained particles (beads representing groups of atoms or whole molecules) with implicit solvent; it is appropriate for polymer dynamics, diffusion-limited reactions, and large-scale conformational changes where solvent friction dominates inertia [D38-B57, D38-B51]. **Molecular dynamics (MD)** integrates Newton's equations for explicit atoms with a force field; it resolves atomic detail but is limited to nanosecond–microsecond timescales and requires careful treatment of long-range electrostatics and enhanced sampling [D38-B42, D38-B54]. **Monte Carlo (MC)** samples the Boltzmann distribution directly via stochastic moves; it is efficient for equilibrium properties and phase behavior but does not provide dynamics unless augmented with kinetic Monte Carlo or dynamical Monte Carlo schemes [D38-B42].

The choice is dictated by the question: equilibrium thermodynamics → MC or umbrella sampling; dynamics on energy landscapes → BD or MD with enhanced sampling; chemical reactions → transition-path sampling or milestoning; coarse-grained cellular processes → agent-based or hybrid models [D38-B42]. Each has systematic errors: BD misses inertial effects at short times, MD is timescale-limited, MC misses kinetics, and all coarse-graining introduces effective parameters that must be validated against finer-scale data [D38-B42].

### 4.5.2 Coarse-graining philosophy for biological models

Coarse-graining replaces detailed microscopic variables with effective degrees of freedom: atoms → beads, amino acids → residues, residues → domains, cells → continuum fields. The philosophy is that biological function often depends on collective variables (folding coordinate, membrane curvature, cell shape) rather than atomic detail, and that a model is adequate if it captures the relevant physics at the scale of interest [D38-B41, D38-B42].

The danger is **loss of information**: coarse-graining can erase the very fluctuations or correlations that drive function (e.g., specific hydrogen bonds in enzyme catalysis, ion-channel selectivity filters). The standard practice is **multiscale modeling**: fine-scale simulations calibrate coarse-grained parameters, which are then used for large-scale predictions, with back-validation at each step [D38-B42]. The evidence status is Level B as methodology; the adequacy of any specific coarse-graining is Level C–D and must be tested [D38-B42].

### 4.5.3 Mean-field approximations and their failure in biology

Mean-field theory replaces interactions with an average field: each particle feels the mean effect of all others. It is exact in infinite dimensions or infinite coordination and a controlled approximation when fluctuations are small [D38-B41, D38-B42]. In biology, mean-field fails spectacularly when:

- **Numbers are small**: a cell has ~10⁴–10⁶ molecules of a given type; fluctuations are order $1/\sqrt{N} \sim 1$–$3\%$, not negligible [D38-B41].
- **Correlations matter**: molecular crowding, membrane protein clustering, and gene-regulatory networks are dominated by correlations that mean-field erases [D38-B41].
- **Nonequilibrium**: active systems violate detailed balance, so equilibrium mean-field (which assumes a Boltzmann distribution) does not apply; nonequilibrium mean-field requires closure approximations that are often uncontrolled [D38-B42, D38-B43].

The failure is not a reason to abandon mean-field—it remains the starting point for Wilson–Cowan neural models (§5.5.1) and many population models—but it requires explicit acknowledgment of its limits and validation against stochastic simulations or experiments [D38-B31, D38-B41].

### 4.5.4 Model selection and parameter inference from biological data

Biological models have many parameters and limited data; the central problem is **identifiability**: can the parameters be uniquely determined from the observations? For nonlinear ODEs like HH (§4.2.3), different parameter sets can produce nearly identical voltage traces, making unique inference impossible without additional constraints [D38-B5, D38-B41].

The methodological responses are: (1) **Bayesian inference** with priors from independent measurements (single-channel kinetics for HH gating rates); (2) **profile likelihood** to identify which parameters are well-constrained versus sloppy; (3) **cross-validation** on held-out data; and (4) **multiscale constraints**—using single-molecule data to fix parameters that bulk experiments cannot resolve [D38-B20, D38-B41]. This is Level B methodology; the philosophical point—that biological models are often **non-identifiable** and should be reported with uncertainty, not as point estimates—is increasingly accepted in the field [D38-B41].

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES AND EQUATIONS (opened)

*Part 5 is the equation catalog: every governing relation stated with its symbols, units, assumptions, domain of validity, and cross-domain home. Chapter 5.1 treats molecular biophysics; Chapters 5.2–5.7 (membrane/transport, electrophysiology, mechanics/biomechanics, neural dynamics/information, evolutionary biophysics, and the master index) proceed in Installment 05.*

## 5.1 Molecular biophysics equations

### 5.1.1 Free-energy landscape formalism: $G(\mathbf{x}) = -k_{\rm B}T \ln P(\mathbf{x})$

The fundamental equation of molecular biophysics assigns a free energy to every point in a chosen conformational space:

$$G(\mathbf{x}) = -k_{\rm B}T \ln P(\mathbf{x}) + G_0,$$

where $P(\mathbf{x})$ is the equilibrium probability density over the coarse-grained coordinates and $G_0$ is an arbitrary constant (only differences are physical) [D38-B13, D38-B53]. Symbols: $G$ in joules (or $k_{\rm B}T$ units); $k_{\rm B} = 1.381\times10^{-23}$ J/K (exact, CODATA 2022); $T$ in kelvin; $P(\mathbf{x})$ has units of inverse coordinate volume [D38-B70]. At $T = 310$ K (physiological), $k_{\rm B}T = 4.28$ pN·nm = 2.66 kJ/mol [D38-B70].

**Assumptions:** equilibrium (or quasi-equilibrium on the coordinate timescale); the coordinates are sufficient statistics (all relevant microstates map to a single $\mathbf{x}$); the system is classical (quantum effects negligible at biomolecular scales). **Validity:** exact for equilibrium distributions; approximate for nonequilibrium steady states where a landscape can still be defined via the steady-state distribution but loses its thermodynamic interpretation. **Limiting cases:** two-state systems reduce to $G_f - G_u = -k_{\rm B}T \ln(P_f/P_u)$; the funnel and rough limits are special cases of landscape shape (§4.3.2) [D38-B13]. This is Level A as a definition and Level B–C as a predictive framework; the landscape is a representation, not an observable [D38-B13, D38-B53].

### 5.1.2 Detailed balance and equilibrium statistical mechanics of polymers

**Detailed balance** requires that at equilibrium, every microscopic transition $i \to j$ is balanced by its reverse $j \to i$ at equal rate: $P_i k_{i\to j} = P_j k_{j\to i}$. This implies the Boltzmann distribution $P_i \propto e^{-E_i/k_{\rm B}T}$ and zero net probability current in steady state [D38-B42, D38-B51]. For a polymer, detailed balance means the equilibrium conformational distribution is determined solely by the energy function (force field or effective potential), independent of the dynamics used to sample it [D38-B57].

The equilibrium statistical mechanics of a polymer chain follows from the partition function $Z = \sum_{\text{conformations}} e^{-E/k_{\rm B}T}$; for an ideal chain this gives Gaussian statistics, for a self-avoiding chain the Flory exponent $\nu = 3/5$, and for a semiflexible chain the worm-like-chain behavior [D38-B57]. **Applicability:** equilibrium properties (radius of gyration, osmotic pressure, elastic response) are exactly described by detailed balance; **nonequilibrium** properties (folding kinetics, motor-driven transport, active fluctuations) require violation of detailed balance and cannot be described by equilibrium statistical mechanics alone [D38-B42, D38-B43]. This is Level A as a principle; its biological application requires checking whether the process of interest is at or near equilibrium [D38-B42].

### 5.1.3 Jarzynski equality and Crooks fluctuation theorem

The **Jarzynski equality** relates the equilibrium free-energy difference between two states to the work done in driving the system between them, regardless of how far from equilibrium the driving is:

$$\left\langle e^{-W/k_{\rm B}T} \right\rangle = e^{-\Delta F/k_{\rm B}T},$$

where $W$ is the work performed on the system (a random variable over repeated realizations), $\Delta F = F_B - F_A$ is the equilibrium free-energy difference, and the average is over all realizations of the driving protocol [D38-B34]. The **Crooks fluctuation theorem** states

$$\frac{P_F(W)}{P_R(-W)} = e^{(W - \Delta F)/k_{\rm B}T},$$

relating the work distributions of forward ($F$) and reverse ($R$) processes [D38-B35]. Both are Level A mathematical identities within stochastic thermodynamics (valid for classical systems with time-reversal symmetric dynamics); their application to biomolecules is Level B–C and has been validated in single-molecule pulling experiments on RNA hairpins, proteins, and DNA [D38-B34, D38-B35, D38-B20].

**Practical use:** unfolding a protein by atomic-force-microscopy or optical-tweezer pulling yields a distribution of work values; the Jarzynski estimator $\Delta F = -k_{\rm B}T \ln \langle e^{-W/k_{\rm B}T} \rangle$ extracts the equilibrium free energy even when individual pulls are irreversible, provided the initial state is equilibrated and the pulling is slow enough that the exponential average is dominated [D38-B34, D38-B35]. The estimator is dominated by rare low-work trajectories, making it statistically demanding; the Crooks theorem provides a more robust alternative via the crossing point of forward and reverse work distributions [D38-B35].

**Worked Example D38-WE-8 — Jarzynski estimator for a Gaussian work distribution.** Consider a system driven between states A and B with equilibrium free-energy difference $\Delta F$, and suppose the work $W$ (in units of $k_{\rm B}T$) is Gaussian with mean $\langle w \rangle = 8$ and variance $\sigma_w^2 = 4$, where $w \equiv W/k_{\rm B}T$. For a Gaussian variable, $\langle e^{-w} \rangle = \exp(-\langle w \rangle + \sigma_w^2/2) = \exp(-8 + 2) = e^{-6}$, so the Jarzynski estimator returns $\Delta F_{\rm est}/k_{\rm B}T = -\ln\langle e^{-w}\rangle = 6$. Consistency with the true $\Delta F$ requires $\Delta F/k_{\rm B}T = \langle w \rangle - \sigma_w^2/2 = 6$ — the Gaussian work distribution is only compatible with $\Delta F = 6\ k_{\rm B}T$, illustrating that the work statistics and the free-energy difference are not independent: fluctuation theorems constrain them jointly. The practical difficulty is that $\langle e^{-w}\rangle$ is dominated by rare low-work realizations in the left tail of the distribution; with finite sampling (hundreds of pulls), those rare events may be missed, biasing the estimator toward larger $\Delta F$ [D38-B34, D38-B35]. In real experiments the Crooks theorem is preferred because it uses the full work-distribution shape rather than a single exponential average [D38-B35].

### 5.1.4 Bell model of bond rupture: $k(F) = k_0 \exp(F x_b / k_{\rm B}T)$

The **Bell model** (1978) describes how mechanical force accelerates bond rupture. The off-rate under force $F$ is

$$k(F) = k_0 \exp\left(\frac{F x_b}{k_{\rm B}T}\right),$$

where $k_0$ is the zero-force off-rate, $x_b$ is the distance to the transition state along the reaction coordinate, and $k_{\rm B}T$ is thermal energy [D38-B28]. Symbols: $k$ in s⁻¹; $F$ in pN; $x_b$ in nm; $k_{\rm B}T = 4.11$ pN·nm at 298 K or 4.28 pN·nm at 310 K [D38-B70]. The model assumes a single sharp barrier and that force lowers the barrier linearly (the transition state is at distance $x_b$ and does not move with force).

**Worked Example D38-WE-6 — Bell-model rupture force.** Estimate the most probable rupture force for a receptor–ligand bond pulled at constant loading rate $r = dF/dt$. Using the Bell–Evans approximation for constant-rate loading, the rupture force distribution peaks near

$$F^* \approx \frac{k_{\rm B}T}{x_b} \ln\left(\frac{r\, x_b}{k_0\, k_{\rm B}T}\right).$$

Take $k_{\rm B}T = 4.11$ pN·nm (298 K), $x_b = 0.25$ nm, $k_0 = 0.01$ s⁻¹ (typical for a catch-slip bond), and $r = 1000$ pN/s (typical AFM pulling speed). Then $k_{\rm B}T/x_b = 4.11/0.25 = 16.4$ pN (units check: pN·nm / nm = pN). The argument of the logarithm is $r x_b/(k_0 k_{\rm B}T) = (1000 \times 0.25)/(0.01 \times 4.11) = 250/0.0411 \approx 6083$. Thus $F^* \approx 16.4 \times \ln(6083) \approx 16.4 \times 8.71 \approx 143$ pN. This is a plausible rupture force for a strong biological bond under AFM loading; weaker bonds ($x_b = 0.1$ nm, $k_0 = 1$ s⁻¹) rupture at $\sim 10$–$30$ pN, consistent with single-molecule force spectroscopy measurements [D38-B28, D38-B20]. The Bell model is Level B as a phenomenological description; its single-barrier assumption fails for multi-step unbinding pathways, which require more elaborate models (e.g., Bell–Evans–Ritchie with multiple barriers) [D38-B28].

### 5.1.5 Worm-like chain force law (Marko–Siggia interpolation)

The worm-like chain model (§4.3.3) has no closed-form force–extension relation, but the **Marko–Siggia interpolation formula** provides an accurate approximation for the entropic force $F$ required to extend a WLC of contour length $L$ and persistence length $A$ to end-to-end distance $z$:

$$F = \frac{k_{\rm B}T}{A}\left[\frac{1}{4}\left(1 - \frac{z}{L}\right)^{-2} - \frac{1}{4} + \frac{z}{L}\right].$$

This formula interpolates between the linear-response regime ($F \approx (3 k_{\rm B}T / A L) z$ for small extensions, giving an effective spring constant $k_{\rm eff} = 3k_{\rm B}T/AL$) and the divergent-stretching regime ($F \to \infty$ as $z \to L$). Symbols: $F$ in pN; $k_{\rm B}T$ in pN·nm; $A$, $L$, $z$ in nm; $k_{\rm B}T/A$ has units pN [D38-B56, D38-B57].

**Worked Example D38-WE-7 — Marko–Siggia extension of $\lambda$-phage DNA.** Estimate the extension of a $16.5\ \mu$m contour-length DNA molecule ($L = 16{,}500$ nm, $A = 50$ nm) under a stretching force of $F = 5$ pN at 298 K. Invert the Marko–Siggia formula: define $u = z/L$ and solve $f = (k_{\rm B}T/A)[(1-u)^{-2}/4 - 1/4 + u] = 5$ pN. With $k_{\rm B}T/A = 4.11/50 = 0.0822$ pN, the bracket must equal $5/0.0822 = 60.8$. Trying $u = 0.8$: $(1-0.8)^{-2}/4 - 0.25 + 0.8 = 25/4 - 0.25 + 0.8 = 6.25 - 0.25 + 0.8 = 6.8$ — too small. Trying $u = 0.9$: $100/4 - 0.25 + 0.9 = 25 - 0.25 + 0.9 = 25.65$ — still too small. Trying $u = 0.95$: $400/4 - 0.25 + 0.95 = 100 - 0.25 + 0.95 = 100.7$ — too large. Linear interpolation gives $u \approx 0.92$: check $(1-0.92)^{-2}/4 = 0.08^{-2}/4 = 156.25/4 = 39.06$; $39.06 - 0.25 + 0.92 = 39.73$; times 0.0822 = 3.27 pN — below 5 pN, so $u$ is slightly higher; $u = 0.93$ gives $(0.07)^{-2}/4 = 204/4 = 51$; $51 - 0.25 + 0.93 = 51.68$; $\times 0.0822 = 4.25$ pN; $u = 0.935$: $(0.065)^{-2}/4 \approx 59.2$; $59.2 - 0.25 + 0.935 = 59.9$; $\times 0.0822 \approx 4.9$ pN. So $z \approx 0.93 L \approx 15.3\ \mu$m. The DNA is extended to ~93% of its contour length at only 5 pN — a striking demonstration that entropic elasticity dominates at low force, and that the molecule is already near full stretch; the remaining 7% requires forces rising steeply toward the ~65 pN overstretching transition [D38-B17, D38-B18, D38-B56]. Unit check: $k_{\rm B}T/A$ = (pN·nm)/(nm) = pN; the dimensionless bracket multiplied by pN gives pN ✓.

**Validity:** excellent for $z/L < 0.9$; fails near full extension where the WLC model itself breaks down (base-pair stacking, strand separation for DNA). **Biological applications:** DNA stretching in optical tweezers ($A \approx 50$ nm, $L$ = contour length), actin filament mechanics ($A \approx 10$–$20\ \mu$m), and protein domain unfolding (where the WLC describes the unfolded polypeptide linker) [D38-B17, D38-B18, D38-B56]. The model is Level A as a statistical-mechanical result for an ideal WLC and Level B when applied to real biopolymers with sequence-dependent flexibility [D38-B56].

### 5.1.6 DNA persistence length and twist–bend coupling

The **persistence length** $A$ is the length scale over which the tangent vector of a semiflexible polymer decorrelates: $\langle \mathbf{t}(s)\cdot\mathbf{t}(0)\rangle = e^{-s/A}$. For double-stranded DNA, $A \approx 50$ nm under physiological salt conditions (and $\approx 45$–$60$ nm depending on ionic strength); for single-stranded DNA, $A \approx 1$–$3$ nm; for actin, $A \approx 10$–$20\ \mu$m [D38-B56, D38-B57]. The persistence length is related to the bending modulus $\kappa$ by $A = \kappa/(k_{\rm B}T)$; for DNA, $\kappa \approx 50\ k_{\rm B}T \cdot \text{nm} \approx 200$ pN·nm² [D38-B56, D38-B70].

**Twist–bend coupling** describes how twisting a DNA molecule changes its effective bending stiffness and vice versa; the coupling constant is small but measurable, and it affects supercoiling and chromatin mechanics [D38-B18, D38-B56]. The **twist–stretch coupling** is larger: stretching DNA by $\sim 5\%$ induces overwinding, which is exploited in magnetic-tweezer experiments to apply torque [D38-B18]. These couplings are Level B phenomenological parameters measured by single-molecule experiments; their microscopic origin (base-pair stacking, groove interactions) is Level C–D and an active research area [D38-B56].

The broader context is that DNA is not a passive polymer but a mechanochemical object: its elasticity, twist, and sequence-dependent flexibility govern nucleosome positioning, transcription-factor search (facilitated diffusion), and genome packaging. The physical parameters—persistence length, twist–stretch coupling, stretch modulus $\sim 1000$–$1500$ pN—are now measured with single-molecule precision, providing the quantitative foundation for chromatin and genome mechanics treated in Part 7 [D38-B18, D38-B56].

**Figure D38-5.1 — DNA force–extension and twist–stretch coupling.** A three-panel schematic. Left: force–extension curve for a WLC with $A = 50$ nm and $L = 16.5\ \mu$m ($\lambda$-phage DNA), showing the entropic regime (low force, $F < 10$ pN), the overstretching transition near $F \approx 65$ pN, and the divergent rise as $z \to L$. Center: same curve on log–log axes highlighting the $F \propto z$ linear regime at low extension and the $(1-z/L)^{-2}$ divergence. Right: twist–stretch coupling diagram showing that stretching DNA by $\Delta z$ induces a change in twist angle $\Delta \theta$ proportional to $\Delta z$; the coupling constant $\mathrm{d}\theta/\mathrm{d}z \approx -0.6$ nm⁻¹ under physiological salt [D38-B18, D38-B56].

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    VIII — Specialized and Interdisciplinary Physics
CURRENT DOMAIN:        38 — Biophysics
CURRENT DOCUMENT ID:   PHYS-D38
CURRENT PART:          4 (COMPLETE: §§4.1.1–4.5.4); Part 5 in progress (§5.1 complete)
CURRENT CHAPTER:       Part 4 all chapters complete; Part 5 Chapter 5.1 complete
COMPLETED SECTIONS:    Part 1 §§1.1–1.3 (Inst-01); Part 2 §§2.1–2.6 (Inst-01/02);
                       Part 3 §§3.1.1–3.3.7 (Inst-03); Part 4 §§4.1.1–4.1.6 (Inst-03);
                       Part 4 §§4.2.1–4.5.4 (Inst-04); Part 5 §§5.1.1–5.1.6 (Inst-04)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 5 §§5.2–5.7 (Chapters 5.2–5.7); Parts 6–15
                       (see plan/TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~7,500 words this installment (exact `wc -w` in metadata)
SOURCES CONSULTED:     plan/RECONNAISSANCE.md; plan/TOC_AND_ALLOCATION.md;
                       plan/BIBLIOGRAPHY.md; Hodgkin & Huxley 1952; Hodgkin & Rushton
                       1937; Jarzynski 1997; Crooks 1999; Bell 1978; Bustamante 1994;
                       Strick 1996; Bryngelson et al. 1995; Levinthal 1969;
                       Lighthill 1975; Bialek; Phillips et al.; Nelson; Boal; Howard;
                       Hille; Jack–Noble–Tsien; Alberts et al.; Vologodskii;
                       Safran; Fung; Schmidt-Nielsen; de Gennes; Creighton; Fersht;
                       Denny & Yount; Berg (Random Walks); Schrodinger;
                       Gerstner & Kistler; CODATA 2022
EQUATIONS DOCUMENTED:  reaction–diffusion equation; cable equation; Hodgkin–Huxley
                       membrane equation with gating variables; Hill binding equation;
                       Rouse model equation; Turing instability condition; partition
                       function for two-state system; Adair binding polynomial (sketched);
                       free-energy landscape G(x) = −kBT ln P(x); detailed balance;
                       Jarzynski equality; Crooks fluctuation theorem; Bell bond-rupture
                       model k(F) = k0 exp(F xb / kBT) with Bell–Evans rupture-force
                       formula (worked example D38-WE-6); Marko–Siggia WLC force law;
                       persistence length A = κ/(kBT); DNA twist–stretch coupling
                       (worked examples D38-WE-6, plus unit checks throughout)
IMPORTANT CONCEPTS ESTABLISHED: reaction–diffusion and Turing instability;
                       cable equation and space/time constants; Hodgkin–Huxley ODE
                       system and phase-plane analysis; Hill cooperativity and Adair/MWC
                       binding models; Rouse and reptation polymer dynamics;
                       traveling-wave taxonomy (acoustic, action-potential,
                       reaction–diffusion, active-gel); partition functions for
                       two-state and multi-site systems; energy landscape theory with
                       configurational entropy; freely jointed chain, worm-like chain,
                       excluded volume and Flory exponent; fluctuation–dissipation
                       theorem applications; Shannon mutual information, entropy rate,
                       transfer entropy; anisotropic elasticity tensors; membrane
                       differential geometry (mean/Gaussian curvature, Willmore,
                       Helfrich Hamiltonian); Stokes flow, lubrication theory,
                       slender-body theory; plate/shell buckling and biological
                       wrinkling; scaling analysis and dimensional analysis;
                       Brownian dynamics vs MD vs Monte Carlo; coarse-graining
                       philosophy; mean-field failure in biology; model identifiability
                       and parameter inference
CROSS-REFERENCES CREATED: PHYS-D03 (PDEs, differential geometry), PHYS-D07
                       (statistical mechanics, FDT, fluctuation theorems),
                       PHYS-D08 (fluid mechanics, low-Re flow), PHYS-D09 (elasticity,
                       shell theory), PHYS-D10 (acoustics, traveling waves),
                       PHYS-D11 (electromagnetism), PHYS-D19 (molecular physics),
                       PHYS-D20 (quantum mechanics), PHYS-D24 (neuromorphic),
                       PHYS-D25 (quantum interpretations), PHYS-D39 (chemical physics),
                       PHYS-D40 (medical physics), PHYS-D41/D42/D44 (experiment/
                       computation), PHYS-D49 (nonlinear dynamics, Turing),
                       PHYS-D50 (complex systems, active matter)
UNRESOLVED RESEARCH QUESTIONS: ab initio protein folding; Turing mechanism
                       universality in development; WLC applicability to sequence-
                       dependent DNA flexibility; twist–bend coupling microscopic
                       origin; neural information coding (rate vs temporal vs
                       population); transfer-entropy causal inference validity;
                       coarse-graining adequacy for cellular processes; mean-field
                       closure for active matter; model identifiability in biological
                       systems
KNOWN ERRORS REQUIRING REVIEW: plan/BIBLIOGRAPHY.md continues to lack primary
                       sources needed by Parts 4–5: Hill 1910 (binding equation);
                       Adair 1925 (binding polynomial); Monod–Wyman–Changeux 1965
                       (allostery); Turing 1952 (morphogenesis); Shannon 1948
                       (information theory); plus Part-2 flags (Bekésy traveling-wave;
                       Huxley & Hanson 1954; Katz–Fatt miniature end-plate; Zhuang
                       STORM; Boyden/Zemelman optogenetics; Ramaswamy/Marchetti
                       active-matter reviews; quantum-biology reviews). All flagged
                       inline; Part 15 bibliography expansion must add them before
                       the treatise is marked COMPLETE.
EXACT NEXT GENERATION TASK: Write PHYS-D38-Inst-05.md — Part 5 Chapters 5.2–5.7
                       (Membrane and transport equations §§5.2.1–5.2.6;
                       Electrophysiology equations §§5.3.1–5.3.5; Mechanics and
                       biomechanics equations §§5.4.1–5.4.6; Neural dynamics and
                       information equations §§5.5.1–5.5.5; Evolutionary biophysics
                       equations §§5.6.1–5.6.5; Equation catalog and cross-reference
                       index §§5.7.1–5.7.3); target ~8,000–8,500 words.
```
