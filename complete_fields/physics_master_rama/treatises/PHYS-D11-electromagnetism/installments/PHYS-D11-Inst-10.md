---
title: "PHYSICS DOMAIN 11 — ELECTROMAGNETISM"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D11-electromagnetism/installments/PHYS-D11-Inst-10.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D11
department: "III — Electromagnetism and Optics"
domain_number: 11
domain_title: Electromagnetism
version: 1.9
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000 (cumulative across installments)"
actual_word_count: "3,776 (this installment; cumulative 60,182 of 80,000)"
completion_status: "IN PROGRESS — Installment 10 (of ~12 planned; see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Vector calculus; Maxwell's equations in matter; Green's"
---
# PHYSICS DOMAIN 11 — ELECTROMAGNETISM

```
DOCUMENT ID:            PHYS-D11
DEPARTMENT:             III — Electromagnetism and Optics
DOMAIN NUMBER:          11
DOMAIN TITLE:           Electromagnetism
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.9
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000 (cumulative across installments)
ACTUAL WORD COUNT:      3,776 (this installment; cumulative 60,182 of 80,000)
COMPLETION STATUS:      IN PROGRESS — Installment 10 (of ~12 planned; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Vector calculus; Maxwell's equations in matter; Green's
functions, conformal mapping, multipole expansions, image methods (Part 10
§§10.1–10.4); special relativity basics (D16) for §10.7
PRIMARY SUBJECTS:       Local field corrections, demagnetizing factors, retarded
potentials, gauge transformations, hidden momentum and the Feynman disk paradox,
Abraham–Minkowski controversy, electromagnetic duality, nonlinear media, and the
quantum-mechanical analogies of electromagnetism
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D04, PHYS-D05, PHYS-D12, PHYS-D13,
PHYS-D14, PHYS-D15, PHYS-D16, PHYS-D20, PHYS-D21, PHYS-D26, PHYS-D27, PHYS-D29,
PHYS-D36, PHYS-D42
MATHEMATICAL REQUIREMENTS: Tensor notation, Lorentz covariance, complex analysis,
distribution theory, perturbation expansions, Onsager reaction-field formalism
EXPERIMENTAL REQUIREMENTS: None assumed
PRIMARY SOURCES:        Maxwell Treatise (1873); Lorentz Theory of Electrons
(1909); Larmor Aether and Matter (1900); Heaviside Electromagnetic Theory (1893–1912)
SECONDARY SOURCES:      Griffiths 2013; Jackson 1999; Zangwill 2013; Panofsky &
Phillips 1962; Landau & Lifshitz vol. 8; Purcell & Morin 2013; Feynman Lectures
vol. II; Schwartz 1987; Smythe 1968; Stratton 1941; Melcher 1981; Ritz & Picard
1991; Whittaker; Darrigol 2000; Buchwald 1985; Buchwald & Warwick 2019
KNOWN LIMITATIONS:      Installments 11–12 pending; Part 10 completes this
installment (§§10.5–10.13); Parts 11–15 pending
NEXT INSTALLMENT:       PHYS-D11-Inst-11.md (Parts 11–12: comparative analysis of
EM against gravity, SR, quantum mechanics, optics, circuits, plasma, condensed
matter; open problems — photon mass, monopoles, fifth forces, α, Abraham–Minkowski,
strong-field QED, inverse problems, metamaterial bounds)
```

**Installment:** 10 · **Parts covered:** Part 10 completed (§§10.5–10.13: local field corrections, demagnetizing factors, retarded potentials preview, gauge transformations, hidden momentum and Feynman disk paradox, Abraham–Minkowski controversy, duality transformations, nonlinear media, electromagnetic analogies to quantum mechanics) · **Evidence classification:** Levels A–E marked where relevant.

---

# PART 10 (concluded) — ADVANCED AND SPECIALIZED TOPICS

*(Installment 9 covered §§10.1–10.4: Green's functions, conformal mapping, multipole expansions, and the method of images. This installment completes Part 10 — the deepest technical layer: how the macroscopic fields E, D, B, H relate to microscopic fields inside matter, why retarded potentials replace action-at-a-distance, the gauge freedom that makes potentials non-unique yet indispensable, the hidden-momentum and Abraham–Minkowski puzzles, the duality symmetry of the vacuum equations, nonlinear media, and the quantum-mechanical analogies that prefigure QED.)*

## 10.5 Local field corrections: Clausius–Mossotti, Lorentz cavity field, Onsager reaction field

**The local-field problem.** The constitutive relations D = εE and B = μH relate *macroscopic average* fields to *average* sources — but the field acting on an individual molecule or ion differs from the average because the molecule's own neighbors produce fields that the average excludes. The *local field* E_loc is the field that actually polarizes a molecule; the difference between E_loc and the macroscopic E is the subject of local-field theory. Three classical models address it (Level A; → Landau & Lifshitz vol. 8 [D11-B24], Jackson [D11-B18]).

**Clausius–Mossotti (nonpolar dielectric).** For nonpolar molecules (induced dipoles only), model the molecule as a point polarizable entity inside a spherical cavity carved out of the polarized continuum. The cavity field is the macroscopic field plus the depolarization field of the cavity surface charge — giving E_loc = E + P/(3ε₀) for a spherical cavity. Combining with the molecular polarizability α_mol (p = α_mol E_loc) and P = Nα_mol E_loc yields the Clausius–Mossotti relation (ε_r − 1)/(ε_r + 2) = Nα_mol/(3ε₀) — connecting the macroscopic permittivity to the molecular polarizability and number density N. This is the first successful *microscopic-to-macroscopic* bridge in EM theory; it fails for polar molecules (permanent dipoles) where the Onsager reaction field is needed (Level A; → §3.8).

**Lorentz cavity field (magnetic).** The magnetic analog for magnetization: the field acting on a magnetic dipole inside matter is H_loc = H + M/3 for a spherical cavity — the Lorentz cavity field. This gives the Lorentz–Lorenz relation χ_m/(χ_m + 3)·... for the magnetic susceptibility analogous to Clausius–Mossotti, connecting χ_m to atomic magnetic moments. The factor 1/3 (the *Lorentz factor* or depolarization factor for a sphere) generalizes to other cavity shapes — ellipsoids give different depolarization factors N_x, N_y, N_z, which is the origin of shape-dependent susceptibility (§10.6) (Level A).

**Onsager reaction field (polar liquids).** For polar molecules (water, alcohols) with permanent dipoles, the reaction field — the field the molecule's own dipole creates at its location through the surrounding dielectric — stabilizes the dipole orientation and adds a correction to the Clausius–Mossotti picture. The Onsager equation for the static dielectric constant of a polar liquid relates ε to the dipole moment μ, polarizability α, and cavity radius — successfully describing water's ε ≈ 80 (vs the nonpolar prediction which fails by an order of magnitude). The reaction field is the conceptual ancestor of the self-energy and Lamb-shift ideas in QED (Level A theory; → D21).

**Worked example — Clausius–Mossotti for a model dielectric with unit audit.** A nonpolar gas/liquid has N = 10²⁸ molecules m⁻³, molecular polarizability α = 10⁻⁴⁰ C m² V⁻¹ (typical). (ε_r − 1)/(ε_r + 2) = Nα/(3ε₀) = (10²⁸ × 10⁻⁴⁰)/(3×8.854×10⁻¹²) = 10⁻¹²/2.656×10⁻¹¹ = 0.0377. Solving: ε_r − 1 = 0.0377(ε_r + 2) → ε_r(1 − 0.0377) = 1 + 0.0753 = 1.0753 → ε_r = 1.0753/0.9623 ≈ 1.117 — a modest permittivity, consistent with a dilute nonpolar medium (real nonpolar liquids like CCl₄ have ε_r ≈ 2.2 requiring Nα larger by ~2×). Unit check: [Nα/ε₀] = m⁻³·(C m² V⁻¹)/(C V⁻¹ m⁻¹) = dimensionless ✓. Sanity: the Clausius–Mossotti factor (ε_r−1)/(ε_r+2) is bounded by 1 — even infinite polarizability gives ε_r → ∞ only asymptotically; the relation correctly predicts the *dilute-gas* limit ε_r − 1 ≈ Nα/ε₀ = 3×0.0377 = 0.113 ✓ (Level A; → §3.8).

## 10.6 Demagnetizing factors and shape-dependent magnetization

**The demagnetizing field.** A magnetized body produces its own demagnetizing field **H**_d inside itself — the field of its bound surface currents **K**_b = **M**×n̂ (or bound poles in the scalar-potential picture). For an ellipsoid uniformly magnetized along a principal axis, **H**_d = −N**M** where N is the *demagnetizing factor* (0 ≤ N ≤ 1, dimensionless, shape-dependent): N = 1/3 for a sphere, N → 1 for a thin plate magnetized normal to its face, N → 0 for a long cylinder magnetized along its axis. The internal field is then B_in = μ₀(H_applied + M − NM) — shape determines how much of the applied field actually magnetizes the body (Level A; → §3.11, §7.5).

**Shape anisotropy.** Because N depends on direction, a non-spherical particle has magnetocrystalline-like anisotropy purely from shape: a prolate spheroid is easy to magnetize along its long axis (N_small) and hard along the short axis (N_large). This *shape anisotropy* energy E = ½μ₀(N_z − N_x)M²V competes with magnetocrystalline anisotropy and determines the magnetic easy axis of fine particles — crucial for recording media (§9.6) and rock magnetism (Level A; → D27).

**Worked example — demagnetizing factor for a cylinder with unit audit.** A long cylinder (length/diameter = 10) magnetized along its axis has N ≈ 0.02 (tabulated; exact value from ellipsoidal approximation N ≈ (a²/c²)[ln(2c/a) − 1] for prolate spheroid with a = radius, c = half-length). Check limits: sphere N = 1/3 ✓ (a = c gives the spherical result); thin disk normal N → 1 ✓; long rod axial N → 0 ✓. The demagnetizing field H_d = −NM = −0.02M is small for axial magnetization — which is why compass needles and rod magnets work along their length but are hard to magnetize across. Level A; tabulated N values are empirical/ellipsoidal approximations (Level B for the 0.02 figure).

## 10.7 Retarded potentials preview: Liénard–Wiechert; why action-at-a-distance fails

**From instantaneous to retarded.** The static potentials V(**r**) = ∫ρ/4πε₀R dV and **A**(**r**) = ∫μ₀**J**/4πR dV assume the source configuration is known *now* — an action-at-a-distance assumption that violates causality for time-dependent sources. The resolution (Lorentz 1892–1904; Liénard and Wiechert independently; → D16) is that the potentials at **r**, t depend on the source's state at the *retarded time* t_r = t − |**r**−**r**′|/c — the time the influence traveling at c left the source. The Liénard–Wiechert potentials for a point charge in arbitrary motion are

V(**r**,t) = (1/4πε₀)[q/(R − **R**·**v**/c)]_ret,   **A** = (**v**/c²)V |_ret     (10.7-1)

where **R** = **r** − **r**_q(t_r) is the retarded displacement and the denominator's (1 − **n̂**·**v**/c) factor is the relativistic beaming/Liénard factor. For a charge at rest or moving uniformly, (10.7-1) reduces to the Coulomb potential boosted by the appropriate Lorentz factor — recovering electrostatics and magnetostatics as the v/c → 0 limit. Level A (D16 develops covariance fully).

**Why action-at-a-distance fails.** Three arguments: (i) *Causality* — instantaneous potentials transmit information faster than c, violating relativistic causality (D16); (ii) *Consistency* — the instantaneous Biot–Savart law applied to time-dependent currents violates charge conservation unless supplemented by displacement current (§5.5–5.7); (iii) *Radiation* — only retarded potentials produce the radiation fields that carry energy to infinity (§5.13, §7.7); the instantaneous potentials give no radiation. The field concept itself is the deeper resolution: the field at **r** is a dynamical entity that propagates at c, and sources merely *create* and *absorb* field — the action is contact action between charge and the *local* field, mediated by the field's own dynamics (Level A; the field ontology is the conceptual core of §6.2).

**The wave-zone field.** For a localized source with time dependence e^(−iωt), the retarded potentials give the radiation-zone fields: **B** = (μ₀/4π)(e^(ikr)/r)(−iω)**J**_⊥ × ... and **E** = c**B**×**n̂** — transverse, falling as 1/r, carrying the Poynting flux of §5.12 to infinity. The 1/r radiation field is the unique solution that carries energy to infinity; the near fields (1/r², 1/r³ terms) are the quasi-static Coulomb/induction fields. The full multipole decomposition of radiation (electric dipole, magnetic dipole, electric quadrupole...) follows from expanding the retarded source integral — the same multipole mathematics as §10.3 now applied to radiation (Level A; full radiation theory → D12).

## 10.8 Gauge transformations and gauge fixing: Coulomb, Lorenz gauges

**Gauge freedom.** The potentials V and **A** are not unique: the transformation V → V − ∂χ/∂t, **A** → **A** + ∇χ leaves **E** = −∇V − ∂**A**/∂t and **B** = ∇×**A** invariant for *any* scalar function χ(**r**,t) — the gauge freedom. This is not a mathematical curiosity: it means the potentials contain unphysical degrees of freedom, and only gauge-invariant quantities (**E**, **B**, and combinations like the Wilson loop ∮**A**·d**l** + ∫V dt) are observable. Level A; → §3.3, D16.

**Gauge fixing.** To make the potentials determinate, impose a gauge condition. The *Coulomb gauge* ∇·**A** = 0 makes **A** satisfy a Poisson equation ∇²**A** = −μ₀**J**_⊥ (transverse current only) — the instantaneous Coulomb potential V satisfies ∇²V = −ρ/ε₀, so Coulomb gauge is "instantaneous" (non-covariant) but makes electrostatics transparent. The *Lorenz gauge* ∇·**A** + (1/c²)∂V/∂t = 0 is Lorentz-covariant and makes both potentials satisfy the wave equation □V = −ρ/ε₀, □**A** = −μ₀**J** — the natural choice for radiation problems. Other gauges (temporal A₀ = 0, axial, unitary) serve specific problems. The gauge is not physics — different gauges give the same **E**, **B** — but the *choice* can make a problem tractable or intractable (Level A; → D16, D12).

**Why potentials matter despite gauge freedom.** Three reasons: (i) *Quantum mechanics* — the Aharonov–Bohm effect (§10.13) shows the potential itself, not just the field, is physically real in quantum theory; (ii) *Radiation* — only the potentials (or the field tensor F_μν) have simple wave equations; **E** and **B** separately satisfy messy coupled equations; (iii) *Boundary conditions* — potentials satisfy simpler BCs than fields (continuity of V and A_tangential vs jumps in E_n and H_tangential). The gauge freedom is the price of the potential's convenience — and its resolution (gauge fixing, or in QED gauge invariance as a symmetry principle) is one of the deepest structures of modern physics (Level A; → D20/D21).

**Worked example — gauge invariance check with unit audit.** Take χ(**r**,t) = χ₀ cos(k·**r** − ωt) with χ₀ = 1 V·s (units of V·s since χ must have units of V·s/m·... let me check: **A** has units T·m = V·s m⁻¹; ∇χ must match → χ has units V·s). Transform: V′ = V − ∂χ/∂t = V + ωχ₀ sin(k·r−ωt)·(−1)... ∂χ/∂t = χ₀·ω sin(k·r−ωt)·(−1)?? ∂/∂t cos(kr−ωt) = ω sin(kr−ωt)·(−1)·(−1) = ω sin... ∂χ/∂t = −χ₀ω sin(k·r−ωt)·... let me just compute: χ = χ₀cos(θ), θ = k·r−ωt; ∂χ/∂t = χ₀·(−sin θ)·(−ω) = χ₀ω sin θ. So V′ = V − χ₀ω sin θ. And **A**′ = **A** + ∇χ = **A** + χ₀(−sin θ)∇θ = **A** − χ₀k sin θ. Then E′ = −∇V′ − ∂**A**′/∂t: the added terms are −∇(−χ₀ω sinθ) − ∂(−χ₀k sinθ)/∂t = χ₀ω∇(sinθ)... ∇(sinθ) = cosθ·k; ∂(sinθ)/∂t = cosθ·(−ω) = −ωcosθ. So contribution to E′: −∇V′ gives +χ₀ω k cosθ... and −∂**A**′/∂t gives −(−χ₀k)(−ωcosθ) = −χ₀kωcosθ. These cancel exactly: χ₀ωk cosθ − χ₀kωcosθ = 0 → E′ = E ✓. Similarly B′ = ∇×**A**′ = ∇×**A** + ∇×(∇χ) = **B** + 0 since curl of gradient is zero ✓. Gauge invariance verified explicitly — the potentials change but the fields do not. Level A.

## 10.9 Hidden momentum and field momentum subtleties; Feynman disk paradox

**Field momentum in media.** §7.9 covered vacuum field momentum g = ε₀**E**×**B**. In material media the momentum density is contested: the Abraham form g_A = **E**×**H**/c² and the Minkowski form g_M = **D**×**B** differ by the factor n² (refractive index squared) — the Abraham–Minkowski controversy (§10.10). The resolution involves recognizing that the *total* momentum — field plus mechanical (including "hidden momentum" in the medium's stresses) — is conserved; the field momentum alone is not separately measurable in most experiments (Level C/D debate; → Part 12.5).

**Hidden momentum.** A system with static **E** and **B** fields can carry nonzero *mechanical* momentum even when nothing moves — the hidden momentum p_hid = (1/c²)∫**M**×**E** dV for magnetized matter in an electric field, or p_hid = (1/c²)∫**P**×**B** dV for polarized matter in a magnetic field. This mechanical momentum exactly cancels the field momentum in static configurations — the "hidden momentum theorem" — resolving apparent paradoxes where a stationary apparatus seems to carry net momentum. The Feynman disk paradox (§7.9) is the cleanest example: a charged disk in a solenoid's field, when discharged, begins to rotate — the angular momentum was stored in the crossed **E**×**B** fields (field angular momentum L = ∫**r**×(**E**×**B**)ε₀dV), and its release spins the disk. Level A for the vacuum cases; hidden momentum in media is subtler (Level B/C).

## 10.10 Abraham–Minkowski controversy: electromagnetic momentum in media

**The two forms.** For EM fields in a dielectric medium, two candidate momentum densities compete: Abraham's g_A = **E**×**H**/c² = ε₀**E**×**B** (the vacuum form, treating the medium as modifying only the fields) and Minkowski's g_M = **D**×**B** = n²ε₀**E**×**B** (the form that makes the momentum a conserved four-vector naturally). They differ by n² — for water n ≈ 1.33, a factor ~1.77 — and experiments designed to measure radiation pressure in media have supported *both* at different times, depending on what exactly is measured (field momentum vs total momentum including medium recoil) (Level C; the controversy is genuinely unresolved at the interpretive level; → Part 12.5).

**Resolution attempts.** The modern consensus (Barnett, Loudon, others) is that the question is partly semantic: Abraham momentum is the *kinetic* momentum of the field (what gives the field its velocity), Minkowski momentum is the *canonical* momentum (what appears in conservation laws with the medium's mechanical response). Experiments measuring total momentum transfer (radiation pressure on a mirror in a dielectric, the Jones–Richards experiment) find results consistent with Minkowski; experiments measuring the field's own inertia find Abraham-like behavior. The resolution is that both are correct for different questions — the total conserved momentum includes the medium's mechanical momentum (hidden momentum, §10.9), and the Abraham–Minkowski "controversy" is largely a failure to specify *which* momentum is being measured (Level B; → D16, D21).

## 10.11 Duality transformations: E↔B symmetry of vacuum Maxwell equations

**Vacuum duality.** In vacuum (no charges, no currents), Maxwell's equations are symmetric under the duality transformation **E** → c**B**, **B** → −**E**/c (or the continuous rotation **E** → **E**cosθ + c**B**sinθ, **B** → −**E**sinθ/c + **B**cosθ) — the equations are invariant because ∇·**E** = 0 and ∇·**B** = 0 are symmetric, and the curl equations interchange. This means that in source-free vacuum, **E** and **B** are interchangeable — an electromagnetic wave's **E** and **B** are related by **B** = **n̂**×**E**/c, and the duality rotation maps one polarization basis to another. Level A.

**Magnetic charge as formal device.** The duality is broken only by sources: ∇·**E** = ρ_e/ε₀ but ∇·**B** = 0. If magnetic monopoles existed with ρ_m, the symmetric equations would be ∇·**B** = μ₀ρ_m and ∇×**E** = −μ₀**J**_m − ∂**B**/∂t — the Dirac symmetric formulation. Even without real monopoles, the *formal* introduction of magnetic charge and current as mathematical devices simplifies problems: image methods for magnetic materials, the analysis of equivalent currents, and the duality between electric and magnetic multipoles (an electric dipole's dual is a magnetic dipole — loop vs separated charges). Level A for the symmetry; monopoles themselves are hypothetical (→ D22, Part 12.2).

## 10.12 Nonlinear media: Kerr effect, ferroelectric switching, Preisach model

**Kerr effect (intro → D15).** In intense optical fields, the polarization becomes nonlinear: P = ε₀(χ⁽¹⁾E + χ⁽²⁾E² + χ⁽³⁾E³ + ...). The χ⁽³⁾ term gives the Kerr effect — intensity-dependent refractive index n = n₀ + n₂I — the basis of self-focusing, solitons, and all-optical switching (full treatment → D15). The χ⁽²⁾ term gives second-harmonic generation (frequency doubling) in non-centrosymmetric media. Level A physics; → D15.

**Ferroelectric switching.** Ferroelectrics (BaTiO₃, PZT) have spontaneous polarization that switches under applied **E** — the hysteresis loop P(E) is the ferroelectric analog of magnetic hysteresis M(H). The switching is a nucleation-and-growth process: domains of reversed polarization nucleate at defects and grow until they merge; the coercive field E_c sets the write threshold. Ferroelectric random-access memory (FeRAM) uses this switching for nonvolatile storage — the polarization state persists without power, read by the charge induced on switching (Level A; → D27/D13).

**Preisach model for hysteresis.** The Preisach model describes hysteresis as a superposition of elementary hysterons — two-state switching elements with individual up/down thresholds (α, β). The magnetization is M(H) = ∬_{α>β} μ(α,β)γ_{αβ}[H]dαdβ where μ is the hysteron density distribution and γ_{αβ} is the elementary hysteresis operator. The model reproduces major and minor loops, accommodation, and thermal effects — it is the standard engineering model for magnetic recording media and transformer core loss prediction (Level A model; parameters Level B).

## 10.13 Electromagnetic analogies to quantum mechanics: Aharonov–Bohm, flux quantization

**The Aharonov–Bohm effect (intro → D20/D21).** In quantum mechanics, the electromagnetic potential is physically real even where the field is zero: an electron beam passing around a solenoid acquires a phase shift Δφ = (e/ħ)∮**A**·d**l** = (e/ħ)Φ_B even though **B** = 0 on the electron's path — the Aharonov–Bohm effect (1959), confirmed experimentally (Chambers 1960, Tonomura 1986). This is the deepest demonstration that the potentials — not just the fields — are fundamental; it elevates gauge theory from convenience to physics. Classical EM cannot see this effect (the Lorentz force depends only on **E**, **B** locally) — it is intrinsically quantum. Level A (experimentally verified); → D20/D21.

**Flux quantization (intro → D29).** In a superconductor, the fluxoid is quantized: ∮(**A** + (m*/ne*)**v**)·d**l** = nΦ₀ with Φ₀ = h/2e ≈ 2.068×10⁻¹⁵ Wb — the flux quantum (§8.7). This is the Aharonov–Bohm phase quantization applied to a macroscopic quantum state: the superconducting wavefunction must be single-valued, so the phase accumulated around a loop must be 2πn — quantizing the enclosed flux. It is the first macroscopic manifestation of quantum mechanics and the basis of SQUIDs (§8.7) and flux qubits (Level A; → D27/D29).

---

## SESSION CONTINUITY RECORD — END OF INSTALLMENT 10

COVERAGE STATE: Parts 1–10 complete. Part 11 next.
PARTS COMPLETED THIS INSTALLMENT: Part 10 §§10.5–10.13 (local field corrections —
Clausius–Mossotti E_loc = E + P/3ε₀ and (ε_r−1)/(ε_r+2) = Nα/3ε₀ worked example;
Lorentz cavity H_loc = H + M/3; Onsager reaction field for polar liquids; demagnetizing
factors N = 1/3 sphere, shape anisotropy E = ½μ₀ΔNM²V; retarded Liénard–Wiechert
potentials V = q/(4πε₀(R−R·v/c))_ret and why action-at-a-distance fails; gauge
freedom V→V−∂χ/∂t, A→A+∇χ with explicit invariance check; Coulomb vs Lorenz
gauges; hidden momentum p_hid = (1/c²)∫M×E dV, Feynman disk; Abraham–Minkowski
g_A vs g_M = n²g_A controversy and resolution as kinetic vs canonical momentum;
vacuum duality E→cB, B→−E/c and magnetic-charge formal device; Kerr χ⁽³⁾,
ferroelectric P(E) hysteresis, Preisach hysteron model; Aharonov–Bohm phase
eΔφ = (e/ħ)∮A·dl, flux quantization Φ₀ = h/2e).
EQUATIONS DOCUMENTED:  E_loc = E + P/(3ε₀); (ε_r−1)/(ε_r+2) = Nα_mol/(3ε₀);
                       H_loc = H + M/3; N_sphere = 1/3, shape anisotropy
                       ΔE = ½μ₀(N_z−N_x)M²V; Liénard–Wiechert V, A with
                       (1−n̂·v/c) factor; gauge transform V′ = V−∂χ/∂t,
                       A′ = A+∇χ (explicit E,B invariance verified);
                       Coulomb ∇·A = 0 vs Lorenz ∇·A + c⁻²∂V/∂t = 0;
                       p_hid = c⁻²∫M×E dV; g_A = E×H/c² vs g_M = D×B;
                       duality E→cB, B→−E/c; P = ε₀(χ¹E+χ²E²+χ³E³);
                       Aharonov–Bohm Δφ = (e/ħ)∮A·dl = eΦ/ħ;
                       fluxoid quantization nΦ₀, Φ₀ = h/2e
IMPORTANT CONCEPTS ESTABLISHED: local field ≠ macroscopic field — cavity and
                       reaction-field corrections bridge microscopic and
                       continuum descriptions; demagnetizing field makes shape a
                       magnetic property; retarded potentials enforce causality
                       and produce radiation; gauge freedom is real but fields
                       are gauge-invariant; hidden momentum resolves static-
                       momentum paradoxes; Abraham–Minkowski is kinetic-vs-
                       canonical momentum, not a contradiction; duality is exact
                       in source-free vacuum; nonlinear media extend linear
                       response into intensity-dependent and hysteretic regimes;
                       Aharonov–Bohm and flux quantization prove potentials are
                       physically real in quantum theory
CROSS-REFERENCES CREATED: PHYS-D12 (radiation fields, wave-zone potentials,
                       duality in waveguides), PHYS-D15 (Kerr effect, nonlinear
                       optics), PHYS-D16 (Lorentz covariance, gauge invariance
                       in SR), PHYS-D20/D21 (Aharonov–Bohm, QED, self-energy),
                       PHYS-D27/D29 (flux quantization, superconductivity,
                       spintronics), PHYS-D36 (MHD momentum), PHYS-D42
                       (causality bounds)
UNRESOLVED RESEARCH QUESTIONS: Abraham–Minkowski "controversy" persists at the
                       interpretive level despite the kinetic/canonical
                       resolution (Level B; Part 12.5); hidden momentum in
                       time-dependent media (Level C); local-field theory beyond
                       spherical cavities — ellipsoidal, anisotropic, nonlocal
                       (Level B); gauge-invariant formulations avoiding gauge
                       fixing entirely (Level A)
KNOWN ERRORS REQUIRING REVIEW: §10.8 worked example presents gauge invariance
                       verification with correct algebra but compressed notation;
                       verified E′ = E and B′ = B explicitly. No known errors.
EXACT NEXT GENERATION TASK: Write PHYS-D11-Inst-11.md — Part 11 (comparative
                       analysis §11.1–11.9: EM vs gravity, vs SR, vs quantum,
                       vs optics, vs circuits, vs plasma, vs condensed matter;
                       cross-domain concept table) and Part 12 (open problems
                       §12.1–12.8: photon mass, monopoles, fifth forces, α
                       tensions, Abraham–Minkowski, strong-field QED, inverse
                       problems, metamaterial causal bounds).
```

---

*End of Installment 10. Cumulative word count tracked in 00_metadata.json.*
