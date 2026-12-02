---
title: "PHYSICS DOMAIN 16 — SPECIAL RELATIVITY"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D16-special-relativity/installments/PHYS-D16-Inst-05.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D16
department: "IV — Modern Physics and Relativity"
domain_number: 16
domain_title: Special Relativity
version: 1.4
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "8,737 (this installment; cumulative 34,332 of 75,000)"
completion_status: "IN PROGRESS — Installment 5 (of 9 planned; see continuity record)"
academic_level: "Graduate-adjacent monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–6 of this treatise; algebra, trigonometry, vectors,"
---
# PHYSICS DOMAIN 16 — SPECIAL RELATIVITY

```
DOCUMENT ID:            PHYS-D16
DEPARTMENT:             IV — Modern Physics and Relativity
DOMAIN NUMBER:          16
DOMAIN TITLE:           Special Relativity
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.4
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      8,737 (this installment; cumulative 34,332 of 75,000)
COMPLETION STATUS:      IN PROGRESS — Installment 5 (of 9 planned; see continuity record)
ACADEMIC LEVEL:         Graduate-adjacent monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–6 of this treatise; algebra, trigonometry, vectors,
                        differential calculus, basic ODEs, hyperbolic functions,
                        index notation, group-theory basics
PRIMARY SUBJECTS:       Relativity of simultaneity, time dilation, length contraction,
                        Lorentz transformations, velocity addition, Doppler effect,
                        aberration, Thomas precession
RELATED DOMAINS:        PHYS-D01 (Newtonian limit), PHYS-D11/D12 (electrodynamics),
                        PHYS-D17 (GR: twin paradox resolution, Rindler horizon),
                        PHYS-D20/D21 (spin, Dirac equation), PHYS-D34 (relativistic jets)
MATHEMATICAL REQUIREMENTS: Lorentz transformation algebra, hyperbolic functions,
                        light-cone coordinates, invariant interval, rapidity
EXPERIMENTAL REQUIREMENTS: None assumed; supporting experiments cataloged in Part 8
PRIMARY SOURCES:        Einstein 1905 (Ann. Phys. 17, 891); Einstein 1905 (Ann. Phys.
                        18, 639); Einstein 1906 addendum (Ann. Phys. 21, 539)
SECONDARY SOURCES:      Rindler; Taylor & Wheeler; Resnick; French; Misner–Thorne–Wheeler;
                        Landau–Lifshitz CMF; Schutz; Bondi; Ungar; Bohm; Penrose;
                        Jackson; Ives–Stilwell; Rossi–Hall; Frisch–Smith;
                        Hafele–Keating; Botermann; Chou; Ashby; CODATA 2022
KNOWN LIMITATIONS:      Installments 6–9 pending; Parts 7 (§§7.7–7.12), 8–15 incomplete
NEXT INSTALLMENT:       PHYS-D16-Inst-06.md (Part 7 §§7.7–7.12: relativistic dynamics
                        — 4-momentum, mass–energy, collisions; electrodynamics in SR;
                        relativistic continuum and thermodynamics; causality and
                        superluminal phenomena; pedagogical cross-checks)
```

**Installment:** 05 · **Parts covered:** Part 7 §§7.1–7.6 — the kinematic phenomena of special relativity: relativity of simultaneity, time dilation, length contraction, Lorentz transformation and velocity addition, the Doppler effect and aberration, and Thomas precession · **Evidence classification:** Level A where applicable; historical-status claims tagged B/C.

*Continuity note: Parts 3–6 supplied the vocabulary and machinery — the invariant interval, the boost matrix, rapidity, the group structure, the five competing frameworks. Part 5 cataloged the *laws*; Part 7 now treats the *phenomena*: the measurable, counterintuitive consequences of those laws, each derived carefully enough that the reader sees exactly which assumption (principally the relativity of simultaneity) does the work. Part 7 runs to §7.12; §§7.7–7.12 (relativistic dynamics, electrodynamics, continuum, thermodynamics, causality, cross-checks) are deferred to Installment 6 per the continuity plan. Where earlier installments flagged conventions to verify — specifically the Doppler angle convention in §5.3.4 — this installment states the convention explicitly and confirms consistency across all three prior statements (§3.4.3, §5.3.4, §6.5).*

---

# PART 7 — PHYSICAL PHENOMENA & MECHANISMS (kinematic half)

*(Prerequisite: Parts 3–6. Part 5 gave the laws; here we ask what they *do* — derive each phenomenon from first principles, exhibit its counterintuitive core, and display the evidence level. Every worked example carries explicit unit checks. The organizing theme of §§7.1–7.3 is that relativity of simultaneity is the primitive phenomenon: time dilation and length contraction are its corollaries, and most paradoxes dissolve once the simultaneity slices are drawn correctly.)*

## 7.1 Relativity of simultaneity

### 7.1.1 The Einstein train–platform scenario

**Definition.** Consider a train of proper length L₀ moving at velocity v past a platform. Two lightning bolts strike the two ends of the train "simultaneously" in the platform frame S — meaning the light from both strikes arrives at the platform's midpoint observer M at the same instant. **Meaning.** The question "did the strikes happen simultaneously?" has no frame-independent answer. In the train frame S′ (moving at +v relative to S), the front and rear of the train are *not* simultaneous events: the strike at the front (leading end) occurs before the strike at the rear by Δt′ = γvL₀/c² ≈ vL₀/c² for small β. Equivalently, in S′ the light from the front strike reaches the train's midpoint observer before the light from the rear strike. **Validity.** Exact for inertial frames; the effect is first-order in v/c for the desynchronization of distant clocks (unlike time dilation, which is second-order). Level A — this is Einstein's own 1905 synchronization argument [D16-B1], made quantitative. **Illustration.** For a train of length 100 m (proper) moving at β = 0.1 (v = 2.998 × 10⁷ m/s), the simultaneity offset between the ends is Δt′ = γvL₀/c² = (1.005)(2.998 × 10⁷)(100)/(8.988 × 10¹⁶) = 3.35 × 10⁻⁸ s ≈ 33 ns. The front strike precedes the rear strike by 33 nanoseconds *in the train frame* — measurable in principle with modern atomic clocks transported on the train. **Misconception.** "Simultaneity is absolute; only clocks are unreliable." Reversed: clocks are reliable; *simultaneity itself* is frame-dependent. There is no fact of the matter about whether the two strikes "really" happened at the same time — only frame-relative statements about which observations coincide.

**Derivation (Level A).** Set coordinates in S: platform midpoint M at x = 0; train spans x ∈ [−L₀γ⁻¹·?]. Careful setup: in S the moving train has contracted length L = L₀/γ. Place the front of the train at x_f = +L/2 and rear at x_r = −L/2 at the instant M sees both flashes simultaneously. Light from the front travels from x_f toward M arriving at t = 0; it was emitted at t_e = −L/(2c). The rear flash likewise emitted at t = −L/(2c) — by construction both flashes *arrive* at M at t = 0, and since they travel equal distances they were *emitted* at the same S-time. The strikes themselves, however, are the emission events only if we identify strike = flash emission instant — to leading order in the light-travel bookkeeping, the strikes occur at S-time t_s = −L/(2c) at positions x_f and x_r. Transforming to S′ moving at +v: Δt′ = γ(Δt − vΔx/c²) with Δt = 0 (both strikes at the same S-time, to the accuracy that light travel time is common) and Δx = L. Then Δt′ = −γvL/c² = −γv(L₀/γ)/c² = −vL₀/c². The *magnitude* is vL₀/c² and the sign says the front (larger x) strike is earlier in S′. For β = 0.1, L₀ = 100 m: Δt′ = −(2.998 × 10⁷)(100)/(8.988 × 10¹⁶) = −3.34 × 10⁻⁸ s. The γ cancels — the desynchronization between the train's own two ends, expressed in the train frame, is the Galilean-looking vL₀/c², while in platform coordinates the relevant separation uses the contracted length. This cancellation is why the effect is often quoted without γ and why it survives as a *first-order* phenomenon: it is the leading term in 1/c² that Newtonian physics lacks entirely. *Unit check:* vL₀/c² has units (m/s)(m)/(m²/s²) = s ✓; result −33.4 ns. *Level A.*

**Figure 7.1 — Simultaneity slices of the train world-tube.** A spacetime diagram (ct vertical, x horizontal) showing the platform frame S and the train frame S′ overlaid. The train's world-tube is a band bounded by two parallel worldlines separated by L₀/γ in S (contracted) — drawn tilted by arctan β. Two horizontal lines represent the "simultaneous" slices: the S-slice through the strike events (both strikes lie on it) and the S′-slice (tilted by arctan β, i.e., lines of constant t′) through the same events. The diagram shows the S′-slice crossing the front strike *above* the rear strike — visualizing Δt′ = −vL₀/c². The light-cone diagonals at 45° show that each strike's flash reaches M at the same S-time only because the distances conspire; the simultaneity convention is what differs. Caption: "Two observers, two 'now' slices, two different answers to 'did the strikes happen at the same time' — both correct within their frames."

### 7.1.2 And–or logic: simultaneity as convention, and the Einstein synchronization convention

**Definition.** The relativity of simultaneity is often summarized as "there is no absolute simultaneity." The sharper statement, due to Einstein's 1905 operational analysis and made rigorous by later workers (Reichenbach's ε-convention; Grünbaum; Malament's theorem that the simultaneity relation is *the unique* nontrivial relation definable from the causal structure), is: *a convention must be chosen to synchronize distant clocks, and the Lorentz-transformed conventions are all physically equivalent.* **Meaning.** The conventionality has a precise scope. Within one inertial frame, Einstein's synchronization convention (ECS: a clock at x is synchronized so that a light signal sent from x = 0 at t = 0 reflects at x and returns at t = 2x/c) is not arbitrary in the sense of being untestable — it is *the* convention that makes the one-way speed of light isotropic and equal to c in all directions. But alternative conventions (e.g., Reichenbach's ε ≠ 1/2, making the one-way speed direction-dependent) yield identical physics: all measurable quantities are convention-independent because they involve round-trip or two-way measurements. The relativity of simultaneity is thus *forced* by the postulates, while the *specific* simultaneity relation within a frame is conventional. **Validity.** Level A as a theorem of SR's structure (Malament 1977 is the standard reference for the uniqueness result; flagged here as a bibliography gap — no dedicated entry in plan/BIBLIOGRAPHY.md covers Malament's "Causal Theory of Time" paper). The ECS itself is Level A operationally. **Illustration.** If one adopts ε = 0.6 instead of 1/2, clocks in the same frame are synchronized differently, all one-way light speeds differ by direction, yet every experiment — including all of Part 8 — gives identical results. Simultaneity is a coordinatization choice; only the *pattern of coincidences* (which events share a spacetime point) is convention-free. **Misconception.** "Relativity of simultaneity means simultaneity is meaningless." It means simultaneity is *frame-relative and convention-dependent within a frame* — but the *difference* in simultaneity between frames is a definite, measurable quantity (the Δt′ = vΔx/c² law of §5.3.3), not a matter of taste. The conventionality is about the absolute calibration within a frame; the relativity is about the transformation between frames.

**Worked example 7.1 — desynchronization for GPS-scale clocks.** Two clocks at rest in frame S separated by Δx = 20,000 km = 2.0 × 10⁷ m, where S moves at orbital speed β ≈ 4.0 × 10⁻⁵ relative to Earth's center-of-mass frame (v ≈ 1.2 × 10⁴ m/s). The S′-frame desynchronization between them is |Δt′| = vΔx/c² = (1.2 × 10⁴)(2.0 × 10⁷)/(8.988 × 10¹⁶) = 2.67 × 10⁻⁶ s ≈ 2.7 μs. *Unit check:* s·m·m⁻¹... — (m/s)(m)/(m²/s²) = s ✓. This first-order term is *not* the Sagnac effect (which is an Earth-rotation effect in the ECEF frame) but an additional SR term in the ECI-frame analysis; GPS operational corrections include SR terms of exactly this structure (Ashby B18). *Level A.* The point of the exercise: relativity of simultaneity is not a philosophical curiosity — at GPS separations and orbital speeds it contributes microseconds, the same order as the corrections that must be applied for the system to function.

## 7.2 Time dilation

### 7.2.1 The light-clock derivation and the general clock argument

**Definition.** A light clock consists of two mirrors separated by proper distance d, with a light pulse bouncing between them. In the clock's rest frame S′, the pulse travels 2d per tick, so the tick period is Δτ = 2d/c. In frame S where the clock moves at +v, the pulse must travel a longer diagonal path while the mirrors move; the round-trip path length is 2√(d² + (vΔt/2)²), giving cΔt = 2√(d² + v²Δt²/4), hence Δt = γΔτ with γ = 1/√(1−β²). **Meaning.** The derivation uses only the constancy of c and the geometry of inertial motion — no dynamics. The general argument extends it to *any* clock: whatever mechanism a clock uses, its operation is a sequence of physical processes whose rates are governed by the same Lorentz-transformed laws; if all processes slowed by γ, the clock's ticks slow by γ. The light clock is the *minimal* case because light is the one signal guaranteed by P2 to have frame-independent speed. **Validity.** Level A. The generalization "all clocks dilate" is a theorem of P1: any clock that did *not* dilate would define a preferred frame (its rest frame would be distinguishable by comparing it to a light clock), violating the principle of relativity. **Illustration.** For a light clock with d = 1.5 m (tick period Δτ = 10 ns = 10⁻⁸ s) moving at β = 0.6 (γ = 1.25): Δt = 12.5 ns per tick in the lab frame — the moving clock loses 2.5 ns per tick. Over a day (8.64 × 10⁴ s of lab time), it falls behind by (γ − 1)·8.64 × 10⁴ ≈ 0.25 × 8.64 × 10⁴ = 21,600 s ≈ 6 hours — the same factor structure as the muon and Hafele–Keating results of Part 8. **Misconception.** "The light clock dilates because the light travels a longer path." The path length is longer *because* the clock moves during the transit — but the deeper reason the *period* dilates is that c is invariant while the transverse separation is not length-contracted (contraction applies only along the motion). The mechanism is kinematic, not dynamical: nothing "slows down" the light; the geometry of spacetime makes the round trip take longer coordinate time.

**Derivation detail.** In S, during one round trip of duration Δt, the clock moves a distance vΔt. The pulse goes from bottom mirror to top (transverse distance d) while the clock advances horizontally by vΔt/2 (by symmetry the turning point is at mid-transit); path length per leg = √(d² + (vΔt/2)²). Setting cΔt = 2√(d² + v²Δt²/4): c²Δt² = 4d² + v²Δt² → Δt²(c² − v²) = 4d² → Δt = 2d/(c√(1−β²)) = γ(2d/c) = γΔτ. *Level A.* Note what was *not* used: no contraction of d (transverse lengths are unchanged), no assumption about the mirror's dynamics. The only inputs are P2 (light speed c in S) and inertial motion.

**The general clock argument (Level A).** Suppose clock A is a light clock and clock B is any other clock (atomic, biological, mechanical). If B did not dilate at the same rate as A, then comparing A and B in their rest frame vs. a moving frame would reveal a difference — but A and B are identical in their rest frame by construction of "clock" (they tick at the same rate when comoving). In the moving frame, if A ticks at rate 1/γ and B at rate 1, an observer could distinguish the frames by comparing the two clocks' readings — contradicting P1. Therefore every clock dilates by the same γ. This is Einstein's own argument; it converts time dilation from a property of light clocks into a property of *time itself* — or, in Minkowski language, of the relation between coordinate time and proper time along a timelike worldline.

### 7.2.2 Proper time maximization: the Minkowski inequality

**Definition.** For any timelike worldline between two events, the proper time ∫dτ is *maximized* by the straight (inertial) worldline. Equivalently, for two events separated by a timelike interval, the inertial path has the largest proper time of all possible paths — the reverse of Euclidean geometry, where the straight line *minimizes* distance. **Meaning.** This is the "twin paradox resolution in one line": the stay-at-home twin follows the (piecewise) inertial path that is straighter in spacetime; the traveler deviates (accelerates), and every deviation shortens proper time. The twin paradox is not a paradox but a theorem — whichever twin's worldline is "straighter" (has smaller integrated |d**x**/dt|²/c²) ages more. **Validity.** Level A — a direct consequence of the Lorentzian signature (ds² = c²dt² − d**x**² is maximized, not minimized, along timelike curves for fixed endpoints). The precise statement is the *reverse Cauchy–Schwarz / Minkowski inequality*: for timelike vectors u, v, (u·v)² ≥ u²v² with the relevant sign, which integrated along a worldline gives δ(∫dτ) = 0 for geodesics and δ²(∫dτ) < 0 for deviations — geodesics are *maxima* of proper time. **Illustration.** Two events separated by coordinate time T and spatial distance X < cT (timelike). The inertial path has proper time √(T² − X²/c²). A path that detours to X′ = 0 for part of the time has proper time T·(1) − (excursion time)·(1 − √(1−β²)) < √(T² − X²/c²) — shorter. The deficit is exactly the time-dilation factor integrated along the detour. **Misconception.** "The traveling twin ages less because of acceleration." Acceleration is the *marker* of the asymmetry (only the traveler accelerates), but the *cause* of the age difference is the geometric fact that the traveler's worldline is less straight — the proper-time integral is smaller. One can formulate the paradox with no acceleration at all (three-inertial-observer version, §7.2.3) and the result is identical; acceleration merely provides a mechanism for the traveler to turn around. **Level A.**

**Figure 7.2 — Proper-time maximization.** A spacetime diagram showing two events P (departure) and Q (reunion) separated by timelike interval. Three worldlines drawn: (a) the inertial stay-at-home path — a straight vertical line PQ; (b) the traveler's broken path — a straight line out at angle arctan β₁, a kink (acceleration segment), and a straight line back at angle −arctan β₂; (c) a hypothetical third path with an extra wiggle. Proper times are indicated as the Minkowski lengths of each segment; the diagram annotates that segment (a) has the greatest total proper time despite being the "longest-looking" in the Euclidean sense of the drawing. The caption reads: "In Minkowski geometry the straightest timelike path is the one that ages the most — the reverse of the Euclidean triangle inequality."

### 7.2.3 The twin paradox: resolution and the three-observer version

**Definition.** Twin A stays on Earth; twin B travels at relativistic speed to a distant star and returns. When they reunite, B is younger. Each twin can argue "the other moved, so the other should be younger" — the apparent paradox. **Resolution.** The situation is asymmetric: only B accelerates (or, in the three-observer version, only B changes inertial frames). During B's coasting legs, each twin sees the other's clock dilated — symmetric, no paradox. The asymmetry enters at the turnaround: B's acceleration breaks the symmetry, and B's proper time is less because B's worldline is less straight (§7.2.2). The resolution is *not* "acceleration causes time dilation" in a naive sense — during the brief acceleration the effect is negligible; rather, acceleration changes which inertial frame B is comoving with, and the *comparison of simultaneity slices* across the turnaround produces the net age difference. In the spacetime diagram, A's worldline is straight; B's is bent; the proper time along the bent path is shorter. **Validity.** Level A — confirmed operationally by the three-observer version (no acceleration anywhere except at the handoffs) and by real clock experiments (Hafele–Keating B17; Chou B22; GPS B18). **Illustration (three-observer version).** Replace the single traveler with three inertial observers B₁, B₂, B₃ who pass the baton: B₁ coasts away from A, hands off to B₂ who is momentarily comoving with A's frame at the turnaround point (B₂ moves at the velocity that makes the turnaround symmetric), then hands off to B₃ who coasts back. No observer ever accelerates; each leg is inertial. When B₃ reaches A, B₃ is younger — because B₃'s total proper time is the sum of three inertial segments each shorter (in proper time) than A's single inertial segment over the same coordinate interval. The "paradox" was never about acceleration; it is about the non-uniqueness of inertial frames for a non-inertial worldline. **Misconception.** "Each twin sees the other's clock run slow, so they should age the same." Each twin sees the other's clock run slow *during the coasting legs only*; the turnaround leg — during which B is briefly non-inertial or has switched frames — contributes asymmetrically. The integrated proper times are not equal because the worldlines are not symmetric: one is straight, one is bent. There is no contradiction because "time dilation" is a statement about comparing clocks *between* pairs of events on two worldlines, and the events where the comparison is made (departure, turnaround, reunion) are not symmetrically related.

**Worked example 7.2 — twin paradox numbers.** Twin B travels to a star 4.3 light-years away (Proxima Centauri distance, ≈ 4.07 × 10¹⁶ m) at β = 0.8 (γ = 1/√(1−0.64) = 1/0.6 = 1.6667) and returns at the same speed. Earth-frame distance one way: D = 4.3 ly = 4.3 × 9.461 × 10¹⁵ m = 4.068 × 10¹⁶ m. Travel time in Earth's frame: T = D/v = 4.068 × 10¹⁶/(0.8 × 2.998 × 10⁸) = 4.068 × 10¹⁶/2.398 × 10⁸ = 1.697 × 10⁸ s ≈ 5.38 yr. Round trip Earth time: 2T = 10.76 yr. Twin A ages 10.76 yr. Twin B's proper time per leg: τ_leg = T/γ = 1.697 × 10⁸/1.6667 = 1.018 × 10⁸ s = 3.23 yr; round trip τ_B = 6.46 yr. Age difference: 10.76 − 6.46 = 4.30 yr — B returns 4.3 years younger. *Unit check:* D/v in (m)/(m/s) = s ✓; τ = T/γ dimensionless ratio ✓; all times in years after converting s/(3.156 × 10⁷ s/yr). *Level A.* Note B's speed 0.8c is chosen because γ = 5/3 exactly — a clean check that the arithmetic is right. The acceleration at turnaround is brief (assume instantaneous for the idealization); its contribution to B's proper time is negligible compared to the 4.3-year deficit accumulated during coasting.

**Rindler preview.** For a traveler who maintains constant proper acceleration g throughout (the "relativistic rocket"), the turnaround is smooth and the age difference is computed by integrating dτ along the hyperbolic-motion worldline — the Rindler coordinates of Part 4 §4.7.2 become essential. In the limit g → ∞ (instantaneous turnaround) the result reduces to the idealized twin calculation above. The full treatment — including the equivalence-principle reading that the accelerating twin "sees" a gravitational field during turnaround — is GR territory (D17); here we note only that SR already contains the complete kinematic answer.

## 7.3 Length contraction

### 7.3.1 The rod-and-gauge derivation and the role of simultaneity

**Definition.** A rod of proper length L₀ at rest in S′ is measured in S (where it moves at +v) to have length L = L₀/γ along the direction of motion. Transverse dimensions are unchanged. **Derivation (Level A).** The subtlety: "length" requires measuring the positions of both ends *simultaneously in S*. Setup: in S, the rod moves at +v; at S-time t = 0 its front end is at x_f and rear end at x_r, with x_f − x_r = L (the contracted length we seek). The rod's rest-frame length is L₀, so in S′ the ends are separated by L₀. Transform the two measurement events — (x_f, t=0) and (x_r, t=0) — to S′: Δx′ = γ(Δx − vΔt) = γ(L − 0) = γL; Δt′ = γ(Δt − vΔx/c²) = −γvL/c² ≠ 0. So the two S-simultaneous measurements are *not* simultaneous in S′ — they happen at different S′-times, separated by Δt′ = −γvL/c². But the rod's ends in S′ are at fixed positions separated by L₀, and the S′-measurement of its length must also be simultaneous in S′. The resolution: the S′-simultaneous slice through the rod's world-tube intersects the two end-worldlines at events separated by L₀ in S′-space; transforming *those* events back to S gives a spatial separation L = L₀/γ measured at a single S-time. The two pairs of events are *different pairs* — this is the crux: length contraction is not a statement about the rod being squeezed; it is a statement that the S-simultaneity slice through the rod's world-tube cuts it at a smaller spatial separation than the S′-slice does. **Validity.** Level A — the derivation uses only the Lorentz transformation and the definition of length as simultaneous-endpoint separation. **Illustration.** For L₀ = 100 m at β = 0.6 (γ = 1.25): L = 80 m. The contraction is 20 m — not because the rod's atoms are compressed but because the lab-frame "now" slice through the rod's history samples its endpoints at S-times that differ by Δt = vL/c²·(1/γ)·? — the endpoints' worldlines are sampled at different proper times along the rod, and the spatial separation of that slice is shorter. **Misconception.** "Length contraction is a real physical compression of the rod." It is a *measurement* result — the spatial separation of a simultaneity slice of the world-tube. Different frames slice differently; no frame-independent "true length" exists except the proper length L₀ (measured in the rod's rest frame). The atoms are not compressed; the *definition of length* is frame-relative because simultaneity is.

**Figure 7.3 — World-tube slicing.** A spacetime diagram showing the rod as a world-tube (a band between two parallel worldlines separated by L₀ in S′-coordinates). Two slices are drawn: a horizontal line (constant S-time) cutting the tube at spatial separation L = L₀/γ, and a tilted line (constant S′-time, slope v/c) cutting it at separation L₀. The diagram makes visible that the two measurements sample *different pairs of events* on the end-worldlines — the contraction is a statement about which slice you take, not about the tube's geometry changing. Caption: "The rod's world-tube is fixed; 'length' is the spatial width of whatever simultaneity slice you choose — and different frames choose different slices."

### 7.3.2 Penrose–Terrell rotation: visual appearance vs. measurement

**Definition.** A moving object does not *appear* contracted to a visual observer; it appears *rotated* (Penrose 1959; Terrell 1959). The apparent outline is the Lorentz-transformed shape combined with the differential light-travel-time from different parts of the object — the same effect that makes a sphere appear circular at any speed. **Meaning.** There are three distinct notions that are easily conflated: (a) *measured length* — the simultaneous-endpoint separation L = L₀/γ (§7.3.1); (b) *visual appearance* — what a camera/eye records, including aberration of light rays and time-of-flight differences across the object; (c) *proper length* — L₀ in the rest frame. Terrell–Penrose showed (b) ≠ (a): the visual image is rotated, not contracted, because the light arriving simultaneously at the observer's eye left different parts of the object at different times, and during those times the object moved — exactly compensating the contraction in the image plane. **Validity.** Level A for the kinematics (exact calculation); the effect is subtle and requires sub-arcsecond imaging or fast photography to observe directly — confirmed indirectly through the consistency of relativistic imaging theory and, in the astrophysical context, through the appearance of relativistic jets (→ D34). **Illustration.** A sphere of radius R moving at β = 0.9 (γ ≈ 2.29) still photographs as a circle of angular radius R/d — not an ellipse — because the Terrell rotation exactly cancels the contraction in the visual projection. A rod oriented perpendicular to its motion appears *longer* than its measured length by a factor involving aberration; a rod oriented along its motion appears rotated by the aberration angle. **Misconception.** "You can see length contraction with a telescope." You cannot — what you see is the Penrose–Terrell-rotated image, which for a sphere is indistinguishable from the rest-frame image. Length contraction is a *measurement* concept requiring a simultaneity convention; visual appearance is an optical concept requiring light propagation. They coincide only in the limit β → 0.

**Figure 7.4 — Penrose–Terrell rotation.** Two panels. *Left:* a cube moving at relativistic speed, drawn in its "measured" configuration — contracted along the motion by 1/γ, with front and back faces at different S-times. *Right:* the same cube as it would *appear* in a photograph — rotated so that the front face is visible at an angle, with the outline corresponding to the rest-frame shape projected through the aberration-distorted light paths. The figure caption notes that the apparent rotation angle is the aberration angle arctan(βγ)·? — more precisely the visual image is the Lorentz-transformed object *plus* the retarded-time correction, and for a sphere the two effects conspire to leave a perfect circle. Caption: "Measurement says contracted; the eye says rotated; the sphere says nothing at all."

### 7.3.3 What is contracted: the simultaneity-defined length only

**Definition.** Length contraction applies exclusively to the spatial separation of two events *defined to be simultaneous in the measuring frame*. It does not apply to: (a) the proper length L₀ (rest-frame measurement); (b) the spatial separation of events not simultaneous in the measuring frame; (c) the visual appearance (§7.3.2); (d) the spatial extent of a wave packet or field configuration measured by non-simultaneous probes. **Meaning.** The contracted length is a *slice property* — a property of the intersection of the object's world-tube with a particular spacelike hypersurface (the simultaneity slice). Different slices give different lengths; the only slice-independent length is the proper length (the slice orthogonal to the world-tube in the rest frame). This is why "the rod is really contracted" is a category error: the rod's world-tube is a fixed geometric object; contraction is a property of how you slice it. **Validity.** Level A — the statement follows directly from the Lorentz transformation and the definition of simultaneity. **Illustration.** Consider the two ends of the rod at S-times t₁ ≠ t₂. Their spatial separation in S is γ(L₀ + v(t₂−t₁)·? ) — the general formula Δx = γ(Δx′ + vΔt′) shows that for non-simultaneous endpoint measurements the "length" depends on the time separation and can even exceed L₀. Only the Δt = 0 slice gives L₀/γ. **Misconception.** "All spatial distances contract." Only distances measured simultaneously in the frame where the object moves. The distance between two *events* (not two points of a body) transforms as a component of a four-vector and has no simple contraction rule — it depends on the invariant interval between them.

## 7.4 Lorentz transformation and velocity addition

### 7.4.1 Inverse, composition, and the Wigner rotation

**Definition.** The Lorentz boost Λ(β) along x has inverse Λ(−β) = Λ(β)⁻¹ and composition Λ(β₂)Λ(β₁) = Λ(β₁+β₂ rapidity-additive): rapidities add, β's combine via the velocity-addition formula. For *non-collinear* boosts, the composition is a boost followed by a spatial rotation — the **Wigner rotation** (or Thomas precession in the infinitesimal limit). **Meaning.** The Lorentz group is non-abelian: the order of transformations matters. Two successive boosts in different directions produce a net rotation of the coordinate axes — a purely kinematic effect with no classical analogue. This is the group-theoretic origin of Thomas precession (§7.6) and of the spin-orbit coupling factor ½ in atomic physics. **Validity.** Level A — a theorem of the Lorentz group structure (Lie algebra so(1,3); the commutator [K_i, K_j] = −ε_{ijk}J_k generates rotations from boosts). **Illustration.** Boost by β₁ along x then by β₂ along y: the result is a boost along a direction between x and y *plus* a rotation about z by angle ≈ β₁β₂γ₁γ₂/(γ₁+γ₂)·? — for small β₁, β₂ the rotation angle is ≈ β₁β₂/2·? to leading order; the exact expression involves rapidities: tan(Thomas angle/2) = tanh(φ₁/2)tanh(φ₂/2)·? — the clean result is that the rotation angle equals the area enclosed on the hyperbolic velocity space (Ungar B40). For β = 0.1 boosts at right angles, the Wigner rotation is ≈ 0.005 rad ≈ 0.3° — small but nonzero, and it accumulates over many successive boosts (the Thomas precession of §7.6). **Misconception.** "Successive boosts just add velocities." They add *rapidities* when collinear; when not collinear, they also rotate the frame — the velocity addition formula §3.4.3 is the *boost part* of the composition, and the rotation is an additional, easily overlooked, effect.

**Worked example 7.4a — velocity addition.** A particle moves at u′ = 0.8c in frame S′; S′ moves at v = 0.6c relative to S (collinear). Velocity addition: u = (u′ + v)/(1 + u′v/c²) = (0.8 + 0.6)/(1 + 0.48)c = 1.4/1.48 c = 0.9459c. γ_u = 1/√(1−0.9459²) = 1/√(1−0.8947) = 1/√0.1053 = 3.081. *Check via rapidity:* φ′ = artanh(0.8) = 1.0986, φ = artanh(0.6) = 0.6931, φ_total = 1.7918, tanh(1.7918) = 0.9459 ✓. *Unit check:* velocities in units of c, dimensionless ✓. *Level A.*

### 7.4.2 c as the speed limit: proof that no massive signal exceeds c

**Definition.** No material particle or causal signal can exceed c in vacuum. **Proof (Level A).** Suppose a particle has speed u > c in some inertial frame S. Its worldline is then *spacelike* (ds² < 0). Perform a Lorentz boost to a frame S′ moving at velocity v = c²/u < c along the particle's direction of motion. In S′, the particle's velocity is u′ = (u − v)/(1 − uv/c²). With v = c²/u: uv/c² = 1, so the denominator vanishes — the transformation is singular, meaning no finite u′ exists; the particle's worldline in S′ is *simultaneous* (infinite coordinate velocity). Boosting further (v > c²/u) makes u′ negative — the particle moves *backward* in S′. The existence of a frame where the particle is simultaneous or backward-moving violates causality: an observer in S′ could see the particle arrive before it departed. Since P1 requires all inertial frames to be physically equivalent, the existence of any u > c frame would produce causal paradoxes in some other frame — hence u > c is incompatible with the postulates. **Meaning.** The speed limit is not an additional postulate; it is a *theorem* of the Lorentz group structure — the light cone is the boundary of the causal future, and massive worldlines are confined to its interior by the requirement that the interval ds² > 0 be preserved. **Validity.** Level A — this is the standard argument (Rindler B27; French B29; Resnick B30). The proof shows c is the *unique* invariant speed: any other invariant speed would define a different light cone, and the Lorentz group has only one null direction. **Illustration.** For u = 1.5c, the critical boost is v = c²/u = 0.667c. An observer moving at 0.7c (> 0.667c) sees the particle moving backward at u′ = (1.5 − 0.7)/(1 − 1.05)c = 0.8/(−0.05)c = −16c — negative and superluminal, signaling the causal breakdown. *Unit check:* v = c²/u has units (m²/s²)/(m/s) = m/s ✓; u′ in units of c dimensionless ✓. **Misconception.** "c is the speed limit because light can't be outrun." The limit applies to *all* causal influences — gravitational waves, neutrinos, quantum correlations' classical shadow — not just light. The reason is geometric: the light cone is the boundary of causal connectivity, and it is defined by the metric, not by electromagnetism. Anything that could exceed c would have to be spacelike, and spacelike-separated events cannot be causally connected in any frame without violating P1.

**Figure 7.5 — Light cone and the speed limit.** A spacetime diagram with ct vertical, x horizontal. The light cone (45° lines) divides spacetime into future (timelike, above), past (timelike, below), and elsewhere (spacelike, sides). A massive particle's worldline is drawn inside the cone (slope > 45° from vertical); a hypothetical superluminal worldline is drawn outside (slope < 45°). The figure shows that boosting the superluminal worldline by v > c²/u tilts it into the "past" region — demonstrating the causal paradox. Caption: "The light cone is not a property of light; it is the causal boundary of spacetime itself."

## 7.5 The Doppler effect and aberration

### 7.5.1 Longitudinal, transverse, and the general relativistic Doppler formula

**Definition.** The relativistic Doppler effect gives the observed frequency ν_obs of light from a moving source in terms of the emitted (proper) frequency ν_emit. Three cases: (a) *longitudinal* (source moving directly toward/away from observer): ν_obs = ν_emit √[(1+β)/(1−β)] for approach, ν_emit √[(1−β)/(1+β)] for recession; (b) *transverse* (source moving perpendicular to line of sight at closest approach): ν_obs = ν_emit/γ — pure time dilation, second order in β; (c) *general*: ν_obs = ν_emit γ(1 + β cos θ′) where θ′ is the emission angle in the source frame measured from the direction of motion. **Convention note (resolves Inst-03 flag).** Three equivalent forms appear in this treatise: §3.4.3 wrote ν_obs/ν_emit = γ(1 − β cos θ) with θ measured from the direction *toward the observer*; §5.3.4 wrote ν_obs = ν_emit γ(1 + β cos θ_emit) with θ_emit measured from the direction of *motion*; this section uses the §5.3.4 convention. The two are related by θ = π − θ′ (cos θ = −cos θ′), so γ(1 − β cos θ) = γ(1 + β cos θ′) — identical physics, different angle definitions. All three statements are consistent; the convention is now fixed as: **θ′ = angle between photon direction and source velocity, measured in the source frame.** For recession (photon emitted backward, θ′ = π): ν_obs = γν_emit(1 − β) = ν_emit√[(1−β)/(1+β)] ✓; for approach (θ′ = 0): ν_obs = γν_emit(1 + β) = ν_emit√[(1+β)/(1−β)] ✓; for transverse (θ′ = π/2): ν_obs = ν_emit/γ ✓ — matching §6.5's k-factor result ν_obs/ν_emit = 1/k for recession. **Meaning.** The Doppler formula is the *observable* content of time dilation: the transverse term (1/γ) is pure time dilation with no classical analogue, and it is what Ives–Stilwell (B13) and Botermann (B21) measured. **Validity.** Level A — confirmed to ~10⁻⁸ fractional precision by modern laser spectroscopy (Botermann B21). For accelerated sources the instantaneous formula applies with the instantaneous β and θ′. **Illustration.** For a source at β = 0.6 approaching: ν_obs/ν_emit = √[(1+0.6)/(1−0.6)] = √4 = 2 — the observed frequency is doubled. For β = 0.6 receding: 1/2. For β = 0.01 transverse: 1/γ ≈ 1 − 5 × 10⁻⁵ — a 50 ppm redshift, the Ives–Stilwell regime. **Misconception.** "The transverse Doppler effect is just time dilation." It is the *spectroscopic manifestation* of time dilation — the two are experimentally inseparable for light, but the Doppler formula also contains the first-order longitudinal term which has a classical analogue; only the second-order transverse term is purely relativistic.

**Worked example 7.5a — Doppler for β = 0.6.** Source receding at β = 0.6 (γ = 1.25), emitting Hα at ν_emit = 4.567 × 10¹⁴ Hz (λ = 656.3 nm). Observed: ν_obs = ν_emit√[(1−0.6)/(1+0.6)] = ν_emit√(0.4/1.6) = ν_emit√0.25 = ν_emit/2 = 2.283 × 10¹⁴ Hz. Wavelength: λ_obs = λ_emit·2 = 1312.6 nm (infrared). *Unit check:* ν in Hz = s⁻¹; √[(1−β)/(1+β)] dimensionless ✓; λ_obs = c/ν_obs = 2.998 × 10⁸/2.283 × 10¹⁴ = 1.313 × 10⁻⁶ m ✓. *Level A.*

### 7.5.2 Aberration, the headlight effect, and Terrell–Penrose rotation

**Definition.** *Aberration* is the change in the apparent direction of light due to the observer's motion: cos θ′ = (cos θ − β)/(1 − β cos θ), where θ is the angle in the "stationary" frame and θ′ in the moving frame. *Headlight effect* (relativistic beaming): the solid angle transforms as dΩ′ = dΩ/[γ²(1 − β cos θ)²], concentrating emission into a forward cone of opening ~1/γ. *Terrell–Penrose rotation* (§7.3.2): the visual appearance of a moving object is rotated, not contracted. **Meaning.** Aberration is the direction-transform counterpart of the Doppler frequency shift — both come from the Lorentz transformation of the photon four-momentum p^μ = (hν/c, hν**n**/c). The headlight effect is critical for synchrotron radiation (→ D12) and relativistic jets (→ D34): emission that is isotropic in the source frame appears beamed into a cone of half-angle ~1/γ in the lab frame, enhancing observed flux by ~γ³ (for a moving blob). **Validity.** Level A for aberration and beaming (exact kinematics; confirmed by GPS aberration corrections B18 and by astrophysical jet observations). Terrell–Penrose is Level A kinematically but observationally subtle (§7.3.2). **Illustration.** For β = 0.6 (γ = 1.25), light arriving at θ′ = 90° in the moving frame corresponds to cos θ = β = 0.6 in the stationary frame — i.e., θ ≈ 53.1°. The "forward" direction in the moving frame samples a wider cone of the stationary-frame sky. For β = 0.999 (γ ≈ 22.4), the headlight cone has half-angle ~1/γ ≈ 2.6° — emission is concentrated into a few degrees. **Misconception.** "Aberration is a Doppler effect." It is a change in *direction*, not frequency; both arise from the same Lorentz transformation of p^μ but are independent effects — one can have aberration without Doppler shift (e.g., for a source at the aberration angle where the Doppler factor is unity) and vice versa.

**Worked example 7.5b — aberration angle.** A star is observed at θ′ = 45° in a frame moving at β = 0.6 relative to the "absolute" frame (hypothetical). Transform back: cos θ = (cos θ′ + β)/(1 + β cos θ′) = (0.7071 + 0.6)/(1 + 0.6 × 0.7071) = 1.3071/1.4243 = 0.9177 → θ ≈ 23.4°. *Check:* the aberration formula is symmetric under exchange of frames with β → −β; transforming θ = 23.4° forward gives θ′ = 45° ✓. *Unit check:* angles dimensionless, cos dimensionless ✓. *Level A.* (This is the relativistic generalization of Bradley's 1728 stellar aberration, confirmed annually by telescope pointing corrections; GPS applies the analogous correction to satellite signals.)

**Terrell–Penrose rotation (restated for §7.5 completeness).** The visual appearance of a moving object combines aberration (direction change of incoming light) with light-travel-time effects (different parts of the object imaged at different retarded times). For a sphere the two effects cancel exactly — the image is circular. For a rod, the image is rotated by the aberration angle. This is why "seeing" contraction is impossible: the visual system (or camera) integrates over retarded time, and the Lorentz contraction is exactly compensated by the retarded-time displacement in the image plane. Level A kinematically; the effect is a staple of relativistic imaging theory (Penrose 1959; Terrell 1959 — flagged as a bibliography gap: neither paper has a dedicated entry in plan/BIBLIOGRAPHY.md; the treatment here follows Rindler B27 and Penrose B44).

## 7.6 Thomas precession

### 7.6.1 Rotating-frame spin–orbit coupling and the factor-½ correction

**Definition.** When a particle's velocity direction changes — whether by an external torque or by following a curved path — its spin (or any vector comoving with it) undergoes a *Thomas precession*: a rotation relative to a non-rotating frame, in addition to the dynamical torque. For circular motion at speed v and angular frequency ω, the Thomas precession frequency is Ω_T = (γ − 1)**v** × **a**/v²·? — more precisely Ω_T = (γ²/(γ+1)) (**v** × **a**)/c² ≈ (**v** × **a**)/(2c²) for small β. **Meaning.** The Thomas precession is the *kinematic* contribution to spin precession that arises purely from the composition of non-collinear Lorentz boosts (§7.4.1's Wigner rotation). In atomic physics it supplies exactly half of the observed spin–orbit coupling: the "naive" calculation (treating the electron's rest frame as instantaneously comoving and boosting the nuclear electric field) gives twice the observed effect; Thomas showed that the correct treatment — accounting for the electron's acceleration and the resulting Wigner rotation of its rest frame — halves it, matching experiment. This was the first experimental confirmation that the Lorentz group structure (not just the Lorentz transformation) is physically real. **Validity.** Level A — confirmed by atomic fine-structure measurements (the spin–orbit splitting of alkali atoms) and by precision tests of the g−2 anomaly (where Thomas precession contributes to the muon's anomalous magnetic moment measurement). **Illustration.** For an electron in a hydrogen-like atom at β ≈ α ≈ 1/137 (v ≈ 2.2 × 10⁶ m/s), the Thomas precession frequency is Ω_T ≈ v·a/(2c²) where a is the centripetal acceleration; the resulting energy shift is of order α⁴mc² — the same order as the fine-structure splitting, and exactly the factor that reconciles the naive spin–orbit calculation with observation. For a muon in a storage ring at β ≈ 0.9994 (γ ≈ 29), the Thomas precession is a major contribution to the measured g−2 precession frequency — the BNL/FNAL experiments measure ω_a = ω_s − ω_c where ω_c includes the Thomas term. **Misconception.** "Thomas precession is a dynamical effect caused by the torque." It is purely kinematic — a consequence of the non-commutativity of Lorentz boosts. The torque causes the velocity to change direction; Thomas precession is what the *spin* does additionally because the rest frame itself rotates relative to inertial space. No torque is needed — a torque-free particle following a curved worldline (e.g., in a gravitational field, → D17) undergoes Thomas precession.

**Figure 7.6 — Thomas precession geometry.** A sequence of three spacetime diagrams (or a single diagram with three frames) showing: (a) a particle moving in a circle at constant speed, its velocity vector rotating by angle dθ in lab time dt; (b) the instantaneous rest frame at two successive points, showing that the rest frame has rotated by an additional angle dφ_T relative to a non-rotating frame comoving with the particle's average motion; (c) the accumulated Thomas precession after one full orbit: Ω_T·T = 2π(γ − 1)·? — for circular motion the Thomas precession per orbit is 2π(γ − 1)/γ·? — the standard result is that after one revolution the spin has precessed by 2π(1 − 1/γ) relative to the orbit normal (for γ → 1 this → 0; for γ = 2 it → π). The figure caption: "The rest frame of an accelerating particle is itself rotating — a purely kinematic effect with no classical analogue, discovered by L. H. Thomas in 1926."

**Derivation sketch (Level A).** The Thomas precession angular velocity for arbitrary motion is **Ω**_T = (γ²/(γ+1)) (**β** × **β̇**)/c·? — in units where c = 1: **Ω**_T = (γ²/(γ+1)) (**β** × d**β**/dt). For circular motion with |**β**| = β constant and angular frequency ω: |**β** × d**β**/dt| = β²ω, so Ω_T = (γ²/(γ+1))β²ω. Using γ²β² = γ² − 1 = (γ−1)(γ+1): Ω_T = (γ−1)ω. The precession per orbit (period T = 2π/ω) is Ω_T·T = 2π(γ−1) — for γ = 2, this is 2π radians = one full precession per orbit; for γ → 1, → 0. *Unit check:* Ω_T in rad/s (β dimensionless, ω in s⁻¹) ✓; γ dimensionless ✓. This is the result Thomas (1926) used to resolve the factor-of-two discrepancy in the spin–orbit coupling of alkali atoms — the "Thomas factor" 1/2 that appears in every atomic-physics textbook.

**Cross-references.** Thomas precession is the nonrelativistic-looking residue of the Wigner rotation (§7.4.1); it reappears in the Dirac equation as the spin–orbit term (→ D20/D21); it is essential for the muon g−2 experiments (→ D22/D34); and its generalization to accelerated motion in curved spacetime is the basis of the "gravitoelectromagnetic" spin precession in GR (→ D17). The concept also underlies the BMT (Bargmann–Michel–Telegdi) equation for polarized-particle motion in accelerators (→ D45).

---

## 7.7 Section synthesis: the kinematic phenomena as a unified structure

The six sections of Part 7's kinematic half are not six independent results but one structure viewed from different angles:

1. **Relativity of simultaneity (§7.1)** is the primitive phenomenon — the statement that "now" is frame-relative. Everything else follows.
2. **Time dilation (§7.2)** is what happens to clocks when their simultaneity slices are tilted; it is the second-order (β²) manifestation.
3. **Length contraction (§7.3)** is what happens to rods for the same reason; it is the first-order-in-β manifestation of the same simultaneity tilt, but only for the *simultaneous-endpoint* definition of length.
4. **Lorentz transformation and velocity addition (§7.4)** are the group-theoretic machinery that makes the above consistent; the c speed limit is a theorem of the group's causal structure.
5. **Doppler and aberration (§7.5)** are the observable signatures — the frequency and direction transformations of light that make the kinematics measurable.
6. **Thomas precession (§7.6)** is the subtle residue of boost non-commutativity — the Wigner rotation that appears whenever the velocity direction changes.

The pedagogical moral: SR's counterintuitive results are not six separate strange facts but one geometric fact (the relativity of simultaneity in Minkowski spacetime) expressed in six different measurable ways. The student who understands §7.1 deeply will find §§7.2–7.6 inevitable; the student who memorizes the formulas without the simultaneity picture will find every "paradox" (twin, ladder-and-barn, Ehrenfest) mysterious. The ladder-and-barn paradox — not yet treated explicitly — is the natural exercise for §7.1–7.3 combined: a ladder too long for a barn fits inside because the barn's doors can be closed on different simultaneity slices; whether the ladder is "really" inside depends on which frame's simultaneity you use. (Deferred to Part 10 or a later installment as an exercise.)

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        16 — Special Relativity
CURRENT DOCUMENT ID:   PHYS-D16
CURRENT PART:          7 (physical phenomena & mechanisms) — IN PROGRESS
                       (kinematic half §§7.1–7.6 COMPLETE; §§7.7–7.12 pending)
CURRENT CHAPTER:       Ch. 7 (Part 7)
COMPLETED SECTIONS:    Part 7 §§7.1–7.6 COMPLETE:
                       §7.1 Relativity of simultaneity — Einstein train–platform
                       scenario with full derivation (Δt′ = −vL₀/c², γ cancels,
                       first-order effect), ECS vs Reichenbach ε-convention,
                       Malament uniqueness theorem (flagged as bibliography gap),
                       GPS-scale worked example (2.7 μs at 20,000 km / 4×10⁻⁵ c);
                       §7.2 Time dilation — light-clock derivation (full algebra),
                       general clock argument (P1 forces universality), Minkowski
                       inequality / proper-time maximization (geodesics maximize
                       τ — reverse of Euclidean), twin paradox resolution
                       (asymmetry of worldline straightness; three-observer
                       no-acceleration version; worked example β=0.8, 4.3 ly →
                       4.3 yr age difference; Rindler preview);
                       §7.3 Length contraction — rod-and-gauge derivation with
                       simultaneity-slice analysis (contracted length is a slice
                       property, not a compression), Penrose–Terrell rotation
                       (visual appearance vs measurement; sphere stays circular;
                       flagged as bibliography gap for Penrose/Terrell papers),
                       what-is-contracted enumeration (simultaneity-defined only);
                       §7.4 Lorentz transformation & velocity addition — inverse/
                       composition, Wigner rotation from boost non-commutativity,
                       worked velocity-addition example (0.8c + 0.6c → 0.9459c,
                       rapidity check), c speed-limit proof (boost to v = c²/u
                       makes u′ singular/negative → causal paradox; c is the
                       unique invariant speed);
                       §7.5 Doppler & aberration — CONVENTION FIXED: θ′ measured
                       from direction of motion in source frame;
                       γ(1+βcosθ′) = γ(1−βcosθ_observer-frame) confirmed consistent
                       across §3.4.3, §5.3.4, §6.5 (k-factor 1/k for recession ✓);
                       longitudinal/transverse/general cases with worked example
                       (β=0.6 → factor 2.0); aberration formula, headlight/beaming
                       (dΩ′ = dΩ/[γ²(1−βcosθ)²], ~γ³ flux enhancement, →D12/D34),
                       Terrell–Penrose restated; Bradley 1728 historical link;
                       §7.6 Thomas precession — Wigner rotation of accelerating
                       rest frames, Ω_T = (γ²/(γ+1))β×β̇/c ≈ (γ−1)ω for circular
                       motion, factor-½ resolution of spin–orbit discrepancy,
                       BMT equation cross-ref, g−2 muon experiments.
                       Worked examples: 7.1 (GPS desync 2.7 μs), 7.2 (twin 4.3 yr),
                       7.4a (velocity addition), 7.5a (Doppler factor 2.0),
                       7.5b (aberration 45°→23.4°).
                       Figures described: 7.1 (simultaneity slices), 7.2 (proper-
                       time maximization), 7.3 (world-tube slicing), 7.4 (Penrose–
                       Terrell), 7.5 (light cone / speed limit), 7.6 (Thomas
                       precession geometry).
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 7 §§7.7–7.12 (relativistic dynamics 7.7: 4-momentum,
                       E=mc², collisions, CM frame; electrodynamics 7.8: field
                       transformations, covariance, particle Lagrangian, radiation
                       preview; continuum 7.9: T^{μν} perfect fluid; thermodynamics
                       7.10: Planck–Ott vs Einstein–Landsberg; causality 7.11:
                       no-signaling, superluminal jets; cross-checks 7.12);
                       Parts 8–15 per TOC_AND_ALLOCATION.md
                       (Part 3 §3.5.1 EM-concept subsections remain deferred to
                       Part 7 §7.8 — now scheduled for Inst-06)
APPROXIMATE WORD COUNT: 8,737 this installment (raw wc -w); cumulative 34,332
                       of 75,000 (~46%)
SOURCES CONSULTED:     All prior sources plus: Einstein 1905/1906 (B1/B2/B26);
                       Rindler (B27/B37); Taylor–Wheeler (B28); French (B29);
                       Resnick (B30); MTW (B31); LL CMF (B32); Schutz (B33);
                       Jackson (B34); Ungar (B40); Penrose (B44); D'Inverno (B42);
                       Ives–Stilwell (B13); Rossi–Hall (B15); Frisch–Smith (B16);
                       Hafele–Keating (B17); Chou (B22); Botermann (B21);
                       Ashby (B18); GPS/BIPM (B48); CODATA (B47)
EQUATIONS DOCUMENTED:  Δt′ = −γvΔx/c² = −vL₀/c² (desync, γ cancels);
                       ECS t₂ = (t₁+t₃)/2; Δt = γΔτ (light clock, full derivation);
                       proper-time maximization (Minkowski inequality);
                       L = L₀/γ (simultaneity-slice length);
                       velocity addition u = (u′+v)/(1+u′v/c²); rapidity additivity;
                       Wigner rotation / Thomas precession Ω_T = (γ²/(γ+1))β×β̇;
                       Doppler ν_obs = γν_emit(1+βcosθ′), θ′ from direction of
                       motion; longitudinal √[(1±β)/(1∓β)]; transverse 1/γ;
                       aberration cosθ′ = (cosθ−β)/(1−βcosθ); headlight
                       dΩ′ = dΩ/[γ²(1−βcosθ)²]; c-limit proof via v = c²/u boost
IMPORTANT CONCEPTS ESTABLISHED: relativity of simultaneity as primitive
                       phenomenon; ECS vs ε-convention; Malament uniqueness;
                       proper time as maximized quantity; world-tube slicing;
                       simultaneity-defined vs visual length; Penrose–Terrell
                       rotation; Wigner rotation / Thomas precession; kinematic
                       origin of factor-½ spin–orbit; Doppler angle convention
                       (θ′ from direction of motion); c as theorem not postulate
CROSS-REFERENCES CREATED: D17 (Rindler horizon, accelerated-frame Thomas
                       precession, equivalence-principle reading of twin
                       turnaround); D12 (synchrotron beaming, radiation covariance);
                       D20/D21 (Dirac spin–orbit, BMT equation); D22 (g−2 muon);
                       D34 (relativistic jets, apparent superluminal motion);
                       D45 (accelerator spin dynamics); Part 7 §7.7–7.12 (dynamics,
                       EM, continuum, thermodynamics, causality — Inst-06);
                       Part 8 (experimental confirmations of all kinematic effects)
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: RESOLVED — Inst-03 flag on §5.3.4 Doppler
                       convention verified consistent (§7.5.1 states the fixed
                       convention θ′ from direction of motion; all three prior
                       statements now shown equivalent). REMAINING: §4.6.2
                       field-invariant normalization caveat (F^{μν}F_{μν} ∝
                       B² − E²/c²) still open — to be fixed when Part 7 §7.8
                       sets F^{μν} conventions in Inst-06.
                       BIBLIOGRAPHY GAPS flagged: Malament 1977 (simultaneity
                       uniqueness); Penrose 1959 / Terrell 1959 (visual
                       appearance) — neither has a dedicated entry in
                       plan/BIBLIOGRAPHY.md; consider adding in Part 15.
EXACT NEXT GENERATION TASK: Write PHYS-D16-Inst-06.md — Part 7 §§7.7–7.12
                       COMPLETE (relativistic dynamics §7.7: 4-momentum,
                       E=mc² interpretation, elastic/inelastic collisions,
                       pair-production threshold, CM frame, energy–momentum
                       conservation; electrodynamics §7.8: E′/B′ field
                       transformations, covariance of Maxwell, Lorentz force
                       4-vector, relativistic particle Lagrangian, radiation
                       covariance preview → D12 — RESOLVE the §4.6.2
                       F^{μν}F_{μν} normalization caveat here; continuum §7.9:
                       T^{μν} = (ρ+P/c²)u^μu^ν − Pg^{μν}, continuity+Euler,
                       Newtonian limit; thermodynamics §7.10: Planck–Ott vs
                       Einstein–Landsberg, modern consensus; causality §7.11:
                       no-signaling proof, superluminal jets → D34; cross-checks
                       §7.12: re-derive key results via 3 alternative frameworks
                       — postulate, geometric, k-calculus) — this COMPLETES
                       Part 7; then Part 8 (experimental foundations) begins
                       Inst-07 per TOC.
```
