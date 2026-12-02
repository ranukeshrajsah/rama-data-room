---
title: "PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D35-gravitational-physics/installments/PHYS-D35-Inst-12.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D35
department: "VII — Astrophysics and Cosmology"
domain_number: 35
---
# PHYSICS DOMAIN 35 — GRAVITATIONAL PHYSICS & GRAVITATIONAL WAVES

```
DOCUMENT ID:            PHYS-D35
DEPARTMENT:             VII — Astrophysics and Cosmology
DOMAIN NUMBER:          35
DOMAIN TITLE            Gravitational Physics and Gravitational Waves
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      100,000
ACTUAL WORD COUNT:      3,370 (this installment per `wc -w`)
COMPLETION STATUS:      IN PROGRESS — Installment 12 of 40 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–4 complete (Inst-01–11); Newtonian mechanics;
                        vector calculus; basic potential theory
PRIMARY SUBJECTS:       Newton's law of gravitation and G metrology;
                        Poisson equation and boundary conditions; multipole
                        expansion of the potential; shell theorems I–III;
                        tidal acceleration tensor; Newtonian geodesic
                        deviation; orbital constants (energy, angular
                        momentum, Laplace–Runge–Lenz); EFE and geodesic
                        equation statements; Newtonian limit
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D16, PHYS-D17, PHYS-D31,
                        PHYS-D32, PHYS-D37, PHYS-D42, PHYS-D44, PHYS-D48
MATHEMATICAL REQUIREMENTS: Vector calculus; Green's functions; potential
                        theory; orbital mechanics; index notation
EXPERIMENTAL REQUIREMENTS: Cavendish-type G measurements and equivalence
                        tests quoted as calibration anchors
PRIMARY SOURCES:        Poisson & Will (B59); Maggiore Vol. 1 (B56); Weinberg
                        (B61); Landau & Lifshitz (B62); Will (B60); CODATA
                        (B99)
SECONDARY SOURCES:      MTW (B58); Hofmann-Wellenhof & Moritz (B106) for
                        potential-theory/geodesy conventions
KNOWN LIMITATIONS:      Installments 13–40 pending; Parts 5–15 incomplete;
                        EFE/geodesic equation stated only — full GR
                        development belongs to D17
NEXT INSTALLMENT:       PHYS-D35-Inst-13.md (Part 5 §5.5–5.8 per TOC: PN
                        equations of motion, quadrupole luminosity, chirp
                        evolution, energy flux; 3.5PN phase and amplitude
                        statements; PPN metric and parameter catalog;
                        detector response and SNR equations; event parameters;
                        equation catalog — per continuity record)
```

**Contents of this installment:** §5.1 Newton's law (§5.1.1 the law, $G$, active/passive mass) · §5.2 Poisson equation (§5.2.1 potential, boundary conditions, multipole expansion; §5.2.2 shell theorems I–III, tidal tensor) · §5.3 Newtonian orbital mechanics (§5.3.1 geodesic-deviation analog and Jacobi equation; §5.3.2 orbital energy, angular momentum, Laplace–Runge–Lenz vector) · §5.4 Relativistic statements (§5.4.1 Einstein field equations; §5.4.2 geodesic equation and Newtonian limit).

**Installment:** 12 · **Parts covered:** Part 5 §5.1–5.4 · **Evidence classification:** as Installments 1–11 — **A** measured/observed; **B** strongly supported theory; **C** accepted inference/indirect or textbook-level; **D** model-dependent or partial-evidence; **E** speculative.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS

Part 5 collects the governing equations of gravitational physics into a catalog — the "laws" in the same way Part 3 collected the concepts and Part 4 the mathematical machinery. The strategy is to state each equation, give its domain of validity and its limits, and flag where a fuller treatment belongs to a neighboring domain (GR proper → D17; geodesy → D37). This installment opens with the Newtonian foundation (§5.1–5.3) and closes with the relativistic statements (§5.4) that anchor the approximation hierarchy.

## 5.1 Newton's law of gravitation

### 5.1.1 The law, the constant $G$, and the mass concepts

Newton's law of universal gravitation states that two point masses $m_1, m_2$ separated by $r$ attract with force

$$\mathbf{F} = -\frac{G m_1 m_2}{r^2}\hat{\mathbf{r}},$$

where $G = 6.67430\times10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$ is the Newtonian gravitational constant (CODATA 2022, relative uncertainty $2.2\times10^{-5}$) [Level A for the value; B for the law at classical scales]. The inverse-square form is an empirical fact at the precisions tested — deviations are constrained to below the $10^{-9}$ level in laboratory and solar-system tests (Part 2, Part 8) [Level B; B10, B60]. The law is linear in each mass and independent of composition — the empirical basis of the equivalence principle (Part 1, §3.2) [Level A; B4].

The mass appearing in Newton's law is the **passive gravitational mass** $m_p$ — the mass that responds to a gravitational field. The mass in Newton's second law $\mathbf{F} = m_i\mathbf{a}$ is the **inertial mass** $m_i$. The mass sourcing the field (the "charge" of gravity) is the **active gravitational mass** $m_a$. Newton's law as written assumes all three are equal; the equivalence principle is precisely the statement that they are — experimentally verified to $\eta \sim 10^{-15}$ by MICROSCOPE [Level A; B22] and to $\sim10^{-13}$ by lunar laser ranging for the strong equivalence of massive bodies [Level B; B17]. The conceptual distinction matters because alternative theories (scalar–tensor, Part 6) can violate it, and because the Nordtvedt effect (§7, Part 8) is a *differential* acceleration between bodies of different gravitational self-energy [Level B; B20].

The constant $G$ is unique among fundamental constants in being measurable only through gravity itself — there is no non-gravitational way to calibrate it. Its value comes from torsion-balance experiments (Cavendish 1798 → modern CODATA) with a persistent ~10⁻⁴ relative scatter among different measurements that remains an unresolved metrological puzzle [Level A for the measurements; D for the interpretation — see §9.6]. For most of this treatise $G$ is treated as exact; the uncertainty matters only for absolute G measurements and precision cosmology [Level B].

## 5.2 The Poisson equation and the gravitational potential

### 5.2.1 Poisson equation, boundary conditions, and multipole expansion

In the Newtonian limit the gravitational field is conservative, $\mathbf{g} = -\nabla\Phi$, and the field equation is the **Poisson equation**

$$\nabla^2\Phi = 4\pi G\rho,$$

with $\rho$ the mass density [Level B; B59, B61]. This is the gravitational analog of Gauss's law; its integral form $\oint \nabla\Phi\cdot d\mathbf{A} = -4\pi G M_{\rm enc}$ is the gravitational Gauss law used for shell theorems and planetary structure [Level B]. The boundary conditions are: $\Phi \to 0$ at infinity (or $\Phi \to -GM/r$ matching the exterior point-mass solution), and regularity at the origin for nonsingular sources [Level B]. For a spherically symmetric source the solution is $\Phi(r) = -GM(r)/r$ outside and $\Phi(r) = -4\pi G\int_0^r \rho(r')r'^2dr'/r - 4\pi G\int_r^\infty \rho(r')r'dr'$ inside [Level B; B59].

The **multipole expansion** of the potential follows from the Green's-function solution $\Phi(\mathbf{x}) = -G\int \rho(\mathbf{x}')/|\mathbf{x}-\mathbf{x}'|\,d^3x'$ and the expansion of $1/|\mathbf{x}-\mathbf{x}'|$ in Legendre polynomials (§4.1 STF formalism provides the tensor version). In spherical coordinates the exterior potential is

$$\Phi(r,\theta) = -\frac{GM}{r}\left[1 - \sum_{\ell=2}^{\infty}\left(\frac{R}{r}\right)^\ell J_\ell P_\ell(\cos\theta)\right],$$

where $J_\ell$ are the dimensionless **zonal harmonic coefficients** — $J_2$ is the quadrupole moment, $J_3$ the octupole, etc. — and $P_\ell$ are Legendre polynomials [Level B; B59, B106]. For Earth, $J_2 \approx 1.0826\times10^{-3}$ dominates and produces the equatorial bulge and the latitude-dependent gravity that satellite geodesy measures (GRACE/GOCE, §3.4.2) [Level A for the measured value; B for the theory]. The multipole expansion is the Newtonian prototype of the STF multipole formalism of §4.4 — the same irreducible-decomposition logic, applied to the static potential rather than the radiative field [Level B; B56, B59].

### 5.2.2 Shell theorems I–III and the tidal tensor

The **shell theorems** are the three structural results of Newtonian gravity for spherically symmetric shells [Level B; B59, B61]:

- **Shell Theorem I:** the gravitational field inside a uniform spherical shell is zero everywhere.
- **Shell Theorem II:** the field outside a spherically symmetric shell is $GM/r^2$, as if all mass were concentrated at the center.
- **Shell Theorem III:** the gravitational potential inside a uniform spherical shell is constant (= its surface value).

These follow from Gauss's law plus spherical symmetry; Theorem III (constant interior potential) is the Newtonian shadow of Birkhoff's theorem in GR — the exterior of a spherically symmetric mass is Schwarzschild regardless of interior dynamics [Level B; B59]. A crucial consequence: **there is no gravitational shielding** — you cannot block gravity by placing mass between you and a source, because Theorem I only applies to *spherical* shells; an arbitrary mass distribution produces a nonzero interior field [Level B]. Superposition holds exactly: $\Phi_{\rm total} = \sum_i \Phi_i$ for arbitrary mass distributions, which is both the power and the limitation of the linear theory — nonlinearity enters only at relativistic order [Level B].

The **tidal acceleration tensor** is the gradient of the field,

$$T_{ij} = \frac{\partial g_i}{\partial x_j} = -\frac{\partial^2\Phi}{\partial x_i\partial x_j} = \frac{\partial^2\Phi}{\partial x_i\partial x_j},$$

(with sign convention such that $T_{ij}$ is the tidal tensor; the relative acceleration of two nearby test particles is $\Delta a_i = -T_{ij}\Delta x^j$) [Level B; B59]. For a point mass $M$ at distance $d$, $T_{ij}$ has eigenvalues $+2GM/d^3$ along the line of sight and $-GM/d^3$ in the two transverse directions — stretching along the axis, squeezing perpendicular — the Newtonian content of geodesic deviation (§5.3.1, §3.4.1) [Level B]. The tidal tensor is what a gravitational-wave detector measures: the TT strain of §3.6 produces exactly this kind of differential acceleration between test masses [Level B; B56].

## 5.3 Newtonian orbital mechanics

### 5.3.1 Geodesic deviation and the Jacobi equation

In Newtonian gravity, the analog of geodesic deviation is the relative acceleration of two nearby test particles in the same gravitational field. If $\mathbf{x}(t)$ and $\mathbf{x}(t) + \boldsymbol{\xi}(t)$ are two trajectories, subtracting their equations of motion and expanding to first order in $\boldsymbol{\xi}$ gives

$$\ddot\xi^i = -\frac{\partial^2\Phi}{\partial x^i\partial x^j}\xi^j = T^i{}_j\,\xi^j,$$

the **Newtonian Jacobi equation** (or tidal equation) — the same tidal tensor of §5.2.2 acting on the separation vector [Level B; B59]. This is the Newtonian limit of the relativistic geodesic-deviation equation $D^2\xi^\mu/d\tau^2 = -R^\mu{}_{\nu\rho\sigma}u^\nu u^\rho \xi^\sigma$ (§3.4.1, §4.3.2): in the weak-field slow-motion limit the Riemann tensor's only relevant components reduce to $\partial_i\partial_j\Phi/c^2$, and the Jacobi equation becomes the Newtonian tidal equation [Level B; B59, B62]. The physical content — that gravity is detectable only through *differences* in acceleration (tidal effects), not through absolute acceleration — is the Newtonian shadow of the equivalence principle: a uniform gravitational field is locally indistinguishable from acceleration, so only the tidal (differential) part is observable as "gravity" in the Einstein sense [Level B; B59].

### 5.3.2 Orbital constants: energy, angular momentum, and the Laplace–Runge–Lenz vector

For a test particle in a Newtonian central potential, three conserved quantities organize the orbital mechanics [Level B; B59, B61]:

- **Specific orbital energy:** $\mathcal{E} = \tfrac12 v^2 - GM/r = -GM/(2a)$ for bound orbits, with $a$ the semimajor axis. $\mathcal{E} < 0$ bound, $=0$ parabolic, $>0$ hyperbolic.
- **Specific angular momentum:** $\mathbf{h} = \mathbf{r}\times\mathbf{v}$, conserved because the force is central; its magnitude $h = \sqrt{GMa(1-e^2)}$ fixes the orbit's shape.
- **Laplace–Runge–Lenz (LRL) vector:** $\mathbf{A} = \mathbf{v}\times\mathbf{h} - GM\hat{\mathbf{r}}$, conserved for the pure $1/r$ potential; it points toward periapsis with magnitude $GMe$ (for bound orbits). The LRL vector is special to the inverse-square law — it is *not* conserved for general central potentials or in GR, and its breakdown is the Newtonian signature of perihelion precession [Level B; B59].

The orbit is then the conic section $r = p/(1 + e\cos\nu)$ with $p = a(1-e^2) = h^2/GM$ and $\nu$ the true anomaly; Kepler's equation $M = E - e\sin E$ relates mean and eccentric anomaly [Level B]. These constants are the Newtonian scaffolding that the PN corrections of §4.6 modify: in GR, $\mathcal{E}$ and $\mathbf{h}$ remain conserved (by the symmetries of the two-body problem), but the LRL vector is not — its precession *is* the periastron advance [Level B; B56, B59].

## 5.4 Relativistic statements

### 5.4.1 The Einstein field equations

The fundamental equation of general relativity relates spacetime curvature to mass-energy:

$$G_{\mu\nu} \equiv R_{\mu\nu} - \tfrac12 g_{\mu\nu}R = \frac{8\pi G}{c^4}T_{\mu\nu},$$

where $G_{\mu\nu}$ is the Einstein tensor (a specific contraction of the Riemann curvature tensor $R^\rho{}_{\sigma\mu\nu}$), $g_{\mu\nu}$ the metric, $R$ the Ricci scalar, and $T_{\mu\nu}$ the stress-energy tensor of matter and fields [Level B; B6, B17]. An optional cosmological-constant term $\Lambda g_{\mu\nu}$ may be added to the left side; its status as "gravity" vs "vacuum energy" is a foundational question (Part 12, D33/D48) [Level B]. The full development — the meaning of $R_{\mu\nu}$, the Bianchi identity $\nabla^\mu G_{\mu\nu} = 0$ implying energy-momentum conservation, the initial-value problem — belongs to general relativity proper (D17); here we state the equation and its role as the relativistic generalization of Poisson's equation [Level B; B59, B61].

The Newtonian limit is recovered by writing $g_{\mu\nu} = \eta_{\mu\nu} + h_{\mu\nu}$ with $|h| \ll 1$, taking the nonrelativistic slow-motion limit $T_{00} \approx \rho c^2$, $T_{0i} \approx 0$, $T_{ij} \approx 0$, and keeping only leading-order terms: the $00$ component of the field equations reduces to $\nabla^2\Phi = 4\pi G\rho$ with $\Phi = -c^2 h_{00}/2$ [Level B; B59, B61]. This is the bridge between §5.2 and §5.4 — Poisson's equation is the Newtonian shadow of the Einstein equations, just as Newtonian gravity is the weak-field limit of GR [Level B].

### 5.4.2 The geodesic equation and its Newtonian limit

Free test particles follow **geodesics** — the straightest possible paths through curved spacetime:

$$\frac{d^2 x^\mu}{d\tau^2} + \Gamma^\mu{}_{\nu\rho}\frac{dx^\nu}{d\tau}\frac{dx^\rho}{d\tau} = 0,$$

where $\Gamma^\mu{}_{\nu\rho}$ are the Christoffel symbols (the metric connection) and $\tau$ is proper time [Level B; B17, B59]. This is the relativistic replacement for Newton's second law with gravitational force: particles move under "gravity" not because of a force but because spacetime is curved [Level B]. The Newtonian limit follows from the weak-field metric $g_{00} \approx -(1 + 2\Phi/c^2)$, $g_{ij} \approx \delta_{ij}(1 - 2\Phi/c^2)$: the spatial components of the geodesic equation reduce to $d^2\mathbf{x}/dt^2 = -\nabla\Phi$ to leading order, recovering Newtonian free fall [Level B; B59].

The full geodesic equation — its conservation laws, its role in the equivalence principle (geodesics are the "straight lines" that define inertial motion), and its application to orbits, light bending, and gravitational time delay — is developed in D17. For this treatise its role is to anchor the statement that **all the Newtonian orbital mechanics of §5.3 is the weak-field, slow-motion limit of geodesic motion in a curved spacetime**, and that the PN corrections of Part 4 are the systematic expansion of this limit [Level B; B56, B59].

## Part 5 — interim synthesis

Part 5's first installment has laid the Newtonian foundation and stated the relativistic anchor. The equations collected so far — Newton's law, Poisson's equation, shell theorems, tidal tensor, Jacobi equation, orbital constants, EFE, geodesic equation — form the skeleton on which the approximation hierarchy (Newtonian → PN → full GR) is built. The next installments add the PN equations of motion and radiation-reaction terms (§5.5–5.6), the waveform and detector equations (§5.7–5.9), event parameters (§5.10), and the equation catalog (§5.11) that completes Part 5.

## Worked Example 5.1 — Gravitational potential and surface gravity of a uniform-density planet

*Purpose:* verify Poisson's equation and its solutions for a tractable density profile, and connect the potential to the measurable surface gravity.

*Given:* a planet of uniform density $\rho$, radius $R$, total mass $M = \frac43\pi R^3\rho$ [Level B; B59].

*Step 1 — interior potential:* inside ($r < R$), $\rho$ is constant so $M(r) = \frac43\pi r^3\rho$. Solving Poisson's equation with spherical symmetry gives $\Phi(r) = -\frac{2}{3}\pi G\rho(r^2 - 3R^2) = -\frac{GM}{2R^3}(3R^2 - r^2)$, with $\Phi(R) = -GM/R$ matching the exterior [Level B; B59].

*Step 2 — exterior potential:* outside ($r > R$), $\Phi(r) = -GM/r$ by Shell Theorem II [Level B].

*Step 3 — surface gravity:* $g = |\nabla\Phi|_{r=R} = GM/R^2 = \frac43\pi G\rho R$. For Earth ($M = 5.972\times10^{24}$ kg, $R = 6.371\times10^6$ m): $g = (6.674\times10^{-11})(5.972\times10^{24})/(6.371\times10^6)^2 = 3.986\times10^{14}/4.059\times10^{13} = 9.82$ m/s² ✓ — the standard gravity, confirming the whole chain Poisson → potential → field → observable [Level A; B59, B99].

*Unit checks:* $\Phi$ in m²/s² (J/kg) ✓; $g$ in m/s² ✓; $\rho$ in kg/m³ ✓.

*Interpretation:* the uniform-density model is crude (Earth is centrally condensed, $J_2 \neq 0$) but captures the essential structure — the potential is determined by the density distribution through Poisson's equation, and the surface gravity is its gradient. The real Earth requires the multipole expansion of §5.2.1 and the geodetic corrections of §3.4.2 [Level B].

## Worked Example 5.2 — Tidal acceleration across Earth from the Moon

*Purpose:* quantify the tidal tensor's physical effect — the differential acceleration that produces ocean tides and the geodesic-deviation signal.

*Given:* Moon mass $m = 7.342\times10^{22}$ kg at distance $d = 3.844\times10^8$ m; Earth radius $R_\oplus = 6.371\times10^6$ m [B99].

*Calculation:* the tidal tensor eigenvalues are $+2Gm/d^3$ (radial, stretching) and $-Gm/d^3$ (transverse, squeezing). $Gm/d^3 = (6.674\times10^{-11})(7.342\times10^{22})/(3.844\times10^8)^3 = 4.900\times10^{12}/5.679\times10^{25} = 8.63\times10^{-14}$ s$^{-2}$. Across Earth's diameter ($2R_\oplus$), the differential acceleration is $\Delta a \approx 2\times(2Gm/d^3)\times R_\oplus$? More precisely, the radial tidal acceleration difference between sub-lunar and antipodal points is $\Delta a_{\rm tidal} = 2\times(2Gm/d^3)\times R_\oplus = 4GmR_\oplus/d^3 = 4(8.63\times10^{-14})(6.371\times10^6) = 2.20\times10^{-6}$ m/s² ≈ 2.2 $\mu$m/s² — the classic lunar tidal acceleration [Level B; B59].

*Unit checks:* $Gm/d^3$ in s$^{-2}$ (since $Gm$ is m³/s², $d^3$ is m³) ✓; $\times R_\oplus$ (m) → m/s² ✓.

*Interpretation:* ~2 $\mu$m/s² is tiny compared to surface gravity (9.8 m/s²) — a fractional effect of $2\times10^{-7}$ — yet it is what drives the tides, because it acts coherently over the whole planet. This is the same tidal tensor that a gravitational-wave detector measures, but at vastly different magnitude: LIGO's strain sensitivity corresponds to differential accelerations of $\sim10^{-18}$ m over 4 km arms, or $\sim10^{-22}$ m/s² — fourteen orders of magnitude smaller than the lunar tide [Level B; B56, B91]. The example calibrates the enormous dynamic range of GW detection.

## WORKED EXAMPLE status note

Two worked examples appear in this installment: **5.1** (uniform-density planet potential and surface gravity → $g = 9.82$ m/s² for Earth, Level B) and **5.2** (lunar tidal acceleration across Earth → $\Delta a \approx 2.2\times10^{-6}$ m/s², Level B). Constants follow CODATA [B99]; potential-theory and orbital-mechanics results follow B56, B59, B61.

## FIGURE descriptions (to be rendered)

- **Figure 5.1 (to be rendered).** Newtonian potential and shell theorems: (a) the potential $\Phi(r)$ for a uniform-density planet showing the parabolic interior and $-GM/r$ exterior, continuous at $R$; (b) a schematic of Shell Theorem I — test particle inside a spherical shell experiencing zero net force from the shell's mass elements; (c) the tidal tensor eigenvalue pattern around a point mass — radial stretching ($+2GM/d^3$) and transverse squeezing ($-GM/d^3$). Caption: "Poisson's equation determines the potential from the density; shell theorems give its spherical symmetry consequences; the tidal tensor $\partial_i\partial_j\Phi$ is the observable content of gravity (§5.2–5.3)."

- **Figure 5.2 (to be rendered).** Orbital constants and the approximation hierarchy: a diagram showing the three conserved quantities (energy $\mathcal{E}$, angular momentum $\mathbf{h}$, LRL vector $\mathbf{A}$) for a Newtonian ellipse, with an arrow indicating that in GR the LRL vector precesses (periastron advance) while $\mathcal{E}$ and $\mathbf{h}$ remain conserved; a second panel shows the approximation ladder Newtonian → 1PN → 3.5PN → EOB/NR → exact GR with the equations valid in each regime. Caption: "Newtonian orbital mechanics is characterized by conserved quantities; GR preserves energy and angular momentum but not the LRL vector — its precession is the periastron advance (§5.3–5.4)."

## SESSION CONTINUITY RECORD

**Completed in this installment:** Part 5 §5.1.1 (Newton's law $\mathbf{F} = -Gm_1m_2\hat{\mathbf{r}}/r^2$; $G = 6.67430\times10^{-11}$ SI with CODATA uncertainty; active/passive/inertial mass distinction; G metrology problem flagged), §5.2.1 (Poisson equation $\nabla^2\Phi = 4\pi G\rho$; boundary conditions; interior/exterior solutions; multipole expansion with $J_\ell$ zonal harmonics; Earth $J_2$), §5.2.2 (shell theorems I–III; no gravitational shielding; superposition; tidal tensor $T_{ij} = \partial_i\partial_j\Phi$ with point-mass eigenvalues), §5.3.1 (Newtonian Jacobi equation $\ddot\xi^i = T^i{}_j\xi^j$; equivalence-principle interpretation; Newtonian limit of geodesic deviation), §5.3.2 (orbital energy $\mathcal{E} = -GM/2a$, angular momentum $\mathbf{h}$, LRL vector $\mathbf{A}$; conic-section orbit; LRL non-conservation = perihelion precession), §5.4.1 (EFE $G_{\mu\nu} = 8\pi GT_{\mu\nu}/c^4$ stated; cosmological constant flagged; Newtonian limit $\nabla^2\Phi = 4\pi G\rho$), §5.4.2 (geodesic equation stated; Christoffel symbols; Newtonian limit $\ddot{\mathbf{x}} = -\nabla\Phi$; role as GR anchor). Two worked examples (5.1 uniform-density planet $g = 9.82$ m/s²; 5.2 lunar tidal acceleration $2.2\times10^{-6}$ m/s²), two figure descriptions, one worked-example status note. **Part 5 opened.**

**Exact next scope:** Installment 13 = Part 5 §5.5–5.8 per TOC (5b allocation):
- §5.5.1 PN equations of motion: 1PN periastron advance $\Delta\omega = 6\pi GM/[a(1-e^2)c^2]$;
- §5.5.2 2PN/3PN conservative corrections (statement level);
- §5.5.3 1.5PN/2.5PN radiation-reaction terms; Burke–Thorne potential;
- §5.6.1 quadrupole luminosity formula; circular-orbit Peters results $(a(t), e(t))$;
- §5.6.2 chirp mass $\mathcal{M}$; frequency derivative; time to coalescence;
- §5.6.3 energy flux to infinity $F = c^3/(16\pi G)\langle\dot h_{ij}\dot h^{ij}\rangle$ TT;
- §5.7.1 GW phase at 3.5PN (TaylorF2 statement; coefficient catalog);
- §5.7.2 amplitude corrections through 2PN (statement);
- §5.8.1 PPN metric $g_{00}, g_{0j}, g_{ij}$ parametrization; $\gamma, \beta$ definitions;
- §5.8.2 PPN parameter catalog: $\xi, \alpha_1, \alpha_2, \alpha_3, \zeta_1$–$\zeta_4$, preferred-frame parameters.

**Open flags for next installment:** none new. Carried flags unchanged: B89 avoided; B100/B101/B105/B106 reserved for geodesy sections; Inst-08 Worked Example 8.1 factor-10 exponent slip still flagged for errata/audit; Inst-09 multipole normalization conventions — Inst-12 adopted standard potential-theory conventions consistent with B59/B106.

**Cumulative word count (this installment):** 3,370 words per `wc -w` · **Cumulative treatise:** 52,733 words of 100,000 target (through Inst-11: 49,363 + this installment).

---
*End of PHYS-D35-Inst-12.md*
