---
title: "PHYSICS DOMAIN 11 — ELECTROMAGNETISM"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D11-electromagnetism/installments/PHYS-D11-Inst-03.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D11
department: "III — Electromagnetism and Optics"
domain_number: 11
domain_title: Electromagnetism
version: 1.2
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000 (cumulative across installments)"
actual_word_count: "6,002 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 3 (of 10 planned; see continuity record)"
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
VERSION:                1.2
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000 (cumulative across installments)
ACTUAL WORD COUNT:      6,002 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 3 (of 10 planned; see continuity record)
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
KNOWN LIMITATIONS:      Installments 4–10 pending; Parts 4–15 incomplete
NEXT INSTALLMENT:       PHYS-D11-Inst-04.md (Part 4 §4.7–4.12 + Part 5 §5.1–5.6:
multipole expansion math, distributions, circuit ODEs, PDE classification, complex
analysis, units; then the law-by-law statement of Coulomb, Gauss, Poisson, Biot–Savart,
Ampère, Faraday)
```

**Installment:** 03 · **Parts covered:** Part 3 completed in depth (§§3.5–3.17: multipoles, conductors, polarization theory, magnetization classes, currents, induction, field energy/momentum, terminology table, misconceptions); Part 4 opened (§§4.1–4.6: vector calculus, integral theorems, Poisson/Laplace, Green's functions, separation of variables, special functions) · **Evidence classification:** Levels A–E marked where relevant.

---

# PART 3 (completed) — FUNDAMENTAL CONCEPTS AND TERMINOLOGY

*(Installment 2 gave compressed previews of §§3.1–3.10. This installment develops the depth pass: full dipole and multipole structure, conductor electrostatics, polarization and magnetization theory, current taxonomy, induction mechanisms, field energy/momentum, the complete terminology table, and the misconceptions catalog — then opens Part 4.)*

## 3.5a Dipole field and potential in detail

The point-dipole potential is the first term of a multipole expansion that recurs throughout Part 4. For a dipole **p** at the origin,

V(**r**) = (1/4πε₀) **p**·**r̂**/r² = (1/4πε₀r³) **p**·**r**,

**E** = −∇V = (1/4πε₀r³)[3(**p**·**r̂**)**r̂** − **p**].

On the axis (θ = 0) the field is E = (1/2πε₀)p/r³ pointing along **p**; in the equatorial plane (θ = π/2) it is E = −(1/4πε₀)p/r³, antiparallel to **p**. The field is not radial: dipole field lines close on themselves, emerging from the positive lobe and re-entering the negative one. A useful decomposition writes **E**_dipole = **E**_∥ + **E**_⊥ where only the parallel component carries the 3cos²θ − 1 angular dependence; the perpendicular component is −sinθ/r³ times a constant.

**Torque and energy.** In an external field **E**, a dipole experiences τ = **p**×**E**, tending to rotate it into alignment, and U = −**p**·**E**. The torque vanishes only at θ = 0, π; the energy minimum at θ = 0 is stable for permanent dipoles. For *induced* dipoles **p** = α**E**, the energy is U = −½αE² — the factor ½ (absent for permanent dipoles) reflects that the induced moment must be *built* by the field: half the interaction energy goes into polarizing the molecule. This ½ is a classic point of confusion in dielectric energetics (see §3.17).

**Example — dipole pair vs. monopole dominance.** Two charges ±5 nC separated by 1 cm give p = 5×10⁻¹¹ C m. At r = 10 cm on the axis, E_dipole = 2p/(4πε₀r³) ≈ 9.0×10³ V m⁻¹, while a single +5 nC charge alone would give E = kq/r² ≈ 4.5×10⁶ V m⁻¹ — three orders of magnitude stronger. Neutral matter speaks softly: its electromagnetic signature at long range is generically dipolar or weaker. This is why screening and neutrality dominate electrostatic phenomena in matter, and why the dipole approximation — not the monopole — is the workhorse of intermolecular physics (van der Waals/Keesom/Debye forces are dipole–dipole and induced-dipole interactions; Level B phenomenology, microscopic theory in PHYS-D26).

## 3.6a Multipoles: spherical harmonics and the far-field hierarchy

The general localized charge distribution ρ(**r**′) produces, at an exterior point **r** with r > r′_max,

V(**r**) = (1/4πε₀) Σ_{l=0}^∞ Σ_{m=−l}^{l} [4π/(2l+1)] q_{lm} Y_{lm}(θ,φ)/r^{l+1},

with multipole moments

q_{lm} = ∫ ρ(**r**′) r′^l Y*_{lm}(θ′,φ′) d³r′.

Here Y_{lm} are the spherical harmonics — the eigenfunctions of angular momentum (the same functions that label atomic orbitals: s, p, d, f correspond to l = 0,1,2,3). The l-th multipole moment has dimensions of charge × length^l and falls off as r^{−(l+1)} in potential, r^{−(l+2)} in field. Three structural facts follow [D11-B17, B18]:

- **Orthogonality and independence**: the moments are independent projections; a distribution can carry arbitrarily many simultaneously. The expansion converges for r > r′_max and diverges inside the charge distribution — it is an exterior ("multipole") expansion, not a global solution.
- **Parity**: the l-th multipole has parity (−1)^l; only even-l or only odd-l interactions occur between two sources unless parity is broken. This underlies selection rules in spectroscopy (PHYS-D18/D20).
- **Gauges of origin**: the dipole moment depends on the choice of origin unless the net charge vanishes; quadrupole and higher moments are origin-independent only when all lower moments vanish. In practice one chooses the center of charge (monopole) or center of dipole (dipole).

**Cartesian multipoles** give the same physics in tensor form — monopole Q, dipole vector p_i, quadrupole tensor Q_ij — and are often more transparent for low orders; spherical harmonics become indispensable when l is large or when combining sources (the **addition theorem** for Y_{lm} expresses the potential of a translated source — essential for crystal lattices and antenna arrays). Magnetic multipoles are defined identically with **J** → the vector-potential analogue **A**(r) = (μ₀/4π)∫ **J**(r′)/|r−r′| dV′ expanded in the same harmonics; the magnetic dipole moment of a localized current distribution is **m** = ½∫ **r′**×**J** d³r′ — note the factor ½, which makes the formula origin-independent for ∇·**J** = 0.

**Example — quadrupole of a square.** Four charges +q at (±a, ±a) in the plane, with signs alternating (+ at (+a,+a), − at (−a,+a), − at (+a,−a), + at (−a,−a)) have zero net charge and zero dipole moment; the leading term is the quadrupole, whose potential on the axis falls as 1/r³ with angular factor (3cos²θ − 1)-type structure. This geometry — four alternating charges at square corners — is the standard quadrupole source in mass spectrometry and ion traps (PHYS-D45).

## 3.7a Conductors in electrostatic equilibrium — the full picture

Installment 2 stated the equilibrium conditions; here is the mechanism. A conductor contains mobile carriers. Place it in an external field **E**_ext: carriers drift until the field they themselves produce, **E**_ind, cancels **E**_ext everywhere in the interior — which requires ∇·**E** = 0 inside (no net charge density) and ∇×**E** = 0 with **E** = 0 as the unique regular solution. The induced surface charge σ is not arbitrary: it must satisfy σ = ε₀E_just-outside·n̂ at every point, and its total equals any net charge placed on the conductor. Three consequences deserve their own statement:

- **The Faraday cage is exact in electrostatics.** A closed conducting shell of any thickness, even a thin mesh (mesh spacing ≪ field-variation length), excludes static fields from its interior. There is no decay length — shielding is perfect for DC fields because mobile carriers have infinite time to rearrange. At AC frequencies the shield's effectiveness is set by skin depth and aperture diffraction (→ D12/D41); at optical frequencies metals reflect via the plasma response of their conduction electrons (→ D13/D26).
- **Field enhancement at sharp points.** Since E_just-outside = σ/ε₀ and σ must arrange so field lines leave the surface normally, curvature concentrates charge: on a conductor surface with principal radii of curvature R₁, R₂, σ ∝ E·(curvature), so field and charge density diverge as 1/√(radius) at a sharp tip (the exact result for a paraboloid tip is a logarithmic/elliptic-integral form; the physics is that geometric field lines crowd). This is why lightning rods are pointed, why corona discharge starts at sharp edges, and why high-voltage hardware rounds its corners [D11-B17].
- **Induced-charge problems are Dirichlet problems.** Finding σ on a conductor in an external field is mathematically identical to solving Laplace's equation outside with V = const on the conductor surface — the method of images and conformal mapping (§4.4, §4.11) are the tools. Worked example below.

**Worked example — point charge near a conducting plane.** Charge q at distance d above an infinite grounded conducting plane. The induced surface charge must make V = 0 everywhere on the plane. The method of images (§4.4) gives the exact result: replace the plane by an image charge −q at mirror position −d; the potential in the upper half-space is V = (q/4πε₀)[1/|**r**−**r**₀| − 1/|**r**−**r**′|] with **r**′ the mirror point. The field in the upper half-space is *identical* to that of two opposite charges ±q separated by 2d; the force on the real charge is therefore F = −q²/(16πε₀d²), attractive — the physical origin of van der Waals attraction between a polarizable molecule and a surface, and of image-charge effects throughout condensed matter. The induced surface charge density is σ(x,y) = −qd/(2πε₀(x²+y²+d²)^{3/2}) — integrable, total −q, concentrated within ~d of the foot of the perpendicular. (This is the standard textbook result [D11-B17, B21]; a full derivation via Green's function follows in §4.4.)

## 3.8a Polarization theory: from microscopic dipoles to **D**

The polarization density **P** = dipole moment per unit volume has a microscopic basis worth stating precisely. In a dielectric, three mechanisms produce **P**:

- **Electronic polarization** (~10⁻¹⁶ s response): the electron cloud of each atom displaces opposite the field, creating an induced dipole p = αE_local. Universal, present in all matter.
- **Ionic/vibrational polarization** (~10⁻¹³–10⁻¹² s): polar molecules or lattice ions displace relative to each other (e.g., NaCl lattice distortion).
- **Orientational polarization** (~10⁻¹⁰–10⁻⁹ s at room temperature): permanent molecular dipoles rotate toward the field. Strong but slow — this is why water's ε_r ≈ 80 collapses to ~5 at optical frequencies (microwave frequencies sit between orientational and vibrational response; the Debye relaxation spectrum is standard physical chemistry → D49).

**Linear response and susceptibility.** For weak fields each mechanism gives p_i = α_i E_local; the macroscopic result is **P** = ε₀χ_e**E** with χ_e = ε_r − 1. The **local field** E_local differs from the macroscopic **E**: a dipole sits in the cavity field of its neighbors. Three standard models — Lorentz cavity (spherical cavity: E_local = E + P/3ε₀), Onsager reaction field (for polar liquids), Clausius–Mossotti (virtual-cavity derivation for nonpolar media) — relate microscopic α to macroscopic χ_e [D11-B20, B21, B24].

**Clausius–Mossotti relation.** For a medium of polarizable particles with number density N and atomic polarizability α, the Clausius–Mossotti formula reads

(ε_r − 1)/(ε_r + 2) = Nα/(3ε₀).

Derivation sketch: a spherical cavity in polarized medium has depolarization field −**P**/3ε₀, giving E_local = **E** + **P**/3ε₀; summing dipole fields yields the relation. Its domain of validity is narrow — nonpolar, isotropic, weakly interacting media — and it fails spectacularly near ferroelectric transitions where ε_r diverges (the Lyddane–Sachs–Teller relation governs the corresponding lattice mode). The formula is historically important because it is one of the few places classical continuum theory makes a quantitative microscopic prediction [D11-B20].

**Ferroelectrics.** Below a Curie temperature, certain crystals (BaTiO₃, PbTiO₃, Rochelle salt) develop spontaneous polarization switchable by an applied field — a ferroelectric hysteresis loop in P vs E mathematically identical in form to the magnetic hysteresis of ferromagnets (§3.11a). Domains, domain walls, and switching dynamics are condensed-matter physics proper (PHYS-D49); classically they are just very large, switchable χ_e.

## 3.9a Magnetic materials in detail: susceptibility classes and hysteresis

Magnetization **M** responds to the auxiliary field **H** (not **B** — the distinction matters near ferromagnets where the two differ hugely). Classes, in order of response magnitude:

- **Diamagnetism** (χ_m < 0, |χ_m| ~ 10⁻⁵–10⁻⁶): Larmor precession of atomic orbital currents opposes the applied field — a purely quantum-orbital effect (the spin contribution is smaller); universal, present in every material including "nonmagnetic" ones. Superconductors are perfect diamagnets (χ_m = −1, Meissner effect → D29).
- **Paramagnetism** (χ_m > 0, ~10⁻⁵–10⁻³): permanent atomic moments align with **H**, opposed by thermal disorder. Curie's law χ_m = C/T for noninteracting moments; Curie–Weiss χ_m = C/(T − θ) with θ > 0 signals incipient ferromagnetic order.
- **Ferromagnetism** (χ_m ~ 10²–10⁵): exchange coupling locks neighboring spins parallel below T_C. Domains minimize magnetostatic energy; hysteresis is intrinsic — **M** vs **H** traces a loop with remanence M_r and coercivity H_c. Soft magnets (high μ_r, low H_c: transformer iron, permalloy) vs hard magnets (high H_c, large energy product: Nd₂Fe₁₄B, SmCo₅) is the central engineering classification. The microscopic theory — Heisenberg exchange, spin waves — is condensed-matter physics (PHYS-D27).
- **Antiferromagnetism** (χ_m small positive, peaks at Néel temperature) and **ferrimagnetism** (antiparallel unequal moments → net moment; ferrites Fe₃O₄, MnFe₂O₄ are the canonical example): ordered but nearly canceling; phenomenologically distinct from ferro- and paramagnetism.

**Hysteresis** deserves emphasis as a concept, not just a phenomenon: the M–H loop means the medium has memory; the area enclosed equals the energy dissipated per cycle (hysteresis loss, a major constraint in transformer and motor design). The **Preisach model** — representing hysteresis as a superposition of elementary two-state switching units — is the standard phenomenological model; more microscopic descriptions belong to D27. Linear constitutive relations **B** = μ**H** are valid only on the initial magnetization curve's low-field portion or as secant approximations; engineering "μ_r" for iron is not a constant but a curve — a fact students routinely miss.

**Demagnetizing fields.** A finite magnetized body produces its own demagnetizing field **H**_d = −N**M** with shape-dependent demagnetizing factor N (N = 1/3 for a sphere, → 1 for a thin film normal to the plane, → 0 for a long rod along its axis). This makes the internal **B** depend on sample geometry, not just material — why the same iron is "magnetic" as a bar magnet and nearly paramagnetic as a thin film. Full treatment → §10.6.

## 3.10a Currents: taxonomy and the continuity equation

Current density **J** (A m⁻²) is the fundamental object; all circuit quantities derive from it. Types:

- **Convection current**: ρ**v** — charge carried by bulk motion of the charge distribution itself (a spinning charged sphere, an electron beam, a moving capacitor plate).
- **Conduction current**: Σ n_i q_i **v**_i — drift of carriers relative to the lattice (metals, electrolytes, plasmas, semiconductors). Microscopic drift velocity in copper at 1 A mm⁻² is ~0.1 mm s⁻¹ — signals propagate at field speed ~10⁸ m s⁻¹, not electron speed.
- **Displacement current**: ∂**D**/∂t — not charge motion at all; the field's own dynamics, but it completes the continuity of total current through capacitors and makes radiation possible.
- **Surface current** **K** (A m⁻¹): current confined to an interface — sheet currents on conductors, magnetization bound current **K**_b = **M**×n̂, and the effective surface current on perfect diamagnets/superconductors.
- **Polarization current** ∂**P**/∂t: time-varying polarization is a real current (it appears explicitly when the Ampère–Maxwell law is written for **E** rather than **D**; equivalently it is contained in ∂**D**/∂t = ε₀∂**E**/∂t + ∂**P**/∂t).

**Continuity equation.** Charge conservation in local form, ∂ρ/∂t + ∇·**J** = 0, is not an extra assumption in Maxwell's theory: taking the divergence of ∇×**H** = **J**_free + ∂**D**/∂t and using ∇·(∇×**H**) = 0 gives ∂ρ_free/∂t + ∇·**J**_free = 0 identically. Conservation is *built in* — a profound structural feature distinguishing Maxwell's theory from Newtonian mechanics, where momentum conservation is a derived consequence of translation invariance (Noether's theorem, PHYS-D03/D16) rather than an identity.

**Example — RC circuit as field problem.** A charging capacitor is not "current stopping at the plates": conduction current in the wire equals displacement current in the gap at every instant, I = dQ/dt = ε₀A(dE/dt), with E = V/d and Q = CV. The circuit laws of D13 are the quasistatic shadow of this field-level current continuity (§6.6).

## 3.11a Electromagnetic induction: motional vs transformer EMF

Faraday's law ∮_C **E**·d**l** = −dΦ_B/dt unifies two physically distinct mechanisms:

- **Motional EMF**: the loop moves or deforms through a static **B**. The force q**v**×**B** on charges in the moving conductor does work; ∮(**v**×**B**)·d**l** = −dΦ_B/dt by the same flux argument. No electric field exists in the lab frame in the magnetostatic region — the EMF is magnetic-force work.
- **Transformer EMF**: the loop is fixed but **B**(t) changes. Faraday's law supplies an induced **E** with ∇×**E** = −∂**B**/∂t — a genuine electric field, not a force on moving charges.

The two are frame-dependent partitions of one relativistic effect: in the rest frame of a moving magnet, what was motional becomes transformer and vice versa — a preview of the E–B unity that special relativity will make exact (§6.8, D16). **Lenz's law** — the minus sign — is not an independent law but energy conservation: the induced current must oppose the flux change, else the induced current's own field would amplify the change, releasing unlimited energy. The quantitative statement: induced EMF drives current I; the mechanical power needed to move the conductor against the induced magnetic braking force equals I·ε — energy conservation in circuit form.

**Worked example — rotating loop in uniform B.** A rectangular loop (area a, N turns) rotates at angular velocity ω in uniform **B**. Flux linkage λ = NBa cos ωt; EMF = −dλ/dt = NBaω sin ωt = ε₀ sin ωt with ε₀ = NBaω the peak EMF — the operating principle of every AC generator (→ §9.2). At ω = 2π×50 s⁻¹, N = 100, B = 1 T, a = 0.01 m²: ε₀ ≈ 314 V peak. The factor N shows why real generators use many turns; the ω factor is why frequency is proportional to shaft speed.

## 3.13a Field energy, momentum, and angular momentum — the full accounting

**Energy.** The field energy density u = ½(ε₀E² + B²/μ₀) in vacuum follows from Poynting's theorem. In matter the correct general expression (Landau–Lifshitz vol. 8 [D11-B24]) includes material response terms; the Abraham–Minkowski ambiguity affects momentum more than energy. Capacitor and inductor examples in Installment 2 confirmed U = ½CV² = ½LI² — field energy, not plate charge, is the reservoir.

**Momentum.** Vacuum momentum density **g** = ε₀**E**×**B**. The canonical example: a charged parallel-plate capacitor at rest in a uniform **B** parallel to its plates carries field momentum p = ε₀∫**E**×**B** dV ≠ 0 while all mechanical momenta vanish. If the capacitor plates are then discharged through a wire, the stored field momentum must go somewhere — the capacitor recoils (the "hidden momentum" problem; full treatment §10.9). This gedankenexperiment, due to Shockley–James (1967), is one of the cleanest classical demonstrations that the field carries momentum independently of charges [D11-B24].

**Angular momentum.** The Feynman disk paradox: a charged ring/disk with a coaxial bar magnet. Initially the system is at rest; **E** (from charges) and **B** (from magnet) coexist only in the region between them, giving field angular momentum L_field = ∫ r×**g** dV ≠ 0 — while mechanical angular momentum is zero. When the magnet is demagnetized or the charges discharged, the disk begins to rotate: the field's angular momentum converts to mechanical rotation. Angular momentum conservation demands the field store exactly the compensating amount. This is a Level-A theoretical result (the experiment is effectively done in electromechanical systems and modern analogs) establishing that field angular momentum is as real as field energy [D11-B17, B24].

**Radiation reaction** (preview): an accelerated charge loses energy to radiation; the Abraham–Lorentz equation supplies the recoil force — a classical pathology (runaway solutions) resolved by QED (→ D21). Flagged here; detailed in Part 10.

## 3.16 Terminology distinctions — the complete table

| Pair | Distinction |
|---|---|
| Charge vs current | Charge is the conserved scalar (C); current is its flux (A). Static charge → **E** only; moving charge → **E** and **B**. |
| **E** vs **D** vs **P** | **E** is fundamental (force/charge, V m⁻¹). **P** is matter's dipole density (C m⁻²). **D** = ε₀**E** + **P** is auxiliary; ∇·**D** = ρ_free only. |
| **B** vs **H** vs **M** | **B** is fundamental (Lorentz force, flux, T). **M** is matter's moment density (A m⁻¹). **H** = **B**/μ₀ − **M** is auxiliary (A m⁻¹); ∇·**H** = 0. |
| Scalar vs vector potential | V (V) and **A** (Wb m⁻¹) are computational potentials; only −∇V and ∇×**A** give physical fields. Gauge: V → V − ∂χ/∂t, **A** → **A** + ∇χ. |
| Flux vs field | Flux Φ = ∫**F**·d**A** is a surface integral; field **F** is local. Gauss-type laws link them. |
| EMF vs voltage | EMF ε = ∮(**F**/q)·d**l** around a closed loop including non-electrostatic forces (chemical, mechanical); voltage ΔV is an electrostatic potential difference (path-independent only in electrostatics). Equal for ideal sources; differ in general. |
| Conductor vs dielectric vs semiconductor | Carrier mobility: yes/no/partial. Response: surface-charge rearrangement / polarization / tunable conduction. |
| Convection vs conduction vs displacement current | Charge bulk motion / carrier drift / changing field — all appear in ∇×**H** = total current + ∂**D**/∂t. |
| Motional vs transformer EMF | Flux change by loop motion (v×B work) vs by ∂B/∂t at fixed loop (induced E). Same law, different mechanism. |
| Electroquasistatics vs magnetoquasistatics | ωL/c ≪ 1 regimes: neglect displacement current (EQS) or neglect ∂B/∂t (MQS). |
| σ, σ_b, σ_free | Total, bound (polarization), and free surface charge densities; only σ_free enters ∇·**D** boundary condition. |
| ε₀ vs ε vs ε_r | Vacuum permittivity (measured, ~8.854×10⁻¹² F m⁻¹), absolute permittivity ε = ε₀ε_r, relative permittivity ε_r dimensionless. |
| μ₀ vs μ vs μ_r | Same structure; post-2019 μ₀ is *measured*, not exact (Level A). |
| Field energy vs circuit energy | u = ½(ε₀E² + B²/μ₀) is the local density; ½CV², ½LI² are its integrated forms for lumped elements. |
| Field momentum vs mechanical momentum | **g** = ε₀**E**×**B** (vacuum); total momentum conservation includes both — the Feynman disk resolution. |
| Biot–Savart vs Ampère | Field pointwise from currents vs circulation constraint; equivalent in magnetostatics, Ampère is the integral form. |

## 3.17 Common misconceptions — the catalog

Each entry: the error, why it persists, and the correction.

1. **"Field lines are physical objects."** They are a visualization convention — density ∝ magnitude, direction = field direction. Real objects: the field's energy, momentum, and measurable forces. Evidence: radiation pressure experiments, field momentum (Shockley–James).
2. **"Voltage is a substance that flows."** Charge flows; voltage is a potential difference. Water-in-pipe analogies fail at the displacement-current level — no charge traverses a capacitor gap, yet current is continuous.
3. **"Electrons move fast through wires."** Drift velocity ~10⁻⁴ m s⁻¹ in household wiring; the signal is the field propagating at ~c. The two-speed confusion is the most persistent beginner error.
4. **"Gauss's law gives E at a point."** It gives total flux through a closed surface; pointwise E requires symmetry or solving the full PDE.
5. **"Dielectric = insulator."** Every insulator polarizes; dielectric emphasizes the polarization response. Conductors also "polarize" (free-charge rearrangement) — the distinction is carrier mobility, not response kind.
6. **"Displacement current is a mechanical current."** It is ∂**D**/∂t — field dynamics, not charge motion; but it is as real as conduction current for generating **B**.
7. **"H is the magnetic field."** **B** is fundamental (Lorentz force, flux quantization in D29); **H** is a bookkeeping field meaningful only in matter. Outside matter, **H** = **B**/μ₀ and is rarely used.
8. **"Induced dipoles don't contribute to energy."** The ½αE² factor in induced-dipole energy is essential — omitting it overcounts dielectric energy by a factor of two.
9. **"Lenz's law is a separate law."** It is the sign of Faraday's law, equivalent to energy conservation; separate statement is pedagogical redundancy.
10. **"A vector potential is unphysical because it's gauge-dependent."** **A** itself is gauge-dependent but ∮**A**·d**l** around a loop (flux) and quantum phases are physical — the Aharonov–Bohm effect (→ D20) makes this experimental, not philosophical.
11. **"μ₀ = 4π×10⁻⁷ exactly."** Post-2019 SI: μ₀ is measured with ~1.5×10⁻¹⁰ relative uncertainty; the 4π×10⁻⁷ value is a conventional approximation (Level A caveat for all numerical work).
12. **"Magnetic field lines begin on north poles."** ∇·**B** = 0 forbids sources; lines close on themselves. Inside a bar magnet they run south→north completing the loop.
13. **"Ferromagnetic μ_r is a constant."** It is a nonlinear, history-dependent function — the hysteresis loop. "Permeability of iron" without specifying field history is meaningless.
14. **"Static fields are the simple case."** Static problems are the *hard* case mathematically (elliptic PDEs, boundary-value problems) but the easy case physically; radiation is the easy case dynamically and hard analytically.

---

# PART 4 — MATHEMATICAL FOUNDATIONS

*(This part supplies the mathematical machinery Part 5 will apply law by law. Prerequisites: multivariable calculus, elementary PDE theory, and the special functions of PHYS-D03 are recalled briefly where needed.)*

## 4.1 Vector calculus recap — the working dictionary

Electromagnetism is the most vector-calculus-saturated domain in physics; fluency with the operators is assumed, but the *physical dictionary* must be fixed:

- **Gradient** ∇V: points in the direction of steepest increase of V; its negative −∇V is the field. Units: V m⁻¹.
- **Divergence** ∇·**F**: net outflow per unit volume; sources/sinks. ∇·**E** = ρ/ε₀, ∇·**B** = 0, ∇·**D** = ρ_free.
- **Curl** ∇×**F**: circulation per unit area; rotation/vorticity. ∇×**E** = −∂**B**/∂t, ∇×**H** = **J** + ∂**D**/∂t.
- **Laplacian** ∇² = ∇·∇: the combination appearing in Poisson-type equations.

Key identities used constantly: ∇·(∇×**F**) = 0 (curl fields are divergence-free — why **B** = ∇×**A** works), ∇×(∇V) = 0 (gradients are curl-free — why **E** = −∇V works electrostatically), ∇×(∇×**F**) = ∇(∇·**F**) − ∇²**F** (the wave-equation engine), and ∇·(**A**×**B**) = **B**·(∇×**A**) − **A**·(∇×**B**) (Poynting-theorem engine).

**Orthogonal curvilinear coordinates** — Cartesian (x,y,z), cylindrical (ρ,φ,z), spherical (r,θ,φ) — are chosen by symmetry of the problem: planes → Cartesian, lines/wires → cylindrical, points/spheres → spherical. The gradient, divergence, curl, and Laplacian formulas differ in each; using the wrong one is a standard source of factor errors (e.g., ∇² in spherical coordinates contains the 2/r ∂_r term absent in Cartesian).

**Pseudovectors.** **B** is an axial (pseudovector) quantity: under spatial inversion **r** → −**r**, polar vectors (**E**, **J**, **p**) flip sign, pseudovectors (**B**, **M**, **m**, **L**) do not — because they are defined via cross products or angular quantities. This has physical consequences: **B** is unchanged by mirror reflection combined with time reversal; the Biot–Savart law is manifestly pseudovectorial. Most textbooks suppress this distinction; it becomes unavoidable in relativistic covariance (the electromagnetic field tensor F^{μν} mixes polar and axial components) — flagged for PHYS-D16.

## 4.2 Integral theorems — the bridge between local and global

Three theorems convert between differential statements (∇·, ∇×) and integral statements (flux, circulation):

- **Divergence theorem**: ∫_V (∇·**F**) dV = ∮_S **F**·d**A** — flux through the boundary equals volume integral of divergence. Applied to ∇·**E** = ρ/ε₀ gives Gauss's law ∮**E**·d**A** = Q_enc/ε₀.
- **Stokes' theorem**: ∮_C **F**·d**l** = ∫_S (∇×**F**)·d**A** — circulation equals flux of curl. Applied to ∇×**E** = −∂**B**/∂t gives Faraday's law ∮**E**·d**l** = −dΦ_B/dt.
- **Green's identities** (divergence theorem applied to **F**∇G − G∇**F**): ∫_V (ψ∇²φ − φ∇²ψ) dV = ∮_S (ψ∇φ − φ∇ψ)·d**A** — the workhorse for uniqueness proofs and reciprocity (Green's reciprocity theorem underlies antenna theory and reciprocity of circuits).

**Conditions and subtleties.** The theorems require piecewise-smooth fields and surfaces; surface currents and surface charges are handled by pillbox and loop arguments giving the jump conditions (§5.11). A closed surface has no boundary, so ∮_S **B**·d**A** = ∫(∇·**B**)dV = 0 identically — the integral form of "no magnetic monopoles" is automatic.

## 4.3 Poisson and Laplace equations: the electrostatic boundary-value problem

In electrostatics, **E** = −∇V and ∇×**E** = 0 reduce Maxwell's equations to a single scalar equation:

∇²V = −ρ/ε₀  (Poisson, where ρ ≠ 0);
∇²V = 0     (Laplace, in charge-free regions).

**Boundary conditions.** Three types: **Dirichlet** (V specified on boundary — conductor surfaces are Dirichlet since V = const), **Neumann** (∂V/∂n specified — from surface charge σ = −ε₀∂V/∂n), **mixed** (Robin). Physical sources of Neumann data: imposed surface charge.

**Uniqueness theorem.** The solution of Poisson's equation in a bounded region is unique given Dirichlet data on the entire boundary (proof: difference of two solutions satisfies Laplace's equation with zero boundary values; the maximum principle for harmonic functions forces it to vanish identically — Level A theorem, standard proof in all texts [D11-B17, B18]). With pure Neumann data the solution is unique up to an additive constant — the gauge freedom of V made precise. Mixed problems are unique as stated.

**Why this matters.** Every electrostatic problem — capacitor fringing fields, field of a charged needle, the potential outside a polarized sphere — is a boundary-value problem for Poisson/Laplace. The maximum principle also gives physics directly: the potential inside a charge-free cavity bounded by conductors attains its extrema on the boundary, so no interior charge can create a local potential maximum — shielding again.

**Example.** Parallel-plate capacitor, plate separation d, potential difference V₀, neglecting fringing: V(z) = V₀z/d, E = −V₀/d ẑ, uniform — the zeroth-order solution; fringing corrections are a 2D Laplace problem solvable by conformal mapping (§4.11) or series (§4.5).

## 4.4 Green's functions: from point sources to arbitrary geometry

The Green's function G(**r**, **r**′) is the potential at **r** due to a unit point source at **r**′ satisfying the same boundary conditions as the problem. Once G is known, the solution for arbitrary ρ is the superposition

V(**r**) = (1/ε₀) ∫ G(**r**, **r**′) ρ(**r**′) d³r′.

For Poisson's equation in free space, G₀ = 1/(4π|**r**−**r**′|) — literally the Coulomb potential; this is why "Green's function" and "point-source response" are synonymous here. In bounded geometries G is modified: the method of images constructs G for planes, spheres, cylinders by placing fictitious charges so boundary conditions hold (§3.7a example; full catalog → §10.4).

**Physical interpretation.** G encodes the geometry entirely; ρ encodes the sources. Reciprocity — G(**r**,**r**′) = G(**r**′,**r**) for self-adjoint operators like ∇² — is Green's reciprocity theorem and underlies mutual inductance symmetry, antenna reciprocity, and circuit duality.

**Example.** Grounded conducting sphere of radius R, point charge q at distance a > R from center. The image is a charge q′ = −qR/a at distance b = R²/a from center (inside the sphere), plus a central charge Q = −q′ making the sphere equipotential at V = 0. The induced potential in the exterior region is exactly the two-image field; the force on q and the induced surface charge follow analytically. This is the canonical worked example of image theory [D11-B18, B21].

## 4.5 Separation of variables: exploiting symmetry systematically

When G is unavailable in closed form, expand V in eigenfunctions of the Laplacian. In each coordinate system the Laplacian separates: V = R(r)Θ(θ)Φ(φ) (spherical) or R(ρ)Φ(φ)Z(z) (cylindrical) or X(x)Y(y)Z(z) (Cartesian), reducing ∇²V = 0 to three ODEs whose solutions are special functions (§4.6). Boundary conditions quantize the separation constants — the same mathematics as quantum bound states (PHYS-D20) and normal modes (PHYS-D01).

Standard problems and their coordinates:

- **Cartesian**: rectangular cavities, slabs — Fourier series in x,y,z; trigonometric/hyperbolic functions.
- **Cylindrical**: wires, coaxial cables, cylindrical cavities — Bessel functions J_m, Y_m, I_m, K_m; angular Fourier series e^{imφ}.
- **Spherical**: point charges near spheres, atomic orbitals — Legendre/spherical harmonics P_l(cosθ), Y_{lm}; radial powers r^l, r^{−l−1}.

The general solution is a linear combination matching boundary data via orthogonality integrals — the same projection procedure as Fourier analysis. Convergence is uniform on compact sets away from boundary singularities; charge-sheet discontinuities in ∂V/∂n are handled by matching (the pillbox condition σ = −ε₀∂V/∂n|jump).

## 4.6 Special functions: the eigenfunctions of ∇²

The functions appearing in §4.5 are precisely the eigenfunctions of the angular and radial parts of the Laplacian:

- **Legendre polynomials** P_l(x): solutions of (1−x²)y″ − 2xy′ + l(l+1)y = 0 on [−1,1], orthogonal with weight 1, P_l(1) = 1, parity (−1)^l. They are the m = 0 sector of spherical harmonics; the multipole expansion (§3.6a) is an expansion in P_l(cosθ) for azimuthally symmetric sources.
- **Spherical harmonics** Y_{lm}(θ,φ) = N_{lm} P_l^m(cosθ) e^{imφ}: complete orthonormal set on the sphere; eigenfunctions of L² and L_z with eigenvalues l(l+1)ℏ² and mℏ — the bridge between electrostatic multipoles and quantum angular momentum (Level A mathematical identity; physical interpretation → D20). Addition theorem: Σ_m Y_{lm}(Ω)Y*_{lm}(Ω′) = (2l+1)/4π P_l(cos γ) — the tool for translating multipole expansions between origins.
- **Bessel functions**: J_m(x), Y_m(x) solve x²y″ + xy′ + (x²−m²)y = 0 (oscillatory, cylindrical standing waves); I_m, K_m solve the modified equation x²y″ + xy′ − (x²+m²)y = 0 (exponential, evanescent/modified-geometry solutions). Orthogonality on finite intervals with weight x dx; roots j_{m,n} of J_m quantize cylinder eigenvalues — the physics of waveguides (→ D12) and cylindrical cavities.
- **Completeness**: each set is complete in its function space (L² on the sphere; L² with weight on intervals), so any well-behaved boundary data expand uniquely — the convergence guarantee behind every separation-of-variables solution.

**Practical note**: modern computation (finite elements, boundary elements) has displaced hand-series for complex geometries, but the eigenfunction expansions remain indispensable for: (i) far-field/multipole characterization, (ii) perturbation theory, (iii) analytic benchmarks to validate numerics, and (iv) physical insight — the eigenvalues are the resonant frequencies and decay constants.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    III — Electromagnetism and Optics
CURRENT DOMAIN:        11 — Electromagnetism
CURRENT DOCUMENT ID:   PHYS-D11
CURRENT PART:          3 complete; Part 4 opened (§§4.1–4.6)
CURRENT CHAPTER:       Ch. 3–4 (Parts 3–4)
COMPLETED SECTIONS:    Part 1 (Inst-01); Part 2 complete §§2.1–2.12 (Inst-02);
                       Part 3 complete §§3.1–3.17 (Inst-02 compressed + Inst-03
                       depth pass); Part 4 §§4.1–4.6 (Inst-03)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 4 §§4.7–4.12 (multipole math detail, distributions,
                       circuit ODEs, PDE classification, complex analysis,
                       units); Parts 5–15 (see TOC_AND_ALLOCATION)
APPROXIMATE WORD COUNT: ~15,817 cumulative of 80,000 target (~20%)
SOURCES CONSULTED:     Griffiths 2013; Jackson 1999; Zangwill 2013; Panofsky–
                       Phillips 1962; Landau–Lifshitz vol. 8; Purcell & Morin 2013;
                       Feynman Lectures vol. II; Smythe 1968; CODATA 2022; NIST SI
                       2019; PDG; Whittaker; Darrigol 2000; Siegel 1991;
                       Buchwald 1985
EQUATIONS DOCUMENTED:  Dipole potential/field; multipole moment expansion q_lm;
                       magnetic dipole moment m = ½∫r×J dV; Clausius–Mossotti
                       (ε_r−1)/(ε_r+2) = Nα/3ε₀; Curie/Curie–Weiss laws;
                       continuity equation ∂ρ/∂t + ∇·J = 0 (as Maxwell identity);
                       motional vs transformer EMF; field energy density and
                       momentum density g = ε₀E×B; Poisson/Laplace equations;
                       boundary conditions (Dirichlet/Neumann/mixed); uniqueness
                       theorem; Green's function superposition; separation of
                       variables in 3 coordinate systems; Legendre/Bessel/spherical-
                       harmonic ODEs; image-charge solutions (plane, sphere)
IMPORTANT CONCEPTS ESTABLISHED: local-field corrections (Lorentz/Onsager/
                       Clausius–Mossotti); ferroelectric vs ferromagnetic hysteresis;
                       demagnetizing factors; current taxonomy (convection/
                       conduction/displacement/polarization/surface); motional vs
                       transformer EMF as frame-dependent partition; field angular
                       momentum (Feynman disk) and Shockley–James hidden momentum;
                       induced-dipole ½αE² factor; pseudovector nature of B;
                       multipole hierarchy r^{−(l+2)}; Green's reciprocity;
                       separation-of-variables eigenvalue quantization
CROSS-REFERENCES CREATED: PHYS-D12 (skin depth, waveguide Bessel eigenvalues),
                       D13 (quasistatic reduction, RC as field problem),
                       D16 (pseudovectors, E–B frame dependence, covariance),
                       D18/D20 (spherical harmonics as angular momentum),
                       D21 (radiation reaction pathology), D26/D27 (magnetic
                       materials microscopic theory, Onsager), D29 (Meissner,
                       flux quantization), D36 (plasma currents), D45 (quadrupole
                       ion traps), D49 (dielectric relaxation, ferroelectrics)
UNRESOLVED RESEARCH QUESTIONS: Abraham–Minkowski (Part 10 §10.10); photon mass
                       (Part 12); none new this installment
KNOWN ERRORS REQUIRING REVIEW: none identified; Part 3 depth-pass numbering used
                       letter suffixes (§3.5a etc.) to preserve TOC §3.x anchors —
                       formal renumbering deferred to Part 13 index
EXACT NEXT GENERATION TASK: Write PHYS-D11-Inst-04.md — complete Part 4
                       (§§4.7–4.12: multipole expansion mathematics with addition
                       theorems, distribution theory (Dirac delta, surface delta),
                       circuit ODEs RC/RL/RLC, PDE classification elliptic/
                       parabolic/hyperbolic with energy methods, 2D complex
                       analysis/conformal mapping, SI vs Gaussian units and
                       dimensional analysis) then begin Part 5 §§5.1–5.6 (Coulomb's
                       law, Gauss's law, Poisson equation + constitutive relations,
                       Biot–Savart, Ampère's circuital law, Faraday's law —
                       statement/symbols/units/assumptions/validity each).
```
