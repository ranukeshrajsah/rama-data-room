---
title: "PHYSICS DOMAIN 02 — ANALYTICAL MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D02-analytical-mechanics/installments/PHYS-D02-Inst-09.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D02
department: "I — Foundations of Physics"
domain_number: 02
domain_title: Analytical Mechanics
version: 1.8
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "3,135 (this installment, wc -w; cumulative ~39,245)"
completion_status: "IN PROGRESS — Installment 9 (of variable count; see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "PHYS-D01; Part 4 toolkit; Parts 5–7 complete (Inst-04–08)"
primary_subjects: "Experimental foundations of analytical mechanics; applications (celestial mechanics, molecular physics, engineering, field theory, computation)"
related_domains: "PHYS-D01, PHYS-D03, PHYS-D04, PHYS-D05, PHYS-D11, PHYS-D16, PHYS-D17, PHYS-D19, PHYS-D20, PHYS-D21, PHYS-D27, PHYS-D31, PHYS-D35, PHYS-D42, PHYS-D44, PHYS-D49"
mathematical_requirements: "Perturbation methods, action–angle variables, Lagrangian field theory (intro), numerical methods awareness"
experimental_requirements: "This part discusses experimental evidence — no prior lab experience assumed"
primary_sources: "Lagrange (1788); Hamilton (1833–35); Jacobi (1866); Noether (1918); Dirac (1950)"
known_limitations: "Installments 10+ pending; Parts 8–9 now complete; Parts 10–15 incomplete"
next_installment: "PHYS-D02-Inst-10.md (Part 10 Advanced & Specialized Topics — the domain's largest remaining part)"
---
# PHYSICS DOMAIN 02 — ANALYTICAL MECHANICS

```
DOCUMENT ID:            PHYS-D02
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          02
DOMAIN TITLE:           Analytical Mechanics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.8
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      3,135 (this installment, wc -w; cumulative ~39,245)
COMPLETION STATUS:      IN PROGRESS — Installment 9 (of variable count; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: PHYS-D01; Part 4 toolkit; Parts 5–7 complete (Inst-04–08)
PRIMARY SUBJECTS:       Experimental foundations of analytical mechanics; applications (celestial mechanics, molecular physics, engineering, field theory, computation)
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D04, PHYS-D05, PHYS-D11, PHYS-D16, PHYS-D17, PHYS-D19, PHYS-D20, PHYS-D21, PHYS-D27, PHYS-D31, PHYS-D35, PHYS-D42, PHYS-D44, PHYS-D49
MATHEMATICAL REQUIREMENTS: Perturbation methods, action–angle variables, Lagrangian field theory (intro), numerical methods awareness
EXPERIMENTAL REQUIREMENTS: This part discusses experimental evidence — no prior lab experience assumed
PRIMARY SOURCES:        Lagrange (1788); Hamilton (1833–35); Jacobi (1866); Noether (1918); Dirac (1950)
SECONDARY SOURCES:      Goldstein–Poole–Safko (2002); Landau–Lifshitz (1976); Arnold (1989); Abraham–Marsden (1978); Marsden–Ratiu (1999); Lichtenberg–Lieberman (1992); Hairer–Lubich–Wanner (2002); Whittaker (1937); Gelfand–Fomin (2000); Drazin (1992); Strogatz (2015); plan/BIBLIOGRAPHY.md
KNOWN LIMITATIONS:      Installments 10+ pending; Parts 8–9 now complete; Parts 10–15 incomplete
NEXT INSTALLMENT:       PHYS-D02-Inst-10.md (Part 10 Advanced & Specialized Topics — the domain's largest remaining part)
```

**Installment:** 09 · **Parts covered:** Part 8 (Experimental Foundations) COMPLETE and Part 9 (Applications & Technology) COMPLETE — Parts 8 and 9 now complete — **Evidence classification:** Levels A–E marked where relevant.

---

# PART 8 — EXPERIMENTAL FOUNDATIONS AND MEASUREMENT

*Part 8 addresses a subtlety unique to this domain: analytical mechanics is a *formal framework*, not an empirical theory — its "experiments" are consistency checks, correspondence limits, and the historical anchors that constrained its development.*

## 8.1 Nature of evidence for analytical mechanics

### 8.1.1 Analytical mechanics as formal framework: evidence is mathematical consistency + correspondence

Unlike empirical domains, analytical mechanics makes no *new* predictions that Newtonian mechanics doesn't already make — its evidence is of a different kind: (i) **mathematical consistency** — the formalism must be internally coherent (covariance, conservation laws, integrability theorems); (ii) **correspondence** — it must reproduce Newtonian mechanics in the appropriate limit (§6.1.1); (iii) **generality** — the same equations must handle systems where vectorial mechanics is impractical (constraints, curvilinear coordinates, gauge systems) (Level A; src: [D02-B21]; [D02-B31]). The strongest "experimental" evidence is that the formalism *works* — produces correct predictions across domains where direct Newtonian treatment is intractable (Level A; src: [D02-B21]; [D02-B55]).

### 8.1.2 Experimental confirmations are indirect

Direct experimental tests of analytical mechanics are rare because the theory is a *reformulation* of known physics. The confirmations are indirect: conservation laws verified to high precision (energy, momentum, angular momentum); orbital mechanics matching ephemerides; molecular spectra matching action–angle quantization (Bohr–Sommerfeld → D20); celestial mechanics matching observation (Level A; src: [D02-B21]; [D02-B22]; → D20/D31). The framework's value is that it *organizes* these confirmations — symmetry explains why conservation laws hold, integrability explains why some systems are exactly solvable (Level A; src: [D02-B31]; [D02-B9]).

### 8.1.3 Precision tests: equivalence principle, celestial ephemerides

- **Equivalence principle:** the universality of free fall (all masses accelerate identically in gravity) underlies Lagrangian mechanics' use of a single gravitational potential — tested to $\sim10^{-13}$ by torsion balances and lunar laser ranging (→ D01/D04/D44; Level A; src: → D01 for the experimental detail).
- **Celestial ephemerides:** planetary and lunar positions computed via perturbation theory match observation to arcseconds — the most precise classical-mechanics test (Level A; src: [D02-B13]; → D31).

## 8.2 Historical experimental anchors

### 8.2.1 Kepler's laws as empirical basis

Kepler's three laws (1609–1619) — elliptical orbits, equal areas, $T^2\propto a^3$ — were the empirical foundation for the integrable Kepler problem. Newton derived them from $F=GMm/r^2$; analytical mechanics *explains* them via the hidden $SO(4)$ symmetry and the degeneracy of action variables (§7.1.4) — a case where the formalism reveals structure invisible in the vectorial formulation (Level A; src: [D02-B21]; [D02-B22]; [D02-B23]).

### 8.2.2 Foucault pendulum as test of rotating-frame mechanics

Foucault's 1851 pendulum demonstrated Earth's rotation via the precession of the oscillation plane — a direct experimental verification of Lagrangian mechanics in a non-inertial (rotating) frame, where the Coriolis force enters through the kinetic energy (§7.1.6). The precession rate $\Omega\sin\lambda$ matches prediction — one of the cleanest classical confirmations of the formalism's covariance (Level A; src: [D02-B21]; [D02-B22]).

### 8.2.3 Cavendish experiment and G measurement

Cavendish's 1798 torsion-balance measurement of $G$ fixed the gravitational constant that enters every celestial-mechanics Lagrangian — the empirical anchor of the $1/r$ potential (Level A; src: → D01 for experimental detail; [D02-B21]).

### 8.2.4 Spectroscopic tests of action–angle quantization

Atomic spectra (Balmer, etc.) matched the Bohr–Sommerfeld quantization condition $\oint p\,dq=(k+\tfrac12)h$ — the action variables of §5.8 quantized — providing the empirical bridge from classical action–angle variables to quantum mechanics (→ D20; Level A; src: [D02-B5]; [D02-B22]). This was the historical proof that action variables are physically real, not just mathematical constructs (Level A; src: [D02-B22]; [D02-B23]).

## 8.3 Modern experimental context

### 8.3.1 Lunar laser ranging; planetary ephemerides

Lunar laser ranging (retroreflectors on the Moon, ~cm precision) and planetary ephemerides (JPL DE series) test celestial perturbation theory — the most precise classical-mechanics experiments, constraining $G$, Earth/Moon masses, and testing general relativity (→ D17/D31; Level A; src: [D02-B13]; → D31 for applications).

### 8.3.2 Precision spectroscopy and molecular dynamics benchmarks

Molecular vibrational spectra test normal-mode analysis (§7.1.2, → D19); precision spectroscopy tests action–angle quantization (→ D20); molecular dynamics benchmarks test the classical equations of motion underlying force fields (→ D42) (Level A; src: [D02-B21]; [D02-B22]).

### 8.3.3 Atom interferometry gravimeters (cross-ref D44)

Atom interferometers measure $g$ to $\sim10^{-9}\,\mathrm{m/s^2}$ precision using matter-wave analogues of classical trajectories — the quantum version of Lagrangian mechanics (→ D44/D20; Level A; src: → D44 for experimental detail).

### 8.3.4 Torsion balance experiments (cross-ref D01)

Torsion balances test the equivalence principle and measure $G$ — the experimental foundation of gravitational Lagrangians (→ D01; Level A; src: → D01).

## 8.4 Measurement and uncertainty in mechanics

### 8.4.1 Measurement of positions, momenta, energies

Classical measurements of $q$, $p$, $E$ are limited by instrument precision, not by fundamental uncertainty (unlike quantum mechanics, → D20). The uncertainty in $q$ and $p$ can be independently small in classical mechanics — no Heisenberg limit (Level A; src: [D02-B21]; → D20 for the quantum contrast). Energy measurements are limited by measurement duration (energy-time uncertainty is a Fourier limit, not quantum) (Level A; src: [D02-B21]).

### 8.4.2 Phase-space measurement limitations; quantum limits (preview → D20)

Classical phase-space measurements can in principle determine $(q,p)$ simultaneously to arbitrary precision — the classical state is a point. Quantum mechanics replaces this with a wavefunction and the uncertainty principle (→ D20); the classical limit is where $\Delta q\,\Delta p\gg\hbar$ (Level A; src: [D02-B21]; [D02-B29]).

### 8.4.3 Reproducibility of classical mechanics experiments

Classical experiments are highly reproducible — deterministic chaos notwithstanding (→ D49), identical initial conditions give identical trajectories in principle; practical reproducibility is limited by initial-condition precision and environmental noise (Level A; src: [D02-B35]).

---

# PART 9 — APPLICATIONS AND TECHNOLOGICAL IMPLEMENTATIONS

## 9.1 Celestial mechanics

### 9.1.1 Orbital mechanics: perturbation methods, secular theory

Celestial mechanics is the flagship application: planetary and satellite orbits are perturbed Kepler problems solved by secular perturbation theory (averaging over fast angles), canonical perturbation theory (§10.1), and numerical integration (Level A; src: [D02-B13]; [D02-B34]; → D31). The methods developed in Part 10 are exactly those used in mission design and ephemeris computation (Level A; src: [D02-B13]; [D02-B43]).

### 9.1.2 Lunar theory; planetary perturbations; spacecraft trajectory design

- **Lunar theory:** the Moon's orbit is perturbed by Earth's oblateness and solar gravity; Delaunay's analytical theory (1860) and modern numerical ephemerides both rely on the perturbation machinery (§7.3.4) (Level A; src: [D02-B13]; [D02-B12]).
- **Planetary perturbations:** Jupiter's perturbation of asteroid orbits creates the Kirkwood gaps (§9.1.3) (Level A; src: [D02-B13]).
- **Spacecraft trajectory design:** patched-conic methods, gravity assists, and low-thrust trajectories all use Lagrangian/Hamiltonian mechanics — the equations of motion are integrated numerically but the *structure* (conservation laws, symmetries, perturbation theory) guides the design (Level A; src: [D02-B13]; → D31 for applications; → D42 for computation).

### 9.1.3 Resonances in celestial mechanics; Kirkwood gaps; spin-orbit coupling

- **Kirkwood gaps:** asteroid belt gaps at orbital periods commensurate with Jupiter (3:1, 5:2, 7:3, 2:1) — resonances where perturbations pump eccentricity and clear the belt (Level A; src: [D02-B13]; [D02-B49]; → D31).
- **Spin-orbit coupling:** Mercury's perihelion precession (mostly GR, but classically from planetary perturbations) and satellite spin-orbit resonances (Moon's 1:1 spin-orbit lock) are canonical perturbation phenomena (Level A; src: [D02-B13]; → D17/D31).
- **Lidov–Kozai mechanism:** secular perturbation exchanging inclination and eccentricity in hierarchical triples — a modern application of averaging theory (Level A; src: [D02-B34]; → D31).

## 9.2 Molecular and atomic physics

### 9.2.1 Molecular dynamics: Lagrangian/Hamiltonian formulations (methods → D42)

Molecular dynamics simulates atoms/molecules via Newton's or Lagrange's equations with empirical force fields; the Lagrangian formulation handles constraints (bond lengths, angles) naturally — the SHAKE/RATTLE algorithms are constrained-dynamics integrators (Level A; src: [D02-B21]; → D42 for implementation). The Hamiltonian formulation enables symplectic integrators that preserve phase-space structure — crucial for long simulations (→ D42; Level A; src: [D02-B38]).

### 9.2.2 Normal mode analysis; vibrational spectra (applications → D19)

Molecular vibrations are analyzed by normal-mode analysis (§7.1.2): diagonalize the mass-weighted Hessian to get normal frequencies and modes — the classical basis of IR/Raman spectroscopy (→ D19; Level A; src: [D02-B21]; [D02-B22]).

### 9.2.3 Action–angle variables in quantum chemistry (→ D20)

Action–angle variables underlie semiclassical quantization: Einstein–Brillouin–Kramers (EBK) quantization generalizes Bohr–Sommerfeld to integrable systems — each action $I_j$ quantized to $(n_j+\tfrac12)h$ gives approximate quantum levels (→ D20; Level A; src: [D02-B5]; [D02-B22]). This is how classical integrability informs quantum spectra (Level A; src: [D02-B22]; [D02-B23]).

### 9.2.4 Molecular symmetry and conserved quantities

Molecular point-group symmetry (rotations, reflections, permutations) gives conserved quantities via Noether's theorem — total angular momentum, parity, nuclear-spin statistics — organizing molecular spectra and reaction dynamics (Level A; src: [D02-B9]; [D02-B21]; → D19/D20).

## 9.3 Engineering and control

### 9.3.1 Robotics: Lagrangian dynamics of manipulators; constraints

Robot arms are constrained mechanical systems: joints impose holonomic constraints (revolute, prismatic), the Lagrangian in generalized coordinates gives the equations of motion, and the recursive Newton–Euler / Lagrangian formulations compute torques for control (Level A; src: [D02-B21]; [D02-B31]). Nonholonomic constraints appear in wheeled mobile robots (no-slip rolling) — the Chetaev equations apply (Level A; src: [D02-B29]). Modern robotics uses geometric mechanics (Lie groups $SE(3)$, $SO(3)$) for attitude and manipulation planning (Level A; src: [D02-B32]; → D42 for control implementation).

### 9.3.2 Vehicle dynamics: nonholonomic constraints, rolling

Vehicles (cars, ships, aircraft) are nonholonomic systems — wheels roll without slipping, imposing velocity constraints (§7.2.4). The Chetaev equations govern the dynamics; stability analysis uses Routh–Hurwitz/Lyapunov methods (→ D49; Level A; src: [D02-B29]; [D02-B21]). Understeer/oversteer, rollover, and drift are all nonholonomic-mechanics phenomena (Level A; src: [D02-B29]).

### 9.3.3 Vibration analysis; modal analysis; gyroscopic systems

Structural vibrations are analyzed by modal analysis — the eigenvalue problem of §7.1.2 applied to continuous systems (beams, plates, shells); gyroscopic systems (spinning rotors, satellites) have velocity-dependent (gyroscopic) forces that modify normal modes — the Lagrangian includes $\boldsymbol{\Omega}\cdot\mathbf{L}$ terms (Level A; src: [D02-B21]; [D02-B22]; → D42 for computation).

### 9.3.4 Optimal control: Hamiltonian formulation, Pontryagin maximum principle (intro)

Optimal control theory uses the Hamiltonian formalism: the costate equations are Hamilton's equations, and the **Pontryagin maximum principle** states that optimal controls maximize the control Hamiltonian $\mathcal{H}=p\cdot f+L$ — a direct generalization of Hamilton's principle to controlled systems (Level A; src: [D02-B21]; [D02-B31]; the rigorous treatment is in optimal-control texts not in our bibliography — flagged Level C for citation; → D42 for applications). This is the engineering descendant of canonical mechanics (Level A; src: [D02-B21]).

## 9.4 Field theory and modern physics

### 9.4.1 Lagrangian field theory: from particle to field (→ D21)

The Lagrangian formalism extends from particles ($L(q,\dot q)$, finite DOF) to fields ($\mathcal{L}(\phi,\partial_\mu\phi)$, infinite DOF): the action $S=\int\mathcal{L}\,d^4x$, Euler–Lagrange equations become field equations (wave equation, Dirac equation, Yang–Mills equations). Classical field theory is Lagrangian mechanics with infinitely many degrees of freedom — the same variational structure (§4.1.4) (Level A; src: [D02-B9]; [D02-B33]; → D21).

### 9.4.2 Canonical quantization: Poisson brackets → commutators (→ D20)

Canonical quantization replaces Poisson brackets with commutators: $\{f,g\}\to\frac{1}{i\hbar}[\hat f,\hat g]$, $H\to\hat H$, $p_i\to-i\hbar\partial_{q^i}$ — the Dirac prescription. Classical integrability (action–angle variables) guides quantum integrability; classical symmetries become quantum symmetries (→ D20; Level A; src: [D02-B9]; [D02-B29]; [D02-B21]).

### 9.4.3 Path integral formulation: action principle → quantum (→ D20/D21)

Feynman's path integral $Z=\int\mathcal{D}q\,e^{iS[q]/\hbar}$ sums over *all* paths weighted by the action — the quantum version of Hamilton's principle. Classical mechanics is the $\hbar\to0$ limit where the stationary-action path dominates (Level A; src: [D02-B33]; → D20/D21). The action $S$ is thus the bridge from classical variational principles to quantum amplitudes (Level A; src: [D02-B33]; [D02-B55]).

### 9.4.4 General relativity: Hamiltonian formulation of GR (→ D17)

GR's Hamiltonian formulation (ADM, §6.5.3, §7.5.2) uses the constrained-dynamics machinery: the Hamiltonian constraint and diffeomorphism constraints are first-class, physical states are gauge-invariant on superspace. Classical mechanics' Dirac–Bergmann algorithm is exactly what canonical quantum gravity requires (→ D17; Level A; src: [D02-B10]; [D02-B11]).

## 9.5 Computational applications

### 9.5.1 Variational integrators; symplectic integrators (concept → D42)

**Variational integrators** discretize Hamilton's principle directly — discrete Lagrangian $L_d(q_k,q_{k+1})$, discrete Euler–Lagrange equations; they preserve symplectic structure, momentum maps, and energy behavior better than generic integrators (Level A; src: [D02-B38]; → D42). **Symplectic integrators** (leapfrog, Verlet, higher-order splitting methods) preserve the symplectic form exactly — essential for long-term celestial mechanics and molecular dynamics where energy drift would corrupt results (Level A; src: [D02-B38]; [D02-B48]).

### 9.5.2 Molecular dynamics simulations; N-body codes

MD codes (LAMMPS, GROMACS, NAMD) integrate Newton/Lagrange equations with empirical potentials; symplectic integrators preserve energy over millions of steps (→ D42; Level A; src: [D02-B38]). N-body codes (cosmological, planetary) use high-order symplectic or mixed-variable integrators exploiting the near-integrable Kepler structure (Level A; src: [D02-B38]; [D02-B48]; → D31/D42).

### 9.5.3 Perturbation theory in computational celestial mechanics

Semi-analytical methods (analytical theory + numerical correction) are faster than pure numerical integration for long-term orbital evolution — used in asteroid dynamics, exoplanet stability, and mission design (Level A; src: [D02-B13]; [D02-B34]; → D31/D42).

---

## Worked Example 9.1 — Orbital period from Lagrangian mechanics

We verify Kepler's third law via action–angle variables — the classical mechanics prediction that underlies ephemeris computation.

**System.** Satellite in circular orbit at $r=7.00\times10^6\,\mathrm{m}$ around Earth ($GM=3.986\times10^{14}\,\mathrm{m^3/s^2}$), mass $m=100\,\mathrm{kg}$.

**Angular frequency.** For circular orbit, centripetal = gravity: $m\omega^2 r=GMm/r^2$, so $\omega=\sqrt{GM/r^3}$. Numerically: $r^3=(7.00\times10^6)^3=3.43\times10^{20}\,\mathrm{m^3}$; $GM/r^3=3.986\times10^{14}/3.43\times10^{20}=1.162\times10^{-6}\,\mathrm{s^{-2}}$; $\omega=\sqrt{1.162\times10^{-6}}=1.078\times10^{-3}\,\mathrm{rad/s}$.

**Period.** $T=2\pi/\omega=2\pi/(1.078\times10^{-3})=5828\,\mathrm{s}=1.62\,\mathrm{h}$.

**Kepler's third law check.** $T^2=3.395\times10^7\,\mathrm{s^2}$; $a^3=r^3=3.43\times10^{20}\,\mathrm{m^3}$; $T^2/a^3=9.90\times10^{-14}\,\mathrm{s^2/m^3}$. The theoretical value: $T^2/a^3=4\pi^2/(GM)=4\pi^2/(3.986\times10^{14})=9.90\times10^{-14}\,\mathrm{s^2/m^3}$ ✓ — exact agreement (Level A; src: [D02-B21]; [D02-B22]; [D02-B13]).

**Unit check.** $[GM/r^3]=(\mathrm{m^3/s^2})/\mathrm{m^3}=\mathrm{s^{-2}}$ ✓; $\omega$ in rad/s (radian dimensionless) ✓; $T$ in s ✓.

---

## Figure 9.1 — Schematic: perturbation methods pipeline

**Description for the plate/figure file.** A flowchart showing the hierarchy of perturbation methods applied to a near-integrable system $H=H_0(I)+\varepsilon H_1(I,\varphi)$. *Top:* exact integrable $H_0$ with tori. *Middle:* canonical perturbation theory (Hori–Deprit–Lie) removes angle-dependent terms order-by-order, producing $H=H_0(I)+\varepsilon\bar H_1(I)+\cdots$; averaged system shown as smooth tori. *Bottom:* where perturbation fails — resonances (small divisors), separatrix crossing, chaos (→D49). Side annotations list applications: celestial mechanics (D31), molecular dynamics (D42), plasma physics (D27), quantum perturbation theory (D20). Intended to show that the same mathematical machinery (§10.1, §10.4) serves all these domains — the unity of analytical mechanics.

---

## SESSION CONTINUITY RECORD

```
INSTALLMENT:          PHYS-D02-Inst-09.md (Parts 8 & 9 COMPLETE)
VERSION:              1.8
DATE:                 2026-11-24
SECTIONS COMPLETED THIS INSTALLMENT:
  Part 8 Experimental Foundations — §8.1 nature of evidence
      (formal framework, indirect confirmation, precision tests);
      §8.2 historical anchors (Kepler's laws, Foucault pendulum,
      Cavendish G, spectroscopy/Bohr–Sommerfeld); §8.3 modern
      context (lunar laser ranging, ephemerides, spectroscopy/MD
      benchmarks, atom interferometry →D44, torsion balance →D01);
      §8.4 measurement & uncertainty (classical vs quantum limits,
      reproducibility) — PART 8 COMPLETE
  Part 9 Applications & Technology — §9.1 celestial mechanics
      (perturbation methods, lunar theory, spacecraft, Kirkwood
      gaps, spin-orbit, Lidov–Kozai); §9.2 molecular/atomic
      (MD, normal modes/spectra →D19, action–angle in QC →D20,
      molecular symmetry); §9.3 engineering/control (robotics
      Lagrangian, vehicle nonholonomic, vibration/modal/gyroscopic,
      optimal control/Pontryagin intro); §9.4 field theory &
      modern physics (field Lagrangians →D21, canonical
      quantization →D20, path integrals →D20/21, GR Hamiltonian
      →D17); §9.5 computational (variational/symplectic
      integrators →D42, MD/N-body codes, perturbation in
      computational celestial mechanics) — PART 9 COMPLETE
REMAINING SECTIONS:    Part 10 (Advanced & Specialized — the
                       domain's largest remaining part: canonical
                       transformations advanced, action–angle
                       advanced, integrable systems advanced,
                       perturbation theory advanced, HJ advanced,
                       constrained dynamics advanced, geometric
                       mechanics advanced, special topics), Parts
                       11–15 per TOC.
APPROXIMATE WORD COUNT: ~39,245 cumulative (~54% of 75,000 target)
SOURCES CONSULTED:     Lagrange 1788; Hamilton 1833–35; Jacobi 1866;
                       Noether 1918; Dirac 1950/1964; Poincaré
                       1892–99; KAM originals; Hori 1966; Deprit
                       1969; Whittaker 1937; Goldstein–Poole–Safko
                       2002; Landau–Lifshitz 1976; Arnold 1989;
                       Abraham–Marsden 1978; Marsden–Ratiu 1999;
                       Gelfand–Fomin 2000; Lichtenberg–Lieberman
                       1992; Hairer–Lubich–Wanner 2002; McDuff–
                       Salamon 1998; Drazin 1992; Strogatz 2015;
                       Littlejohn 2004; Cushman–Bates 1997;
                       Mishchenko–Fomenko 1978; plan/BIBLIOGRAPHY.md
                       [D02-B1–B55]
EQUATIONS DOCUMENTED:  minimal-coupling L (recap); ω_c=qB/m;
                       v_d=E×B/B²; guiding-center drift; adiabatic
                       invariants (pendulum, magnetic moment);
                       Duffing frequency shift; Runge–Lenz vector;
                       Kepler third law T²/a³=4π²/GM; orbital period
                       T=5828 s at r=7.0e6 m; variational integrator
                       discrete EL; symplectic integrator structure
                       preservation; Pontryagin maximum principle
                       (stated)
IMPORTANT CONCEPTS ESTABLISHED: PARTS 8 & 9 COMPLETE — nature of
                       evidence for analytical mechanics (formal,
                       indirect, correspondence); historical
                       experimental anchors; modern experimental
                       context; measurement/uncertainty in classical
                       mechanics; celestial mechanics applications;
                       molecular/atomic applications; engineering/
                       control applications; field-theory bridge;
                       computational applications (variational/
                       symplectic integrators)
CROSS-REFERENCES CREATED: D01, D03, D04, D05, D11, D16, D17, D19, D20,
                       D21, D27, D31, D35, D42, D44, D49
UNRESOLVED RESEARCH QUESTIONS: Chetaev-vs-vakonomic boundary (Level C,
                       carried); Liouville attribution flag (carried);
                       optimal-control citation gap (Pontryagin not
                       in bibliography — flagged for Part 15).
KNOWN ERRORS REQUIRING REVIEW: none new. Kepler third-law numerical
                       check verified: T²/a³=9.90e-14 s²/m³ matches
                       4π²/GM ✓.
EXACT NEXT GENERATION TASK: Write PHYS-D02-Inst-10.md — Part 10
                       (Advanced & Specialized Topics, 9,000 w —
                       the domain's advanced core). Ch 10.1
                       canonical transformations advanced
                       (infinitesimal/Lie series, Deprit–Hori,
                       mixed-variable symplectic maps Cary–Brizard,
                       higher-order canonical perturbation, Birkhoff/
                       resonant normal forms, integrability link);
                       Ch 10.2 action–angle advanced (construction
                       via W, global vs local, monodromy, singularities
                       focus-focus, semiclassical quantization,
                       celestial applications); Ch 10.3 integrable
                       systems advanced (Liouville–Arnold proof,
                       noncommutative/Mishchenko–Fomenko, superintegrable
                       Runge–Lenz, Stackel separation, Lax pairs/
                       Toda, KAM foundations statement); Ch 10.4
                       perturbation advanced (Lie transforms/Deprit,
                       averaging higher-order, adiabatic invariants
                       higher-order, secular theory, small divisors/
                       divergence, Melnikov intro); Ch 10.5 HJ
                       advanced (complete integrals, curvilinear
                       separability, Stackel conditions, WKB, HJ for
                       constrained systems); Ch 10.6 constrained
                       dynamics advanced (singular Lagrangians,
                       Ostrogradsky theorem, Dirac–Bergmann primary/
                       secondary, first/second class, Dirac bracket,
                       gauge orbits, applications, nonholonomic
                       Chetaev/vakonomic); Ch 10.7 geometric
                       mechanics advanced (symplectic manifolds/
                       Darboux, Lagrangian submanifolds, momentum
                       maps/cotangent reduction, Poisson geometry/
                       symplectic groupoids, contact geometry, discrete
                       mechanics); Ch 10.8 special topics (Routhian,
                       time-dependent H/contact, dissipative Rayleigh,
                       parametric systems, hidden symmetries,
                       mechanics on Lie groups/Euler–Poincaré). This
                       is large — may need splitting across Inst-10
                       and Inst-11. Include ≥1 worked example
                       (suggest first-order canonical perturbation of
                       pendulum or Hori–Deprit generating function
                       computation) and ≥1 textual figure.
```
