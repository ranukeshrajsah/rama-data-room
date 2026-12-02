---
title: "PHYSICS DOMAIN 01 — CLASSICAL MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D01-classical-mechanics/installments/PHYS-D01-Inst-13.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D01
department: "I — Foundations of Physics"
domain_number: 01
domain_title: Classical Mechanics
version: 2.2
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "8,083 (this installment; cumulative 54,995 across Installments 01–13 — see completion note)"
completion_status: "INSTALLMENTS COMPLETE + EXPANSION — AUDIT PENDING"
academic_level: Graduate-adjacent monograph
prerequisite_knowledge: All prior installments of this treatise
primary_subjects: "Supplementary depth for Parts 3–6: terminology, mathematical methods, equation archive, and analytical frameworks"
related_domains: "PHYS-D02, PHYS-D03, PHYS-D11, PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D31, PHYS-D49"
mathematical_requirements: "ODEs, variational calculus, linear algebra, differential geometry at introductory level"
experimental_requirements: None
primary_sources: "Newton; Lagrange; Hamilton; d'Alembert; Gauss; Appell; Jourdain; Dirac; Routh; Noether; Airy; Sturm; Liouville"
secondary_sources: "Goldstein; Landau–Lifshitz; Arnold; Whittaker; Morin; José & Saletan; Marion & Thornton; CODATA 2022"
known_limitations: "Independent audit (PHYS-D01_AUDIT.md) not yet performed; supplementary material intentionally overlaps Installments 03–05 at the level of prerequisites"
next_installment: "None — Installment 13 is an expansion supplement; audit (PHYS-D01_AUDIT.md) is next task"
---
# PHYSICS DOMAIN 01 — CLASSICAL MECHANICS

```
DOCUMENT ID:            PHYS-D01
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          01
DOMAIN TITLE:           Classical Mechanics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                2.2
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      8,083 (this installment; cumulative 54,995 across Installments 01–13 — see completion note)
COMPLETION STATUS:      INSTALLMENTS COMPLETE + EXPANSION — AUDIT PENDING
ACADEMIC LEVEL:         Graduate-adjacent monograph
PREREQUISITE KNOWLEDGE: All prior installments of this treatise
PRIMARY SUBJECTS:       Supplementary depth for Parts 3–6: terminology, mathematical methods, equation archive, and analytical frameworks
RELATED DOMAINS:        PHYS-D02, PHYS-D03, PHYS-D11, PHYS-D16, PHYS-D17, PHYS-D20, PHYS-D31, PHYS-D49
MATHEMATICAL REQUIREMENTS: ODEs, variational calculus, linear algebra, differential geometry at introductory level
EXPERIMENTAL REQUIREMENTS: None
PRIMARY SOURCES:        Newton; Lagrange; Hamilton; d'Alembert; Gauss; Appell; Jourdain; Dirac; Routh; Noether; Airy; Sturm; Liouville
SECONDARY SOURCES:      Goldstein; Landau–Lifshitz; Arnold; Whittaker; Morin; José & Saletan; Marion & Thornton; CODATA 2022
KNOWN LIMITATIONS:      Independent audit (PHYS-D01_AUDIT.md) not yet performed; supplementary material intentionally overlaps Installments 03–05 at the level of prerequisites
NEXT INSTALLMENT:       None — Installment 13 is an expansion supplement; audit (PHYS-D01_AUDIT.md) is next task
```

**Installment:** 13 (EXPANSION) · **Parts covered:** Part 3–6 Supplement — Extended Concepts, Mathematical Methods, and Framework Details · **Cumulative word count:** see SESSION CONTINUITY RECORD.

---

# PARTS 3–6 SUPPLEMENT — EXTENDED CONCEPTS, MATHEMATICAL METHODS, AND FRAMEWORK DETAILS

This installment is a **depth supplement**, not a replacement for Installments 02–05. Parts 3–6 were originally completed in compressed form during the first pass through the treatise; this supplement restores the additional material anticipated by the treatise's word-allocation plan and adds genuinely new entries that were not treated elsewhere. Section numbers are deliberately written as **3.S1, 4.S1, 5.S1, 6.S1**, etc., so they cannot collide with the numbering of the original installments. The supplement emphasizes distinctions, methods, and frameworks that are prerequisites for Parts 7–15 and for the specialist domains PHYS-D02 (analytical mechanics), PHYS-D03 (mathematical physics), PHYS-D11 (electromagnetism), PHYS-D16 (special relativity), PHYS-D17 (general relativity), PHYS-D20 (quantum mechanics), PHYS-D31 (astrodynamics), and PHYS-D49 (chaos and nonlinear dynamics).

## Scope and level conventions

- **Level A** — exact classical theorem or law within the stated domain.
- **Level B** — well-supported model or approximation with stated limits.
- **Level C** — phenomenological or engineering model.
- **Level D** — historical or interpretive context.
- **Level E** — frontier extension or speculative bridge beyond classical mechanics.

All vectors are bold, SI units are used unless otherwise stated, and symbols are defined at first use. Where a result belongs to a later domain, the classical statement is given first and the extension is only previewed.

---

# PART 3 SUPPLEMENT — EXTENDED TERMINOLOGY, KINEMATICS, CONSTRAINTS, AND VIRTUAL WORK

## 3.S1 Effective gravity on a rotating Earth

The distinction between **mass** and **weight** is sharpened by Earth's rotation. Mass $m$ is the inertial quantity appearing in $\mathbf F=m\mathbf a$ and in the gravitational force law. Weight, in the operational sense used by a spring scale or balance, is the **contact force required to support the body in the rotating terrestrial frame**. In an inertial frame centered on Earth's center, a body fixed to the surface has acceleration supplied by gravity, normal force, and friction; in the rotating frame those contact forces balance an effective gravity that already includes centrifugal and Coriolis terms.

For a body at rest on the rotating Earth, the effective gravitational acceleration is

$$\mathbf g_{\mathrm{eff}}=\mathbf g-\boldsymbol{\Omega}\times(\boldsymbol{\Omega}\times\mathbf r)-2\boldsymbol{\Omega}\times\mathbf v_{\mathrm{rel}},$$

where $\mathbf g$ is the Newtonian gravitational acceleration, $\boldsymbol{\Omega}$ is Earth's angular velocity vector ($|\boldsymbol{\Omega}|\simeq7.2921159\times10^{-5}\ \mathrm{rad\,s^{-1}}$), $\mathbf r$ is the position relative to Earth's center, and $\mathbf v_{\mathrm{rel}}$ is velocity relative to the rotating surface. For a body at rest on the surface the Coriolis term vanishes. The centrifugal term has magnitude approximately $\Omega^2R_\oplus\cos\lambda\simeq0.034\ \mathrm{m\,s^{-2}}$ at latitude $\lambda$, largest at the equator and zero at the poles; this is about $0.35\%$ of $g$. Earth's equatorial bulge adds a further latitude-dependent correction through the actual $g(\lambda)$ and local vertical. Level A as kinematics; the numerical decomposition depends on the chosen reference ellipsoid (IERS conventions).

*Worked numerical example.* In an idealized spherical model with $R_\oplus=6.3781\times10^6$ m, $\Omega=7.2921159\times10^{-5}$ rad/s, and $g=9.80665$ m/s², the equatorial centrifugal acceleration is $a_c=\Omega^2R_\oplus=(7.2921159\times10^{-5})^2(6.3781\times10^6)=0.0339$ m/s². A 1.00 kg mass would therefore have scale reading $N\simeq m(g-a_c)=9.773$ N instead of $9.807$ N — low by about $0.35\%$. At the pole the same idealized model gives $a_c=0$ because the radius from the rotation axis vanishes. This isolates the rotational effect; real gravity already varies with latitude because Earth is oblate.

Two misconceptions follow directly. First, a bathroom scale measures **normal force**, not gravitational force alone; at the equator it reads slightly low because part of gravity supplies centripetal acceleration. Second, "weight" is frame-dependent in a rotating frame but the *gravitational* force is not the same thing as the scale reading once Earth rotates.

## 3.S2 Normal, tangential, and intrinsic acceleration components

For planar motion, decompose acceleration into components tangent and normal to the trajectory:

$$\mathbf a=a_T\,\hat{\mathbf T}+a_N\,\hat{\mathbf N},$$

where $\hat{\mathbf T}$ is the unit tangent and $\hat{\mathbf N}$ the principal normal. Then

$$a_T=\frac{dv}{dt}=\frac{d|\mathbf v|}{dt},\qquad a_N=v\frac{d\theta}{dt}=v^2\frac{d\theta}{ds}=\kappa v^2=\frac{v^2}{\rho},$$

with $v=|\mathbf v|$, $\rho$ the radius of curvature, and $\kappa=1/\rho$ the curvature. The tangential component changes speed; the normal component changes direction. A common error is to call all inward acceleration "centripetal": centripetal is a *role* for whatever net force produces $a_N$, not a separate force law. In circular motion $a_T=0$ and $a_N=v^2/R$; in uniform rectilinear motion both vanish even though the particle moves.

For space curves, introduce the Frenet–Serret frame $(\hat{\mathbf T},\hat{\mathbf N},\hat{\mathbf B})$ with $\hat{\mathbf B}=\hat{\mathbf T}\times\hat{\mathbf N}$. Then

$$\frac{d\hat{\mathbf T}}{ds}=\kappa\hat{\mathbf N},\qquad
\frac{d\hat{\mathbf N}}{ds}=-\kappa\hat{\mathbf T}+\tau\hat{\mathbf B},\qquad
\frac{d\hat{\mathbf B}}{ds}=-\tau\hat{\mathbf N},$$

where $\tau$ is the **torsion**, measuring the curve's tendency to leave its osculating plane. Curvature $\kappa$ has units $\mathrm{m^{-1}}$ and describes bending in the osculating plane; torsion has units $\mathrm{m^{-1}}$ and describes twisting out of that plane. A straight line has $\kappa=\tau=0$; a circle has constant $\kappa=1/R$ and $\tau=0$; a helix has constant nonzero $\kappa$ and $\tau$. Level A as differential geometry; the mechanical use is diagnostic — e.g., the hodograph below.

## 3.S3 Hodograph, osculating plane, and the instant center

The **hodograph** is the curve traced by the tip of the velocity vector when all velocity vectors are drawn from a common origin. For constant acceleration the hodograph is a straight line; for uniform circular motion it is a circle traversed once per period; for the damped oscillator it is a spiral converging to the origin. Since acceleration is $d\mathbf v/dt=(d\mathbf v/ds)v$, where $s$ is arc length and $v=|\mathbf v|$, the acceleration vector is tangent to the hodograph, and its normal component relative to the hodograph is related to the speed along the original path. The hodograph is therefore a geometric way to visualize force direction: under a central force the hodograph remains in the orbital plane, and for an inverse-square law its shape encodes the conic orbit. Level B as an interpretive tool; hodograph constructions are standard in classical mechanics texts.

*Figure 3.S1 (suggested).* Draw a circular orbit of radius $R$ in a plane, with velocity vectors of constant magnitude $v$ translated to a common origin. Their tips form a circular hodograph of radius $v$. The acceleration vector is tangent to the hodograph and points toward its center, with magnitude $v^2/R=\omega v$. Annotate the osculating plane as the orbital plane, the principal normal along the inward radius, and note that torsion vanishes for this planar curve. For a nonuniform or three-dimensional motion, the hodograph need not be circular and the acceleration acquires a component associated with changing speed.

The **osculating plane** at a point of a space curve is the plane spanned by $\hat{\mathbf T}$ and $\hat{\mathbf N}$, equivalently by $\mathbf v$ and $\mathbf a$ when $\mathbf a$ has a normal component. It is the best-fitting plane to the trajectory at that instant. For planar mechanics it coincides with the physical plane; for three-dimensional motion it is local and changes along the path unless torsion vanishes. Level A definition.

The **instantaneous center** (or **instant center**) of a planar rigid-body motion is the point in the plane whose velocity is zero at that instant. If $I$ is the instant center and $\boldsymbol{\omega}$ the angular velocity, then every material point $P$ has

$$\mathbf v_P=\boldsymbol{\omega}\times(\mathbf r_P-\mathbf r_I).$$

Thus the velocity field at that instant is a pure rotation about $I$. Important caveat: $I$ is defined by *velocity*, not acceleration. Its acceleration need not vanish, so treating it as a fixed pivot is a common error. For a wheel rolling without slipping on a fixed plane, the contact point is the instant center; for a ladder slipping down a wall, the instant center lies at the intersection of the perpendiculars to the velocity directions of two material points. Level A kinematics.

## 3.S4 Degrees of freedom and constraint counting

The number of **degrees of freedom** (DOF) is the minimum number of independent coordinates needed to specify the configuration, not merely the number of coordinates written down. Counting rules:

- A free particle in space: $3$ DOF.
- A system of $N$ free particles: $3N$ DOF.
- A rigid body in space: $6$ DOF — $3$ translations of the center of mass plus $3$ rotations.
- A rigid body constrained to a plane: $3$ DOF — $x,y,\theta$.
- A particle constrained to a fixed surface: $2$ DOF; to a fixed curve: $1$ DOF.
- Each independent **holonomic** constraint $f(q_1,\ldots,q_n,t)=0$ removes one configuration DOF.
- A **nonholonomic** velocity constraint $\sum_i a_i(q,t)\dot q_i+b(q,t)=0$ restricts velocities but, in general, not the accessible configuration space; it does not reduce the number of configuration coordinates in the same way.

"Independent" means the constraints cannot be combined to produce an identity or a redundant relation. Scleronomic constraints are time-independent; rheonomic constraints depend explicitly on $t$. A coordinate set is admissible for Lagrangian mechanics if it parameterizes all allowed configurations smoothly and locally. Level A counting; integrability of nonholonomic constraints is the subtle part deferred to Part 6 supplement.

**Holonomic vs nonholonomic preview.** A holonomic constraint can be integrated to a relation among coordinates alone, $f(q,t)=0$. A nonholonomic constraint generally cannot; the rolling-without-slipping conditions are the standard example because they couple velocities of translation and rotation. This distinction matters computationally: holonomic constraints may be eliminated by choosing fewer coordinates or enforced by Lagrange multipliers, while general nonholonomic constraints require multiplier or acceleration-level methods. Level A definitions; detailed treatment in §6.S5.

**Generalized coordinates preview.** Any independent coordinates $q_1,\ldots,q_n$ respecting the constraints may replace Cartesian coordinates: angles, arc lengths, relative distances, Euler angles, or problem-adapted variables. Velocities $\dot q_i$ then play the role of generalized velocities. This coordinate freedom is the practical reason Lagrangian mechanics scales to complex systems. Level A.

## 3.S5 D'Alembert's principle, virtual work, and the principle of virtual work

**Virtual displacement** $\delta\mathbf r_i$ is an infinitesimal displacement imagined at fixed time, consistent with the constraints but otherwise arbitrary; it is not necessarily the actual displacement $d\mathbf r_i=\mathbf v_i\,dt$. Virtual displacements need not satisfy $\delta t=0$ dynamics — only kinematic admissibility.

**Virtual work** of a force is $\delta W=\mathbf F\cdot\delta\mathbf r$. For ideal constraints, the constraint forces do no virtual work: $\sum_i\mathbf F_i^{(c)}\cdot\delta\mathbf r_i=0$ for every admissible virtual displacement. This is the precise meaning of "ideal" — tension in an inextensible string, normal force on a smooth surface, rolling friction at the contact point in pure rolling.

**D'Alembert's principle** states

$$\sum_i(\mathbf F_i^{(a)}-m_i\mathbf a_i)\cdot\delta\mathbf r_i=0,$$

where $\mathbf F_i^{(a)}$ denotes applied forces and the sum runs over all particles. It recasts Newton's second law as an equilibrium condition among applied forces and the "inertial forces" $-m_i\mathbf a_i$. D'Alembert did not eliminate dynamics; he converted it into a static-looking principle from which Lagrange's equations descend. Level A for holonomic systems; the modern form is d'Alembert–Lagrange.

**Principle of virtual work for statics** is the $\mathbf a_i=0$ specialization: a system is in equilibrium if and only if

$$\sum_i\mathbf F_i\cdot\delta\mathbf r_i=0$$

for all virtual displacements compatible with the constraints. This is more powerful than balancing force components because it automatically eliminates unknown ideal constraint forces — their virtual work vanishes. The lever rule, Archimedes' principle, and virtual-work machine analysis are direct applications. Level A.

**Lagrange multipliers preview.** For holonomic constraints $f_a(q,t)=0$, adjoin them to the Lagrangian:

$$\mathcal L'=\mathcal L+\sum_a\lambda_a f_a(q,t),$$

and apply the unconstrained Euler–Lagrange equations to $\mathcal L'$. The multipliers $\lambda_a(t)$ are determined by imposing the constraints after solving the equations; they encode the generalized constraint forces. The sign convention depends on whether $\lambda f$ or $-\lambda f$ is added. Level A mechanics; a systematic treatment belongs to D02.

## 3.S6 Conservative and dissipative decomposition; Rayleigh dissipation

Any force may be split as

$$\mathbf F=\mathbf F_c+\mathbf F_d+\mathbf F_{\mathrm{other}},$$

where $\mathbf F_c=-\nabla V$ is derivable from a scalar potential, $\mathbf F_d$ is dissipative, and $\mathbf F_{\mathrm{other}}$ contains velocity-dependent or constraint forces not fitting either category. The decomposition is not unique until the potential and dissipation model are specified. Friction and viscous drag are dissipative because they remove mechanical energy; magnetic forces on moving charges are a subtle third case — they do no work on the charge but are not derivable from a velocity-independent scalar potential in the ordinary mechanical sense (PHYS-D11).

**Rayleigh's dissipation function** provides a systematic model for linear velocity-dependent damping. For generalized velocities $\dot q_i$, define a positive quadratic form

$$\mathcal R=\frac12\sum_{i,j}b_{ij}\dot q_i\dot q_j,\qquad b_{ij}=b_{ji},$$

with $\mathcal R\ge0$. The generalized dissipative forces are

$$Q_i^{(d)}=-\frac{\partial\mathcal R}{\partial\dot q_i}=-\sum_j b_{ij}\dot q_j.$$

The equations become

$$\frac{d}{dt}\left(\frac{\partial\mathcal L}{\partial\dot q_i}\right)-\frac{\partial\mathcal L}{\partial q_i}=Q_i^{(d)}+Q_i^{(\mathrm{other})}.$$

The power dissipated is $\dot E_{\mathrm{mech}}=-2\mathcal R$ for the quadratic model, since $\sum_iQ_i^{(d)}\dot q_i=-2\mathcal R$. For a single viscous coordinate, $\mathcal R=\frac12 b\dot q^2$ gives $Q^{(d)}=-b\dot q$ and power loss $-b\dot q^2$. Level A for the formalism; the quadratic law itself is Level C for many real systems.

**Generalized forces** are the virtual-work coefficients

$$Q_i=\sum_a\mathbf F_a\cdot\frac{\partial\mathbf r_a}{\partial q_i},$$

so that $\delta W=\sum_iQ_i\,\delta q_i$. They convert ordinary forces into the generalized-coordinate language and include torques, tension along a coordinate, friction generalized to angular coordinates, and thrust in rocket problems. Level A definition.

**Covariance and contravariance — first distinction.** Under a coordinate transformation $q'^i=f^i(q)$, generalized velocities transform as tangent-vector components, $\dot q'^i=(\partial f^i/\partial q^j)\dot q^j$; these are conventionally called contravariant components. Gradients $\partial V/\partial q_i$ transform with the inverse Jacobian and are covariant components. In ordinary mechanics no metric is needed to state the equations, but the distinction prepares the reader for tensors, phase-space geometry, and field theory. The phrase "generally covariant" in later domains means exactly that equations keep their form under admissible coordinate changes. Level A as transformation rule; geometric interpretation is previewed in §4.S7. A closely related preview: infinitesimal transformations that leave the action unchanged generate conserved quantities — the classical ancestor of Killing-vector arguments in general relativity (PHYS-D17), but here only the mechanical statement is needed.

## 3.S7 Supplementary terminology register — extended distinctions

The following entries complement, rather than repeat, the ~180-term glossary in Part 13. Each is glossary-grade: a precise working definition, not a popular paraphrase.

1. **Apsis line** — line through periapsis and apoapsis; the major axis of a Kepler ellipse.
2. **Areolar velocity** — areal velocity $dA/dt=L/(2m)$ for central-force motion; Kepler's second law is its constancy.
3. **Appell function** — "energy of acceleration" $S=\frac12\sum_a m_a|\mathbf a_a|^2$ used in Appell's variational principle (§6.S1).
4. **Asymptote** — limiting straight line approached by a hyperbolic orbit as $r\to\infty$.
5. **Axial vector** — vector defined through a cross product; changes sign under improper rotations.
6. **Binet equation** — orbit equation for central forces written in $u=1/r$, $d^2u/d\theta^2+u=-mf(1/u)/(L^2u^2)$.
7. **Body cone** — cone traced by $\boldsymbol{\omega}$ in space for torque-free symmetric-top motion.
8. **Catenary** — curve of a uniform hanging chain; not a mechanics trajectory under gravity alone but a static equilibrium shape.
9. **Centrifugal barrier** — $L^2/(2mr^2)$ term in $V_{\mathrm{eff}}$ preventing radial collapse for nonzero angular momentum.
10. **Coriolis parameter** — $f=2\Omega\sin\lambda$, the latitude-dependent factor in the Coriolis term $-2\boldsymbol{\Omega}\times\mathbf v_{\mathrm{rel}}$ for horizontal motion.
11. **Curvature radius** — $\rho=1/\kappa$, the radius of the osculating circle.
12. **Cyclic coordinate** — coordinate absent from $\mathcal L$; its conjugate momentum is conserved.
13. **D'Alembert force** — inertial force $-m_i\mathbf a_i$ in d'Alembert's principle; not a physical interaction force.
14. **Dynamical constraint** — constraint whose enforcement changes with motion, e.g., rolling without slipping.
15. **Effective mass** — coefficient multiplying $\frac12v^2$ after eliminating a constraint, e.g., $M+I/R^2$ for rolling.
16. **Euler force** — fictitious force $-m\dot{\boldsymbol{\Omega}}\times\mathbf r$ in a rotating frame with time-dependent $\boldsymbol{\Omega}$.
17. **Fictitious torque** — torque appearing only in non-inertial descriptions; Euler equations in body frame are not fictitious but frame-adapted.
18. **First integral** — function constant on solutions; in mechanics usually equivalent to a conservation law.
19. **Gauge function** — scalar $\chi$ generating equivalent potentials; $V$ shifts by constants, vector potential by gradients (§5.S5).
20. **Geodesic curvature** — curvature within a surface; relevant when constraining motion to curved manifolds.
21. **Hodograph** — locus of velocity-vector tips; acceleration is tangent to it.
22. **Holonomic constraint** — integrable constraint $f(q,t)=0$.
23. **Impulse-momentum theorem** — $\int\mathbf F\,dt=\Delta\mathbf p$ for a defined mass system.
24. **Instantaneous axis** — line through the instant center perpendicular to the plane of motion.
25. **Kinematic pair** — idealized contact relation between bodies, e.g., revolute, prismatic, spherical joint.
26. **Lagrange bracket** — function $[u,v]=\sum_i(\partial q_i/\partial u\,\partial p_i/\partial v-\partial q_i/\partial v\,\partial p_i/\partial u)$ used in canonical perturbation theory.
27. **Lagrangian density** — field-theory extension $\mathcal L(\phi,\partial_\mu\phi,x)$; preview only, developed in PHYS-D21.
28. **Least action** — principle $\delta\int\mathcal L\,dt=0$; "least" is historical because stationary need not be minimum.
29. **Linear momentum flux** — rate at which momentum crosses a control surface in variable-mass systems.
30. **Mechanical similarity** — scaling symmetry of equations under $\mathbf r\to\lambda\mathbf r$, $t\to\lambda^{1-n/2}t$ for homogeneous potentials of degree $n$.
31. **Metric tensor** — object that converts coordinate displacements into distance; absent in flat Cartesian mechanics but essential in curvilinear and relativistic settings.
32. **Normal mode** — eigenvector pattern of coupled linear oscillators; all coordinates share one frequency.
33. **Null vector** — vector of zero norm under an indefinite metric; appears in relativity, not ordinary Euclidean mechanics.
34. **Nutation** — oscillatory motion of a symmetry axis superimposed on precession.
35. **Osculating conic** — instantaneous Keplerian ellipse fitting an orbit under perturbations.
36. **Pfaffian constraint** — linear velocity constraint $\sum_i a_i(q)\dot q_i=0$; integrability decides holonomic status.
37. **Phase point** — point $(q,p)$ in phase space representing the complete mechanical state.
38. **Polhode** — curve traced by $\boldsymbol{\omega}$ in body frame during torque-free rotation.
39. **Proper time** — relativistic time along a worldline; excluded from classical mechanics proper but named here to prevent confusion with coordinate time.
40. **Rayleigh quotient** — variational ratio $\int y^*\hat H y/\int|y|^2$; its classical analog underlies normal-mode eigenvalues.
41. **Revolute joint** — idealized hinge permitting rotation about one axis only.
42. **Rigidity constraint** — fixed mutual distances among particles of a rigid body; reduces DOF from $3N$ to $6$.
43. **Scleronomic** — time-independent constraint.
44. **Symplectic form** — canonical two-form $\sum_i dq_i\wedge dp_i$ underlying Hamiltonian phase-space structure.
45. **Virtual displacement** — infinitesimal kinematically admissible displacement at frozen time.
46. **Virial** — $\sum_i\mathbf r_i\cdot\mathbf F_i$; its time average relates kinetic and potential energies (§5.S2).
47. **World line** — trajectory in spacetime; classical mechanics uses only the spatial projection.

## 3.S8 Supplementary misconceptions — five additional corrections

1. **"Weight is an intrinsic property."** Weight is a force measured by a scale and depends on local gravity, altitude, latitude, and frame rotation; mass is the intrinsic inertial/gravitational charge.
2. **"The instantaneous center is a fixed pivot."** It has zero velocity at one instant but generally nonzero acceleration; it is a kinematic construct, not a material point.
3. **"A nonholonomic constraint reduces configuration DOF."** A velocity-level constraint restricts admissible motions but does not generally reduce the number of independent configuration coordinates.
4. **"D'Alembert's principle removes time."** It reformulates dynamics statically only at each instant; the inertial forces still contain accelerations and hence time dependence.
5. **"Rayleigh dissipation is fundamental."** It is a convenient quadratic model for many damped systems, not a law of nature; dry friction, hysteresis, and turbulent drag require other models.

**Part 3 supplement complete.**

---

# PART 4 SUPPLEMENT — EXTENDED MATHEMATICAL METHODS

## 4.S1 Linear ODEs with variable coefficients and the Airy preview

The constant-coefficient oscillator is the exactly solvable paradigm, but mechanics constantly encounters equations such as

$$y''+P(t)y'+Q(t)y=0$$

with variable coefficients. There is no general closed-form solution; methods proceed by (i) exact special-function forms, (ii) series solutions, (iii) asymptotic analysis, and (iv) numerical integration (PHYS-D42). Level A classification; Level B for individual solvable families.

The **Airy equation**

$$y''-xy=0$$

is the simplest variable-coefficient equation with global significance: it arises in WKB turning-point problems, quantum tunneling near a linear potential, optics near a caustic, and beam bending. Its two independent solutions are the Airy functions $\mathrm{Ai}(x)$ and $\mathrm{Bi}(x)$. For $x\to+\infty$ one solution decays exponentially and the other grows exponentially; for $x\to-\infty$ both oscillate with slowly varying amplitude and phase. The turning point $x=0$, where the effective coefficient changes sign, is where the WKB approximation fails and Airy functions provide the uniform connection formulas. Full special-function theory belongs to PHYS-D03; classical mechanics needs only the lesson that a second-order linear ODE has a two-dimensional solution space and that coefficient zeros can change the character of solutions.

A second instructive family is the **Euler equation** $t^2y''+aty'+by=0$, solved by $y=t^r$ with indicial roots $r(r-1)+ar+b=0$; repeated roots add $\ln t$ terms. Euler equations model scale-invariant or power-law systems and appear when transforming radial equations to logarithmic variables.

## 4.S2 Frobenius method — series solutions at regular singular points

When a linear ODE has a point where the leading coefficient vanishes but the equation is not necessarily singular, seek

$$y(x)=x^r\sum_{n=0}^{\infty}a_nx^n,\qquad a_0\neq0.$$

Substitution into a second-order ODE produces a recurrence for $a_n$ and an **indicial equation** for $r$. Cases:

- Roots differ by a noninteger: two independent Frobenius series.
- Repeated root $r$: second solution contains $\ln x$ times the first.
- Roots differ by an integer: logarithmic terms may also be required.

The method converts differential equations into algebraic recurrences and is the standard route to special functions (Bessel, Legendre, hypergeometric). In mechanics it underlies normal-mode problems on singular domains, e.g., radial equations in spherical coordinates (PHYS-D03). Level A method; convergence and boundary conditions must be checked case by case.

## 4.S3 Systems of ODEs and matrix exponentials

A linear system

$$\dot{\mathbf x}=A(t)\mathbf x+\mathbf f(t)$$

has state vector $\mathbf x\in\mathbb R^n$. For constant $A$, the homogeneous solution is

$$\mathbf x(t)=e^{At}\mathbf x(0),$$

where the matrix exponential is defined by its power series $e^{At}=\sum_{n=0}^\infty A^nt^n/n!$. If $A$ is diagonalizable, $A=PDP^{-1}$ and $e^{At}=Pe^{Dt}P^{-1}$, reducing the system to independent exponentials. Complex eigenvalues produce oscillations; negative real parts produce damping; positive real parts produce instability. Level A.

For coupled oscillators,

$$M\ddot{\mathbf q}+K\mathbf q=0,$$

with symmetric positive-definite mass matrix $M$ and stiffness matrix $K$, seek $\mathbf q=\mathbf a e^{i\omega t}$. This gives the generalized eigenvalue problem

$$K\mathbf a=\omega^2M\mathbf a.$$

Equivalently, mass-normalize $\mathbf y=M^{1/2}\mathbf q$ to obtain an ordinary symmetric eigenproblem. The eigenvalues $\omega_n^2$ are squared normal-mode frequencies and eigenvectors $\mathbf a_n$ are mass-orthogonal mode shapes. General motion is a superposition $\mathbf q(t)=\sum_n c_n\mathbf a_n\cos(\omega_nt+\phi_n)$ for distinct frequencies. Level A for linear conservative coupling; damping and nonlinearity require perturbation or numerical methods (PHYS-D42, PHYS-D49).

*Worked numerical example.* Take two unit masses connected to fixed walls and to each other by identical springs: each wall spring has $k=2$ N/m and the coupling spring has $k_c=1$ N/m. With coordinates $q_1,q_2$ measured from equilibrium,

$$M=I,\qquad K=\begin{pmatrix}3&-1\\-1&3\end{pmatrix}\ \mathrm{N/m}.$$

The eigenvectors $(1,1)/\sqrt2$ and $(1,-1)/\sqrt2$ have eigenvalues $2$ and $4$ N/m, giving $\omega_1=\sqrt2=1.414$ rad/s and $\omega_2=2.000$ rad/s. The symmetric mode has the masses moving together against the wall springs while the coupling spring is unstretched; the antisymmetric mode stretches the coupling spring and raises the frequency.

## 4.S4 Green's function for the one-dimensional oscillator

The **Green's function** converts an inhomogeneous differential equation into an integral representation. For the operator

$$\mathcal L=\frac{d^2}{dt^2}+\omega_0^2,$$

the causal Green function satisfying $\mathcal L G(t,t')=\delta(t-t')$ with $G=0$ for $t<t'$ is

$$G(t,t')=\frac{\sin[\omega_0(t-t')]}{\omega_0}\,\Theta(t-t').$$

Then a forced oscillator $\ddot x+\omega_0^2x=f(t)$ with zero initial conditions and forcing that vanishes before some initial time has

$$x(t)=\int_{-\infty}^{t}G(t,t')f(t')\,dt' =\frac1{\omega_0}\int_{-\infty}^{t}\sin[\omega_0(t-t')]f(t')\,dt',$$

the Duhamel superposition of impulse responses. Boundary-value problems require a different Green function adapted to the boundary conditions; the general theory is self-adjoint Sturm–Liouville theory (§4.S5) and is developed fully in PHYS-D03. Level A for the causal oscillator; Level B preview otherwise.

## 4.S5 Sturm–Liouville problem statement

A **Sturm–Liouville problem** has the form

$$-\frac{d}{dx}\left(p(x)\frac{dy}{dx}\right)+q(x)y=\lambda w(x)y,\qquad a<x<b,$$

with $p(x)>0$, $w(x)>0$, and self-adjoint boundary conditions such as $y(a)=y(b)=0$ or $y'(a)=y'(b)=0$. Under these conditions:

- Eigenvalues $\lambda_n$ are real and may be ordered $\lambda_1<\lambda_2<\cdots$.
- Eigenfunctions $y_n(x)$ are orthogonal with weight $w$: $\int_a^b w\,y_ny_m\,dx=0$ for $n\neq m$.
- The eigenfunctions form a complete set on the Hilbert space $L^2([a,b],w\,dx)$.

This is the mathematical backbone of normal modes: a vibrating string, membrane, rod, or quantum well is a Sturm–Liouville eigenproblem, and its eigenfunctions are the allowed modes. Level A theorem under stated hypotheses; singular endpoints and distribution-valued weights require extensions in PHYS-D03.

## 4.S6 Second variation and sufficiency conditions in calculus of variations

The Euler–Lagrange equation is a **necessary** condition for an extremum of

$$S[q]=\int_{t_1}^{t_2}\mathcal L(q,\dot q,t)\,dt.$$

Write a varied path $q+\epsilon\eta$ with fixed endpoints. The quadratic part of the expansion is

$$\delta^2S=\frac12\int_{t_1}^{t_2}\left[\mathcal L_{qq}\eta^2+2\mathcal L_{q\dot q}\eta\dot\eta+\mathcal L_{\dot q\dot q}\dot\eta^2\right]dt.$$

Two classical conditions organize sufficiency:

- **Legendre condition**: for a minimum, $\mathcal L_{\dot q\dot q}\ge0$ along the extremal; strict positivity gives the strengthened Legendre condition. For mechanical $\mathcal L=T-V$ with positive kinetic metric, this condition is automatic when $T$ is positive-definite quadratic in velocities.
- **Jacobi condition**: no point conjugate to the initial point may lie in the interior of the interval for a minimizing extremal. A conjugate point signals that a neighboring path with the same endpoints has equal action to second order.

The **Weierstrass condition** and field theory of extremals give sufficiency theorems for sufficiently short intervals or positive-definite second variation. In mechanics the practical message is simple: action is often stationary but not always a minimum — e.g., harmonic-oscillator intervals longer than half a period can have conjugate points, while a free-particle extremal does not. Level A theory; full proofs belong to PHYS-D03.

## 4.S7 Noether's theorem in mechanics language

**Noether's theorem (mechanical form).** If an infinitesimal transformation of coordinates and time leaves the action invariant up to a boundary term, there is a conserved quantity. For a transformation $\delta q_i=\epsilon\,\xi_i(q,t)$ and $\delta t=\epsilon\,\tau(q,t)$ under which

$$\delta\mathcal L=\epsilon\frac{dG}{dt},$$

the conserved Noether charge is schematically

$$Q=\sum_i p_i\xi_i-H\tau-G,$$

with $p_i=\partial\mathcal L/\partial\dot q_i$ and $H=\sum_ip_i\dot q_i-\mathcal L$. The formula is convention-dependent; the invariant content is the symmetry–conservation correspondence.

Mechanics examples:

- Time translation $t\to t+\epsilon$ with $\mathcal L$ time-independent gives $Q=H$: conservation of energy.
- Spatial translation $q_i\to q_i+\epsilon$ for a coordinate absent from $\mathcal L$ gives $Q=p_i$: linear momentum.
- Rotation $\delta\mathbf r=\epsilon\,\hat{\mathbf n}\times\mathbf r$ gives $Q=\hat{\mathbf n}\cdot\mathbf L$: angular momentum.
- Scaling symmetry in special potentials gives additional first integrals (e.g., the virial-related constant for homogeneous potentials).

Proof sketch: substitute the varied path into $\delta S$, integrate by parts, use the Euler–Lagrange equations, and require the boundary term to vanish; the remaining total time derivative defines the conserved charge. Level A theorem (Emmy Noether, 1918); converse questions — whether every conservation law implies a symmetry — have qualified answers in singular systems.

## 4.S8 Geometric mechanics preview: configuration space, tangent bundle, and forms

Let the **configuration manifold** $Q$ be the space of all allowed configurations, with local coordinates $q^i$ ($i=1,\ldots,n$). For holonomic systems $Q$ is an ordinary manifold — a point, line, plane, sphere, torus, or product thereof. Velocities are not independent coordinates on $Q$; they are tangent vectors. The set of all pairs $(q^i,\dot q^i)$ is the **tangent bundle** $TQ$, locally $\mathbb R^{2n}$. A Lagrangian is intrinsically a function

$$\mathcal L:TQ\times\mathbb R\to\mathbb R,\qquad \mathcal L=\mathcal L(q^i,\dot q^i,t),$$

quadratic and positive-definite in the velocity arguments for ordinary mechanical systems. The Euler–Lagrange equations are the coordinate expression of an intrinsic equation on $TQ$; choosing different coordinates changes components but not the geometric content. The Hamiltonian formulation lives on the **cotangent bundle** $T^*Q$ with coordinates $(q^i,p_i)$, where $p_i=\partial\mathcal L/\partial\dot q^i$ are covector components.

Differential forms enter as the coordinate-free language for integration and symplectic structure. On phase space the canonical two-form is locally $\omega=\sum_i dq^i\wedge dp_i$; Hamiltonian flow preserves it, which is the geometric content of Liouville's theorem. On configuration space, the exterior derivative $d$ and the operations $\wedge$, interior product, and Lie derivative provide the calculus of constraints, symmetries, and conserved currents. This installment gives only the dictionary: $d^2=0$, $d(fg)=f\,dg+g\,df$, and exact forms are closed. Full differential geometry is deferred to PHYS-D02 and PHYS-D17; the important classical point is that Lagrangian and Hamiltonian mechanics are already geometry, not merely clever algebra.

**Part 4 supplement complete.**

---

# PART 5 SUPPLEMENT — EXTENDED EQUATION ARCHIVE

## 5.S1 Lagrange equations in generalized coordinates

For generalized coordinates $q_i$ ($i=1,\ldots,n$) and nonconservative generalized forces $Q_i$, the equations of motion are

$$\boxed{\frac{d}{dt}\left(\frac{\partial\mathcal L}{\partial\dot q_i}\right)-\frac{\partial\mathcal L}{\partial q_i}=Q_i,\qquad \mathcal L=T-V.}$$

If holonomic constraints are retained explicitly, add $\sum_a\lambda_a f_a$ to $\mathcal L$ and determine $\lambda_a$ from the constraints. If velocity-dependent forces are present, either compute their $Q_i$ directly or include a suitable potential; magnetic-type forces require the vector-potential formulation of PHYS-D11. Level A for holonomic natural systems.

The power of the form is coordinate invariance: the same equation describes a particle in spherical coordinates, a rigid body in Euler angles, or a robot arm in joint coordinates. The price is that $T$ and $V$ must be expressed in the chosen coordinates, which can generate metric factors and Coriolis-like coupling terms automatically.

## 5.S1A Hamilton's equations — canonical form

For a regular Lagrangian system, define the conjugate momenta and Hamiltonian by the Legendre transform

$$p_i=\frac{\partial\mathcal L}{\partial\dot q_i},\qquad H(q,p,t)=\sum_i p_i\dot q_i-\mathcal L.$$

When the map $\dot q_i\mapsto p_i$ is invertible, Hamilton's equations are

$$\dot q_i=\frac{\partial H}{\partial p_i},\qquad \dot p_i=-\frac{\partial H}{\partial q_i}.$$

If $H$ has explicit time dependence, the energy changes according to $dH/dt=\partial H/\partial t$; for time-independent $H$, $H$ is conserved. For a particle in a potential, $H=p^2/(2m)+V(\mathbf r)$ and Hamilton's equations reproduce $\dot{\mathbf r}=\mathbf p/m$, $\dot{\mathbf p}=-\nabla V$. The formulation is especially valuable because it treats positions and momenta symmetrically, exposes phase-space structure, and prepares the canonical transformations and Poisson-bracket formalism of PHYS-D02. Singular Lagrangians require Dirac's constraint classification before this transform is safe (§6.S5). Level A for regular systems.

## 5.S2 Virial theorem — statement and derivation

For a bounded mechanical system, work in its center-of-mass frame and define the **virial**

$$G=\sum_i m_i\,\mathbf r_i\cdot\mathbf v_i.$$

Differentiate:

$$\frac{dG}{dt}=\sum_i m_i v_i^2+\sum_i m_i\mathbf r_i\cdot\mathbf a_i=2T+\sum_i\mathbf r_i\cdot\mathbf F_i,$$

using $\mathbf F_i=m_i\mathbf a_i$ and $2T=\sum_i m_iv_i^2$. If the motion is bounded and recurrent enough that the time average of $dG/dt$ vanishes,

$$2\langle T\rangle=-\left\langle\sum_i\mathbf r_i\cdot\mathbf F_i\right\rangle.$$

For conservative forces $\mathbf F_i=-\nabla_iV$, so $\mathbf r_i\cdot\mathbf F_i=-\mathbf r_i\cdot\nabla_iV$, giving

$$2\langle T\rangle=\left\langle\sum_i\mathbf r_i\cdot\nabla_iV\right\rangle.$$

If $V$ is homogeneous of degree $n$, Euler's theorem gives $\sum_i\mathbf r_i\cdot\nabla_iV=nV$, hence

$$2\langle T\rangle=n\langle V\rangle.$$

Combined with $E=T+V$:

- $n=-1$ (Newtonian gravity, Coulomb): $\langle T\rangle=-E$, $\langle V\rangle=2E$.
- $n=2$ (harmonic oscillator): $\langle T\rangle=\langle V\rangle=E/2$.
- $n=0$ (logarithmic potential): $\langle T\rangle=0$ in the averaged sense — a warning that the theorem's hypotheses matter.

The boundedness/recurrence condition is essential; unbound scattering orbits require a different averaging prescription. Level A theorem under stated conditions.

## 5.S3 Bertrand's theorem — statement

**Bertrand's theorem.** Among central potentials $V(r)$, the only ones for which *every* bounded orbit is closed are

$$V(r)=-\frac{k}{r}\qquad\text{and}\qquad V(r)=\frac12kr^2,$$

the Kepler inverse-square potential and the isotropic harmonic oscillator. Equivalently, among central force laws only the inverse-square law and Hooke's law produce closed orbits for arbitrary initial conditions. Level A theorem; the proof uses the precession of nearly circular orbits and the rationality condition for angle closure. The theorem explains why the two-body Kepler problem and the isotropic oscillator are exceptionally integrable while generic central potentials produce precessing, nonclosing rosettes. Full proof is deferred to D02/D03; the statement and physical interpretation are Level A.

## 5.S4 Laplace–Runge–Lenz vector for the Kepler problem

For a particle of mass $m$ in a fixed Kepler field $\mathbf F=-(k/r^2)\hat{\mathbf r}$ with $k=GMm$ in the one-fixed-center convention, define

$$\mathbf A=\mathbf p\times\mathbf L-mk\,\hat{\mathbf r},$$

where $\mathbf p=m\mathbf v$, $\mathbf L=\mathbf r\times\mathbf p$, and $\hat{\mathbf r}=\mathbf r/r$. For the relative coordinate of a two-body system, the same formula applies with $m$ replaced by the reduced mass $\mu$ and $k$ by $Gm_1m_2$. Equivalently, in units where $mk$ is factored out, $\mathbf A/(mk)$ has magnitude equal to eccentricity $e$ and points toward periapsis.

*Derivation outline.* Since the force is central, $d\mathbf L/dt=0$. Differentiate:

$$\frac{d}{dt}(\mathbf p\times\mathbf L)=\dot{\mathbf p}\times\mathbf L=\mathbf F\times\mathbf L.$$

For $\mathbf F=-k\mathbf r/r^3$, using $\mathbf L=\mathbf r\times\mathbf p$ and the triple-product identity,

$$\mathbf F\times\mathbf L=\frac{k\mathbf p}{r}-\frac{k(\mathbf r\cdot\mathbf p)\mathbf r}{r^3}.$$

On the other hand,

$$\frac{d}{dt}(mk\hat{\mathbf r})=mk\left(\frac{\mathbf p}{mr}-\frac{(\mathbf r\cdot\mathbf p)\mathbf r}{mr^3}\right)=\frac{k\mathbf p}{r}-\frac{k(\mathbf r\cdot\mathbf p)\mathbf r}{r^3}.$$

The two expressions are identical, so $d\mathbf A/dt=0$. The magnitude follows from $|\mathbf A|=mk\,e$ and its direction fixes the apsidal line; thus $\mathbf A$ encodes both the size and orientation of the orbit ellipse. For circular orbits $e=0$ and $\mathbf A=0$, so the vector has no preferred direction — consistent with rotational symmetry of the circle. Level A conservation law; its deeper group-theoretic meaning (hidden SO(4) symmetry) is previewed in D02.

## 5.S5 Gauge freedom in potentials

A scalar potential is defined only up to an additive constant:

$$V'(\mathbf r)=V(\mathbf r)+C\quad\Longrightarrow\quad \mathbf F=-\nabla V'=-\nabla V.$$

Only energy *differences* are physical in mechanics. Choosing $V=0$ at infinity for gravity or at a reference height for $mgh$ is a convention, not a measurable statement. In velocity-dependent or field formulations, the gauge freedom enlarges: for a charged particle the vector potential may be shifted by the gradient of a scalar function,

$$\mathbf A\to\mathbf A+\nabla\chi,$$

leaving $\mathbf B=\nabla\times\mathbf A$ unchanged; with the accompanying scalar-potential transformation, the physical fields are unchanged (PHYS-D11); in relativistic and quantum settings this becomes the gauge principle underlying the Standard Model (PHYS-D16, PHYS-D20, PHYS-D21). Level A for mechanics; the field-theoretic extension is preview only.

## 5.S6 Rolling constraint and its acceleration consequence

Let a rigid body have center-of-mass position $\mathbf R$, angular velocity $\boldsymbol{\omega}$, and contact-point vector $\boldsymbol{\rho}$ from the center to the contact point. Pure rolling without slipping on a fixed surface requires

$$\mathbf v_{\mathrm{contact}}=\mathbf V+\boldsymbol{\omega}\times\boldsymbol{\rho}=0,$$

where $\mathbf V=\dot{\mathbf R}$. On a fixed plane $\boldsymbol{\rho}$ has constant length but changes direction as the body moves; differentiating gives an acceleration-level constraint involving $\dot{\boldsymbol{\omega}}$ and centripetal terms. For a sphere of radius $R$ rolling on a horizontal plane, choosing $\boldsymbol{\rho}=-R\hat{\mathbf z}$ gives $\mathbf V=R(\boldsymbol{\omega}\times\hat{\mathbf z})$ — equivalently horizontal speed equals $R$ times the spin component about the horizontal axis perpendicular to motion.

Because the contact point of the *body* is instantaneously at rest, static friction does no work in ideal rolling: $\mathbf f\cdot\mathbf v_{\mathrm{contact}}=0$. The friction force is nevertheless essential — it is the constraint force enforcing $\mathbf v_{\mathrm{contact}}=0$. If the required friction exceeds $\mu_sN$, slip begins and the constraint is lost. Level A idealization; deformation and micro-slip are Level C/B refinements (PHYS-D09, tribology domains).

## 5.S7 Nonholonomic constraints — examples and consequences

A Pfaffian constraint

$$\sum_{i=1}^n a_i(q,t)\dot q_i+b(q,t)=0$$

is nonholonomic if it cannot be integrated to a relation among the $q_i$ alone. Standard examples:

- **Disk or sphere rolling without slipping on a plane**: two or three velocity constraints couple translation and rotation; the system cannot generally be described by fewer configuration coordinates.
- **Vertical knife edge or sleigh**: the blade can slide along itself but not sideways; the no-sideways-velocity condition is nonholonomic.
- **Coin rolling on edge**: orientation and position remain coupled by rolling constraints.
- **Skate blade / ice skate**: approximately the same idealization as the knife edge.

Consequences: Lagrange multipliers still enforce constraints, but one cannot always eliminate velocities globally or use only configuration coordinates; the accessible velocity set at each point is a linear subspace, or an affine subspace when the constraint has a nonzero $b(q,t)$ term. Nonholonomic systems can exhibit counterintuitive motion — e.g., the Chaplygin sleigh can change momentum without external force in idealized models — a subtlety treated carefully in D02/D49. Level A classification; Chaplygin-sleigh details are Level B model-dependent.

## 5.S8 Variable-mass systems — general impulse–momentum form

For a body of instantaneous mass $M(t)$ and velocity $\mathbf V(t)$ exchanging mass with its environment, the correct statement is a **control-volume momentum balance**, not simply $\mathbf F=m\mathbf a$ with variable $m$. Let $dM/dt$ be the rate of mass added to the body (negative for mass loss), and let $\mathbf u$ be the inertial-frame velocity of the exchanged mass element — the incoming mass before it joins, or the exhaust after it leaves. Conservation of momentum over $dt$ gives

$$M\,d\mathbf V=(\mathbf F_{\mathrm{ext}}\,dt)+(\mathbf u-\mathbf V)\,dM,$$

so

$$M\frac{d\mathbf V}{dt}=\mathbf F_{\mathrm{ext}}+(\mathbf u-\mathbf V)\frac{dM}{dt}.$$

For a rocket ejecting mass at speed $u_{\mathrm{rel}}$ relative to the rocket, with $dM/dt<0$, this becomes the standard form

$$M\frac{d\mathbf V}{dt}=\mathbf F_{\mathrm{ext}}-u_{\mathrm{rel}}\frac{dM}{dt},$$

where the thrust term $-u_{\mathrm{rel}}\,dM/dt$ is positive because $dM/dt<0$. Integrating along the flight direction with constant $u_{\mathrm{rel}}$ and no external force gives the Tsiolkovsky equation $\Delta V=u_{\mathrm{rel}}\ln(M_0/M_f)$. *Worked numerical example:* for $M_0=1000$ kg, $M_f=400$ kg, and $u_{\mathrm{rel}}=3000$ m/s, the ideal delta-v is $\Delta V=3000\ln(1000/400)=3000\ln(2.5)=2.75\times10^3$ m/s. This ignores gravity, drag, and finite burn time; it isolates the momentum bookkeeping. For accretion of ambient mass initially at rest, $\mathbf u=0$ and the added mass must be accelerated from rest, producing a drag-like term $-(dM/dt)\mathbf V$. Level A momentum balance; thrust magnitude depends on the chosen exhaust frame and must be stated explicitly.

**Part 5 supplement complete.**

---

# PART 6 SUPPLEMENT — EXTENDED FRAMEWORKS AND VARIATIONAL PRINCIPLES

## 6.S1 Appell's equations and the energy of acceleration

Appell's formulation is the acceleration-level counterpart of Lagrange's equations. For a system of particles, define the **Appell function** (also called the Gibbs–Appell function or energy of acceleration)

$$S=\frac12\sum_a m_a|\mathbf a_a|^2,$$

where each acceleration $\mathbf a_a$ is expressed in terms of independent generalized accelerations $\alpha_i=\ddot q_i$ that are compatible with the constraints at the frozen state $(q,\dot q,t)$. Because $\partial\mathbf a_a/\partial\alpha_i=\partial\mathbf r_a/\partial q_i$, differentiation gives

$$\frac{\partial S}{\partial\alpha_i}=\sum_a m_a\mathbf a_a\cdot\frac{\partial\mathbf r_a}{\partial q_i}=Q_i,$$

where $Q_i=\sum_a\mathbf F_a\cdot\partial\mathbf r_a/\partial q_i$ is the generalized applied force. These are **Appell's equations**. Despite the name, $S$ is not ordinary mechanical energy; its dimensions are energy per unit time squared, and it is best viewed as a mass-weighted measure of acceleration. Level A formulation; singular or higher-order constraints require the extended Dirac–Bergmann treatment in D02.

**Why it matters.** Appell's principle is naturally an *acceleration* principle: at each instant it determines the generalized accelerations algebraically from the applied forces and the kinematically admissible acceleration space. It is especially convenient for systems with nonholonomic constraints or constraints written at acceleration level, because it never requires solving for constraint forces before writing equations. Level A principle; comparative advantage is problem-dependent.

**Comparison with Lagrange.** Lagrange's equations are second-order ODEs obtained from a scalar action and use positions/velocities as primary variables. Appell's equations are algebraic in the accelerations at each instant (with $q,\dot q$ frozen) and then must be integrated with kinematic equations $\dot q_i=\dot q_i$. Lagrange exposes conservation laws and symmetries through Noether's theorem; Appell exposes constraints more directly. Neither is more fundamental — both are equivalent for the systems where both apply. Level A equivalence; practical choice depends on constraint structure.

## 6.S2 Gibbs–Appell principle and Jourdain's principle

The **Gibbs–Appell principle** states that the actual accelerations make the Appell function stationary (equivalently, in the standard form, minimize the appropriate constrained acceleration functional). It is the acceleration analogue of Hamilton's least action: where Hamilton compares neighboring *paths*, Gibbs–Appell compares neighboring *accelerations* at fixed $(q,\dot q,t)$.

**Jourdain's principle** is the velocity-level companion obtained by differentiating d'Alembert's principle with respect to time. Schematically,

$$\sum_i(\mathbf F_i-m_i\mathbf a_i)\cdot\delta\mathbf v_i=0$$

for virtual velocity changes $\delta\mathbf v_i$ consistent with the constraints and with $\delta\mathbf r_i=0$ at the frozen instant. It is complementary rather than identical to d'Alembert: d'Alembert varies positions at fixed time; Jourdain varies velocities at fixed position. Level A principles; their systematic use is mostly historical and theoretical because Lagrange multipliers already solve the same problems, but they clarify the logical structure of analytical mechanics.

## 6.S3 Gauss's principle of least constraint — statement and example

Gauss (1829) proposed that the true acceleration minimizes the **constraint function**

$$Z=\frac12\sum_a m_a\left|\mathbf a_a-\frac{\mathbf F_a}{m_a}\right|^2,$$

where $\mathbf F_a/m_a$ is the acceleration the particle would have under applied forces alone if unconstrained, and the actual accelerations $\mathbf a_a$ are required to satisfy the instantaneous constraints. In words: the motion departs from free motion as little as possible, measured by mass-weighted squared acceleration deviation.

*Example.* A bead of mass $m$ slides without friction on a circular wire of radius $R$ in a vertical plane, with gravity $g$. Consider the instant the bead passes through the bottom with speed $v$. Kinematics fixes the centripetal acceleration at $v^2/R$ toward the center; the only dynamical freedom is the tangential acceleration. Gravity is vertical while the tangent is horizontal, so the force-only acceleration has zero tangential component. Least constraint therefore selects zero tangential acceleration: the bead's acceleration is purely centripetal, and the wire supplies whatever normal force is needed. The example is elementary, but it displays Gauss's logic — constraints remove or fix some acceleration components, and the remaining components stay as close as possible to the force-only motion. Level A principle; Level B worked illustration.

## 6.S4 Comparative table of variational and quasi-variational principles

| Principle | Quantity extremized/stationary | Primary variables | Best suited for | Main limitation |
|---|---|---|---|---|
| Hamilton least action | $S=\int\mathcal L\,dt$ | paths $q(t)$ | holonomic systems, symmetries, field theory | needs $\mathcal L$; second-order EL equations |
| Maupertuis/Jacobi | $\int p\,dq$ at fixed energy | orbit geometry | conservative systems, orbit determination | energy must be fixed; less direct for time dependence |
| d'Alembert–Lagrange | $\sum(\mathbf F-m\mathbf a)\cdot\delta\mathbf r=0$ | instantaneous virtual displacements | derivation of Lagrange equations; constraints | virtual displacements require care |
| Gauss least constraint | $Z=\frac12\sum m|\mathbf a-\mathbf F/m|^2$ | instantaneous accelerations | nonholonomic or acceleration-level constraints | accelerations must be eliminated with kinematics |
| Appell/Gibbs–Appell | $S=\frac12\sum m|\mathbf a|^2$ over admissible accelerations | generalized accelerations | nonholonomic systems, Appell equations | requires admissible acceleration parameterization |
| Jourdain | $\sum(\mathbf F-m\mathbf a)\cdot\delta\mathbf v=0$ | virtual velocity changes | conceptual complement to d'Alembert | rarely computationally superior |

All are equivalent for holonomic systems satisfying the usual regularity conditions; the differences are computational and conceptual, not physical. Level A equivalence; the "best suited" column is Level B guidance rather than theorem.

## 6.S5 Dirac's classification of constraints — summary

In singular Lagrangian systems, the Hessian $\partial^2\mathcal L/\partial\dot q_i\partial\dot q_j$ may be degenerate, so not all velocities can be solved for in terms of momenta. Dirac's algorithm classifies constraints as:

- **Primary constraints**: relations among coordinates and momenta implied directly by the definition $p_i=\partial\mathcal L/\partial\dot q_i$.
- **Secondary constraints**: new relations generated by demanding that primary constraints be preserved in time.
- **First-class constraints**: constraints whose Poisson brackets with all others vanish on the constraint surface; they generate gauge transformations.
- **Second-class constraints**: constraints with nonzero mutual Poisson brackets; they reduce phase-space dimension and require Dirac brackets rather than ordinary Poisson brackets.

The practical message for classical mechanics is that singular systems — e.g., gauge theories, some constrained relativistic systems, and certain nonholonomic reductions — cannot always be handled by naive Legendre transformation to Hamiltonian form. Level A classification scheme; full quantization consequences belong to D20/D21. This is the precise reason "Hamiltonian mechanics" in Part 6 was introduced with the caveat that singular Lagrangians need Dirac's treatment.

## 6.S6 Routhian mechanics for cyclic coordinates

When $k$ coordinates $s_\alpha$ are cyclic — absent from $\mathcal L$, so $p_\alpha=\partial\mathcal L/\partial\dot s_\alpha$ are constants — a **Routhian** partially Legendre-transforms only those coordinates:

$$\mathcal R=\mathcal L-\sum_{\alpha=1}^k p_\alpha\dot s_\alpha,$$

with the velocities $\dot s_\alpha$ expressed through $p_\alpha$. With this convention, the remaining noncyclic coordinates $q_i$ obey Lagrange equations built from $\mathcal R$ with the $p_\alpha$ held fixed:

$$\frac{d}{dt}\left(\frac{\partial\mathcal R}{\partial\dot q_i}\right)-\frac{\partial\mathcal R}{\partial q_i}=0,$$

while $\dot p_\alpha=0$ and $\dot s_\alpha=-\partial\mathcal R/\partial p_\alpha$. Some authors define $\mathcal R$ with the opposite sign; the equations are equivalent once conventions are fixed. The advantage is dimensional reduction: cyclic coordinates disappear from the differential equations and re-enter only through constants of motion.

*Symmetric-top example.* For a symmetric top with moments $I_t$ (transverse) and $I_3$ (symmetry axis), Euler angles $(\varphi,\theta,\psi)$ with $\theta$ measured from the upward vertical, CM height $l$, and mass $M$, the Lagrangian is

$$\mathcal L=\frac12I_t(\dot\theta^2+\dot\varphi^2\sin^2\theta)+\frac12I_3(\dot\psi+\dot\varphi\cos\theta)^2-Mgl\cos\theta.$$

Both $\varphi$ and $\psi$ are cyclic. Their momenta are

$$p_\psi=I_3(\dot\psi+\dot\varphi\cos\theta),\qquad
p_\varphi=I_t\dot\varphi\sin^2\theta+I_3(\dot\psi+\dot\varphi\cos\theta)\cos\theta,$$

both constants. Eliminating $\dot\psi$ and $\dot\varphi$ leaves a one-degree-of-freedom Routhian for $\theta$ with an effective potential containing $p_\varphi,p_\psi$. The resulting equation describes nutation; $\varphi$ and $\psi$ are then reconstructed by quadrature from their momentum definitions. This is exactly the structure used in Part 7 for heavy symmetric tops, but now seen as Routhian reduction rather than as two separate conservation laws. Level A mechanics; the explicit effective potential is algebraically involved and is left in implicit form here.

## 6.S7 Adiabatic invariants — introduction and link to slow parameter variation

An **adiabatic invariant** is a quantity that remains approximately constant when a system's parameters change slowly compared with its internal dynamical timescales. The prototype is a pendulum whose length $\ell(t)$ is varied slowly: its action

$$J=\oint p\,dq$$

is approximately conserved, so the product of amplitude and frequency adjusts according to the invariant rather than to energy alone. Einstein (1911) introduced the idea for quantum arguments; Burgers and later Ehrenfest developed it classically. Applications include charged particles in slowly varying magnetic fields, planetary migration under tidal friction, and the stability of certain nonequilibrium systems. The precise theorem requires a small parameter $\epsilon$ measuring the slowness of parameter change and yields conservation up to $O(\epsilon)$ or better over long times. Level A/B depending on hypotheses; this installment only previews the concept and links it to Part 10's treatment of slow perturbations and to PHYS-D49 for modern extensions.

**Part 6 supplement complete.**

---

# SUPPLEMENTARY SYNTHESIS AND READING PATH

The four supplements are deliberately asymmetric. Part 3's supplement is terminological and geometric — it sharpens the language used everywhere else. Part 4's supplement is mathematical infrastructure — it prepares the reader for D02/D03 without pretending to prove the theorems. Part 5's supplement extends the equation archive with results that are used repeatedly in celestial mechanics, field theory, and variable-mass engineering. Part 6's supplement compares alternative formulations so that no later domain has to re-derive why mechanics has so many equivalent starting points.

Recommended reading order for a reader returning to the treatise:

1. §3.S1–3.S5 for physical intuition and vocabulary.
2. §4.S1–4.S8 for the ODE, variational, symmetry, and geometric machinery.
3. §5.S1–5.S8 for the equation catalog.
4. §6.S1–6.S7 for framework choice and reduction techniques.

The next task for PHYS-D01 is not another installment but an audit: verify cumulative word count, cross-reference integrity, level tags, and whether any statement in this supplement requires correction before the treatise is declared complete.

---

## SESSION CONTINUITY RECORD (Installment 13 — EXPANSION)

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        01 — Classical Mechanics
CURRENT DOCUMENT ID:   PHYS-D01
CURRENT PART:          3–6 Supplement (Parts 3–6 deepened; no original sections replaced)
CURRENT CHAPTER:       Ch. 3.S–6.S
COMPLETED SECTIONS:    Parts 1–15 plus Parts 3–6 expansion supplement
REMAINING SECTIONS:    None structural; independent audit remains
APPROXIMATE WORD COUNT: 8,083 (this installment; cumulative 54,995 by wc -w: Installments 01–12 = 46,912 plus this file = 8,083)
SOURCES CONSULTED:     Goldstein; Landau–Lifshitz; Arnold; Whittaker; Morin; José & Saletan;
                       Gauss 1829; Appell; Jourdain; Dirac; Routh; Noether 1918; Airy;
                       Sturm–Liouville theory; Bertrand theorem; CODATA 2022; IERS conventions
EQUATIONS DOCUMENTED:  effective gravity; Frenet–Serret frame; hodograph/instant center;
                       DOF counting; d'Alembert principle; virtual work; Rayleigh dissipation;
                       generalized forces; Airy equation; Frobenius method; matrix exponential;
                       normal modes; oscillator Green function; Sturm–Liouville problem;
                       second variation; Noether charge; tangent/cotangent bundle;
                       Lagrange equations; Hamilton equations; virial theorem; Bertrand theorem; LRL vector;
                       gauge freedom; rolling constraint; nonholonomic Pfaffian constraints;
                       variable-mass momentum balance; Appell function; Gauss Z; Routhian;
                       adiabatic invariant preview
IMPORTANT CONCEPTS ESTABLISHED: 47-term extended glossary register; 5 new misconceptions;
                       constraint taxonomy; variational-principle comparison table; Dirac
                       constraint classes; Routhian reduction; hidden Kepler symmetry
CROSS-REFERENCES CREATED: PHYS-D02 (Lagrange multipliers, Dirac, Noether, Routhian detail);
                       PHYS-D03 (special functions, Sturm–Liouville, Jacobi fields);
                       PHYS-D09 (rolling/deformation); PHYS-D11 (vector potential/gauge);
                       PHYS-D16/D17/D20 (relativistic/quantum previews); PHYS-D21 (field Lagrangian);
                       PHYS-D42 (numerics); PHYS-D49 (nonholonomic/adiabatic chaos links)
UNRESOLVED RESEARCH QUESTIONS: Independent audit must verify all Level A/B/C tags and any
                       convention-sensitive formulas (Routhian sign, LRL normalization,
                       Appell admissible-acceleration convention)
KNOWN ERRORS REQUIRING REVIEW: Prior cumulative count was stated as 47,005 in tasking; wc -w
                       of Installments 01–12 was 46,962 early in this session and is 46,912 at final
                       measurement, indicating concurrent edits to earlier files; this record uses the
                       final measured value
EXACT NEXT GENERATION TASK: Audit PHYS-D01 — verify cumulative word count, cross-references,
                       level tags, and correct any errors found; do not generate Installment 14
```
