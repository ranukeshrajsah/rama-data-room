---
title: "PHYSICS DOMAIN 11 — ELECTROMAGNETISM"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D11-electromagnetism/installments/PHYS-D11-Inst-02.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D11
department: "III — Electromagnetism and Optics"
domain_number: 11
domain_title: Electromagnetism
version: 1.1
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000 (cumulative across installments)"
actual_word_count: "5,466 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 2 (of 10 planned; see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Vector calculus (∇·, ∇×, ∇²); ordinary and partial differential"
---
# PHYSICS DOMAIN 11 — ELECTROMAGNETISM

```
DOCUMENT ID:            PHYS-D11
DEPARTMENT:             III — Electromagnetism and Optics
DOMAIN NUMBER:          11
DOMAIN TITLE:           Electromagnetism
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.1
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000 (cumulative across installments)
ACTUAL WORD COUNT:      5,466 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 2 (of 10 planned; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Vector calculus (∇·, ∇×, ∇²); ordinary and partial differential
equations; multivariable integration; Newtonian mechanics (PHYS-D01); elementary
mathematical physics (PHYS-D03 for special functions, Green's functions, distributions)
PRIMARY SUBJECTS:       Electric charge, currents, E and B fields, electrostatics,
magnetostatics, electromagnetic induction, Maxwell's equations, electromagnetic
energy and momentum, quasistatics, boundary conditions, gauge freedom
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D04, PHYS-D05, PHYS-D12, PHYS-D13,
PHYS-D14, PHYS-D15, PHYS-D16, PHYS-D21, PHYS-D27, PHYS-D29, PHYS-D36, PHYS-D37,
PHYS-D40, PHYS-D41, PHYS-D49
MATHEMATICAL REQUIREMENTS: Vector calculus, Gauss/Stokes theorems, Poisson/Laplace and
wave equations, separation of variables, Green's functions, distribution theory
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES:        Gilbert De Magnete (1600); Coulomb Mémoires (1785–1791);
Ørsted Annales (1820); Ampère Théorie (1826); Biot–Savart (1820); Faraday
Experimental Researches (1831–1851); Maxwell On Physical Lines of Force (1861–62);
Maxwell Treatise (1873); Hertz Untersuchungen (1890); Lorentz Theory of Electrons
(1909); Heaviside Electromagnetic Theory (1893–1912)
SECONDARY SOURCES:      Griffiths 2013; Jackson 1999; Zangwill 2013; Panofsky &
Phillips 1962; Landau & Lifshitz vol. 8; Purcell & Morin 2013; Feynman Lectures
vol. II; Whittaker; Darrigol 2000; Siegel 1991; Buchwald 1985
KNOWN LIMITATIONS:      Installments 3–10 pending; Parts 3–15 incomplete
NEXT INSTALLMENT:       PHYS-D11-Inst-03.md (Part 3 §3.x continued — magnetization,
currents, induction, energy/momentum, terminology table, misconceptions)
```

**Installment:** 02 · **Parts covered:** Part 2 §§2.9–2.12 complete (Hertz → modern era → controversies); Part 3 opened (concept entries §3.1–§3.x through multipole expansion) · **Evidence classification:** Levels A–E marked where relevant.

---

# PART 2 (concluded) — THE FIELD CONFIRMED AND TRANSFORMED, 1880–2026


![PHYS-D11 Electromagnetism: RC charge & RL current step response](assets/plots/rc_rl.png) <!-- asset:PHYS-D11-rc_rl.png -->
## 2.9 Hertz: the electromagnetic spectrum made real

Maxwell's equations were mathematically self-consistent but, in 1865, experimentally unconfirmed in their boldest prediction: that light is an electromagnetic wave and that other, invisible electromagnetic waves exist at other wavelengths. **Heinrich Hertz** (1857–1894) supplied that confirmation in a celebrated series of experiments at Karlsruhe, published in *Untersuchungen über die Ausbreitung der elektrischen Kraft* (1890) and translated as *Electric Waves* (1893) [D11-B14].

Hertz's apparatus was conceptually simple and technically demanding. A **spark-gap transmitter** — a high-voltage oscillating discharge between two spheres — produced rapid oscillations at frequencies of roughly 10⁸ Hz; a **resonant receiver** consisting of a wire loop with a spark gap could be tuned by adjusting its length, and the presence of received waves was detected by a faint spark. By systematically varying geometry, Hertz demonstrated:

- **Finite propagation**: waves traveled a measurable distance and could be blocked, reflected, and refracted by conductors and dielectrics — they were real propagating entities, not instantaneous action at a distance.
- **Finite velocity**: by interferometric and standing-wave measurements, Hertz obtained a wave speed "not sensibly different from that of light" — within the (large) experimental uncertainty of his apparatus, consistent with Maxwell's c = 1/√(μ₀ε₀) ≈ 3×10⁸ m s⁻¹ [D11-B14].
- **Polarization**: rotating the receiver loop extinguished the spark at certain orientations — the waves carried a transverse polarization, just as light does.
- **Reflection and refraction**: metallic reflectors and dielectric prisms acted on the waves as optics predicts.

Hertz did not pursue applications; he reportedly regarded his waves as a laboratory curiosity. The engineering transformation — radio, then radar, television, and the entire wireless spectrum — followed within a generation. Within physics, Hertz's work converted Maxwell's equations from an elegant hypothesis into an experimentally anchored theory; the electromagnetic spectrum, from radio to gamma rays, became a single family of phenomena distinguished only by wavelength. Roentgen's X-rays (1895), discovered by accident through cathode-ray tubes, were soon understood as the short-wavelength end of the same spectrum (the identification of X-rays as electromagnetic radiation was completed by the crystal diffraction experiments of von Laue, Friedrich, and Knipping in 1912).

A sober historiographical note: Hertz's role was decisive but not solitary. Maxwell had predicted the waves; Hertz built the first apparatus capable of generating and detecting them. The claim that Hertz "proved Maxwell's equations" is slightly overstated — his measurements confirmed wave propagation at light-like speed and polarization, and the detailed quantitative agreement (dispersion, impedance, antenna theory) accumulated over subsequent decades.

## 2.10 The electron theory: Lorentz, Larmor, and the microscopic foundation

Two smaller 19th-century threads deserve recording before the electron theory proper. First, **electromagnetic induction applied**: Wheatstone's bridge and the telegraph (1830s–40s) made circuits an engineering discipline; Kelvin's dimensional analysis and the telegraph-cable work forced precision in resistance, capacitance, and inductance — the metrological culture Maxwell himself drew upon. Second, the **quantitative theory of magnetostatics in media** (Poisson, Neumann, Thomson) had already shown that magnetization could be represented by equivalent currents — the Amperian picture that Lorentz would subsume. None of this changed the ontology; it prepared the ground.

Maxwell's macroscopic theory described fields and continuous charge and current densities. The second great transformation of electromagnetism came from giving charge and current a **microscopic** foundation: the electron.

The decisive experimental event was **J. J. Thomson's** measurement of the charge-to-mass ratio of cathode-ray "corpuscles" (1897): e/m ≈ 1.76×10¹¹ C kg⁻¹, nearly three orders of magnitude larger than any known atomic ion [D11-B15, B45]. Together with Millikan's oil-drop measurement of the elementary charge (1909–1913), this established that electricity is carried by discrete, subatomic particles — the electron — with charge e = 1.602176634×10⁻¹⁹ C (now exact by SI definition) [D11-B35]. Atomic structure itself became an electromagnetic problem: the Rutherford model (1911) placed electrons in orbit around a nucleus, and the stability and spectra of atoms demanded new physics — eventually quantum mechanics (PHYS-D20) and quantum electrodynamics (PHYS-D21).

**Hendrik Lorentz** (1853–1928) constructed the classical electron theory in a series of papers culminating in *The Theory of Electrons* (1909) [D11-B15]. Lorentz's framework, the **Lorentz electron theory**, treated matter as a collection of charged particles (electrons and ions) moving in vacuum, with Maxwell's equations holding in the interstitial space. Within this framework he:

- Formulated the force on a moving charge — the **Lorentz force** **F** = q(**E** + **v**×**B**) — as the fundamental interaction, unifying electrostatic and magnetic forces into a single velocity-dependent law.
- Explained the **Zeeman effect** (1896–97): the splitting of spectral lines in a magnetic field arises from the precession of atomic orbital angular momentum (and spin) in the magnetic field — the first direct evidence that atoms possess quantized internal angular momentum interacting electromagnetically with external fields.
- Explained **Stark effect** broadening/splitting (electric analogue) and derived the correct equations of motion for electrons in fields, including the theory of electrical conduction in metals (the Drude–Lorentz theory's ancestor).
- Derived **electromagnetic mass**: an accelerated charge carries an electromagnetic field momentum that increases its effective inertia — a classical precursor of mass–energy equivalence (E = mc² belongs formally to PHYS-D16, but its electromagnetic origin was already visible in Lorentz's theory) [D11-B15, B43].

**Joseph Larmor** (1857–1942) contributed the **Larmor precession** formula — the precession frequency ω_L = eB/2m of a magnetic moment in a field — and the classical theory of radiation by accelerated charges (the Larmor formula for dipole radiation), as well as early work on the electron theory of matter in *Aether and Matter* (1900) [D11-B16]. The Zeeman effect and Larmor precession became foundational tools: Zeeman spectroscopy measured atomic magnetic moments; Larmor precession underlies every nuclear magnetic resonance and MRI experiment (PHYS-D40).

The electron theory also exposed the limits of the classical framework. Classical electrodynamics predicts that an accelerated charge radiates continuously, losing energy — so a classical atom should collapse in ~10⁻¹¹ s. This catastrophic prediction was one of the direct motivations for quantum mechanics (Bohr's 1913 model patched it by fiat; proper resolution came with quantum electrodynamics, PHYS-D21) [D11-B43, B45].

## 2.11 The twentieth century: relativity, quantum theory, and the modern era

Four twentieth-century developments define the modern status of electromagnetism:

- **Special relativity (1905)**: Einstein's special theory showed that Maxwell's equations are **Lorentz-covariant** — they retain their form under Lorentz transformations — while Newtonian mechanics is not. The tension between Galilean mechanics and Maxwellian electrodynamics, long noted (Ampère's law is inconsistent with Galilean velocity addition), was resolved by relativity rather than by modifying electrodynamics. The full covariant formulation (PHYS-D16) shows that **E** and **B** are components of a single antisymmetric tensor F^{μν}; what one inertial observer calls a pure electric field, another may see as electric plus magnetic. The speed c appears in relativity as the invariant velocity — the same c that Maxwell computed from μ₀ε₀. Full treatment is deferred to PHYS-D16.
- **Quantum electrodynamics (1940s–50s)**: Dirac's relativistic electron theory (1928), followed by Feynman–Schwinger–Tomonaga QED, quantized the electromagnetic field: the photon is the quantum of the field, and electromagnetic interactions are mediated by photon exchange. QED achieves agreement with experiment to ~10 significant figures in quantities such as the electron anomalous magnetic moment — the most precise tests in all of physics [D11-B36]. Classical electromagnetism is recovered as the ℏ → 0 limit (correspondence principle). QED belongs to PHYS-D21; D11 stops at the classical boundary.
- **Plasma physics and high-energy-density regimes**: the 20th century's plasma (ionized gas) research — from Langmuir's coinage (1928) through magnetic confinement fusion programs — treats electromagnetism in conducting, magnetized media at scales where MHD and kinetic theory (PHYS-D36) replace simple circuit theory.
- **Modern metrology**: the 2019 SI redefinition fixed e and h exactly and made ε₀ and μ₀ **measured** quantities rather than definitional constants. μ₀ = 1.25663706212(19)×10⁻⁶ N A⁻² now carries a small experimental uncertainty; the historical value 4π×10⁻⁷ is retained only to ~10⁻¹⁰ relative precision [D11-B35, B37]. This is a subtle but important epistemic change: electromagnetism's vacuum constants are now determined experimentally through quantum electrical standards (the Josephson and quantum Hall effects, whose theoretical basis is QED). The engineering side of the century — radar (1930s), microwave electronics, lasers (1960, D15), semiconductor devices (D13), superconducting magnets (D29), fusion plasmas (D36) — all run on classical Maxwell equations at heart, even where quantum effects dominate the components.

## 2.12 Historical controversies and corrected myths

The history of electromagnetism contains several persistent disputes and misconceptions, worth recording honestly:

- **Action at a distance vs. contact action vs. field**: Coulomb's and Ampère's laws are instantaneous action-at-a-distance; Faraday's lines of force suggested a mediator; Maxwell's displacement current made the mediator dynamical. Whether the field is "real" or a bookkeeping device was debated well into the 20th century. The modern consensus (Level B): the field carries measurable energy, momentum, and angular momentum (Poynting vector, field momentum experiments, Casimir forces), so it is physically real — but "real" here means operationally measurable, not a mechanical medium. The **ether** question (was there a mechanical substratum?) was settled negatively by Michelson–Morley (1887) and Einstein's relativity: no ether is required, and none is detected [D11-B42, B43].
- **The displacement current's origin**: Maxwell introduced ∂**D**/∂t in 1861–62 through a vortex-and-idle-wheel mechanical analogy that was physically wrong even then. Darrigol and Siegel have shown the term arose from Maxwell's effort to satisfy charge conservation and energy bookkeeping in his mechanical model — the physics survived the model's death [D11-B43, B44].
- **Heaviside's vector notation**: Maxwell's *Treatise* used quaternions (20 equations); Heaviside (and independently Gibbs, for American audiences) recast the theory in vector calculus — ∇·, ∇×, ∇² — reducing it to four equations. Heaviside also identified the Poynting vector's precursor forms and made major contributions to transmission-line theory. The vector formulation is what the rest of this treatise uses [D11-B13].
- **Priority disputes**: induction was discovered by Faraday (1831) and Henry (1830, published later); the electromagnetic discovery belongs to Ørsted (1820), with Arago's Paris demonstration accelerating European work. Ampère's force law between current elements has multiple historically inequivalent formulations (Assis & Chaib 2013 document the variants); the Biot–Savart field formulation eventually superseded them because it is symmetric and yields a field. These disputes are documented rather than adjudicated here — they matter mainly as warnings against Whig-history simplification [D11-B34, B43].
- **"Two fluids vs one fluid"**: resolved decisively in favor of Franklin's single-fluid picture once the electron established charge as a signed scalar quantity; the "fluids" survive only as pedagogical metaphor.
- **The Abraham–Minkowski controversy** (flagged now; fully treated in Part 10 §10.10): when light propagates in a dielectric, the electromagnetic momentum density has two candidate forms — Abraham's **g** = **E**×**H**/c² and Minkowski's **g** = **D**×**B** — differing by a factor of n² for refractive index n. Both have experimental support in different configurations; the controversy, a century old, reflects genuine subtleties in assigning momentum between field and medium. It remains formally open in the sense that different experiments probe different momentum partitions; we flag it here and treat it honestly later [D11-B24].

---

# PART 3 — FUNDAMENTAL CONCEPTS AND TERMINOLOGY

*(Concept entries below follow the standard: definition → physical meaning → conditions/validity → mathematics → example → misconception. The TOC's fine-grained §3.x numbering is compressed here because Installment 3 will develop each concept to full depth; numbering resumes formally in Installment 3.)*

## 3.1 Electric charge — charge, quantization, conservation

**Charge** q is the intrinsic property of matter that sources and responds to the electric field. Post-1920s knowledge makes three facts Level A:

- **Quantization**: all observed free charge is an integer multiple of the elementary charge magnitude e = 1.602176634×10⁻¹⁹ C (exact by SI definition) [D11-B35]. Quarks carry fractional charges (±e/3, ±2e/3) but are confined; hadrons and all accessible matter are integer-charged.
- **Conservation**: charge is conserved in all known processes — total charge in any isolated system is constant. In local form: ∂ρ/∂t + ∇·**J** = 0 (the continuity equation), which Maxwell's equations themselves enforce (derivable by taking ∇· of Ampère–Maxwell).
- **Additivity and sign**: charge is a scalar, additive, and exists in two signs. Like signs repel, unlike attract.

**Mathematics**: discrete charges → charge density ρ(r,t) (C m⁻³); surface σ (C m⁻²); line λ (C m⁻¹); point charge → ρ = qδ³(r−r₀) distributionally. **Physical meaning**: charge is the conserved Noether charge of U(1) gauge symmetry — but that interpretation belongs to PHYS-D21/D22; classically it is simply the conserved scalar whose flux sources **E**. **Conditions**: classical electrodynamics assumes charge is a classical variable; quantization of charge is an empirical fact, not derived classically (Dirac's 1931 argument explains why charge quantization is *consistent* with a magnetic monopole — Level D theory, treated in Part 12). **Example**: charging a metal sphere by induction redistributes but never creates net charge — total q is fixed by electron excess/deficit. **Misconception**: "charge is created by friction" — friction separates charge; the total is conserved. Also: charge is not "mass of electricity" — the two-fluid vocabulary is dead.

## 3.2 Electric field **E**

**Definition**: **E**(r,t) is the force per unit charge on a stationary test charge: **F**_elec = q**E**. Units V m⁻¹ = N C⁻¹. For a point charge, **E** = (1/4πε₀) q/r² r̂ (worked example, Installment 1). **Physical meaning**: **E** is the fundamental field entity — it carries energy density ε₀E²/2 and momentum; it exists whether or not a test charge is present. Field lines begin on positive charge, end on negative (or close at infinity); density ∝ field magnitude; **E** is a polar vector. **Conditions**: defined operationally for test charges whose own field is negligible (q_test → 0 limit); in matter, **E** remains the microscopic average field. **Mathematics**: ∇·**E** = ρ/ε₀; ∇×**E** = −∂**B**/∂t; electrostatic **E** = −∇V. **Example**: uniform field between capacitor plates, E = V/d; field of an infinite line charge λ: E = λ/(2πε₀r) radial. **Misconceptions**: field lines are not physical objects (they are a visualization); "the field only exists where charges are" — wrong: fields propagate (Hertz) and self-sustain as waves. The direction of **E** at a point is the direction of force on a *positive* test charge — the sign convention that trips every beginner.

## 3.3 Electric potential V and voltage

**Potential**: because electrostatic ∇×**E** = 0, **E** = −∇V with V(r) = −∫_∞^r **E**·d**l**; **voltage** is V itself (or the difference ΔV between two points). Units: volt = joule per coulomb. **Physical meaning**: V is the work per unit charge needed to assemble the configuration; equipotential surfaces are perpendicular to field lines; V is defined up to an additive constant — a **gauge freedom** whose physical irrelevance is guaranteed because only ∇V = −**E** enters mechanics. **Conditions**: single-valued V requires path-independence — guaranteed in electrostatics (∇×**E** = 0); in time-dependent fields **E** has a curl and the scalar potential must be supplemented by the vector potential. **Mathematics**: Poisson ∇²V = −ρ/ε₀; superposition V = Σ k_e q_i/r_i. **Example**: V = k_e q/r for a point charge; inside a uniform sphere V = (k_e q/2R)(3 − r²/R²). **Misconceptions**: "voltage is a substance that flows" — charge flows; voltage is a difference. Absolute V is gauge-arbitrary; only voltage *differences* are measurable.

## 3.4 Electric flux Φ_E and Gauss's law

**Flux**: Φ_E = ∮_S **E**·d**A** through a surface S; open surfaces give flux, closed surfaces give net outward flux. **Gauss's law**: ∮_S **E**·d**A** = Q_enc/ε₀ — the flux through any closed surface equals enclosed charge over ε₀, independent of surface shape or external charges. **Physical meaning**: it is the integral form of ∇·**E** = ρ/ε₀ (Level A), i.e., **E** has sources but no sinks: field lines can only begin/end on charge. **Conditions**: exact for any closed surface in vacuum or matter (with care: in matter with polarizable media, apply to **D** for free charge, or to **E** for total including bound charge). Useful only with symmetry (spherical, cylindrical, planar); otherwise a constraint, not a calculational shortcut. **Mathematics**: ∮**E**·d**A** = ∫(∇·**E**)dV = (1/ε₀)∫ρ dV. **Example**: through a sphere radius r around a point charge, Φ_E = q/ε₀; through a cube, the same. **Misconception**: Gauss's law does not give **E** at a point — it gives total flux; symmetry is needed to extract **E**. A subtler point: Gauss's law alone cannot determine **E** because ∇×**E** = 0 (electrostatics) or −∂**B**/∂t (general) is a separate constraint — both equations together define the field.

## 3.5 Electric dipole **p**

**Definition**: two charges ±q separated by displacement **d** form a dipole with moment **p** = q**d** (C m); the dipole limit is |**d**| → 0 with q|**d**| fixed. A polarized dielectric is a continuum of such dipoles — **P** is the dipole-moment density, and bound surface charge σ_b = **P**·n̂ is literally the exposed end of an array of microscopic dipoles. **Dipole potential**: V = **p**·r̂/(4πε₀r²); **dipole field** on-axis E = (1/2πε₀)p/r³, equatorial E = −(1/4πε₀)p/r³ — both ∝1/r³, strictly faster than the monopole's 1/r², so at large distance the lowest nonvanishing moment dominates. **Torque** τ = **p**×**E** tends to align the dipole with the field; **energy** U = −**p**·**E** (minimum when aligned). Permanent molecular dipoles (water, ε_r ≈ 80) respond strongly and orientationally; induced dipoles (polarizability α) appear in any field. **Example**: a pair of ±1 nC charges 1 mm apart has p = 10⁻¹² C m; on the axis at r = 1 m, E ≈ 1.8×10⁻⁵ V m⁻¹ — small but nonzero. **Misconceptions**: "neutral objects produce no field" — a dipole is net-neutral yet produces a 1/r³ field; "the dipole moment is the separation" — it is charge × separation, a vector; torque does not change |**p**|, only its orientation.

## 3.6 Conductor, insulator, dielectric — and polarization **P**

**Conductors** (metals, electrolytes, plasmas): contain mobile charge carriers; in electrostatic equilibrium **E** = 0 inside, excess charge resides on the surface, and the interior is an equipotential. **Insulators**: no mobile carriers; field penetrates, polarization only. **Dielectrics**: insulators that polarize — microscopic dipoles align or induce, producing a **polarization density** **P** (C m⁻²), defined as dipole moment per unit volume. Bound (frozen-in) charge appears as surface density σ_b = **P**·n̂ and volume density ρ_b = −∇·**P**. **Auxiliary field**: **D** = ε₀**E** + **P**, which satisfies ∇·**D** = ρ_free — Gauss's law for free charge only. **Linear response**: **P** = ε₀χ_e**E** (χ_e susceptibility); **D** = ε**E**, ε = ε₀(1 + χ_e); relative permittivity ε_r = 1 + χ_e. **Electrostatic equilibrium in conductors** deserves emphasis because it generates the boundary conditions used throughout Parts 4–5: a conductor in an external field redistributes its mobile charge until the interior field vanishes; the surface charge density adjusts so that E_just-outside = σ/ε₀ n̂. Consequences: (i) cavity shielding — a closed conducting shell excludes static fields from its interior (the Faraday cage principle); (ii) charge on a conductor migrates to regions of high curvature, producing field enhancement at sharp points (the physics of lightning rods and corona discharge); (iii) a conductor need not be neutral — net charge can be placed on it, residing entirely on the surface.

**Conditions**: linear response holds for weak fields; ferroelectrics (e.g., BaTiO₃) show spontaneous **P** and hysteresis — beyond linear theory (→ D49/D15). **Mathematics**: ∇·**P** = −ρ_b; boundary σ_b = **P**·n̂. **Example**: water ε_r ≈ 80 — enormous polarization response. **Misconceptions**: "dielectric = insulator" is incomplete — all insulators polarize; "bound charge is real charge" — it is displaced charge, not free. The Clausius–Mossotti relation and local-field corrections are developed in Installment 3.

## 3.7 Magnetostatics: current, **B**, flux, Ampère, vector potential **A**

**Current**: charge in motion. **Conduction current** **J** (A m⁻²) in matter — drift of carriers superposed on thermal motion, **J** = Σ n_i q_i **v**_i averaged; **convection current** ρ**v** for moving charge distributions (a rotating charged sphere is a current source); **surface current** **K** (A m⁻¹) on conductors. Steady current satisfies ∇·**J** = 0 (no accumulation); time-dependent current obeys ∇·**J** = −∂ρ/∂t — the continuity equation. Current is measured in amperes; current density in A m⁻². The microscopic carrier picture conceals a classic misconception: electron drift velocities in a copper wire are ~mm s⁻¹ while signals travel at ~10⁸ m s⁻¹ — the *field* propagates at c, not the electrons.

**Magnetic field B**: defined by the Lorentz force on a moving charge, **F** = q**v**×**B**; units tesla (T = V s m⁻² = N s C⁻¹ m⁻¹). **B** is produced by currents (and intrinsic magnetic moments); it is a pseudovector (axial vector) — it reverses under coordinate inversion differently from **E**. **No magnetic monopoles** (Level A empirically): ∇·**B** = 0 always; field lines close on themselves — unlike **E** lines which begin/end on charge. **Magnetic flux** Φ_B = ∫**B**·d**A**; flux through a closed surface is identically zero.

**Biot–Savart law**: **B**(r) = (μ₀/4π)∫ **J**(r')×(r−r')/|r−r'|³ dV' — the magnetostatic analog of Coulomb's law; exact only for steady currents in vacuum (or with μ_r corrections in matter).

**Ampère's circuital law**: ∮_C **B**·d**l** = μ₀I_enc — the circulation of **B** around a loop equals μ₀ times enclosed current. Valid **only in magnetostatics**; for time-dependent fields it fails, and the displacement-current correction (∇×**B** = μ₀**J** + μ₀ε₀∂**E**/∂t) restores consistency with charge conservation — the pivot of Part 5.

**Vector potential A**: since ∇·**B** = 0, **B** = ∇×**A**; **A** defined up to the gauge freedom **A** → **A** + ∇χ. In Coulomb gauge (∇·**A** = 0) magnetostatics gives ∇²**A** = −μ₀**J**, so **A**(r) = (μ₀/4π)∫ **J**(r')/|r−r'| dV' — mathematically simpler than Biot–Savart and the route to multipole expansions. The Aharonov–Bohm effect (phases depending on ∮**A**·d**l** even where **B** = 0) is quantum (PHYS-D20); classically **A** is purely a computational device — though Part 10 shows its classical subtleties (hidden momentum, gauge invariance of physical quantities).

**Example**: infinite straight wire, B = μ₀I/(2πr) azimuthal; solenoid interior B = μ₀nI uniform. **Misconceptions**: "magnetic field lines are physical threads" — visualization only; "there are magnetic charges" — none observed (monopoles are Level D theory/speculation; searches in Part 12). Ampère's law without displacement current is not wrong — it is incomplete outside magnetostatics.

## 3.8 Magnetization **M**, auxiliary field **H**, magnetic dipole

**Magnetic dipole moment** **m**: a current loop of area a carrying current I has **m** = I**a** (direction by right-hand rule); equivalently, torque τ = **m**×**B**, energy U = −**m**·**B**. Atomic-scale moments arise from electron orbital motion and spin (spin is inherently quantum — classical treatment only approximates it).

**Magnetization** **M** (A m⁻¹): magnetic dipole moment per unit volume of material. Bound (Amperian) currents appear: volume **J**_b = ∇×**M**, surface **K**_b = **M**×n̂. **Auxiliary field** **H** = **B**/μ₀ − **M**, satisfying ∇·**H** = 0 (no magnetic poles) and ∇×**H** = **J**_free in magnetostatics. **Constitutive**: **M** = χ_m**H**, **B** = μ₀(1+χ_m)**H** = μ**H**; relative permeability μ_r = 1 + χ_m. Classes: **diamagnetic** (χ_m < 0, weak, universal — superconductors are perfect diamagnets, → D29); **paramagnetic** (χ_m > 0 small, Curie law); **ferromagnetic** (χ_m ≫ 1, domains, hysteresis, Curie temperature); antiferromagnetic and ferrimagnetic orderings (phenomenology here; microscopic theory → D27). **Conditions**: linear response fails for ferromagnets (hysteresis is inherently nonlinear) and near phase transitions. **Misconceptions**: "H is the real magnetic field" — **B** is the fundamental field (enters Lorentz force, flux quantization); **H** is a bookkeeping auxiliary field whose meaning is material-dependent.

## 3.9 Lorentz force, electromagnetic induction, displacement current

**Lorentz force law**: **F** = q(**E** + **v**×**B**) — Level A, the operational definition of both fields; on a current element d**F** = I d**l**×**B**. It is velocity-dependent and does no work via the magnetic term (q**v**×**B** ⟂ **v**); energy exchange is mediated by **E**.

**Electromagnetic induction**: a changing magnetic flux Φ_B through a circuit induces an EMF: ∮**E**·d**l** = −dΦ_B/dt (Faraday's law; Level A). Two distinct mechanisms — **motional EMF** (∮(**v**×**B**)·d**l**, flux change by geometry) and **transformer EMF** (∂**B**/∘t at fixed loop) — both captured by the same law; Lenz's law (sign) is energy conservation: induced currents oppose the flux change. This is the physics of every generator, transformer, motor, and induction heater.

**Displacement current**: Maxwell's term ∂**D**/∂t (vacuum: ε₀∂**E**/∂t) in Ampère's law. **Physical meaning**: a changing electric field generates magnetic field exactly as a real current does — measured experimentally in Hertz's apparatus and every capacitor-gap field calculation. It is what allows electromagnetic waves to exist and what makes Ampère's law consistent with charge conservation: taking ∇· of the Ampère–Maxwell equation gives ∂ρ/∂t + ∇·**J** = 0 identically, so charge conservation is *built into* Maxwell's equations rather than imposed on them. **Misconception**: it is not a mechanical current of charges — it is the field's own dynamics; in a charging capacitor the displacement current equals the conduction current in the leads, maintaining current continuity through the gap. The displacement current through a parallel-plate capacitor of area A and field rate Ė is I_d = ε₀AĖ — exactly equal to I = dQ/dt since Q = CV = ε₀AV/d.

## 3.10 Maxwell's equations, energy, momentum, gauge, boundaries, multipoles

**Maxwell's equations** (vacuum, SI):
∇·**E** = ρ/ε₀ (Gauss); ∇·**B** = 0 (no monopoles); ∇×**E** = −∂**B**/∂t (Faraday); ∇×**B** = μ₀**J** + μ₀ε₀∂**E**/∂t (Ampère–Maxwell). In matter with **D**, **H** as above: ∇·**D** = ρ_free, ∇·**B** = 0, ∇×**E** = −∂**B**/∂t, ∇×**H** = **J**_free + ∂**D**/∂t [D11-B12, B17, B20]. Each has precise conditions; full derivations and validity domains are Part 5.

**Poynting vector**: **S** = **E**×**H** (W m⁻²) — the electromagnetic energy flux density; Poynting's theorem ∇·**S** + ∂u/∂t = −**J**·**E** is local energy conservation with field energy density u = ½(ε₀E² + B²/μ₀) (vacuum). In matter, u and **S** acquire polarization/magnetization corrections (the Abraham–Minkowski subtlety again). **Field momentum**: momentum density **g** = ε₀**E**×**B** (vacuum). Fields carry both energy and momentum — decisive evidence they are physical entities (Level B). Angular momentum of fields likewise exists: a static configuration of charges and currents can possess net field angular momentum even when all mechanical angular momenta vanish — the Feynman disk paradox (charges on a disk, magnet below; on discharge the disk begins to rotate, the field's angular momentum having been stored electromagnetically).

**Gauge freedom**: potentials V and **A** are defined up to V → V − ∂χ/∂t, **A** → **A** + ∇χ, leaving **E**, **B** invariant. Physical predictions are gauge-invariant; gauge choice (Coulomb, Lorenz) is a computational convenience — full treatment Part 10 §10.8. **Boundary conditions**: at an interface, tangential **E** and **H** are continuous (absent free surface current); normal **D** jumps by σ_free; normal **B** is continuous; with surface currents, tangential **H** jumps by **K**×n̂. **Multipole expansion**: any localized source distribution produces, at large r, a superposition of multipole fields — monopole (∝1/r²), dipole (∝1/r³), quadrupole, octupole — formally expanded in spherical harmonics Y_{lm}. The l-th moment scales as (source size)^l and its far field as r^{−(l+2)}, so the lowest nonvanishing moment dominates: neutral matter speaks first through its dipole, symmetric charge distributions through quadrupoles. This is the vocabulary of atomic spectroscopy (s, p, d, f labels), antenna theory, and intermolecular forces (Keesom/Debye/London classification of molecular interactions — Level B phenomenology, microscopic detail in PHYS-D26/D49).

**Terminology distinctions (preview of the §3.16 table to come in Installment 3).** The concepts above generate recurring confusions worth fixing now:

| Pair | Distinction |
|---|---|
| Charge vs current | Charge is the conserved scalar (C); current is its flux (A = C s⁻¹). Static charge sources **E**; moving charge also sources **B**. |
| **E** vs **D** vs **P** | **E** is the fundamental field (force per charge); **P** is matter's response (dipole density); **D** = ε₀**E** + **P** is the auxiliary field whose divergence sees only free charge. |
| **B** vs **H** vs **M** | **B** is fundamental (Lorentz force, flux); **M** is matter's magnetic response (dipole density); **H** = **B**/μ₀ − **M** is auxiliary. |
| Scalar vs vector potential | V (scalar) and **A** (vector) are computational potentials; only their curls/gradients give fields. Gauge freedom: V → V − ∂χ/∂t, **A** → **A** + ∇χ. |
| Flux vs field | Flux is the surface integral; field is the local vector. Gauss's law links them. |
| EMF vs voltage | EMF is work per charge around a closed loop including non-electrostatic forces; voltage is the electrostatic potential difference. Equal for ideal sources, different in general. |
| Conductor vs dielectric vs semiconductor | Mobile carriers (yes/no/partial); response is surface-charge rearrangement vs polarization vs tunable conduction. |

**Worked example — energy in a capacitor's gap (preview of field energy).** Parallel-plate capacitor: plate area A = 0.01 m², separation d = 1 mm, V = 100 V in vacuum. E = V/d = 10⁵ V m⁻¹; energy density u = ½ε₀E² = ½(8.854×10⁻¹²)(10¹⁰) ≈ 4.43×10⁻² J m⁻³; total U = u·Ad = 4.43×10⁻⁵ J — matching ½CV² with C = ε₀A/d = 8.85×10⁻¹¹ F. This confirms the field-energy interpretation: the stored energy resides in the field in the gap, not on the plates (Level B).

**Figure 2 — The four-field structure of Maxwell's equations.** Schematic: charge/current sources ρ, **J** source **D**/​**E** divergences; changing **B** curls **E**; changing **D** plus **J** curls **H**/​**B**; **B** has no sources. Accompanies the vector-potential and Poynting-vector definitions above.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    III — Electromagnetism and Optics
CURRENT DOMAIN:        11 — Electromagnetism
CURRENT DOCUMENT ID:   PHYS-D11
CURRENT PART:          2 complete; Part 3 opened (concept layer)
CURRENT CHAPTER:       Ch. 2–3 (Parts 2–3)
COMPLETED SECTIONS:    Part 1 complete (Inst-01); Part 2 complete §§2.1–2.12
                       (Inst-02); Part 3 concept layer §§3.1–3.9 (compressed)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 3 depth pass (§3.x full entries: Clausius–Mossotti,
                       ferroelectrics, susceptibility classes detail, spherical-
                       harmonic multipoles, terminology table §3.16, misconceptions
                       §3.17 per TOC); Parts 4–15 (see TOC_AND_ALLOCATION)
APPROXIMATE WORD COUNT: ~9,800 cumulative of 80,000 target (~12%)
SOURCES CONSULTED:     Hertz 1890/1893; Lorentz 1909; Heaviside 1893–1912;
                       Larmor 1900; CODATA 2022; NIST SI 2019; PDG; Whittaker;
                       Darrigol 2000; Siegel 1991; Buchwald 1985; Assis & Chaib
                       2013; Griffiths; Jackson; Panofsky–Phillips; Landau–Lifshitz
EQUATIONS DOCUMENTED:  Biot–Savart (definition); Ampère's law (magnetostatic +
                       displacement-current form); Faraday's law; Lorentz force;
                       B = ∇×A; D = ε₀E + P; H = B/μ₀ − M; Maxwell's four
                       equations (vacuum + matter); Poynting vector and
                       energy density; boundary conditions stated; capacitor
                       energy worked example
IMPORTANT CONCEPTS ESTABLISHED: Hertz's experimental confirmation of EM waves;
                       Lorentz electron theory; Zeeman/Stark effects; Larmor
                       precession; Abraham–Minkowski controversy flagged;
                       QED boundary (→D21); plasma (→D36); superconductivity
                       (→D29); post-2019 SI μ₀ measured; charge quantization/
                       conservation; P, M bound charges/currents; D, H auxiliary
                       fields; gauge freedom; multipole expansion preview
CROSS-REFERENCES CREATED: PHYS-D12 (radiation/Williams comparison), D15 (nonlinear),
                       D16 (covariance), D18/D20/D21 (quantum), D26/D27 (materials),
                       D29 (superconductors), D36 (plasma), D40 (MRI/NMR via Larmor),
                       D45 (accelerators via Lorentz force), D49 (nonlinear media)
UNRESOLVED RESEARCH QUESTIONS: Abraham–Minkowski field momentum in media
                       (full treatment Part 10 §10.10); photon mass (Part 12)
KNOWN ERRORS REQUIRING REVIEW: TOC_AND_ALLOCATION Inst-02 estimate ~9,500 words
                       vs realized ~5,600 (user-specified range) — pacing differs;
                       Part 3 depth still owed in Inst-03 regardless.
EXACT NEXT GENERATION TASK: Write PHYS-D11-Inst-03.md — Part 3 §3.x completion:
                       dipole field/potential detail, spherical-harmonic multipoles,
                       conductor electrostatics (shielding, surface charge),
                       Clausius–Mossotti, magnetic susceptibility classes, hysteresis,
                       convection/conduction current, motional vs transformer EMF,
                       field energy/momentum/angular momentum detail, terminology
                       distinction table, misconceptions catalog. Then Part 4
                       §4.1–4.6 (vector calculus, integral theorems, Poisson/Laplace,
                       Green's functions, separation of variables) if word budget allows.
```
