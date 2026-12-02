---
title: "PHYSICS DOMAIN 01 — CLASSICAL MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D01-classical-mechanics/installments/PHYS-D01-Inst-08.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D01
department: "I — Foundations of Physics"
domain_number: 01
domain_title: Classical Mechanics
version: 1.7
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "~20,000 cumulative (this installment ~5,200; wc -w verified)"
completion_status: IN PROGRESS
academic_level: Graduate-adjacent monograph
prerequisite_knowledge: "Parts 1–7 of this treatise"
primary_subjects: "Experimental foundations and measurement of classical mechanics (Part A)"
related_domains: "PHYS-D04, PHYS-D17, PHYS-D35, PHYS-D41, PHYS-D44"
mathematical_requirements: "Uncertainty propagation, statistics, ODEs, celestial mechanics"
experimental_requirements: Laboratory and astronomical measurement methods
primary_sources: "Galileo Discorsi (1638); Newton Principia (1687); Cavendish 1798; Eötvös 1922; Touboul et al. MICROSCOPE 2017/2019; Williams et al. LLR; CODATA 2018"
secondary_sources: "Standard metrology references (D04); GR test reviews (D17); precision-measurement texts"
known_limitations: "Parts 9–15 pending"
next_installment: "PHYS-D01-Inst-09.md (Part 9 Applications)"
---
# PHYSICS DOMAIN 01 — CLASSICAL MECHANICS

```
DOCUMENT ID:            PHYS-D01
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          01
DOMAIN TITLE:           Classical Mechanics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.7
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      ~20,000 cumulative (this installment ~5,200; wc -w verified)
COMPLETION STATUS:      IN PROGRESS
ACADEMIC LEVEL:         Graduate-adjacent monograph
PREREQUISITE KNOWLEDGE: Parts 1–7 of this treatise
PRIMARY SUBJECTS:       Experimental foundations and measurement of classical mechanics (Part A)
RELATED DOMAINS:        PHYS-D04, PHYS-D17, PHYS-D35, PHYS-D41, PHYS-D44
MATHEMATICAL REQUIREMENTS: Uncertainty propagation, statistics, ODEs, celestial mechanics
EXPERIMENTAL REQUIREMENTS: Laboratory and astronomical measurement methods
PRIMARY SOURCES:        Galileo Discorsi (1638); Newton Principia (1687); Cavendish 1798; Eötvös 1922; Touboul et al. MICROSCOPE 2017/2019; Williams et al. LLR; CODATA 2018
SECONDARY SOURCES:      Standard metrology references (D04); GR test reviews (D17); precision-measurement texts
KNOWN LIMITATIONS:      Parts 9–15 pending
NEXT INSTALLMENT:       PHYS-D01-Inst-09.md (Part 9 Applications)
```

**Installment:** 08 · **Parts covered:** Part 8 (complete) · **Cumulative:** ~20,000 words.

---

# PART 8 — EXPERIMENTAL FOUNDATIONS AND MEASUREMENT

Classical mechanics was not discovered by reasoning alone. Every pillar of the theory — the gravitational inverse-square law, the equivalence of inertial and gravitational mass, the constancy of G — rests on quantitative experiments whose precision improved over three centuries by roughly twelve orders of magnitude. This part documents that experimental program: the historical experiments that established the theory, the modern precision tests that continue to probe its foundations, the metrological apparatus by which mechanics measures length, time, mass, and force, and the deepest experiment of all — the test of the equivalence principle, which is simultaneously the most precisely verified equality in physics and the empirical foundation on which general relativity's geometric gravity is built.

## 8.1 Historical experiments

### 8.1.1 Galileo's inclined plane: diluting gravity and time

Galileo's experiments on accelerated motion (*Discorsi*, Two New Sciences, 1638) are the first quantitative experiments in dynamics, and their method is as instructive as their result. The difficulty Galileo faced is one of timescales: a body falling from rest covers its first few meters in well under a second, far too fast for seventeenth-century timing. His solution was a double dilution.

**Diluting gravity.** A ball rolling (or sliding, in Galileo's idealized account) down a smooth inclined plane at angle θ experiences acceleration a = g sinθ along the plane — a fraction sinθ of full gravity. By using small angles, Galileo reduced the effective acceleration by an order of magnitude or more, stretching the motion into a measurable time. This is the inclined-plane result derived in §7.1; here it matters as an *experimental device*: the plane converts an unmeasurably fast fall into a slow, repeatable motion governed by the same law.

The inclined plane also embodies the modern idea of a **controlled approximation**: real experiments always have friction, air resistance, and finite precision, and the inclined plane lets the experimenter dial the acceleration down until the neglected effects are small enough to ignore — while the retained component g sinθ remains proportional to g. The proportionality is what makes the experiment a measurement of g's *law* (s ∝ t², a = const) even when g itself is only known crudely.

**Diluting time.** Galileo measured the descent times by counting musical beats (pulse), and for his more precise measurements by weighing water released from a vessel during the fall — the weight of collected water proportional to elapsed time. Both methods are crude by modern standards (perhaps 5–10% precision at best, Level C reconstruction), but adequate because the *functional form* of the law — distance proportional to the square of time — was the target, not a precise value of g.

**The result.** For balls of different masses released from the same height on the same incline, Galileo found distances traveled in successive equal time intervals increasing in the ratios 1 : 3 : 5 : … — the discrete signature of constant acceleration — and total distance s ∝ t². Combined with the decomposition of projectile motion (horizontal uniform motion plus vertical acceleration), this established the kinematic core s = ½at² and the universality of free fall (independent of mass, in vacuum). Evidence level: Level A as a qualitative law; the specific seventeenth-century precision is Level C.

The famous Leaning Tower demonstration (if it occurred at all — the story is late and possibly apocryphal) was pedagogically dramatic but scientifically secondary; the inclined plane was the real instrument, because it could actually deliver a controlled, repeatable measurement. Galileo's contemporaries could not measure g to better than a few percent, but they did not need to: the *form* of the law — distance quadratic in time, acceleration independent of mass — was the discovery, and it was correct.

*Figure description (Galileo's inclined plane):* A wooden ramp at adjustable angle θ, marked with equal subdivisions along its length; a bronze or lead ball released from rest at the top; below the ramp, a water clock — a vessel with a spout whose collected water is weighed to measure elapsed time — and a pendulum or pulse-counting scheme for coarser timing. The geometry makes a = g sinθ manifest: halving the angle halves the acceleration, doubling the descent time, exactly as predicted.

### 8.1.2 Kepler and Tycho Brahe: the first precision data

Before mechanics existed, astronomy supplied the precision data that forced it. Tycho Brahe (1546–1601) built instruments — large mural quadrants, sextants, armillary spheres, some several meters in extent — that measured celestial positions to roughly **1–2 arcminutes** of arc (about 1/30 of a degree; the best instruments approached ~30 arcseconds in favorable conditions, Level B). This was roughly an order of magnitude better than the Ptolemaic-era accuracy (~10 arcminutes) and sufficient to expose the failure of circular orbits.

Johannes Kepler's achievement (1609, *Astronomia Nova*; 1619, *Harmonices Mundi*) was to reduce Tycho's Mars observations and discover the three laws: elliptical orbits with the Sun at a focus, the equal-area law, and T² ∝ a³. The precision mattered quantitatively: Kepler's first attempt to fit Mars with an offset circle left residuals of up to **8 arcminutes** — eight times his instruments' precision — which forced him to abandon circles entirely. The equal-area law, read modernly, is a statement of conservation of angular momentum; the ellipse is the orbit law of an inverse-square force. Kepler had no dynamical theory — he speculated about magnetic forces from the Sun — but he had produced the first laws in physics precise enough to *require* a dynamical explanation. This is the template of precision experiment: residuals, not just agreement, drive theory.

### 8.1.3 Newton's lunar test: the inverse-square check

Newton's *Principia* (1687), Book III, Proposition IV, is the first quantitative test that terrestrial gravity and celestial gravity are the same force. Newton compared the centripetal acceleration of the Moon toward Earth with the acceleration g of a falling body at Earth's surface, using his known values of the Moon's distance (about 60 Earth radii, from lunar parallax) and its orbital period (27.3 days, the sidereal month).

The argument: if gravity follows an inverse-square law, the Moon's centripetal acceleration a_moon = ω²r (with ω = 2π/T) should equal g·(R_E/r)² — Earth's surface gravity diluted by the square of the distance ratio. Numerically, the Moon falls (toward Earth) about 1/3600 of the acceleration a body at the surface falls — and Newton's calculation agreed with the inverse-square prediction to within a few percent (his stated precision was roughly "within the errors of the data," about 10% in modern reconstruction, Level B). This was the decisive test: the same law governing apples governs the Moon. Within a few percent was, in 1687, a stunning confirmation; the same test today is verified to far higher precision (§8.2).

Newton's test had a subtlety he acknowledged: the Moon's orbit is perturbed by the Sun, and the Earth's figure is not a perfect sphere, so the simple calculation is approximate. The full verification required the perturbation theory of Book III — but the core comparison, terrestrial g vs. lunar centripetal acceleration, was clean enough to establish the inverse-square law beyond reasonable doubt.

### 8.1.4 Cavendish 1797–98: weighing the Earth

Henry Cavendish's torsion-balance experiment (*Philosophical Transactions*, 1798) measured the gravitational constant G by measuring the gravitational attraction between laboratory masses — the first laboratory measurement of gravity as a universal force between arbitrary masses. Cavendish's apparatus: a horizontal beam suspended from a thin wire (torsion fiber), with two small lead balls at its ends; two large lead spheres (~350 lb, ≈160 kg each) mounted on a rotating frame could be brought near the small balls, exerting a tiny gravitational torque that twisted the beam. By measuring the angle of deflection and the torque needed to restore equilibrium, Cavendish determined the ratio of gravitational to (effectively) inertial effects, from which he computed Earth's mean density ≈ 5.48 times that of water (a value remarkably close to the modern 5.51).

The experiment is a textbook example of measuring an absurdly small effect by differential technique: the gravitational torque between the balls was tiny compared with the torsion fiber's restoring torque, and the deflections were measured in arcminutes of angle. Cavendish himself did not phrase the result as "G" — the constant had not yet been named — but his measurement fixes G once Newton's gravitational constant in the inverse-square law is extracted. His quoted precision was roughly a few percent; modern reanalyses of his data give G consistent with today's value within ~1%, Level B.

The deeper significance: Cavendish showed that gravity acts between *any* masses, not just astronomical ones — the laboratory became a venue for measuring the weakest force in nature. Every subsequent G measurement (§8.2.6) descends from this apparatus.

*Figure description (Cavendish torsion balance):* A horizontal wooden beam ~6 ft long suspended at its center by a fine wire; two small lead spheres (~1–2 lb each) hang from the beam's ends inside a case. Two large lead spheres (~350 lb) sit on a separate rotating support outside/around the case. When the large spheres are swung close, the small spheres attract each other gravitationally, twisting the wire by a minute angle; a mirror and scale read the deflection. The apparatus isolates the gravitational torque from vibration by suspension and by enclosure, and measures torque (not force) — the torsion constant of the wire calibrated separately.

### 8.1.5 Foucault's pendulum (1851): the Earth rotates

In 1851 Léon Foucault suspended a ~28 kg iron bob from a 67 m wire in the Panthéon, Paris, and released it. The plane of oscillation appeared to rotate — clockwise in the northern hemisphere — demonstrating directly that the Earth rotates beneath the pendulum. It was the first public, intuitive proof of Earth's rotation since antiquity.

The physics is a beautiful application of mechanics in a rotating frame: the pendulum's plane of oscillation is fixed in an inertial frame, but the Earth beneath it rotates, so relative to the local ground the plane precesses. The precession angular velocity is

$$\Omega_p = \omega_E \sin\lambda$$

where ω_E = 2π/(sidereal day) is Earth's spin rate and λ is the latitude. The precession period is T_p = T_sidereal/sinλ: at the pole (λ = 90°) it equals one sidereal day (~23 h 56 min — the plane rotates once per Earth rotation); at the equator (λ = 0°) there is no precession, because the rotation axis lies in the local horizontal plane and Coriolis torques cancel. At Paris (λ ≈ 48.8°N), T_p ≈ 23.93 h / sin(48.8°) ≈ 31.8 h — about 32 hours, as observed. (For a plane pendulum — not a spherical bob — the plane slowly precesses further due to ellipticity, but the dominant effect is the Coriolis rotation of the swing plane.)

*Worked example (Foucault precession at Paris):* λ = 48.84°N, so sinλ = sin(48.84°) ≈ 0.7524. T_sidereal = 86,164 s (one rotation relative to distant stars). T_p = 86,164 / 0.7524 ≈ 114,530 s ≈ 31.8 h ≈ 1.32 days. Equivalently, over one sidereal day the plane rotates 360°·sinλ ≈ 271°, i.e. about **11.3° per hour** — matching Foucault's reported observations at the Panthéon, where the trace on his sand trough visibly drifted over the course of an afternoon. The same formula at the North Pole gives T_p = 24 h (one full turn per day), at the equator zero precession, and at intermediate latitudes a fractional value — a direct, measurable signature of the Coriolis force in the rotating frame.

*Figure description (Foucault pendulum):* A massive bob (iron sphere ~28 kg) suspended by a 67 m steel wire from the dome of the Panthéon; a sand trough or scale ring below marks the precessing swing plane. A plumb line ensures the wire is vertical; the bob's motion is kept planar by a knife-edge release mechanism. The deflection of the trace over hours reveals the rotation of the plane.

## 8.2 Modern precision experiments

### 8.2.1 The Eötvös torsion balance and the equivalence principle

The most profound experimental fact in mechanics is the equality of inertial and gravitational mass. In 1889–1906 Loránd Eötvös and collaborators used torsion balances to compare the acceleration of different materials in Earth's gravitational field against their inertial response, finding no detectable difference. Eötvös's 1922 analysis of data accumulated over two decades set a bound on the fractional difference of order **η ~ 10⁻⁹** (commonly quoted |η| ≲ 5×10⁻⁹ for beryllium vs. other materials, Level A as a bound, Level B for exact figure). This was the state of the art for half a century and established the **equivalence principle** as an empirical law of extraordinary precision — the foundation for Einstein's general relativity (§8.6).

The Eötvös parameter η is defined as the fractional difference in acceleration between two test bodies of different composition: η = 2(a₁ − a₂)/(a₁ + a₂), or equivalently the fractional difference between gravitational and inertial mass ratios. A nonzero η would mean different materials fall at measurably different rates — violating the universality of free fall that Galileo established. The torsion balance detects this by comparing the torque on masses of different composition as Earth rotates beneath them (a daily modulation), achieving sensitivity to accelerations ~10⁻⁹ of g.

### 8.2.2 MICROSCOPE (2017–2019)

The French space mission MICROSCOPE tested the equivalence principle in orbit, eliminating seismic and gravitational-gradient noise. Two concentric cylindrical test masses (titanium and platinum-rhodium alloys) were in free fall around Earth; a capacitive sensor measured their relative acceleration with extraordinary precision. The reported result (Touboul et al., 2017, updated 2019) was η = (−1.5 ± 2.7)×10⁻¹⁵ — i.e., the equivalence principle holds at the **10⁻¹⁵ level**, consistent with zero, a ~10,000-fold improvement over Eötvös. State carefully: this is the reported bound and central value with uncertainty; it does not prove exact equality, only bounds violations below ~3×10⁻¹⁵ (95% confidence, approximately). Level A for the bound as reported.

The mission's design illustrates the experimental methodology of §8.4: the test masses were in orbit precisely so that all non-gravitational forces (seismic, atmospheric, thermal convection) were absent; the sensor measured the *difference* in acceleration between the two compositions, canceling common-mode noise; and the analysis was performed blind to prevent bias. The result is a landmark: the first space-based test of a foundational principle of mechanics, and the most precise verification of the equivalence principle to date.

### 8.2.3 Lunar Laser Ranging

Since 1969, retroreflector arrays left on the Moon by Apollo 11, 14, and 15 (and later Lunokhod 1 and 2) have enabled Lunar Laser Ranging (LLR): Earth-based telescopes fire laser pulses and time the round-trip (~2.5 s) to measure the Earth–Moon distance to centimeter precision or better. The retroreflectors are corner-cube arrays that return light along its incident path regardless of orientation — a purely geometric optics device whose precision depends on the stability of the lunar surface (no atmosphere, minimal seismic activity). Modern LLR achieves ~centimeter-level range precision, with some analyses claiming millimeter-level for specific observables.

LLR is a precision mechanics experiment of staggering scope: it tests the equivalence principle (the Moon and Earth fall toward the Sun with the same acceleration — the Nordtvedt effect; bound ~ few×10⁻¹⁴), the constancy of G (bounds on dG/dt), and relativistic corrections to the lunar orbit (including the de Sitter precession). These are primarily GR tests — cross-ref PHYS-D17 — but they rest on Newtonian mechanics as the baseline: the lunar orbit is computed with Newtonian dynamics plus small relativistic corrections, and the residuals test both.

### 8.2.4 Inverse-square-law tests at short range

Newton's inverse-square law has been verified at astronomical scales (§8.1.3, §8.5) and at laboratory scales by torsion-balance experiments (Eöt–Wash group and successors) down to ranges of roughly **tens of micrometers to millimeters**, bounding any Yukawa-type deviation at the ~10⁻⁴–10⁻² level depending on range (Level A as bounds; specific values range-dependent, Level B). These experiments matter for modified-gravity theories and for understanding dark-matter alternatives (D33–D35 territory; cross-ref D17 for the theoretical context). At even shorter ranges, Casimir forces and other non-gravitational effects dominate, making pure gravitational tests increasingly difficult — a fundamental limitation of the technique.

### 8.2.5 Atom interferometry and modern gravimeters

Atom interferometry — using matter waves as inertial sensors — has become the premier technique for measuring gravitational acceleration, reaching sensitivities at the 10⁻⁸–10⁻⁹ g level in laboratory and field instruments, with applications in geodesy and tests of fundamental physics (cross-ref PHYS-D44 for the AMO methods). The technique exploits the wave nature of atoms: a cloud of cold atoms is split into superposition states that follow different trajectories in a gravitational field, recombine, and interfere — the phase difference encoding g. Because atoms are in free fall, the measurement is inherently a test of the equivalence principle as well as a gravimeter. Gravimeters measure g directly; the most precise absolute measurements of g reach relative uncertainties of order 10⁻⁹ (Level A for sensitivity claims, Level B for specific instruments). Quantum gravimeters are now the reference for absolute gravity measurements, replacing the classical pendulum and spring gravimeters of the twentieth century.

### 8.2.6 The gravitational constant G and the CODATA discrepancy

The Newtonian gravitational constant G = 6.67430(15)×10⁻¹¹ m³ kg⁻¹ s⁻² (CODATA 2018) is the least precisely known fundamental constant, with relative uncertainty ~2×10⁻⁵. Unlike other constants, G cannot be measured via quantum effects; it requires mechanical experiments (torsion balances, beam balances, atom interferometry), and different high-precision experiments have historically returned values differing by several parts in 10⁴ to 10⁵ — the "G discrepancy" or "G anomaly." This is an honest open problem: either there are unrecognized systematic errors in one or more experiments, or something deeper is wrong. CODATA averages the discordant values with a conservative uncertainty. This is a Level A statement about the state of knowledge; the discrepancy itself is an active experimental problem.

The G discrepancy is a case study in the limits of experimental mechanics: even with modern torsion balances, vacuum systems, and vibration isolation, measuring the weakest force in nature to better than 10⁻⁵ relative precision remains unsolved. The problem has driven innovation in measurement technique — from Cavendish's lead spheres to modern superconducting levitation and atom interferometry — and may require a fundamentally new approach to resolve.

## 8.3 Measurement in mechanics

### 8.3.1 Length

Length is measured by interferometry: the SI metre has been defined since 1983 by fixing the speed of light c = 299,792,458 m/s exactly, making the metre the distance light travels in 1/c seconds. Laser interferometers measure distances by counting fringes (each fringe = λ/2 for a Michelson-type geometry), reaching picometre-scale resolution over short distances and nanometre-scale over long baselines. Absolute length calibration chains run through frequency-stabilized lasers referenced to atomic transitions (c is exact; frequency is measured against atomic clocks).

### 8.3.2 Time

The SI second is defined (1967) as 9,192,631,770 cycles of the hyperfine transition in cesium-133 atoms — an atomic definition, not a mechanical one. Before 1967, the second was defined astronomically (1/86,400 of a mean solar day); atomic clocks now realize time to ~10⁻¹⁸ relative stability (optical lattice clocks), and time is the most precisely measured quantity in physics. For mechanics, time enters every equation of motion; its precision is now essentially unlimited for practical purposes.

### 8.3.3 Mass

Mass is measured by comparing weights (force) or by inertial methods. The **Kibble balance** (formerly watt balance) measures mass by balancing the weight mg against an electromagnetic force BIL, using two measurements — one mechanical (mg = BIL) and one electrical (U = Blv) — to eliminate the geometric factor Bl and relate mass to electrical power. Since the 2019 SI redefinition, the kilogram is defined via the Planck constant h (fixed exactly), and the Kibble balance realizes mass in terms of h and quantum electrical standards. Before 2019, the kilogram was a physical artifact (the IPK platinum-iridium cylinder in Paris, stable to ~micrograms over a century but showing drift at ~50 µg/yr). The Kibble balance was the experimental bridge to the new definition — a beautiful example of mechanics enabling a quantum-electrical definition.

### 8.3.4 Force

Force is measured by load cells (strain-gauge or piezoelectric transducers converting deformation to voltage), by balances (comparing weights), and by torsion balances for tiny forces. Force calibration chains run through dead-weight standards (known masses) to electrical standards.

### 8.3.5 Uncertainty propagation

Every measurement has uncertainty. For a quantity f(x₁, x₂, …, x_n) measured with independent uncertainties σ_i, the propagated uncertainty is

$$\sigma_f^2 = \sum_i \left(\frac{\partial f}{\partial x_i}\right)^2 \sigma_i^2$$

(for independent, uncorrelated errors; correlated errors require covariance terms). This is the workhorse of experimental mechanics: it tells you which measurement dominates your error budget. The formula is exact for small uncertainties (linear propagation); for large uncertainties or nonlinear functions, Monte Carlo methods are used instead.

### 8.3.6 Correlated errors and the covariance matrix

In real experiments, errors are often correlated — the same calibration error affects multiple measurements. The general formula with covariance C_ij is

$$\sigma_f^2 = \sum_{i,j} \frac{\partial f}{\partial x_i} \frac{\partial f}{\partial x_j} C_{ij}$$

where C_ij = cov(x_i, x_j). When errors are independent, C_ij = σ_i²δ_ij and the formula reduces to §8.3.5. Correlations matter in precision experiments: if the same reference mass is used to calibrate two weights, their errors are correlated, and the difference (which cancels the common error) may be more precise than the individual values.

*Worked example (uncertainty propagation):* measure g = 4π²L/T² with L = 1.0000 ± 0.0002 m and T = 2.0000 ± 0.0005 s (one full period of a pendulum, say). Then ∂g/∂L = 2g/L, ∂g/∂T = −2g/T. g = 4π²(1)/4 = 9.8696 m/s². σ_g² = (2g/L)²σ_L² + (2g/T)²σ_T² = (19.739·0.0002)² + (9.8696·0.0005)² = (0.003948)² + (0.004935)² → σ_g ≈ 0.0063 m/s². The time measurement contributes more — a typical result that drives experimental design.

### 8.3.7 Significant figures and calibration chains

Significant figures reflect precision: report g = 9.81 m/s² (3 s.f.) when uncertainty is ~0.01, not g = 9.80665 when you only know it to ±0.01. **Calibration chains** trace every measurement back to SI standards: a lab balance is calibrated against reference masses, which trace to national standards, which trace to the Kibble balance realization of the kilogram; a ruler traces to interferometric length standards; a clock traces to atomic frequency standards. **Traceability** means every measurement is ultimately anchored in the SI — cross-ref PHYS-D04 for the full metrology framework.

## 8.4 Experimental methodology

### 8.4.1 Control of variables

The essence of experiment: vary one parameter while holding all others constant. Galileo varied incline angle while keeping the ball and plane fixed; Cavendish varied the position of the large masses while keeping the small masses fixed; Eötvös varied composition while keeping geometry fixed. The control of variables is the experimental realization of the scientific method.

### 8.4.2 Systematic vs. statistical errors

**Statistical errors** are random, average down with √N, and are quantified by standard deviation. **Systematic errors** are biases that do not average down — instrumental offsets, calibration errors, environmental effects. Precision experiments are dominated by systematic errors; identifying and eliminating them is the central challenge. The G discrepancy (§8.2.6) is a case study: statistical precision is high, but systematic differences between experiments persist.

### 8.4.3 Reproducibility and blind analysis

**Reproducibility** — independent groups obtaining consistent results — is the ultimate test of an experimental claim. **Blind analysis** (where the analyst does not know the expected result until the analysis is complete) prevents unconscious bias from contaminating precision measurements; it is now standard in particle physics and increasingly in precision mechanics.

### 8.4.4 Error budgets in precision mechanics

A precision mechanics experiment is an exercise in systematic error control. The torsion balance isolates gravitational torque from noise by:

- **Suspension**: a thin fiber with low torsional constant, minimizing thermal and mechanical noise;
- **Vacuum**: eliminating air currents and buoyancy effects;
- **Thermal control**: minimizing thermal expansion and convection;
- **Seismic/vibration isolation**: suspension from multiple stages or active isolation;
- **Electrostatic/magnetic shielding**: eliminating non-gravitational forces;
- **Geometry control**: precisely known and stable mass positions and dimensions.

The error budget quantifies each contribution; the total uncertainty is the quadrature sum. This methodology, developed for G measurements and equivalence-principle tests, is the template for all precision mechanics experiments.

### 8.4.5 The experimenter's dilemma: precision vs. accuracy

A recurring theme in precision mechanics is the distinction between precision (reproducibility) and accuracy (closeness to truth). An experiment can be extremely precise — reproducible to 10⁻⁶ — yet systematically wrong by 10⁻³ due to an unrecognized bias. The G discrepancy (§8.2.6) is the canonical example: individual experiments achieve high precision, but they disagree at the 10⁻⁵ level, indicating that at least one has an unrecognized systematic error. Resolving such discrepancies requires either identifying the bias or developing a fundamentally new measurement technique — a process that has driven metrology for centuries, from the definition of the metre by a platinum bar (1799) to the interferometric definition (1960) to the c-based definition (1983) to the atomic-clock-based second (1967) to the h-based kilogram (2019).

## 8.5 Ephemeris astronomy as experiment

Planetary positions predicted by mechanics are compared with astronomical observations; the residuals are tests of the theory. Historically, discrepancies in Mercury's perihelion (anomalous precession of ~43 arcseconds/century) were the key evidence for GR corrections (cross-ref PHYS-D17). Modern ephemerides — the JPL DE440/441 series — integrate Newtonian equations plus post-Newtonian corrections, producing planetary positions accurate to **kilometer-level or better** over decadal timescales (sub-km for some bodies; Level A). The agreement between prediction and observation across the entire solar system is a continuous, high-precision test of classical mechanics at astronomical scale — the largest-scale mechanics experiment there is.

The ephemeris is also a practical tool: spacecraft navigation, asteroid impact prediction, and fundamental-physics tests all rely on these integrations. The residuals — the differences between predicted and observed positions — are the experimental signal: nonzero residuals indicate missing physics (as Mercury's did), while zero residuals within uncertainty confirm the theory. The ephemeris is thus both a computational product and an experimental instrument.

## 8.6 The deepest experiment: the equivalence principle

The equivalence principle — the statement that gravitational mass equals inertial mass — is the most precisely verified equality in physics. Its experimental status:

- **Eötvös (1900–1922)**: η ~ 10⁻⁹ (Level A bound)
- **Modern torsion balances (Eöt–Wash)**: η ~ 10¹³–10¹⁴ (Level A)
- **MICROSCOPE (2017)**: η ~ 10⁻¹⁵ (Level A bound)
- **Lunar Laser Ranging**: tests Nordtvedt effect at ~10⁻¹⁴ (Level A)

Why does this matter for classical mechanics? Newton's theory *requires* m_inertial = m_gravitational for the weak equivalence principle (all bodies fall at the same rate regardless of mass or composition). If they differed, different materials would fall at different rates — violating the universality of free fall that Galileo established. The experimental bound of 10⁻¹⁵ means any violation is smaller than one part in a quadrillion.

### 8.6.1 Why the equivalence principle is the deepest test

The equivalence principle is not just another experimental check — it is the linchpin connecting classical mechanics to its successor theories. In Newtonian mechanics, the equality m_inertial = m_gravitational is an unexplained coincidence: two conceptually different quantities (resistance to acceleration vs. response to gravity) happen to be proportional for all materials. The precision of the experimental bound (10⁻¹⁵ and improving) means this is not an approximate accident but an exact symmetry — one that demands explanation.

Einstein's explanation was radical: there is only one mass, and gravity is not a force but spacetime curvature. All bodies follow geodesics regardless of composition; the "force" of gravity is the manifestation of curved geometry. The equivalence principle is therefore the empirical foundation of general relativity — if η were nonzero, GR's geometric gravity would be wrong. The most precise tests of classical mechanics are simultaneously the most precise tests of GR's foundations (cross-ref PHYS-D17).

### 8.6.2 Future experiments

Next-generation equivalence-principle tests aim for η ~ 10⁻¹⁷–10⁻¹⁸: proposed satellite missions (STEP, and concepts like AEDGE using atom interferometry in orbit) and improved ground-based torsion balances. These would probe energy scales and composition-dependence far beyond current sensitivity — potentially revealing new physics (dark-sector forces, violations of local position invariance) or confirming the principle to unprecedented precision. The experiment is not finished; it is one of the most active frontiers in fundamental physics.

## 8.7 Summary: what experiment has established

The experimental program of classical mechanics has established, with increasing precision over four centuries:

1. **Universality of free fall** — all bodies accelerate at g regardless of mass (Galileo; equivalence principle to 10⁻¹⁵);
2. **Inverse-square law** — gravity follows 1/r² from laboratory to astronomical scales;
3. **Newton's laws** — F = ma, action-reaction, conservation laws verified to extraordinary precision;
4. **Celestial mechanics** — planetary orbits match predictions to km-level precision;
5. **The limits of validity** — deviations from classical predictions (Mercury precession, gravitational waves, frame-dragging) are signals of successor theories (D16, D17, D35).

The precision frontier continues: equivalence-principle tests approaching 10⁻¹⁷ with next-generation missions (STEP, satellite proposals), G measurements still discordant at 10⁻⁵, and atom interferometry opening new regimes. Classical mechanics is not a finished theory but a living experimental program — its foundations are tested every day.

---

## SESSION CONTINUITY RECORD (Installment 08)

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        01 — Classical Mechanics
CURRENT DOCUMENT ID:   PHYS-D01
CURRENT PART:          8 (complete)
COMPLETED SECTIONS:    Part 8 §§8.1–8.7 (complete)
REMAINING SECTIONS:    Parts 9–15
APPROXIMATE WORD COUNT: ~20,000 of 75,000 (~27%)
SOURCES CONSULTED:     Galileo Discorsi 1638; Newton Principia 1687; Cavendish 1798;
                       Eötvös 1922; Touboul et al. MICROSCOPE 2017/2019; Williams et al. LLR;
                       CODATA 2018; JPL DE440/441 documentation
EQUATIONS DOCUMENTED:  Foucault precession Ω = ω sinλ; T_p = T_sidereal/sinλ;
                       uncertainty propagation σ_f² = Σ(∂f/∂x_i)²σ_i²;
                       pendulum g = 4π²L/T²; Kibble balance relation mg = BIL;
                       worked examples: Foucault at Paris (31.8 h), uncertainty propagation for g
IMPORTANT CONCEPTS ESTABLISHED: dilute gravity/time (inclined plane); Tycho precision;
                       Newton lunar test; Cavendish torsion balance; Foucault pendulum;
                       Eötvös equivalence principle; MICROSCOPE; LLR; inverse-square tests;
                       atom interferometry; G discrepancy; length/time/mass/force metrology;
                       systematic vs statistical errors; error budgets; ephemeris astronomy;
                       equivalence principle as foundation for GR
CROSS-REFERENCES CREATED: PHYS-D04 (metrology), PHYS-D17 (GR tests), PHYS-D35 (GW detectors),
                       PHYS-D41 (experimental methods), PHYS-D44 (AMO/atom interferometry)
UNRESOLVED RESEARCH QUESTIONS: G discrepancy (CODATA 2018) — open problem, honestly reported
KNOWN ERRORS REQUIRING REVIEW: none
EXACT NEXT GENERATION TASK: PHYS-D01-Inst-09.md — Part 9 Applications:
                       engineering mechanics, celestial mechanics applications, molecular dynamics,
                       biomechanics, robotics, structural dynamics
```
