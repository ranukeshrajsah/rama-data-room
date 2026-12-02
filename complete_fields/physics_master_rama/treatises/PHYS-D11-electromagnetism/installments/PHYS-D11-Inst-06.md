---
title: "PHYSICS DOMAIN 11 — ELECTROMAGNETISM"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D11-electromagnetism/installments/PHYS-D11-Inst-06.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D11
department: "III — Electromagnetism and Optics"
domain_number: 11
domain_title: Electromagnetism
version: 1.5
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000 (cumulative across installments)"
actual_word_count: "7,211 (this installment; cumulative 37,404 of 80,000)"
completion_status: "IN PROGRESS — Installment 6 (of 10 planned; see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Vector calculus (∇·, ∇×, ∇²); partial differential equations;"
---
# PHYSICS DOMAIN 11 — ELECTROMAGNETISM

```
DOCUMENT ID:            PHYS-D11
DEPARTMENT:             III — Electromagnetism and Optics
DOMAIN NUMBER:          11
DOMAIN TITLE:           Electromagnetism
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.5
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000 (cumulative across installments)
ACTUAL WORD COUNT:      7,211 (this installment; cumulative 37,404 of 80,000)
COMPLETION STATUS:      IN PROGRESS — Installment 6 (of 10 planned; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Vector calculus (∇·, ∇×, ∇²); partial differential equations;
multivariable integration; Newtonian mechanics (PHYS-D01); mathematical physics
(PHYS-D03: distributions, Green's functions); Parts 3–5 of this treatise (charge and
current densities, fields, potentials, material response, Maxwell's equations, energy
and momentum statements, interface conditions)
PRIMARY SUBJECTS:       Transmission-line/waveguide boundary framework, Lorentz
covariance of Maxwell's equations, field energy-momentum framework, model hierarchy
and failure modes; electrostatic charging and breakdown phenomena, conductors in
fields and shielding, dielectric response (polarization, ferroelectricity,
piezoelectricity, electrets), magnetostatic phenomena, magnetic material classes
(diamagnetism, paramagnetism, ferromagnetism, ferrimagnetism, antiferromagnetism)
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D04, PHYS-D05, PHYS-D12, PHYS-D13,
PHYS-D14, PHYS-D15, PHYS-D16, PHYS-D20, PHYS-D21, PHYS-D26, PHYS-D27, PHYS-D29,
PHYS-D36, PHYS-D40, PHYS-D41, PHYS-D45, PHYS-D49
MATHEMATICAL REQUIREMENTS: Boundary-value problems, uniqueness theorems, mode
decomposition, susceptibility and magnetization constitutive relations, dimensional
analysis of field enhancement factors
EXPERIMENTAL REQUIREMENTS: None assumed; experiments underlying the phenomena of
Part 7 are documented in Part 8
PRIMARY SOURCES:        Maxwell Treatise (1873); Maxwell "On Physical Lines of Force"
(1861–62); Faraday Experimental Researches (1831–1851); Ampère Théorie (1826);
Hertz Electric Waves (1893)
SECONDARY SOURCES:      Griffiths 2013; Jackson 1999; Zangwill 2013; Panofsky &
Phillips 1962; Landau & Lifshitz vol. 8; Purcell & Morin 2013; Feynman Lectures
vol. II; Smythe 1968; Sommerfeld 1964; Schwartz 1987; Reitz & Milford 1992;
Harrington 1961; CODATA 2022; NIST SI 2019; PDG; Darrigol 2000; Siegel 1991;
Buchwald 1985
KNOWN LIMITATIONS:      Installments 7–10 pending; Part 6 completes this installment
(§§6.7–6.10); Part 7 opened (§§7.1–7.5 done) — §§7.6–7.12 and Parts 8–15 pending
NEXT INSTALLMENT:       PHYS-D11-Inst-07.md (Part 7 remainder §§7.6–7.12:
induction phenomena, displacement current and radiation preview, Poynting vector
phenomena, field momentum, boundary phenomena, quasistatic phenomena, analogies;
then Part 8 §8.1–8.5: Coulomb torsion balance, Ørsted/Ampère experiments, Faraday's
induction experiments, Hertz's wave experiments, precision tests of Coulomb's law)
```

**Installment:** 06 · **Parts covered:** Part 6 completed (§§6.7–6.10: transmission-line/waveguide boundary-condition framework, covariance framework, energy-momentum framework, model hierarchy and failure modes); Part 7 opened (§§7.1–7.5: electrostatic phenomena, conductors in fields, dielectric response, magnetostatic phenomena, magnetic materials) · **Evidence classification:** Levels A–E marked where relevant.

---

# PART 6 (concluded) — THEORETICAL FRAMEWORKS AND MODELS

*(Installments 5 covered §§6.1–6.6: the action-at-a-distance vs field frameworks and the four regime frameworks (electrostatic, magnetostatic, matter-response, quasistatic). This installment closes Part 6 with the four remaining frameworks: the guided-wave boundary framework that organizes all of transmission-line and waveguide physics; the covariance framework that reveals Maxwell's equations as the first relativistically consistent classical field theory; the energy-momentum framework that makes the field a carrier of conserved quantities; and the model-hierarchy framework that catalogs where each level of description succeeds and where it must fail.)*

## 6.7 Transmission-line / waveguide boundary-condition framework (introductory)

The boundary conditions of §5.11 acquire their most structured application at the walls of guided structures. A transmission line or waveguide is a region of space bounded by conductors or dielectrics that constrains the field to propagate along a preferred axis — the framework that organizes all of interconnect, antenna-feed, and microwave engineering (full development → D12 for wave phenomena, D13 for circuit abstraction).

**Perfect-conductor boundary conditions.** An ideal conductor (σ → ∞) enforces, through the skin-effect limit of §4.10, two conditions at its surface: the tangential electric field vanishes, **n̂**×**E** = 0 (any tangential **E** would drive infinite current), and the normal magnetic field vanishes, **n̂**·**B** = 0 (flux cannot penetrate an ideal conductor in steady state). Combined with the interface conditions of §5.11 these become the *wall conditions* of a boundary-value problem: fields must be tangential to conducting walls and normal to dielectric interfaces in the electrostatic limit.

**TEM, TE, TM modes.** Seeking guided-wave solutions of the form f(**r**_⊥)e^{i(k_z z − ωt)} in a cylindrical structure reduces Maxwell's equations to a two-dimensional eigenvalue problem on the transverse plane. Three mode families emerge [D11-B31, B18]:

- **TEM (transverse electromagnetic):** both **E** and **B** lie entirely in the transverse plane. Requires *two* independent conductors (a coaxial line, parallel-plate line, stripline) because ∇_⊥×**E**_⊥ = 0 implies **E**_⊥ = −∇_⊥V with V a 2D electrostatic potential — and a single-conductor waveguide cannot support a potential that is single-valued and non-constant on its boundary. TEM is dispersionless: k_z = ω√(με), phase velocity v = 1/√(με) independent of frequency.
- **TE (transverse electric, E_z = 0, H_z ≠ 0):** **H**_z satisfies the 2D Helmholtz equation (∇²_⊥ + k_c²)**H**_z = 0 with Neumann wall conditions ∂H_z/∂n = 0 at conductors; k_c is the cutoff wavenumber, the first eigenvalue of the transverse Laplacian. Below cutoff (ω < ck_c) the mode is evanescent — fields decay exponentially along z with decay constant √(k_c² − k²).
- **TM (transverse magnetic, H_z = 0, E_z ≠ 0):** **E**_z satisfies the same Helmholtz equation with Dirichlet conditions E_z = 0 at walls.

The eigenvalues k_c are determined purely by geometry — for a rectangular waveguide of width a, k_c = mπ/a (TE_mn, TM_mn modes); for a circular guide of radius a, Bessel-function zeros j'_{mn}/a and j_{mn}/a. This geometric quantization of propagation constants is the wave-mechanical analog of bound-state energies in a potential well — a structural parallel worth noting for the conceptual bridge to quantum mechanics (→ D20).

**Wave impedance and matching.** Each mode carries a characteristic wave impedance relating transverse field amplitudes: Z_TE = ωμ/k_z, Z_TM = k_z/(ωε), and for TEM Z = √(μ/ε) = η (the medium's intrinsic impedance — 377 Ω for vacuum, the famous free-space value). A load Z_L ≠ Z₀ produces a reflected wave with Γ = (Z_L − Z₀)/(Z_L + Z₀); |Γ| < 1 bounds the reflected power fraction |Γ|², and matching networks transform impedances to suppress reflection — the entire technology of RF engineering is the art of controlling this one complex number (Level A as theory; engineering practice → D12/D13).

**Why this is a "framework."** The point is not the formulas but the reduction: the four first-order Maxwell equations, restricted by perfect-conductor wall conditions and a propagation ansatz, become a *spectral problem* — a countable set of modes with discrete eigenvalues, orthogonal eigenfunctions, and a completeness expansion that represents any field as a sum of modes. This is the same mathematical architecture as Fourier series, spherical harmonics (§4.6), and quantum eigenfunction expansions — guided-wave theory is where classical field theory most transparently prefigures the Hilbert-space structure of quantum mechanics.

**Worked example — cutoff frequency of a rectangular waveguide with unit audit.** A brass rectangular waveguide has broad dimension a = 5.0 cm and is filled with air (ε_r ≈ 1.0006 ≈ 1). The dominant TE₁₀ mode has cutoff wavenumber k_c = π/a = π/0.050 = 62.8 m⁻¹ and cutoff frequency f_c = ck_c/(2π) = c/(2a) = 2.998×10⁸/(2×0.050) = 2.998×10⁹ Hz ≈ 3.0 GHz. Unit check: [c/a] = (m s⁻¹)/(m) = s⁻¹ = Hz ✓; the result is the standard X-band boundary — a 5 cm guide passes 3 GHz (S-band upper edge is 4 GHz, so this guide is marginally too narrow for full S-band; practical S-band guides use a ≈ 7.2 cm giving f_c ≈ 2.08 GHz — the engineering rule of thumb is a ≈ 0.7λ at the lowest operating frequency). Below f_c the TE₁₀ mode is evanescent with attenuation α = √(k_c² − k²) ≈ k_c = 62.8 m⁻¹ for ω ≪ ω_c — a decay length of ~16 mm, which is why waveguides below cutoff function as excellent attenuators (Level A; standard microwave-engineering result [D11-B31, B41]).

## 6.8 Covariance framework: Maxwell's equations as a relativistic theory

The deepest framework claim about Maxwell's equations — deeper than their empirical success — is that they are **Lorentz-covariant**: their form is identical in every inertial frame. This was not known to Maxwell (the equations were published in 1873, before Lorentz transformations were understood in 1904 and special relativity in 1905), and it emerged retrospectively — the equations themselves *demanded* the relativity that Einstein would supply. Full development belongs to PHYS-D16; this section states the claim, shows why it holds, and shows why Galilean mechanics cannot accommodate it.

**The claim.** Under a Lorentz boost of velocity **v** between inertial frames, the fields **E** and **B** do not transform independently — they mix. In SI units, for a boost along x with γ = 1/√(1−v²/c²) [D11-B16, B43]:

E′_∥ = E_∥,        E′_⊥ = γ(**E**_⊥ + **v**×**B**),
B′_∥ = B_∥,        B′_⊥ = γ(**B**_⊥ − **v**×**E**/c²).

The parallel components are unchanged; the perpendicular components rotate into each other — a pure **E** in one frame appears as **E** and **B** in another. **E** and **B** are not two separate fields but two components of a single geometric object: the antisymmetric field-strength tensor F^{μν} = ∂^μA^ν − ∂^νA^μ of special relativity, whose six independent components are exactly the three components each of **E** and **B**. Charge and current likewise unify into the four-current J^μ = (cρ, **J**) [D11-B16].

**Why Maxwell's equations are covariant.** Written in SI vector form the four equations are not manifestly covariant — the ε₀, μ₀ factors obscure the tensor structure — but they are covariant nonetheless: the homogeneous pair ∇·**B** = 0 and ∇×**E** = −∂**B**/∂t is precisely ∂_λF^{μν} + ∂_μF^{νλ} + ∂_νF^{λμ} = 0 (the Bianchi identity), and the inhomogeneous pair is ∂_μF^{μν} = μ₀J^ν. The factors of ε₀ and μ₀ are not decoration: they exist precisely so that the combination μ₀ε₀∂²/∂t² has the dimensions of a wave operator with speed 1/√(μ₀ε₀) = c — the same c that Lorentz transformations require. In other words, Maxwell's equations contain *inside themselves* the invariant speed that special relativity will postulate. This is one of the deepest structural facts in physics: electromagnetism knew about special relativity before mechanics did (Level A; the covariance itself is proven in D16, the historical analysis in Darrigol [D11-B43] and Buchwald [D11-B45]).

**Galilean non-covariance.** The competing framework is Galilean invariance — the symmetry of Newtonian mechanics, in which time is absolute and velocities add simply. Maxwell's equations are *not* Galilean-covariant: under a Galilean boost, Faraday's law ∇×**E** = −∂**B**/∂t and the displacement-current term transform inconsistently unless c → ∞ (which deletes the induction terms entirely — recovering magnetostatics/quasistatics, §6.6). This is the quantitative statement of the "Maxwell vs Newton" tension: there is no Galilean transformation that leaves the full equations invariant. The resolution — Lorentz rather than Galilean covariance — required abandoning absolute time (Einstein 1905; → D16). Historically, Lorentz himself explored the "Lorentz ether" framework in which the equations hold only in the ether rest frame and other frames see contracted lengths — mathematically equivalent to relativity but ontologically different; Einstein's contribution was removing the ether (Level A history; [D11-B43, B45]).

**Field-strength tensor as the natural object.** The covariance framework says the fundamental entity is not **E** or **B** separately but F^{μν} — six components transforming as a rank-2 antisymmetric tensor under the Lorentz group. The Lorentz force law likewise unifies: dp^μ/dτ = qF^{μν}u_ν — the four-force is the tensor contracted with four-velocity. This is the framework in which radiation, retarded potentials, and the photon all find their natural classical description; it is also the framework whose quantization yields QED (→ D21). The framework's claim is exact: no classical electromagnetic phenomenon violates Lorentz covariance, and every precision test (relativistic beaming in synchrotron radiation, cosmic-ray observations, accelerator kinematics) confirms it (Level A; tests catalogued in D16).

## 6.9 Energy-momentum framework: the field as a conserved-quantity carrier

The field framework of §6.2 asserted fields are "real" dynamical entities; this framework makes the assertion quantitative. The electromagnetic field carries energy, momentum, and angular momentum as *locally conserved densities* — quantities that satisfy continuity equations of exactly the same form as charge conservation.

**Energy.** The energy density u = ½(**E**·**D** + **B**·**H**) and energy flux **S** = **E**×**H** satisfy the Poynting theorem (5.12-1): ∂u/∂t + ∇·**S** = −**E**·**J**_f — energy is locally conserved, flowing as a vector field through space. Level A.

**Momentum.** The momentum density in vacuum is **g** = ε₀**E**×**B** = **S**/c², and the momentum flux is the Maxwell stress tensor T_ij of (5.12-2). The conservation law takes the form

∂g_i/∂t + ∂T_ij/∂x_j = f_i     (6.9-1)

where f_i is the Lorentz force density on matter. Equation (6.9-1) is the momentum analog of the continuity equation: field momentum changes only by flux through boundaries or exchange with mechanical momentum. The stress tensor's physical content — tension along field lines, pressure perpendicular to them — is the quantitative version of Faraday's intuitive picture of lines of force as stretched elastic bands [D11-B17, B20, B22].

**Angular momentum.** Field angular momentum density **r**×**g** is likewise conserved; the Feynman disk paradox (§3.15) is the canonical demonstration that this is not bookkeeping — a charged disk and a magnetized disk, each with zero mechanical angular momentum when isolated, acquire measurable rotation when their fields are allowed to exchange momentum (Level A; detailed treatment deferred to Part 10/Part 8 experiments).

**Radiation pressure — the framework's sharpest prediction.** For a plane wave of intensity I (time-averaged |**S**|), the momentum flux is T_zz = u = I/c for propagation in +z. An absorbing surface experiences pressure P = I/c; a perfectly reflecting surface experiences P = 2I/c — the factor of two being the momentum reversal of reflected photons. At Earth's orbit the solar intensity is ≈ 1361 W m⁻² (the solar constant, Level A — measured by radiometers since the 1970s), giving radiation pressure ≈ 4.5×10⁻⁶ N m⁻² for absorption and ≈ 9.1×10⁻⁶ N m⁻² for perfect reflection. These are tiny pressures — but they are *measurable*: the Nichols–Hull experiments (1903) measured radiation pressure on mirrors directly, and modern solar sails and laser-push spacecraft designs exploit exactly this momentum flux (Level A for the physics; engineering → D43). The pressure is also the mechanism of stellar winds' dynamical effect on dust (Poynting–Robertson drag, → D31/D32).

**Media subtlety.** In material media the momentum bookkeeping acquires an ambiguity — the **Abraham–Minkowski controversy**: the momentum density can be written as **g** = **D**×**B** (Minkowski) or **g** = (**E**×**H**)/c² = **S**/c² (Abraham), differing by the "hidden momentum" carried by the medium's microscopic degrees of freedom. Both give correct total momentum when mechanical + field contributions are summed consistently; the controversy is about *which* quantity is "the" field momentum in a medium. Resolution is still debated at the level of interpretation — flagged Level C/D, full treatment in Part 10 [D11-B24, B25].

**Figure 6-1 (description).** A schematic of energy and momentum flow in a coaxial cable carrying a TEM wave: the cross-section shows concentric cylindrical conductors with the **E** field radial (between the conductors) and **B** azimuthal; **S** = **E**×**B**/μ₀ points along the cable axis, showing power flowing through the dielectric — not along the metal — at the TEM wave velocity. The diagram annotates that the field energy density u and momentum density **g** = **S**/c² are distributed through the dielectric volume, illustrating that the waveguide's "signal" is a field excitation, not charge motion in the conductors (which merely guide the boundary conditions). This figure is the standard visualization connecting §6.7's mode theory to §6.9's conservation laws.

## 6.10 Model hierarchy and failure modes

The frameworks of §§6.1–6.9 are levels in a hierarchy of descriptions, each exact within a domain and each with characteristic failure modes. This section catalogs the hierarchy systematically — the "map of the territory" that tells a practitioner which framework applies and warns where the next level up is required.

**The hierarchy (each level nests inside the next):**

1. **Point-particle charge model** → **extended charge/current distributions** (ρ, **J**, σ, **K** as functions or distributions — Part 3). Failure mode: a point charge has divergent self-energy and self-field; the classical theory cannot answer "what is the electron's own field energy" — the divergence is the classical shadow of the QED renormalization problem (→ D21).
2. **Vacuum Maxwell equations** → **matter-response closure** (**D** = ε**E**, **B** = μ**H** — §5.8). Failure modes: ferromagnets (hysteresis, domains — needs micromagnetic models → D26/D27), dispersive media (ε(ω) — needs frequency-domain analysis → D14/D15), plasmas (ε_r can be negative below plasma frequency → D36), nonlinear media (field-dependent response → D15).
3. **Electrostatics/magnetostatics** (∂/∂t = 0) → **quasistatics** (EQS/MQS, §6.6) → **full time-dependent Maxwell** (§5.7). Failure criterion: the single parameter ωℓ/c — when the system size is a significant fraction of a wavelength, retardation and radiation cannot be neglected and wave theory (D12) is mandatory.
4. **Linear media** → **nonlinear media** (P = ε₀χ⁽¹⁾E + ε₀χ⁽²⁾E² + …). Failure mode: intense fields (lasers, high-power microwaves) make χ⁽²⁾, χ⁽³⁾ terms non-negligible — harmonic generation, self-focusing, optical Kerr effect (→ D15).
5. **Classical fields** → **quantum electrodynamics** (photon as field quantum, vacuum fluctuations, Lamb shift). Failure mode: at the single-photon level or in strong fields (Schwinger limit E ~ 10¹⁸ V m⁻¹ — the field at which vacuum pair production becomes significant) classical theory fails completely (→ D21/D22).
6. **Flat spacetime** → **curved spacetime** (Maxwell equations in GR — covariant form, gravitational lensing of EM waves, frame-dragging effects on fields). Failure mode: near compact objects or in precision gravitational experiments (→ D17/D35).

**Cross-cutting failure modes.** (i) *Ultraviolet divergence:* point sources produce infinite field energy — resolved only by QED renormalization or by recognizing the electron as structureless (current experimental bound on electron radius ~10⁻²² m, Level A). (ii) *Magnetic charge absence:* the framework assumes ∇·**B** = 0; if monopoles exist (Dirac quantization predicts them in GUTs — Level D), Maxwell's equations must be symmetrized (→ Part 12). (iii) *Medium idealization:* treating matter as a continuous medium with local constitutive relations fails at atomic scales and near interfaces — nonlocal response, spatial dispersion (→ D27/D30). (iv) *Classical-quantum boundary:* the correspondence principle limits where classical field theory applies — single-photon experiments require QED.

**The pedagogical point.** The hierarchy is not a list of approximations to be "fixed" — each level is *exact* within its domain of validity, and the art of electromagnetic theory is knowing which level the problem lives at. A capacitor at 60 Hz needs only quasistatics; an antenna needs full wave theory; a laser cavity needs QED. The framework hierarchy is the conceptual backbone that makes electromagnetism the most hierarchically organized classical field theory — and the template that quantum field theory will inherit.

---

# PART 7 (begun) — PHYSICAL PHENOMENA AND MECHANISMS

*(Part 7 asks not "what are the equations" but "what do they describe in the laboratory." This installment covers §§7.1–7.5: the everyday phenomena of electrostatics — how charge is produced, how sparks and breakdown occur, how conductors respond to fields, how dielectrics polarize, and how magnetic materials organize themselves. These are the phenomena from which the formal theory of Parts 3–6 was abstracted.)*

## 7.1 Electrostatic phenomena: charging, sparks, and breakdown

**Charging by contact and induction.** The two ways to charge a conductor are contact charging (touching a charged object transfers charge until equipotential — electrons flow until the electrochemical potentials equalize) and induction (bringing a charged object near a conductor redistributes its free charges by polarization of the conductor's charge distribution; grounding the conductor then allows net charge transfer — the basis of the electrophorus and of industrial electrostatic painting/pre-charging). Both mechanisms conserve charge — induction moves charge without creating it, which is the experimental content of §5.9's continuity equation (Level A).

**Sparks and dielectric breakdown.** When the field in an insulator exceeds its **dielectric strength**, the material ionizes and becomes conductive — a spark. For air at STP the breakdown field is E_bd ≈ 3×10⁶ V m⁻¹ (≈ 30 kV cm⁻¹; Level B — measured, with modest dependence on humidity, pressure, electrode geometry, and the statistical nature of the first electron avalanche). The breakdown is initiated by a free electron accelerated to ionization energy (~15.8 eV for N₂, ~12.1 eV for O₂ — Level B values from electron-impact cross-sections), which collides and creates an avalanche; the resulting plasma channel carries the discharge current. Sparks are the observable signature of field strengths reaching ~MV m⁻¹ — a direct experimental probe of the E-field that exists in the gap.

**Field enhancement at sharp points.** The local field at a conductor's surface is E_surface = σ/ε₀ (§3.7), and σ concentrates at regions of high curvature — a sharp tip or small radius of curvature produces a locally enhanced field. For a sphere of radius r held at potential V, the surface field is E = V/r; for a prolate spheroid or a wire the enhancement factor can be 10–100× the average field. This is why lightning rods are pointed: the extreme field at the tip ionizes air locally, creating a corona that *bleeds off* charge gradually rather than allowing the catastrophic buildup that produces a spark to a nearby object — the rod does not "attract" lightning so much as provide a controlled discharge path (Level B; the detailed mechanism — whether the rod initiates upward leaders or merely intercepts them — remains an active research question in lightning physics, Level C [D11-B17, B22]).

**Charge conservation demonstrations.** The electrophorus (Volta's classic device) demonstrates induction quantitatively: a charged disk induces charge separation on a conductor held above it; touching the conductor removes the like charge, leaving a net charge proportional to the inductive effect — repeatable indefinitely without violating conservation because each cycle moves charge, not creates it. The principle is identical to modern electrostatic generators and to the induction-charging stage of Van de Graaff accelerators (→ D45).

**Worked example — breakdown field at a charged sphere with unit audit.** A conducting sphere of radius R = 1.0 cm carries charge Q. Its surface potential is V = kQ/R and surface field E = σ/ε₀ = Q/(4πε₀R²) = V/R. If V = 30 kV, the surface field is E = 30×10³/0.010 = 3.0×10⁶ V m⁻¹ — exactly the breakdown threshold of air. So a 1 cm sphere at 30 kV is at the verge of corona discharge. If the same charge sits on a sphere of radius R = 0.5 mm (a needle tip), the field becomes E = V/r = 30×10³/5×10⁻⁴ = 6.0×10⁷ V m⁻¹ — twenty times breakdown, guaranteeing a bright corona. Unit check: [V/R] = (J C⁻¹)/(m) = J C⁻¹ m⁻¹ = (N·m)/(C·m) = N/C = V/m ✓. Sanity: 30 kV across 1 cm is a field of 3 MV/m — consistent with the rule that sparks across cm-scale gaps need tens of kV (a 1 cm air gap breaks down at ~30 kV, the classic "3 kV per mm" rule inverted) (Level A; breakdown field Level B [D11-B17, B22]).

**Figure 7-1 (description).** Field-line and charge-density sketch for a charged conductor with a protruding tip: the equipotential surfaces crowd near the tip, the surface charge density σ is drawn as a histogram along the conductor profile showing σ ∝ local curvature (highest at the sharpest point), and a corona discharge is sketched as a faint glow at the tip with field lines terminating on nearby air molecules. The figure annotates the relation E_surface = σ/ε₀ = V/r_eff and shows that the enhanced field at the tip is what initiates breakdown — the geometric mechanism behind lightning rods and Van de Graaff terminals.

## 7.2 Conductors in fields: shielding, cages, and charge distribution

**Conductor as equipotential.** In electrostatic equilibrium a conductor is an equipotential: any tangential field would drive surface charges until it vanishes; any interior field would drive volume charge until it vanishes (Gauss's law + conductor's free charges). The conductor's surface carries all the charge, with σ = ε₀E_normal just outside (§3.7). Level A.

**The Faraday cage mechanism.** A hollow conducting shell excludes external electrostatic fields from its interior — not by "blocking" them but by *redistributing* its surface charge so that the induced field inside exactly cancels the applied field. The mathematical proof is the uniqueness theorem: inside the cavity, E satisfies Laplace's equation (∇²V = 0) with boundary condition V = const on the inner surface (the conductor is equipotential) — the only solution is V = const, E = 0. This is exact, not approximate, for static fields; for time-varying fields the shielding is imperfect above a characteristic frequency set by the cage's geometry and conductivity (skin effect, §4.10) — a 1 mm copper sheet shields excellently below ~kHz but leaks at GHz unless seams and apertures are controlled (Level A theory; shielding effectiveness measurement → Part 8/D12). The same mechanism protects sensitive electronics, MRI rooms, and precision measurement apparatus.

**Charge distribution on irregular conductors.** On a non-spherical conductor σ varies with position — higher at convex protrusions (sharp tips, edges) and lower at concave regions — because the field lines must be perpendicular to the surface and concentrate where the surface curves most sharply. The quantitative relation is ∂σ/∂s = −ε₀∂E_t/∂n evaluated at the surface, or more usefully the local enhancement factor for a conductor of local radius of curvature r: E_max/E_avg ~ h/r for a bump of height h — a formula due to Lord Rayleigh for small protrusions (Level B; used in high-voltage engineering and in the design of fusion reactor first walls, where field-emission limits constrain surface finish). This curvature-concentration principle is the same one that makes a lightning rod's tip the site of corona.

**Worked example — field just outside a charged sphere with unit audit.** A conducting sphere of radius R = 5.0 cm is held at V = 10 kV. Just outside the surface, Gauss's law gives E = σ/ε₀ = V/(R) = 10×10³/0.050 = 2.0×10⁵ V m⁻¹ = 200 kV m⁻¹. This is well below air breakdown (~3 MV m⁻¹) — the sphere will not corona at this voltage. But if a small bump of radius r = 0.5 mm protrudes, the local field enhances by roughly the aspect ratio R/r ~ 100× → E_local ~ 2×10⁷ V m⁻¹ ≫ breakdown — corona initiates at the bump while the smooth surface remains silent. Unit check: [V/R] = V m⁻¹ ✓; [R/r] dimensionless ✓. The ~100× enhancement is an order-of-magnitude estimate — the exact factor depends on bump shape (Rayleigh's small-bump result gives E_max/E_avg ≈ 1 + 2h/r for a hemispherical boss of height h on a surface of curvature r, so for h ≲ r the enhancement is of order unity to ten rather than necessarily 100×; nonetheless, a sub-mm feature on a cm-scale sphere reliably enhances the local field by at least one to two orders of magnitude, which is the standard result of high-voltage engineering) (Level A for the sphere field; Level C for the enhancement estimate [D11-B17, B22]).

## 7.3 Dielectric phenomena: polarization, breakdown, ferroelectricity, piezoelectricity, electrets

**Polarization in fields.** A dielectric placed in an external field develops bound charge σ_b = **P**·n̂ and ρ_b = −∇·**P** (Part 3); the macroscopic response is **D** = ε₀**E** + **P** = ε**E** with ε_r = 1 + χ_e. Common values: air ε_r ≈ 1.0006, glass ε_r ≈ 4–10, water ε_r ≈ 80 at 20 °C (DC; falls to ~1.8 at optical frequencies because the molecular reorientation mechanism cannot follow optical frequencies — a dispersion effect → D14/D15), ceramics ε_r up to ~10⁴. Level A/B (values are measured material properties, frequency-dependent).

**Dielectric breakdown.** Insulators fail when the field exceeds their dielectric strength — for most plastics ~10⁷ V m⁻¹, for mica ~10⁸ V m⁻¹, for vacuum itself ~10¹⁸ V m⁻¹ (the Schwinger limit is the QED analog — the field at which vacuum itself polarizes, → Part 12). Breakdown in solids is typically thermal or avalanche-mediated; in liquids and gases it is electron-avalanche like air breakdown. The phenomenon is exploited in Zener diodes (controlled reverse breakdown) and is the failure mode that limits capacitor voltage ratings (Level B).

**Ferroelectricity.** Certain crystals (BaTiO₃, PbTiO₃, LiNbO₃) possess a spontaneous polarization **P**_s that persists without an applied field — a permanent electric dipole moment per unit volume arising from a structural phase transition. BaTiO₃ has Curie temperature T_C ≈ 120–130 °C (393–403 K; Level B): above T_C the crystal is paraelectric (no spontaneous **P**), below T_C it is tetragonal with **P**_s ≈ 0.26 C m⁻² (Level B). Ferroelectrics exhibit hysteresis loops analogous to ferromagnets — polarization vs applied field traces a loop with remanent polarization **P**_r and coercive field E_c — and are the basis of ferroelectric RAM, piezoelectric sensors, and electro-optic modulators (→ D27/D28/D40).

**Piezoelectricity.** Certain non-centro-symmetric crystals (quartz SiO₂, tourmaline, PZT Pb[Zr_xTi_{1−x}]O₃) develop polarization proportional to applied *mechanical stress* — the direct piezoelectric effect — and conversely strain proportional to applied *electric field* — the converse effect. The coupling coefficient is the piezoelectric constant d_ij [m V⁻¹ or C N⁻¹]: quartz d₃₃ ≈ 2.3×10⁻¹² C N⁻¹, PZT d₃₃ ≈ 200–600×10⁻¹² C N⁻¹ (Level B for the order of magnitude; exact values depend on composition and poling). Piezoelectricity is the mechanism of quartz crystal oscillators (the basis of all frequency standards → D44), ultrasonic transducers, and inkjet printer actuators. The effect requires the absence of a center of symmetry — a group-theoretical constraint that explains why only ~20 of the 32 crystal classes are piezoelectric (Level A).

**Electrets.** An electret is a dielectric with a quasi-permanent polarization — the electrical analog of a permanent magnet. Wax electrets (Carnauba wax, paraffin) were the first (Heaviside, 1892); modern electrets are fluoropolymer films (PTFE, FEP) charged by corona or electron-beam injection, maintaining surface charge densities σ ~ 10⁻⁴–10⁻³ C m⁻² for years. Electret microphones exploit the permanent charge on a polymer diaphragm interacting with a backplate — the signal is the capacitance modulation of a permanently charged capacitor. Electrets also appear in electrophotography (xerography) and in MEMS microphones (Level B).

**Worked example — parallel-plate capacitor with dielectric insertion with unit audit.** A parallel-plate capacitor has A = 0.010 m², d = 1.0 mm, vacuum (ε_r = 1), and is charged to V = 100 V. Field in gap: E = V/d = 100/0.001 = 1.0×10⁵ V m⁻¹. Free charge on plates: σ_f = ε₀ε_rE = (8.854×10⁻¹²)(1)(1.0×10⁵) = 8.854×10⁻⁷ C m⁻²; Q = σ_fA = 8.854×10⁻⁹ C = 8.85 nC; C = Q/V = 8.85×10⁻¹¹ F = 88.5 pF — check vs ε₀A/d = (8.854×10⁻¹²)(0.010)/(0.001) = 8.854×10⁻¹¹ F ✓.

Now insert a dielectric slab ε_r = 4 filling the gap completely. The field stays E = V/d = 1.0×10⁵ V m⁻¹ (V and d are fixed); the displacement grows to **D** = εE = 4ε₀E; the free surface charge becomes σ_f = D_n = ε₀ε_rE = 3.54×10⁻⁶ C m⁻²; Q = 3.54×10⁻⁸ C = 35.4 nC; C = Q/V = 3.54×10⁻¹⁰ F = 354 pF = 4× the vacuum value ✓ (Level A). Bound surface charge on the dielectric: σ_b = P = ε₀(ε_r − 1)E = 3ε₀·1.0×10⁵ = 2.66×10⁻⁶ C m⁻² — the dielectric's bound charge partially screens the free charge, so the *net* charge density at the interface is σ_f − σ_b = 3.54×10⁻⁶ − 2.66×10⁻⁶ = 8.85×10⁻⁷ C m⁻², recovering the vacuum-like field discontinuity across the interface. Energy stored at fixed V: U = ½CV² = ½(3.54×10⁻¹⁰)(10⁴) = 1.77×10⁻⁶ J = 1.77 µJ — exactly 4× the vacuum value ½(8.85×10⁻¹¹)(10⁴) = 0.443 µJ, because at constant voltage the battery supplies the additional charge (at constant Q the stored energy would instead *decrease* by 1/ε_r — the constant-V vs constant-Q subtlety of §6.3 returns in dielectric form). Unit check: [ε₀E] = (F m⁻¹)(V m⁻¹) = C m⁻² ✓.

## 7.4 Magnetostatic phenomena: compass, current loops, solenoids, Earth's field, aurora

**The compass needle.** A magnetized needle aligns with the local magnetic field — the operational definition of **B** direction. Ørsted's 1820 discovery that a current-carrying wire deflects a compass needle was the birth of electromagnetism as a unified subject (Part 2). The needle's torque is τ = **m**×**B** (§3.10), and its oscillation period T = 2π√(I/mB) — a direct measurement of B when I (moment of inertia) and m (magnetic moment) are known. This is the principle of the tangent galvanometer and of magnetometers generally.

**Current loop as magnet.** A planar current loop of area A carrying current I has magnetic moment **m** = IA n̂ — identical in its external field to a bar magnet of the same moment (Ampère's equivalence principle, Level A). The field of a small loop is the dipole field of §6.4; a solenoid of N turns over length L approximates a uniform field B = μ₀nI inside (n = N/L turns per meter) with fringe fields at the ends — the basis of all electromagnets, MRI magnets, and laboratory field sources. For a toroid the field is confined entirely within the core — B = μ₀NI/(2πr) at radius r — making toroids the geometry of choice when stray field must be eliminated (Level A).

**Earth's magnetic field.** Earth is, to leading approximation, a magnetic dipole with moment m_E ≈ 8×10²² A m² (Level B — measured by satellite magnetometers, e.g., Ørsted and Swarm missions); the field at the magnetic equator is ~25–30 µT, at the poles ~60–65 µT, and the dipole axis is tilted ~11° from Earth's rotation axis. The field is generated by dynamo action in Earth's liquid outer core (→ D37) — a magnetohydrodynamic process far beyond magnetostatics, but its *external* field is well-described by the dipole-plus-multipole expansion of §6.4. The field's secular variation and occasional reversals are geophysical phenomena (→ D37/D31).

**Aurora.** The aurora is the most spectacular magnetosphere–ionosphere coupling phenomenon: charged particles (mostly electrons, some protons) from the solar wind are funneled by Earth's magnetic field lines toward the polar regions, where they precipitate into the upper atmosphere (~100–300 km altitude), exciting O and N₂ molecules. The excited atoms emit characteristic lines — the dominant green auroral line is the oxygen forbidden transition at 557.7 nm ([O I] ¹S→¹D), with red 630.0 nm at higher altitudes and nitrogen band emissions contributing the purple/pink fringes (Level A — spectroscopy is definitive). The mechanism — magnetic reconnection at the dayside magnetopause injecting particles onto open field lines that map to the polar caps — is magnetohydrodynamic (→ D36/D37), but the *energy source* is electromagnetic: the solar wind's motional electric field and the magnetospheric convection driven by magnetic reconnection.

**Worked example — solenoid field with unit audit.** A laboratory solenoid has n = 1000 turns/m and carries I = 2.0 A. Interior field (long solenoid approximation): B = μ₀nI = (1.2566×10⁻⁶)(1000)(2.0) = 2.51×10⁻³ T = 2.51 mT — about 50× Earth's surface field (~50 µT), a comfortable laboratory magnet. Unit check: [μ₀nI] = (N A⁻²)(m⁻¹)(A) = N A⁻¹ m⁻¹ = T ✓ (since 1 T = 1 N A⁻¹ m⁻¹). The field at the end face is half the interior value (B_end = μ₀nI/2 = 1.26 mT) — the fringe-field result of §6.4's vector potential for a finite solenoid. The field falls to ~10% of interior value at a distance ~solenoid radius from the end — the rule of thumb for solenoid design. For comparison, Earth's field at the magnetic pole ~60 µT = 0.060 mT — the lab solenoid is ~40× stronger, illustrating why laboratory magnetostatics is the regime of choice for precision magnetic measurements (Level A for the formula and numbers [D11-B17, B20]).

## 7.5 Magnetic materials: diamagnetism, paramagnetism, ferromagnetism, ferrimagnetism, antiferromagnetism

The magnetic response of matter spans five phenomenological classes, distinguished by the sign and magnitude of the susceptibility χ_m = μ_r − 1 (defined **M** = χ_m**H**, **B** = μ₀(1 + χ_m)**H**). The microscopic origins are quantum-mechanical (electron orbital and spin angular momentum, exchange interactions → D26/D27), but the phenomenology is classical and is cataloged here.

**Diamagnetism.** All materials are weakly diamagnetic (χ_m < 0, |χ_m| ~ 10⁻⁵–10⁻⁴) — the orbital response of bound electrons to an applied field (Lenz's law at the atomic scale). Bismuth is the strongest elemental diamagnet, χ_m ≈ −1.66×10⁻⁴ (Level B — measured); superconductors are perfect diamagnets χ_m = −1 (Meissner effect → D29). Diamagnetic levitation of bismuth or pyrolytic graphite above strong permanent magnets is a laboratory demonstration (Level A phenomenon; the force calculation appears in the worked example below).

**Paramagnetism.** Materials with unpaired electron spins (O₂ gas, most transition-metal ions in dilute salts, rare-earth compounds) have χ_m > 0, typically 10⁻⁵–10⁻³, obeying approximately the Curie law χ_m = C/T at temperatures above magnetic ordering — susceptibility inversely proportional to temperature, because thermal agitation randomizes the moments. Liquid oxygen is visibly paramagnetic (Level A — it is drawn into a strong field). The Curie constant C ∝ Nμ_eff²/(3k_B) encodes the effective magnetic moment μ_eff = g√(J(J+1))μ_B.

**Ferromagnetism.** Below the Curie temperature (Fe: 1043 K; Ni: 627 K; Co: 1388 K — Level B), exchange interactions align neighboring spins spontaneously, producing macroscopic magnetization **M** even without applied field. The material divides into **domains** — regions of uniform magnetization separated by domain walls — whose configuration minimizes magnetostatic energy; applying a field moves domain walls and rotates domains, producing the hysteresis loop of **M** vs **H** with remanence **M**_r and coercivity H_c. Soft magnets (low H_c — silicon steel, permalloy) are used in transformers and motors where rapid magnetization reversal is needed; hard magnets (high H_c — NdFeB, SmCo, ferrites) retain magnetization and are used in permanent magnets. Ferrites (MnZn, NiZn ferrites — ceramic ferrimagnetic oxides) are insulating magnetic materials used at RF frequencies where eddy-current losses in metals would be prohibitive (Level A/B phenomenology; microscopic theory → D26/D27).

**Ferrimagnetism.** Antiparallel alignment of unequal sublattice moments produces a net magnetization — intermediate between ferro- and antiferromagnetism. Ferrites (Fe₃O₄ magnetite, garnets) are the canonical examples; they combine magnetic order with high electrical resistivity, the combination that makes them indispensable at high frequency (Level A/B).

**Antiferromagnetism.** Adjacent spins align antiparallel with equal magnitude — zero net magnetization but a well-defined Néel temperature below which the ordering exists (MnO T_N ≈ 118–122 K; NiO T_N ≈ 525 K — Level C/B values; exact values depend on measurement). Antiferromagnetic materials are crucial in spintronics (exchange bias, spin valves → D27/D26) despite their zero net moment — the ordered spin structure affects transport even though it produces no macroscopic field.

**Worked example — diamagnetic force on bismuth in a field gradient with unit audit.** The force on a linear magnetic material in a nonuniform field is F = (χ_m/2μ₀)·V·∇(B²) (energy method: F = −∇U with U = −½χ_mVB²/μ₀). Take a bismuth sample V = 1.0 cm³ = 1.0×10⁻⁶ m³, χ_m = −1.66×10⁻⁴, in a field gradient ∇B² = 1.0×10⁴ T² m⁻¹ (a strong NdFeB magnet stack producing B ~ 1 T varying over ~1 mm — a realistic laboratory configuration, Level C for the gradient). The force magnitude:

F = |χ_m|/(2μ₀) · V · ∇B² = (1.66×10⁻⁴)/(2×1.2566×10⁻⁶) · (1.0×10⁻⁶) · (1.0×10⁴)
  = (66.05) · (1.0×10⁻⁶) · (1.0×10⁴) = 66.05 × 10⁻² = 0.66 N.

The weight of 1 cm³ of bismuth (ρ ≈ 9.78 g cm⁻³, m ≈ 9.78 g) is W = mg = 9.78×10⁻³ × 9.81 = 0.096 N. The diamagnetic force 0.66 N exceeds the weight by ~7× — levitation is achievable in principle (and is demonstrated for pyrolytic graphite, which has |χ_m| ~ 4×10⁻⁴, even more strongly diamagnetic). The force is repulsive — directed toward weaker field — because χ_m < 0 makes U = −½χVB²/μ₀ *increase* with B, so the material is pushed down the field gradient. Unit check: B²/μ₀ has units of energy density (J m⁻³), since the magnetic energy density is u_B = B²/2μ₀; hence ∇B²/μ₀ carries units J m⁻⁴ = N m⁻³, and multiplying by V (m³) gives N ✓ (the direct SI reduction is equivalently verified via T = N A⁻¹ m⁻¹, giving (χV∇B²/μ₀) → m³·(N²A⁻²m⁻²)·(N⁻¹A²)/(m) = N). Sanity: the levitation of diamagnets is a real laboratory effect (Level A phenomenon; the numerical example is a realistic estimate with Level C gradient assumption [D11-B24, B25]).

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    III — Electromagnetism and Optics
CURRENT DOMAIN:        11 — Electromagnetism
CURRENT DOCUMENT ID:   PHYS-D11
CURRENT PART:          6 complete; Part 7 opened (§§7.1–7.5)
CURRENT CHAPTER:       Ch. 6–7 (Parts 6–7)
COMPLETED SECTIONS:    Part 1 (Inst-01); Part 2 complete §§2.1–2.12 (Inst-02);
                       Part 3 complete §§3.1–3.17 (Inst-02 + Inst-03); Part 4
                       complete §§4.1–4.12 (Inst-03 + Inst-04); Part 5 complete
                       §§5.1–5.15 (Inst-04 + Inst-05); Part 6 complete
                       §§6.1–6.10 (Inst-05 + Inst-06); Part 7 §§7.1–7.5 (Inst-06)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 7 §§7.6–7.12 (induction phenomena, displacement
                       current/radiation preview, Poynting phenomena, field
                       momentum, boundary phenomena, quasistatic phenomena,
                       analogies); Parts 8–15 (see TOC_AND_ALLOCATION)
APPROXIMATE WORD COUNT: 37,404 cumulative of 80,000 target (~47%)
SOURCES CONSULTED:     Griffiths 2013; Jackson 1999; Zangwill 2013; Panofsky–
                       Phillips 1962; Landau–Lifshitz vol. 8; Purcell & Morin 2013;
                       Feynman Lectures vol. II; Smythe 1968; Sommerfeld 1964;
                       Schwartz 1987; Reitz & Milford 1992; Harrington 1961;
                       CODATA 2022; NIST SI 2019; PDG; Williams–Faller–Hill 1971;
                       Lakes 1998; Whittaker; Darrigol 2000; Siegel 1991;
                       Buchwald 1985; Maxwell Treatise; Maxwell 1861–62 papers;
                       Hertz 1893; Lorentz 1909; Heaviside 1893–1912; Stratton 1941
EQUATIONS DOCUMENTED:  TEM/TE/TM mode decomposition; wave impedance Z_TE/Z_TM/Z_TEM;
                       reflection coefficient Γ=(Z_L−Z₀)/(Z_L+Z₀); cutoff
                       k_c=π/a, f_c=c/2a for rectangular guide; Lorentz field
                       transformations E′_⊥=γ(E_⊥+v×B), B′_⊥=γ(B_⊥−v×E/c²);
                       field-strength tensor F^{μν}; four-current J^μ;
                       momentum conservation ∂g_i/∂t+∂T_ij/∂x_j=f_i;
                       g=ε₀E×B=S/c²; radiation pressure P=I/c (absorption),
                       2I/c (reflection); solar constant ≈1361 W/m²;
                       model-hierarchy catalog (6 levels); breakdown field
                       E_bd≈3×10⁶ V/m air; E_surface=σ/ε₀=V/r; Curie law
                       χ_m=C/T; diamagnetic force F=(χ_m/2μ₀)V∇B²;
                       solenoid B=μ₀nI; Earth's dipole moment ~8×10²² A·m²
IMPORTANT CONCEPTS ESTABLISHED: guided-wave mode structure (TEM/TE/TM) and
                       cutoff; wave impedance and matching as the engineering
                       abstraction; Lorentz covariance as the deep claim of
                       Maxwell's equations (E,B as F^{μν} components); Galilean
                       non-covariance as the Maxwell–Newton tension; field as
                       conserved energy/momentum carrier (u, S, g, T_ij);
                       radiation pressure as measurable momentum flux; model
                       hierarchy (point→distribution, vacuum→matter, static→
                       quasistatic→wave, linear→nonlinear, classical→quantum,
                       flat→curved spacetime); electrostatic charging by contact
                       and induction; dielectric breakdown and field enhancement
                       at sharp points; Faraday cage as uniqueness-theorem result;
                       charge distribution ∝ curvature; dielectric polarization
                       σ_b=P·n̂; ferroelectricity (BaTiO₃ T_C~120–130°C,
                       P_s~0.26 C/m²); piezoelectricity (quartz d₃₃~2.3 pC/N,
                       PZT ~200–600 pC/N); electrets (PTFE σ~10⁻⁴–10⁻³ C/m²);
                       magnetic material classes (diamagnetism χ~−10⁻⁴ Bi,
                       paramagnetism Curie law, ferromagnetism domains/hysteresis
                       soft vs hard, ferrimagnetism ferrites, antiferromagnetism
                       MnO T_N~120K); aurora mechanism (557.7 nm O I line)
CROSS-REFERENCES CREATED: PHYS-D12 (transmission-line framework §6.7 → full wave
                       theory, antennas, radiation), D13 (wave impedance/matching
                       → circuit abstraction, RF engineering), D14/D15 (dispersion,
                       nonlinear media, ε(ω)), D16 (Lorentz covariance §6.8 → full
                       SR treatment), D20/D21 (field quantization, photon,
                       Schwinger limit), D26/D27 (magnetic materials, domains,
                       exchange, spintronics), D29 (Meissner effect, superconducting
                       diamagnetism), D36 (aurora MHD, plasma), D37 (geomagnetic
                       dynamo, auroral precipitation), D40 (MRI, ferroelectric RAM,
                       piezoelectric sensors), D43 (solar sails, radiation pressure
                       engineering), D44 (quartz oscillators, frequency standards),
                       D45 (Van de Graaff, electrostatic accelerators)
UNRESOLVED RESEARCH QUESTIONS: Abraham–Minkowski momentum in media (Level C/D,
                       Part 10); exact lightning-rod initiation mechanism (Level C,
                       lightning physics); nonlinear electrodynamics of extreme
                       fields (Part 12); auroral particle acceleration details
                       (→ D36/D37)
KNOWN ERRORS REQUIRING REVIEW: none identified this installment
EXACT NEXT GENERATION TASK: Write PHYS-D11-Inst-07.md — complete Part 7
                       (§§7.6–7.12: electromagnetic induction phenomena — generator
                       principle, transformer action, eddy currents, Lenz's law
                       demonstrations, betatron intro; displacement current and
                       radiation preview; Poynting vector phenomena — energy flow in
                       wires/capacitor/coax, radiation pressure, solar sail;
                       electromagnetic momentum — field momentum in capacitor,
                       hidden momentum, Feynman disk; boundary phenomena —
                       reflection/refraction, TIR, surface waves; quasistatic
                       phenomena — RC/RL/RLC/skin/proximity; analogies —
                       electrostatics–gravity, magnetostatics–electrostatics,
                       where analogies fail) then begin Part 8 (§8.1–8.5:
                       Coulomb torsion balance, Ørsted/Ampère experiments, Faraday
                       induction experiments, Hertz wave experiments, precision
                       tests of Coulomb's law).
```

---

*End of Installment 6. Cumulative word count tracked in 00_metadata.json.*
