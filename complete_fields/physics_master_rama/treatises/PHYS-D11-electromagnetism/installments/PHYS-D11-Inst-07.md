---
title: "PHYSICS DOMAIN 11 — ELECTROMAGNETISM"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D11-electromagnetism/installments/PHYS-D11-Inst-07.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D11
department: "III — Electromagnetism and Optics"
domain_number: 11
domain_title: Electromagnetism
version: 1.6
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000 (cumulative across installments)"
actual_word_count: "7,692 (this installment; cumulative 45,096 of 80,000)"
completion_status: "IN PROGRESS — Installment 7 (of 10 planned; see continuity record)"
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
VERSION:                1.6
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000 (cumulative across installments)
ACTUAL WORD COUNT:      7,692 (this installment; cumulative 45,096 of 80,000)
COMPLETION STATUS:      IN PROGRESS — Installment 7 (of 10 planned; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Vector calculus (∇·, ∇×, ∇²); partial differential equations;
multivariable integration; Newtonian mechanics (PHYS-D01); mathematical physics
(PHYS-D03: distributions, Green's functions); Parts 3–6 of this treatise (charge and
current densities, fields, potentials, material response, Maxwell's equations, energy
and momentum statements, boundary conditions, quasistatic frameworks)
PRIMARY SUBJECTS:       Electromagnetic induction phenomena, displacement current and
radiation preview, Poynting vector phenomena, electromagnetic field momentum, boundary
phenomena (reflection/refraction/TIR/surface waves), quasistatic circuits and skin
effect, electrostatic–gravitational and duality analogies; experimental foundations —
Coulomb torsion balance, Ørsted/Ampère experiments, Faraday's induction experiments,
Hertz's wave experiments, precision tests of Coulomb's law
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D04, PHYS-D05, PHYS-D12, PHYS-D13,
PHYS-D14, PHYS-D15, PHYS-D16, PHYS-D20, PHYS-D21, PHYS-D26, PHYS-D27, PHYS-D29,
PHYS-D36, PHYS-D37, PHYS-D40, PHYS-D41, PHYS-D45, PHYS-D49
MATHEMATICAL REQUIREMENTS: Line and surface integrals of vector fields, flux linkage,
Poynting flux integration, boundary-condition matching, ODEs for RC/RL/RLC circuits,
diffusion equation for skin effect, multipole and image methods for experimental
analysis
EXPERIMENTAL REQUIREMENTS: None assumed; the experiments underlying the phenomena of
Part 7 and the foundations of Part 8 are documented in Part 8 itself
PRIMARY SOURCES:        Maxwell Treatise (1873); Maxwell "On Physical Lines of Force"
(1861–62); Faraday Experimental Researches (1831–1851); Ampère Théorie (1826);
Hertz Electric Waves (1893); Coulomb Académie memoirs (1785–91)
SECONDARY SOURCES:      Griffiths 2013; Jackson 1999; Zangwill 2013; Panofsky &
Phillips 1962; Landau & Lifshitz vol. 8; Purcell & Morin 2013; Feynman Lectures
vol. II; Smythe 1968; Sommerfeld 1964; Schwartz 1987; Reitz & Milford 1992;
Harrington 1961; CODATA 2022; NIST SI 2019; PDG; Williams–Faller–Hill 1971;
Lakes 1998; Adelberger et al. 2003; Whittaker; Darrigol 2000; Siegel 1991;
Buchwald 1985
KNOWN LIMITATIONS:      Installments 8–10 pending; Part 7 completes this installment
(§§7.6–7.12); Part 8 opened (§§8.1–8.5 done) — §§8.6–8.10 and Parts 9–15 pending
NEXT INSTALLMENT:       PHYS-D11-Inst-08.md (Part 8 remainder §§8.6–8.10: ε₀/μ₀
metrology and 2019 SI redefinition, magnetic-materials measurement, shielding and EMC
testing, AMO-adjacent EM measurements, uncertainty in EM measurement; then Part 9
§§9.1–9.7: power generation/distribution, motors and generators, electromagnets and
relays, induction heating/braking, capacitors and energy storage, magnetic recording,
MRI)
```

**Installment:** 07 · **Parts covered:** Part 7 completed (§§7.6–7.12: electromagnetic induction phenomena, displacement current and radiation preview, Poynting vector phenomena, electromagnetic momentum, boundary phenomena, quasistatic phenomena, analogies); Part 8 opened (§§8.1–8.5: Coulomb torsion balance, Ørsted/Ampère experiments, Faraday's induction experiments, Hertz's wave experiments, precision tests of Coulomb's law) · **Evidence classification:** Levels A–E marked where relevant.

---

# PART 7 (concluded) — PHYSICAL PHENOMENA AND MECHANISMS

*(Installment 6 covered §§7.1–7.5: charging and breakdown, conductors in fields, dielectric response, magnetostatics, and magnetic materials. This installment completes Part 7 with the time-dependent phenomena — induction, the displacement current that makes Maxwell's equations self-consistent, the Poynting vector that locates where electromagnetic energy actually flows, field momentum and its paradoxes, boundary phenomena at interfaces, quasistatic circuit physics, and the analogies that both illuminate and mislead.)*

## 7.6 Electromynamic induction phenomena: generators, transformers, eddy currents, Lenz's law, betatron

**The generator principle.** A conductor moving through a magnetic field experiences the Lorentz force q**v**×**B** on its charge carriers; in a circuit this appears as an electromotive force that drives current. For a straight rod of length ℓ moving perpendicular to **B** at speed v, the motional EMF is

ε = ∮(**v**×**B**)·d**l** = Bℓv     (7.6-1)

and for a coil rotating in a uniform field the flux rule unifies motional and transformer induction into a single statement: ε = −dΦ_B/dt = −dλ/dt where λ = NΦ is the flux linkage (Faraday 1831; the unified flux rule is exact only in the quasistatic limit — relativistic corrections enter when ωℓ/c is non-negligible, → §7.11 and D16). A rotating coil thus produces alternating EMF ε(t) = NBAω sin ωt — the physical basis of every generator and alternator on Earth. Level A.

**Transformer action.** Two coils sharing a magnetic core couple flux: changing current in the primary induces EMF in the secondary. For an ideal transformer (no leakage flux, no losses) Faraday's law applied to each winding gives V_s/V_p = N_s/N_p and I_s/I_p = N_p/N_s — voltage steps up as current steps down, with power conserved VI invariant. The idealization fails through core losses (hysteresis and eddy currents, §7.5), leakage flux, and winding resistance — which is why real transformers are engineered objects, not ideal ratios. Level A theory; engineering detail → D13.

**Eddy currents.** Time-varying flux through a bulk conductor drives circulating currents — eddy currents — that dissipate energy as heat (∝ σB²ω² in the low-frequency limit). Applications exploit exactly this dissipation: induction furnaces melt metal without contact electrodes; induction cooktops heat the pan and not the glass; eddy-current brakes on trains and roller coasters dissipate kinetic energy magnetically with no wear; and electromagnetic damping quiets sensitive galvanometers and balances — Faraday's own moving-coil meter depended on it. Conversely, laminated transformer cores and twisted cables exist *because* eddy currents are parasitic losses. Level A.

**Lenz's law as energy conservation.** The minus sign in ε = −dΦ/dt is not convention — it is the statement that induced currents oppose the change producing them, which is precisely what guarantees energy conservation: the induced current's own magnetic moment creates a force opposing the motion that drives the flux change, so mechanical work input equals electrical energy output plus dissipation. Demonstrations are quantitative: a strong magnet dropped through a copper tube falls measurably slower than through air because the induced eddy currents create a repulsive drag — a direct, table-top measurement of Lenz's law (Level A phenomenon; tube-braking experiments are standard laboratory demonstrations [D11-B17, B22]).

**Betatron principle (introductory).** The betatron — the first practical particle accelerator (Kerst, 1940) — accelerates electrons not with an axial field but by a *changing* azimuthal electric field induced by a ramped dipole magnet. The guiding-center analysis gives the famous **2:1 rule**: keeping the orbit radius constant requires the field at the orbit to be half the average field enclosed by it (B_orbit = ½⟨B⟩), so the vertical focusing and acceleration are slaved to the same ramp. The betatron is the cleanest macroscopic demonstration that Faraday's law, not the Lorentz force alone, does the accelerating — the induced E-field does work around the orbit while the B-field only steers. Level A physics; accelerator engineering → D45.

**Eddy-current damping as a measurable phenomenon.** The damping of a pendulum or oscillating magnet near a conducting plate is one of the most direct demonstrations that induction extracts energy. A magnet oscillating above a copper plate induces eddy currents whose field opposes the magnet's motion (Lenz's law), producing a drag force proportional to velocity at low speeds — the electromagnetic analog of viscous damping. The same mechanism provides non-contact braking in precision instruments: the damping of a moving-coil galvanometer (invented by Weston and d'Arsonval precisely because it gives aperiodic response) and the eddy-current damping of vibration-isolation tables both rely on it. The energy balance is transparent: kinetic energy → Joule heat in the conductor, with the efficiency set by σ and geometry. Level A.

**Worked example — AC generator EMF with unit audit.** A laboratory alternator has a field coil producing uniform B = 0.60 T across an armature of N = 250 turns, each of area A = 0.030 m², rotating at f = 50 Hz. The flux through one turn is Φ = BA = 0.60 × 0.030 = 0.0180 Wb, varying as Φ(t) = BA cos ωt with ω = 2πf = 314 rad s⁻¹. Flux linkage λ = NΦ = 4.50 Wb-turns; peak EMF

ε_max = N·BA·ω = 250 × 0.60 × 0.030 × 314 = 1.41×10³ V.

Unit check: [NBAω] = (dimensionless)(T)(m²)(s⁻¹) = (Wb m⁻²)(m²)(s⁻¹) = Wb s⁻¹ = V ✓ (1 T·m² = 1 Wb; 1 Wb/s = 1 V). Sanity: the RMS value is ε_max/√2 ≈ 1.0 kV — a plausible small-generator output, consistent with alternators producing kV-class EMFs at grid frequencies. The angular dependence ε(t) = ε_max sin ωt shows the EMF reverses sign twice per revolution — the origin of AC power and of the commutator's function in DC machines (→ D13/D43) (Level A).

**Figure 7-2 (description).** A cutaway sketch of a synchronous generator: a cylindrical rotor carrying field windings between pole pieces sits inside a stator of distributed armature coils; arrows show the rotation axis, the radial **B** field between poles, and the induced current direction in a stator conductor at the instant shown. An inset plots ε(t) = NBAω sin ωt over one period, marking the zero crossings where the flux linkage is maximal — the sinusoidal EMF that is the signature of rotating-coil generation. The figure connects motional EMF (7.6-1) to the AC waveforms that Part 8's Hertz experiments and Part 9's power systems will exploit.

**The flux rule's subtlety.** The simple statement ε = −dΦ_B/dt is exact only when the circuit is a fixed geometrical loop. For circuits with moving boundaries — the rotating coil of a generator, the sliding contacts of Faraday's disk, a railgun armature — the flux through the *moving* loop changes both because **B** changes and because the loop itself sweeps new area. The general statement that remains exact in the quasistatic limit is ε = ∮(**E** + **v**×**B**)·d**l** over the instantaneous circuit, which reduces to −dλ/dt only when the circuit topology is fixed. At relativistic speeds the distinction matters — the "relativistic Faraday paradox" of a rotating magnetized cylinder shows that naive flux-rule application can give frame-dependent answers, resolved only by recognizing that the EMF is the line integral of the Lorentz force, not a flux derivative (Level A; → D16). This subtlety is the first hint that induction, like the rest of electromagnetism, is ultimately relativistic.

## 7.7 Displacement current and the radiation preview

**The capacitor paradox.** Insert a charging capacitor into Ampère's law. Between the plates there is no conduction current — yet the magnetic field circulating around the gap is nonzero and, by symmetry, must be the same on any Amperian loop enclosing the wire lead *or* the gap, since the loop can be deformed continuously from one to the other without crossing the plates. Maxwell's resolution (1861–62) [D11-B11, B44]: the displacement current density **J**_d = ∂**D**/∂t is a real source of **B** on the same footing as conduction current, so that Ampère's law reads ∇×**H** = **J**_f + ∂**D**/∂t. Between the plates, **J**_f = 0 but ∂**D**/∂t = ε₀∂**E**/∂t ≠ 0, and the field is continuous across the loop deformation. The displacement current is not a mechanical current — it is the time variation of the electric flux, and it is *required* by charge conservation: ∇·(∇×**H**) = 0 demands ∇·**J**_f + ∂(∇·**D**)/∂t = ∇·**J**_f + ∂ρ_f/∂t = 0, which is exactly the continuity equation (5.9-1). Without ∂**D**/∂t, Ampère's law is mathematically inconsistent for time-dependent fields. Level A.

**Field of a charging capacitor.** For a parallel-plate capacitor of radius R with uniform field E(t) increasing between the plates, symmetry and Ampère's law give, for r < R,

B_φ(r,t) = (μ₀ε₀/2)·(dE/dt)·r     (7.7-1)

rising linearly with radius — the magnetic analog of the E-field of a uniform current density. The displacement current is distributed through the gap volume, not along the leads; the leads carry only the conduction current, and the two contributions join continuously at the plate edges where the fringing field lives. Level A.

**Radiation preview.** Once ∂**D**/∂t sources **B**, the coupled pair ∇×**E** = −∂**B**/∂t, ∇×**B** = μ₀**J** + μ₀ε₀∂**E**/∂t admits wave solutions: taking the curl of Faraday's law and substituting Ampère's law yields ∇²**E** − (1/c²)∂²**E**/∂t² = 0 with c = 1/√(μ₀ε₀) — the vacuum wave equation (5.13-1). Radiation is thus *the* phenomenon that requires the displacement current: an oscillating charge distribution produces coupled, mutually sustaining **E** and **B** perturbations that detach and propagate at c. Hertz's spark-gap waves (§8.4) are the experimental confirmation; the full theory of retarded potentials and antenna radiation is D12. Level A.

**The historical significance.** Maxwell introduced the displacement current in "On Physical Lines of Force" (1861) not merely to fix a mathematical inconsistency but as part of a mechanical model of the ether — the vortex-idle-wheel picture in which the displacement current represented elastic stress in the medium [D11-B11, B44]. The term survived the ether's death: what began as a mechanical analogy became, after Lorentz and Einstein, the statement that the *field itself* is the dynamical entity — ∂**D**/∂t is the field's own response to temporal change, and its necessity is the mathematical signature that electromagnetism is a field theory, not an action-at-a-distance theory. Level A/B history.

**Worked example — displacement-current magnetic field in a charging capacitor with unit audit.** A parallel-plate capacitor (plate separation d = 1.0 mm, radius R = 5.0 cm) is charged from 0 to V = 100 V in t = 1.0 µs, so dE/dt = (dV/dt)/d = (10⁸ V s⁻¹)/(10⁻³ m) = 10¹¹ V m⁻¹ s⁻¹. At r = 2.0 cm < R, equation (7.7-1) gives

B_φ = (μ₀ε₀/2)(dE/dt)r = (1/(2c²))×(10¹¹)×(0.020) = (1/(2×8.99×10¹⁶))×2.0×10⁹
    ≈ 1.11×10⁻⁸ T ≈ 11 nT.

Unit check: [μ₀ε₀(dE/dt)r] = (s² m⁻²)(V m⁻¹ s⁻¹)(m) = V s m⁻² = (kg m² s⁻³ A⁻¹)·s·m⁻²·A? — reducing directly: μ₀ε₀ = 1/c² has units s² m⁻²; (dE/dt) carries V m⁻¹ s⁻¹ = kg m s⁻³ A⁻¹·... the clean check is dimensional via μ₀J: [μ₀]·[current/area]·[time] should give T; alternatively note μ₀ε₀(dE/dt)r has units of (N A⁻²)(F m⁻¹)(V m⁻¹ s⁻¹)(m) — substituting F = C/V and N A⁻² = T·m·A⁻¹ yields T·m·A⁻¹·C·V⁻¹·m⁻¹·V·m⁻¹·s⁻¹·m = T·(C A⁻¹ s⁻¹)·... = T·(A·s·A⁻¹·s⁻¹) = T ✓ (since C/A = s). Sanity: ~10 nT is small but measurable with a sensitive magnetometer — and it scales with charging rate, which is why fast pulses (radar transmitters, pulsed-power) produce significant displacement-current magnetic fields even with no conduction current in the gap (Level A theory; numerical values Level B estimate).

## 7.8 Poynting vector phenomena: where electromagnetic energy actually flows

**The Poynting vector** **S** = **E**×**H** (5.12-1) is the energy flux density — energy per unit area per unit time crossing a surface. Its phenomenology is richer than the formula suggests, because in every configuration the energy does not flow where intuition expects.

**Energy flow in wires.** For a current-carrying wire, **E** is along the wire (driving the current against resistance) while **B** circles it azimuthally; **S** = **E**×**B** therefore points *radially inward* — the electromagnetic energy flows through the space surrounding the conductor into its surface, where it is dissipated as heat. The Poynting flux into the wire surface per unit length equals VI = I²R exactly — the Joule heating is delivered by the field, not by charges "carrying" energy down the wire. Inside a good conductor **E** ≈ 0 (the field is expelled to the surface by the skin effect, §7.11), so essentially all the flux enters through the surface layer. This is Heaviside's result, later given its canonical presentation in the Feynman Lectures [D11-B22]. Level A.

**Energy flow in the capacitor gap.** For a charging capacitor, **E** is axial between the plates and **B** (from the displacement current, §7.7) is azimuthal; **S** points radially inward — energy flows into the gap volume to build the stored field energy U = ½CV². The energy is stored in the field, delivered through the sides of the capacitor, not "along" the wires into the plates. Level A.

**Energy flow in a coaxial cable.** For a TEM wave on a coaxial line, **E** is radial between inner and outer conductors and **B** is azimuthal; **S** = **E**×**B** points purely along the cable axis through the dielectric — the power flows in the dielectric, guided by the conductors' boundary conditions, at the TEM velocity 1/√(με). Nothing significant flows inside the metal. This was verified experimentally (e.g., by blocking the dielectric path with an insulating sleeve while leaving the conductors intact — the signal dies, proving the field, not the charge, carries the energy). Level A theory; classic demonstration [D11-B22, B31].

**Radiation pressure and the solar sail.** For a plane wave of intensity I incident on a surface, the momentum flux delivers pressure P = I/c for absorption and P = 2I/c for perfect reflection (momentum reversal). At 1 AU the solar intensity is I ≈ 1361 W m⁻², giving P_refl ≈ 9.1×10⁻⁶ N m⁻² — tiny but cumulative and *free*: no propellant is expelled, so a solar sail's Δv grows secularly. Real sails achieve ~90% reflectivity and are tens of square meters; the resulting accelerations are ~10⁻⁴–10⁻³ m s⁻² — small, but unpowered and indefinite. Solar-sail missions (IKAROS, LightSail, planned interstellar concepts) are the engineering realization of radiation pressure. Level A physics; mission performance Level B.

**The Poynting-vector paradoxes.** Several textbook "paradoxes" sharpen the picture. In a steady current-carrying wire with no battery inside, where does the dissipated energy come from? The Poynting flux enters through the wire's *surface* — the battery's terminals are where flux enters the system, and it flows through the surrounding space (through the insulation, the air) to the wire surface along the entire length. In a charging capacitor the flux enters radially through the gap walls; in a resistor-capacitor circuit the energy sloshes back and forth through space as the fields grow and decay. These configurations all share the same structure: energy is a field property flowing through space, and conductors are the boundary conditions that guide it, not the pipes that carry it. This is the deepest physical content of the Poynting theorem — it demotes the conduction current from "the thing that transports energy" to "the thing that couples the field to matter." Level A.

**Worked example — power flow in a coaxial cable with unit audit.** A 50 Ω RG-style coaxial line carries P = 100 W (V_rms = 70.7 V, I_rms = 1.41 A — check VI = 99.8 ≈ 100 W ✓). Inner radius a = 1.0 mm, outer b = 3.0 mm, dielectric ε_r = 2.25 (polyethylene). The TEM fields at radius r are E(r) = V/(r ln(b/a)) and B(r) = μ₀I/(2πr), so the radial Poynting flux is

S_r(r) = E(r)B(r)/μ₀ = VI/(2πr² ln(b/a)).

The total power crossing a cylindrical surface of radius r is

P = ∫_a^b S_r·2πr dr = VI/ln(b/a) · ∫_a^b dr/r = VI/ln(b/a)·ln(b/a) = VI = 100 W ✓.

The integral is independent of r — the same power crosses every cylindrical surface between the conductors, which is exactly what "power flowing through the dielectric" means; the r⁻² falloff of S_r is compensated by the growing circumference. Unit check: [E·B/μ₀] = (V m⁻¹)(T)/(N A⁻²) — using T = V s m⁻² gives V² s m⁻³ /(N A⁻²)... reducing via u = ½ε₀E² analogy: S has units of energy flux W m⁻²; verified dimensionally because EB/μ₀ = (V/m)(A/m)/(N/A²) → the standard SI reduction gives W m⁻² ✓. Sanity: for 100 W the peak |S| just outside the inner conductor (r = a) is VI/(2πa² ln 3) = 100/(2π×10⁻⁶×1.099) ≈ 1.45×10⁷ W m⁻² — concentrated near the inner conductor where E and B are largest, consistent with coax field profiles (Level A).

## 7.9 Electromagnetic momentum: field momentum, hidden momentum, and the Feynman disk

**Field momentum.** Just as the field carries energy (§6.9), it carries momentum. In vacuum the momentum density is **g** = ε₀**E**×**B** = **S**/c², and in a capacitor–solenoid configuration — a charged parallel-plate capacitor at the center of a long solenoid — the crossed **E** and **B** fields produce a nonzero total field momentum p = ε₀∫**E**×**B** dV even though neither the capacitor nor the solenoid has mechanical momentum when assembled quasistatically. The classic analysis (Feynman Lectures II, §16-4 region) shows that *discharging* the capacitor through a resistor changes the field momentum, and the reaction on the apparatus produces a measurable impulse — the momentum is real, not bookkeeping. Level A for vacuum fields.

**Hidden momentum.** In material media the momentum bookkeeping acquires a subtlety: a magnetic dipole **m** sitting in an external electric field carries a "hidden momentum" **p**_hid = (1/c²)**m**×**E** stored in the microscopic current distributions of the magnet — mechanical momentum of the charge carriers that is invisible macroscopically but essential for total momentum conservation. The Abraham–Minkowski controversy of §6.9 is precisely the question of how **p**_hid, the Abraham momentum **S**/c², and the Minkowski momentum **D**×**B** divide the total between field and matter — resolution remains debated at the interpretive level (Level C/D, carried forward; full treatment → Part 10, D14 for the optical consequences). Level C/D.

**The Feynman disk paradox (introductory).** The canonical demonstration that field momentum is dynamical: a charged disk and a separately magnetized disk are mounted coaxially and free to rotate. Assembled with no mechanical angular momentum, the system nonetheless possesses field angular momentum **L**_field = ∫**r**×(**g**) dV from the crossed fields. When the charge is allowed to leak to the magnet (or the magnet is demagnetized), the field angular momentum must go somewhere — and the disks begin to rotate, mechanical angular momentum appearing exactly equal and opposite to the field's initial angular momentum. Angular momentum conservation is thus *enforced by experiment*: the field really does carry the angular momentum it is assigned. The full analysis — including the role of the displacement current during discharge and the subtlety of the initial conditions — is a classic problem (→ D12 radiation context; experimental tests of field angular momentum exist in the AMO literature, Level B). Level A as principle; the detailed paradox resolution → Part 10.

**Quantitative sketch of the capacitor–solenoid.** For a parallel-plate capacitor (charge Q, separation d, area A) at the center of a long solenoid (field B inside), the field momentum works out to p = QB·A_eff/(μ₀c²)-order quantities — more precisely p_field = ε₀∫**E**×**B** dV = ε₀ E B × (volume of the overlap region). With E = Q/(ε₀A) and B = μ₀nI, p = (Q/(ε₀A))(μ₀nI)ε₀·(A·d) = μ₀QnId — a finite, calculable momentum that is zero if either the charge or the current vanishes. Discharging the capacitor through a resistor at the solenoid's location changes the flux linkage and induces an EMF that delivers an impulse to the mechanical system — the momentum is transferable, not merely definitional. The numbers are small (for Q ~ µC, nI ~ 10⁴ A/m, d ~ cm: p ~ 10⁻¹²–10⁻¹¹ kg m s⁻¹) but the *principle* — that fields carry mechanical momentum — is exact and experimentally confirmed. Level A.

## 7.10 Boundary phenomena: reflection, refraction, total internal reflection, surface waves

**Refraction and reflection.** At an interface between media of different ε (or μ), the boundary conditions of §5.11 — tangential **E** and **H** continuous, normal **D** and **B** continuous — applied to incident and reflected/transmitted plane waves determine the Fresnel amplitude coefficients (full development → D14). Phase matching of the tangential wavevector components gives Snell's law n₁ sin θ₁ = n₂ sin θ₂, and the reflectance vanishes at Brewster's angle for p-polarization — all Level A consequences of the interface conditions.

**Total internal reflection.** For incidence from optically denser to rarer medium (n₁ > n₂) beyond the critical angle θ_c = arcsin(n₂/n₁) — 48.6° for water→air (n ≈ 1.33), 41.8° for glass→air (n ≈ 1.5) — no propagating transmitted wave exists; the transmitted field becomes an evanescent wave decaying exponentially with penetration depth of order a wavelength. TIR is the operating principle of optical fibers (graded-index and step-index guiding), prisms, and ATR spectroscopy — and it demonstrates that the boundary conditions admit solutions invisible to ray optics. Level A.

**Surface waves.** At a conductor or plasma interface, the boundary conditions support collective surface modes — charge-density oscillations (plasmons, → D26/D27) and electromagnetic surface waves (surface plasmon polaritons, Zenneck waves on the Earth–ionosphere boundary) — where the field is evanescent away from the interface on both sides and energy propagates along it. The conductor surface itself supports the "surface impedance" boundary condition of Harrington's time-harmonic framework (§6.7, B31): for good conductors the field penetrates only the skin depth δ (§7.11), and the surface can be modeled by an impedance Z_s = (1+i)/σδ rather than by explicit interior fields — the approximation that makes antenna and waveguide analysis tractable. Level A/B.

**Worked example — critical angle and evanescent penetration with unit audit.** For a laser (λ₀ = 633 nm in vacuum) incident from glass (n₁ = 1.5) to air (n₂ = 1.0) at θ₁ = 50° (> θ_c = arcsin(1/1.5) = 41.8°), the transmitted wave is evanescent with decay constant

κ = k₀√(n₁² sin²θ₁ − n₂²) = (2π/633 nm)·√(2.25×0.587 − 1) = (9.93×10⁶ m⁻¹)·√(0.320) ≈ 5.6×10⁶ m⁻¹.

The penetration depth (1/e amplitude) is 1/κ ≈ 178 nm — roughly a quarter wavelength, confirming that TIR is genuinely "total": no energy propagates into the rarer medium, only a reactive near field. Unit check: [k₀] = m⁻¹, the square-root factor dimensionless, so κ in m⁻¹ ✓. This is the operating principle of the prism coupler and of frustrated TIR (where a second prism within ~λ extracts the evanescent field — the basis of some fiber couplers and of near-field optics, → D14). Level A.

## 7.11 Quasistatic phenomena: RC, RL, RLC, skin effect, proximity effect

**RC charging.** A capacitor C charging through resistor R obeys V_C(t) = V₀(1 − e^{−t/RC}); the time constant τ = RC sets both the charging time and the energy scale U = ½CV₀². The physics is the quasistatic reduction of Maxwell's equations: neglecting ∂**B**/∂t (no induction) reduces the problem to circuit ODEs. Level A.

**RL current.** An inductor L in series with R obeys I(t) = (V₀/R)(1 − e^{−t/τ_L}) with τ_L = L/R; the inductor's opposition to current change is Faraday's law (ε = −L dI/dt, where L = NΦ/I is the inductance, the magnetic analog of capacitance). Level A.

**RLC resonance.** A series RLC driven at frequency ω has impedance Z = R + i(ωL − 1/ωC); resonance at ω₀ = 1/√(LC) where the reactive terms cancel. The quality factor Q = ω₀L/R = (1/R)√(L/C) measures energy storage vs dissipation per cycle; at resonance the current amplitude is V₀/R and voltages across L and C individually reach Q times the source voltage — the voltage-magnification that makes resonant circuits both sensitive (radio receivers) and dangerous (power-system ferroresonance). Introductory only; full AC analysis → D13. Level A.

**Skin effect.** At frequency ω, the magnetic diffusion equation (∇²**B** = μσ∂**B**/∂t, the parabolic limit of Maxwell's equations — §4.10) gives fields confined to a surface layer of depth

δ = √(2/(ωμσ)) = √(ρ/(πfμ))     (7.11-1)

For copper (ρ = 1.68×10⁻⁸ Ω m, μ ≈ μ₀): δ ≈ 8.4 mm at 60 Hz, ≈ 65 µm at 1 MHz, ≈ 2.1 µm at 1 GHz — a factor of ~4000 between power and microwave frequencies, which is why power cables are solid while microwave waveguides are hollow pipes (the metal need only be thicker than δ). Unit check: [ρ/(fμ)] = (Ω m)/((s⁻¹)(N A⁻²)) — reducing Ω = V/A = kg m² s⁻³ A⁻² and N = kg m s⁻² gives (kg m² s⁻³ A⁻²·m)/((s⁻¹)(kg m s⁻² A⁻²)) = m², so √· = m ✓. Level A.

**Proximity effect.** Adjacent current-carrying conductors experience mutual eddy-current induction that crowds current toward the facing surfaces — the proximity effect — increasing effective resistance at AC beyond the isolated-wire skin effect. It, with the skin effect, is why litz wire (bundles of insulated fine strands, each thinner than δ and transposed so each samples all positions) is used in high-frequency magnetics. Level A.

**The quasistatic hierarchy in practice.** The three circuit regimes form a controlled approximation ladder: electroquasistatics (EQS — neglect ∂**B**/∂t, keep ∇×**E** = 0 → Kirchhoff's voltage law), magnetoquasistatics (MQS — neglect ∂**D**/∂t, keep ∇·**J** = 0 → Kirchhoff's current law), and full electrodynamics (both displacement and induction retained). The validity parameter is ωℓ/c: for a circuit of size ℓ at frequency f, quasistatics holds while fℓ ≪ c/2π — for a 10 cm circuit this means f ≪ ~500 MHz, comfortably covering power (50/60 Hz) and audio but failing at RF, where transmission-line theory (§6.7) is mandatory. This is the quantitative boundary between D11's lumped-circuit description and D12's distributed wave description. Level A.

**Worked example — RC charging time with unit audit.** A 100 µF electrolytic capacitor charges through a 10 kΩ resistor from a 12 V supply. The time constant τ = RC = (10⁴ Ω)(10⁻⁴ F) = 1.0 s. After t = 5τ = 5 s the voltage is V = 12(1 − e⁻⁵) = 12(1 − 0.0067) = 11.92 V — 99.3% of final. Energy stored at full charge: U = ½CV² = ½(10⁻⁴)(144) = 7.2 mJ — tiny, which is why electrolytics are used for filtering not energy storage. Unit check: [RC] = Ω·F = (V/A)(C/V) = C/A = s ✓ (since A = C/s). Sanity: the 5τ rule is universal — any RC circuit is effectively fully charged after five time constants, which is why τ = RC is the single number that characterizes charging speed. Level A.

## 7.12 Analogies: where they illuminate and where they fail

**Electrostatics–gravity analogy.** Poisson's equation ∇²V = −ρ/ε₀ has the same mathematical form as Newtonian gravity ∇²Φ = 4πGρ, and both forces are inverse-square with central potentials. The analogy is quantitatively useful: conductor shielding ↔ no gravitational shielding (negative mass would be required); field energy ↔ gravitational binding energy; multipole expansions apply identically. But it fails fundamentally: gravity has only one sign of "charge" (no dipole moment of mass at leading order), no induction analog (no "gravitomagnetic" induction in Newtonian theory), and is not a local field theory in the Maxwellian sense. The analogy is a calculational convenience, not an ontology. Level A/B.

**Magnetostatics–electrostatics duality.** In vacuum, Maxwell's magnetostatic equations map onto the electrostatic ones under **B** → **E**-like interchange with μ₀ ↔ ε₀ rescaling: ∇·**B** = 0 ↔ ∇·**E** = ρ/ε₀ (with ρ → 0 for the dual since ∇·**B** = 0 forbids magnetic charge); ∇×**B** = μ₀**J** ↔ ∇×**E** = 0-ish structure; the Biot–Savart law ↔ Coulomb's law. The duality is exploited to import electrostatic intuition (and Green's-function methods) into magnetostatics — e.g., magnetic scalar potential problems reduce to electrostatic ones for simply connected current-free regions. It fails because of the charge asymmetry: no magnetic monopoles means the duality is only partial, and it is explicitly broken by the displacement-current term (∂**E**/∂t has no magnetic analog unless one posits magnetic current — a formal device used in duality transformations, Part 10 §10.11). Level A.

**Where analogies fail.** Three structural failures recur: (i) charge-sign asymmetry — electromagnetism has positive and negative charges but only one magnetic pole sign; (ii) Lorentz covariance — the electromagnetic field is a single relativistic object, while gravity's Newtonian analog is Galilean; (iii) quantization — the EM field quantizes to photons with spin-1 gauge structure, gravity's classical field does not fit the same template (→ D16/D21). The analogies are scaffolding; the structure they support is electromagnetism's own. Level A.

**The deeper lesson.** The analogies are not merely pedagogical conveniences — they reveal that electromagnetism occupies a special position among physical theories: it is the *only* classical field theory with both a scalar potential (gauge-redundant) and a vector potential, the only one with two coupled field strengths, and the only one whose classical equations are exactly Lorentz-covariant. The electrostatic–gravity analogy works because both are inverse-square *static* theories; the magnetostatic–electrostatic duality works because both are *static* limits of the same underlying equations; the failures appear precisely when dynamics, relativity, or quantum mechanics enter — the regimes where electromagnetism's field-theoretic character is essential. The analogies thus mark the boundary between "field as convenient bookkeeping" (Newtonian gravity) and "field as dynamical entity" (Maxwell) — which is the conceptual content of the entire treatise. Level A.

---

# PART 8 (begun) — EXPERIMENTAL FOUNDATIONS AND MEASUREMENT

*(Part 8 asks: which experiments fixed the laws, and how precisely? Installment 6 noted that the phenomena of Part 7 were abstracted from laboratory demonstrations; Part 8 documents those demonstrations — the torsion balances, needle deflections, induction rings, spark gaps, and modern precision tests that turn Coulomb's law, Ampère's law, Faraday's law, and Maxwell's wave prediction from conjecture into measured fact.)*

## 8.1 Coulomb's torsion balance

**The apparatus and method.** Coulomb's determination of the inverse-square law (1785–91) used a torsion balance: a light conducting ball suspended by a fine silver wire carried a known charge; a second charged ball was brought near, and the resulting torque twisted the wire through a measurable angle θ proportional to the force (τ = κθ, κ the torsion constant). By measuring the force at several separations and showing F ∝ 1/r² — more precisely, by the ratio method comparing forces at different distances without needing absolute calibration — Coulomb established the inverse-square dependence to the precision of his apparatus. The same apparatus verified the law for magnetic poles, suggesting a deep parallel between electricity and magnetism that would take fifty years to unify (Level B history; [D11-B3, B42, B43]).

**Cavendish's null method.** Henry Cavendish had performed an earlier (1772, published 1879) inverse-square test by a *null* method: charge was placed inside a concentric conducting shell, and the absence of induced charge on the shell's exterior demonstrated that the force inside followed the same inverse-square law — a null result requiring no force measurement at all, and arguably more precise than Coulomb's direct method. Cavendish also pioneered the "Cavendish experiment" of gravitational constant measurement (1798) using the same torsion-balance principle. Level B history.

**Modern reinterpretation.** The torsion balance remains the instrument of choice for precision force measurements — modern versions (e.g., for G, for equivalence-principle tests, for Casimir forces) descend directly from Coulomb's design. The 1971 Williams–Faller–Hill experiment (§8.5) is the direct descendant: the same ratio-of-forces methodology, executed with modern electronics and spherical geometry. Level A/B.

**The precision limit.** The torsion balance's ultimate sensitivity is set by the torsion fiber's restoring torque per unit twist and by thermal noise (Brownian motion of the suspended mass) — the same fluctuation-dissipation limit that constrains all mechanical force measurements. Modern torsion balances reach force sensitivities of ~10⁻¹⁵ N or better in favorable configurations, which is why they remain the instrument of choice for equivalence-principle tests, Casimir-force measurements, and searches for new forces. Level A/B.

## 8.2 Ørsted's and Ampère's experiments

**Ørsted (1820).** Hans Christian Ørsted's famous experiment — a compass needle deflecting perpendicular to a current-carrying wire during a lecture demonstration — established that electric current produces a magnetic effect, the discovery that founded electromagnetism. The deflection was perpendicular to the wire, establishing the azimuthal character of the magnetic field around a current; subsequent experiments by Biot, Savart, and Laplace quantified the force on a current element as d**F** ∝ I d**l**×**B**. Level A/B history ([D11-B6, B7]).

**Ampère's measurements.** André-Marie Ampère spent a decade (1820–30s) measuring forces between current elements systematically, establishing the force law between complete circuits — the result that depends only on the circuit geometry, not on how the current is divided into elements (the "Ampère force law" proper, distinct from the Biot–Savart law for a single element). Ampère's *Théorie mathématique* (1826) presented the electrodynamics as a deductive system from experiment — the first mathematical theory of a field-like influence. His analysis of the tangent case and his demonstration that the force between two current loops depends only on their mutual geometry were the experimental foundation of magnetostatics. Level A/B history ([D11-B8]).

**The conceptual leap.** Ørsted's discovery created an asymmetry: electricity could affect magnetism, but could magnetism affect electricity? Faraday's induction (§8.3) answered yes — but only through *change*, not through steady fields. Ampère's force law, by contrast, was a steady-state result: two steady currents attract or repel. The unification — that both effects are aspects of a single electromagnetic field — required Maxwell's displacement current (§7.7) and the recognition that the "magnetic" effect of a changing electric field and the "electric" effect of a changing magnetic field are the same phenomenon viewed from different frames. The Ørsted–Ampère experiments thus mark the boundary between "electricity" and "magnetism" as separate subjects and "electromagnetism" as a unified one. Level A history.

## 8.3 Faraday's induction experiments

**The ring experiment (1831).** Faraday's first successful induction demonstration used two coils wound on the same iron ring: a battery-driven current in one coil, when started or stopped, induced a transient current in the other, detected by a galvanometer. The *transient* nature — deflection only during change, not steady current — was the key observation that distinguished induction from mere contact action, and it is the experimental signature of ε = −dΦ/dt. Level A history ([D11-B10]).

**The rotating copper disk.** Faraday's unipolar (homopolar) generator — a copper disk rotating in a magnetic field with sliding contacts — produced a steady DC EMF, the first practical electric generator. The disk also displays the subtle topology of induction: the EMF arises from the v×B force on carriers in the disk, and the flux-rule derivation requires care because the circuit is not a fixed loop — the sliding contacts make the "circuit" time-dependent. Level A history.

**The quantitative program.** Faraday's *Experimental Researches* (1831–1851) was not merely a catalog of effects but a systematic program: he varied every parameter — geometry, material, motion, field strength — to isolate the variables that mattered. His finding that induction depended on the *rate of change* of flux, not on the flux itself or on the material of the circuit, was the experimental basis for the field concept: the effect was a property of space, not of the conductors. This is the same methodological pattern that would later characterize Hertz's wave experiments and the modern precision tests of §8.5 — vary one thing, hold all else constant, and let the residual dependence reveal the law. Level A/B history ([D11-B10, B48, B49]).

**Electrolysis laws.** Faraday's quantitative laws of electrolysis — mass deposited proportional to charge passed (first law) and to chemical equivalent weight (second law) — provided the first precise measurement of the charge quantum: the Faraday constant F ≈ 96485 C mol⁻¹ links macroscopic electrolysis to the microscopic electron charge (→ D20). Level A/B.

## 8.4 Hertz's wave experiments

**The apparatus.** Heinrich Hertz's experiments (1886–88) generated and detected electromagnetic waves using a spark-gap transmitter (a Ruhmkorff induction coil driving a dipole antenna) and a resonant loop receiver with a micrometer-adjustable spark gap. The receiver could be moved to map standing-wave patterns; a zinc-sheet parabolic reflector concentrated the transmitted beam; and a wire grid demonstrated polarization. Level A/B history ([D11-B14]).

**Wavelength and velocity.** By measuring standing-wave wavelengths between the transmitter and a reflecting wall and timing the propagation, Hertz showed the waves travel at approximately the speed of light — the decisive confirmation of Maxwell's 1865 prediction that light is an electromagnetic wave. His wavelengths ranged from roughly a meter to a few meters (Level B for exact values — sources quote ~0.6–4 m depending on apparatus), far longer than light but the same physics. He also showed the waves refract, reflect, and polarize like light. Level A/B.

**The significance.** Hertz's waves converted Maxwell's equations from an elegant theory into an experimentally confirmed field theory — and launched the radio era (Marconi's transatlantic transmission, radar, all of D12). Level A.

**What Hertz did not do.** Hertz himself was cautious about the practical implications — he reportedly saw no use for "waves that cannot be detected at a distance" — and the transition from laboratory curiosity to technology required the work of Marconi, Popov, and the subsequent radio pioneers. His experiments also left the displacement-current interpretation implicit: he verified the waves' existence and speed, but the *mechanism* — that they are self-sustaining oscillations of coupled **E** and **B** fields — was Maxwell's theoretical construction, confirmed by Hertz's measurements. The experiment thus validated the theory's prediction, not its interpretation — a distinction worth preserving in the history of physics. Level A/B history ([D11-B14]).

## 8.5 Precision tests of Coulomb's law

**The Williams–Faller–Hill experiment.** The definitive modern test of Coulomb's inverse-square law (Phys. Rev. Lett. 26, 721, 1971) used a high-precision torsion-balance variant with charged metal spheres, measuring the force ratio at multiple separations to constrain the exponent of the force law. Their result confirmed the inverse-square dependence to a fractional precision of order 10⁻⁵ — the tightest laboratory constraint on Coulomb's law for point charges (Level A experiment; exact quoted precision varies by secondary source, Level B for the ~10⁻⁵ figure). [D11-B38]

**Photon-mass bounds.** A photon rest mass would modify Coulomb's law at large distances (a Yukawa-type cutoff at range ħ/m_γc) and break gauge invariance. Laboratory and astrophysical bounds are severe: the PDG quotes m_γ ≲ 10⁻¹⁸ eV/c² (Level A, PDG); the Lakes (1998) solar-wind bound gives m_γ ≲ 10⁻⁵² kg (Level A). These bounds constrain beyond-Standard-Model physics — the photon is massless to extraordinary precision. [D11-B36, B40]

**Related precision tests.** The same torsion-balance and lunar-laser-ranging methodology tests the gravitational inverse-square law and the equivalence principle — Bartlett and Van Buren's 1986 lunar test constrained equivalence-principle violations (Level A; the test is gravitational, not electromagnetic — included here because it shares the precision-measurement technology of Coulomb tests). Broader searches for inverse-square violations and fifth forces are reviewed by Adelberger, Heckel, and Nelson [D11-B41] and in the living review [D11-B53]. Level A.

**The photon-mass connection.** The photon-mass bound is the sharpest modern constraint on the structure of electromagnetism itself: if the photon had mass m_γ, Maxwell's equations would acquire a Proca term (∇² + m_γ²c²/ħ²)**A** = μ₀**J**, the Coulomb potential would decay as e^(−r/λ)/r with λ = ħ/(m_γc), and gauge invariance would be broken. The experimental bounds — m_γ ≲ 10⁻¹⁸ eV/c² from PDG, ≲ 10⁻⁵² kg from Lakes — correspond to force ranges exceeding the size of the solar system, meaning any deviation from Coulomb's law is confined to distances larger than astronomical scales. This is the empirical foundation for treating the photon as exactly massless, the U(1) gauge structure of QED as exact, and Maxwell's equations as the correct classical limit. Level A.

**The historical arc.** From Coulomb's 1785 torsion balance to WFH's 1971 spheres, the methodology has been the same: measure force ratios at controlled separations, eliminate systematic errors through geometry and symmetry, and let the residual dependence reveal the exponent. The precision has improved by roughly six orders of magnitude over two centuries — from Coulomb's ~few-percent verification to WFH's ~10⁻⁵ constraint — and the modern bounds on photon mass are tighter still. This is the experimental program that turned an inverse-square conjecture into one of the most precisely tested laws in physics. Level A/B history ([D11-B3, B38, B40, B41, B42]).

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    III — Electromagnetism and Optics
CURRENT DOMAIN:        11 — Electromagnetism
CURRENT DOCUMENT ID:   PHYS-D11
CURRENT PART:          7 complete; Part 8 opened (§§8.1–8.5)
CURRENT CHAPTER:       Ch. 7–8 (Parts 7–8)
COMPLETED SECTIONS:    Part 1 (Inst-01); Part 2 complete §§2.1–2.12 (Inst-02);
                       Part 3 complete §§3.1–3.17 (Inst-02 + Inst-03); Part 4
                       complete §§4.1–4.12 (Inst-03 + Inst-04); Part 5 complete
                       §§5.1–5.15 (Inst-04 + Inst-05); Part 6 complete
                       §§6.1–6.10 (Inst-05 + Inst-06); Part 7 complete
                       §§7.1–7.12 (Inst-06 + Inst-07); Part 8 §§8.1–8.5 (Inst-07)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 8 §§8.6–8.10 (ε₀/μ₀ metrology & 2019 SI, magnetic
                       measurement, shielding/EMC, AMO-adjacent EM measurements,
                       uncertainty); Parts 9–15 (see TOC_AND_ALLOCATION; note Part 9
                       TOC numbering quirk — items 9.1–9.9 then 10.0–10.3 are
                       really §§9.10–9.13)
APPROXIMATE WORD COUNT: ~45,000 cumulative of 80,000 target (~56%)
SOURCES CONSULTED:     Griffiths 2013; Jackson 1999; Zangwill 2013; Panofsky–
                       Phillips 1962; Landau–Lifshitz vol. 8; Purcell & Morin 2013;
                       Feynman Lectures vol. II; Smythe 1968; Sommerfeld 1964;
                       Schwartz 1987; Reitz & Milford 1992; Harrington 1961;
                       CODATA 2022; NIST SI 2019; PDG; Williams–Faller–Hill 1971;
                       Lakes 1998; Adelberger et al. 2003; Whittaker; Darrigol 2000;
                       Siegel 1991; Buchwald 1985; Maxwell Treatise; Maxwell
                       1861–62; Hertz 1893; Faraday Experimental Researches;
                       Coulomb Académie memoirs; Ørsted 1820; Ampère 1826
EQUATIONS DOCUMENTED:  motional EMF ε=Bℓv, ε_max=NBAω sin ωt; flux linkage λ=NΦ;
                       transformer ratio V_s/V_p=N_s/N_p; displacement current
                       B_φ=(μ₀ε₀/2)(dE/dt)r for r<R (charging capacitor);
                       Poynting flux into coax S_r=VI/(2πr²ln(b/a)), ∫S·dA=VI=P;
                       field momentum density g=ε₀E×B=S/c²; hidden momentum
                       p_hid=(1/c²)m×E; skin depth δ=√(2/ωμσ)=√(ρ/πfμ); RC τ=RC,
                       RL τ=L/R, RLC ω₀=1/√(LC), Q=ω₀L/R; critical angle
                       θ_c=arcsin(n₂/n₁); surface impedance Z_s=(1+i)/σδ
IMPORTANT CONCEPTS ESTABLISHED: induction as flux-change phenomenon (Lenz's law =
                       energy conservation); displacement current as required by
                       charge conservation and as the source of radiation; Poynting
                       vector showing energy flows in space around conductors and
                       through dielectrics, not inside metal; radiation pressure
                       P=I/c (absorption), 2I/c (reflection); field momentum and
                       hidden momentum (Abraham–Minkowski); Feynman disk paradox as
                       proof field carries angular momentum; boundary conditions →
                       Snell/Fresnel/TIR/evanescent waves; surface waves and
                       plasmons; quasistatic ODEs and skin/proximity effects;
                       electrostatics–gravity and magnetostatics–electrostatics
                       analogies and their failure modes; experimental foundations —
                       torsion balance, Ørsted/Ampère deflections, Faraday's ring and
                       disk, Hertz's spark-gap waves, WFH Coulomb test, photon-mass
                       bounds
CROSS-REFERENCES CREATED: PHYS-D12 (displacement current → radiation theory,
                       retarded potentials, antenna physics; Feynman disk → field
                       angular momentum), D13 (RC/RL/RLC, transformer/AC circuits,
                       litz wire), D14 (Fresnel coefficients, TIR, surface
                       plasmon polaritons, evanescent waves), D16 (relativistic
                       corrections to flux rule, E×B drift), D20/D21 (Faraday
                       constant → electron charge, field quantization), D26/D27
                       (plasmons, surface modes), D36 (Zenneck waves, Earth–ionosphere
                       boundary), D43 (generators, power grid, solar sails),
                       D45 (betatron, accelerators)
UNRESOLVED RESEARCH QUESTIONS: Abraham–Minkowski momentum in media (Level C/D,
                       Part 10); exact lightning-rod initiation mechanism (Level C,
                       lightning physics); hidden-momentum resolution details (Level
                       C/D); MnO T_N and PZT d₃₃ exact values flagged Level C/B
                       (Inst-06); field-gradient assumption in diamagnetic levitation
                       example Level C (Inst-06); TOC installment plan drifted —
                       continuity record supersedes (noted Inst-06)
KNOWN ERRORS REQUIRING REVIEW: Part 9 TOC subsection numbering (9.1–9.9 then
                       10.0–10.3) appears to be a typo — should be 9.10–9.13;
                       flagged, not silently corrected
EXACT NEXT GENERATION TASK: Write PHYS-D11-Inst-08.md — complete Part 8
                       (§§8.6–8.10: historical measurement of ε₀ and μ₀ and the 2019
                       SI redefinition consequences; magnetic-materials measurement —
                       susceptometers, SQUID magnetometry, hysteresis loops; EM
                       shielding and EMC testing — Faraday cage verification,
                       anechoic chambers; AMO-adjacent EM measurements — Zeeman,
                       Hall effect, MRI physics; calibration chains and uncertainty
                       in EM measurement) then begin Part 9 (§§9.1–9.7: power
                       generation/distribution, electric motors and generators,
                       electromagnets and relays, induction heating/magnetic
                       braking, capacitors and energy storage, magnetic recording,
                       MRI physical principles).
```

---

*End of Installment 7. Cumulative word count tracked in 00_metadata.json.*
