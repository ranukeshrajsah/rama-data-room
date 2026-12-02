---
title: MATHEMATICAL PHYSICS
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D03-mathematical-physics/installments/PHYS-D03-Inst-15.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D03
department: "I — Foundations of Physics"
domain_number: 03
domain_title: Mathematical Physics
version: 2.4
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "3,475 (wc -w, this installment; cumulative 77,188 per verified wc -w totals)"
completion_status: "IN PROGRESS — Installment 15 of ~30 (see continuity record)"
academic_level: Graduate / research monograph
prerequisite_knowledge: "Parts 1–7 complete (all machinery, frameworks, equation archive, problem archetypes)"
---
# MATHEMATICAL PHYSICS

```
DOCUMENT ID:            PHYS-D03
DEPARTMENT:             I — Foundations of Physics
DOMAIN NUMBER:          03
DOMAIN TITLE:           Mathematical Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                2.4
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      3,475 (wc -w, this installment; cumulative 77,188 per verified wc -w totals)
COMPLETION STATUS:      IN PROGRESS — Installment 15 of ~30 (see continuity record)
ACADEMIC LEVEL:         Graduate / research monograph
PREREQUISITE KNOWLEDGE: Parts 1–7 complete (all machinery, frameworks, equation archive, problem archetypes)
PRIMARY SUBJECTS        Validation of mathematical physics; applications: acoustics, optics, electromagnetics, MEMS, signal processing, quantum chemistry, inverse imaging, plasma/geophysics, QFT formalism
RELATED DOMAINS        PHYS-D01, PHYS-D02, PHYS-D04, PHYS-D08, PHYS-D09, PHYS-D10, PHYS-D11, PHYS-D12, PHYS-D14, PHYS-D16, PHYS-D17, PHYS-D18, PHYS-D19, PHYS-D20, PHYS-D21, PHYS-D26, PHYS-D36, PHYS-D41, PHYS-D42
MATHEMATICAL REQUIREMENTS: All of Parts 4–7; numerical methods awareness
EXPERIMENTAL REQUIREMENTS: Survey-level awareness of validation experiments (acoustics, spectroscopy, scattering)
PRIMARY SOURCES        Morse–Feshbach; Arfken; Boas; Riley; Bender–Orszag; Olver 1974; DLMF; Courant–Hilbert; Bateman project
SECONDARY SOURCES      Evans; John; Strauss; Reed–Simon; Andrews–Askey–Roy; Drazin–Johnson; Ablowitz–Clarkson; Ladyzhenskaya; Temam
KNOWN LIMITATIONS:      Installments 16–30 pending; Part 3 residual (§3.8) optional pending audit; Parts 10–15 pending; applications at survey level (domain depth → cited D-domains)
NEXT INSTALLMENT:       PHYS-D03-Inst-16.md (Part 10 Ch. 19 — advanced topics: integrable systems, Painlevé, inverse problems, spectral geometry, microlocal, advanced asymptotics, singular perturbation, catastrophe theory, elliptic functions research level, open programs)
```

**Installment:** 15 · **Parts covered:** Part 8 Ch. 17 — experimental foundations & measurement (§17.1–17.6); Part 9 Ch. 18 — applications & technological implementations (§18.1–18.10) · **Evidence classification:** Claims tagged Level A–E per MASTER_DIRECTIVE §7; source classes per standards addendum S2.

**Editorial note on method.** Parts 4–7 built and cataloged the machinery; Parts 8–9 ask the two questions every methods discipline must answer: *how do we know it works?* (Part 8 — validation) and *what is it good for?* (Part 9 — applications). The honest answer to the first is unusual: mathematical physics has no direct experiments — its "experiments" are physical problems whose solutions are independently known (acoustic eigenfrequencies of measured rooms, spectral lines of atoms, scattering cross sections), plus numerical experiments with convergence studies (→ D42). The second is a survey of where the machinery earns its keep across the corpus — acoustics, optics, electromagnetics, MEMS, signal processing, quantum chemistry, inverse imaging, plasma/geophysics, and QFT formalism — each section pointing to the domain treatise that owns the physics while D03 owns the mathematics. All citation keys `[D03-Bnn]` resolve against `plan/BIBLIOGRAPHY.md`.

---

# PART 8 — EXPERIMENTAL FOUNDATIONS & MEASUREMENT

# Chapter 17 — How Mathematical Physics Is Validated

## 17.1 The nature of evidence for a methods discipline

**No direct experiments.** Unlike physics domains that own phenomena (D02 mechanics owns falling bodies; D11 electromagnetism owns circuits), mathematical physics owns *methods* — its claims are mathematical theorems (existence, uniqueness, spectral properties, asymptotic formulas) that are either proved or not. The empirical question is therefore different: *does the mathematics correctly describe physical systems when applied?* — a question answered by applying the methods to physical problems with independently known answers. Level A as methodology.

**Three validation channels.** (i) **Physical validation**: apply the formalism to a real system and compare with measurement — eigenfrequencies of a measured room, spectral lines of hydrogen, scattering cross sections of nuclei (§17.2–17.3). (ii) **Numerical validation**: solve the same problem by independent numerical methods and check convergence — manufactured solutions (problems with known exact answers used to test codes), mesh-refinement studies, conservation-law checks (→ D42). (iii) **Internal consistency**: exactly solvable cases (harmonic oscillator, infinite well, free particle) calibrate approximations — the WKB method is exact for the oscillator, wrong for it would signal a bug (§9.11). The three channels are complementary: physical validation tests the *model*, numerical tests the *algorithm*, internal consistency tests the *implementation*. Level A [D03-B23], [D03-B42-note].

## 17.2 Historical validations

**Acoustics of rooms and churches.** The eigenmode theory of §16.1 was validated by direct measurement: Helmholtz's 19th-century work on organ pipes and resonance (the Helmholtz resonator — a bottle whose resonance frequency f = (c/2π)√(A/(Vl) for neck area A, cavity volume V, neck length l — is a worked application of the Helmholtz equation in the compact limit; Level A [D03-B56]) and the modern measurement of room modes (standing waves in enclosures measurable with a single microphone and a swept sine — the eigenfrequencies predicted by rectangular-room formulas f_{nml} = (c/2)√((n/Lx)²+(m/Ly)²+(l/Lz)²) match measurements to within a few percent for rigid-walled rooms, deviations due to absorption and non-rectangularity → D10). Level A for the physics; Level B for the historical details → D10.

**Fraunhofer diffraction.** The wave-optics prediction of far-field diffraction patterns (Fourier-transform relation between aperture and far field — the Fraunhofer pattern is |FT of aperture|², a direct consequence of the Helmholtz Green's function in the far zone → D14) was validated by exact agreement with measured intensity patterns — the Bessel-function ring pattern of a circular aperture (Airy rings, §8.3's functions appearing in optics) is a textbook-precision confirmation of wave theory. Level A [D03-B22], [D03-B51].

**Spectral lines.** The Balmer/Rydberg formula E_n = −13.6 eV/n² (§8.7) predicts hydrogen's spectral lines to ~10⁻⁸ relative accuracy (the Lamb shift — QED correction → D20/D19); the agreement between the special-function solution of the Schrödinger equation and measured wavelengths is the most precise validation in all of physics — *mathematical physics' equations predict nature's numbers to eight decimal places*. Level A [D03-B30].

## 17.3 Modern validations

**Whispering-gallery modes.** Acoustic and optical whispering-gallery modes (waves trapped near a curved boundary by continuous total internal reflection / grazing incidence — the morphology-dependent resonances of spheres and microtoroids) have eigenfrequencies predicted by asymptotic theory (the WKB quantization on a circle: ω ≈ (c/a)(l + ½ + β(l/2)^{1/3}) with β an Airy-zero constant — the Airy-function corrections of §8.3 give the mode positions to high accuracy; measured Q-factors exceed 10¹⁰ in optical microresonators → D14/D15). Level A for the mathematics; Level B for the experimental specifics → D14/D15.

**Acoustic black holes.** Structured surfaces with thickness/profile designed so that wave speed → 0 (the "acoustic black hole" — a wedge with power-law thickness h(x) ∝ x^m making the local wave speed vanish at the tip) absorb incident waves with near-perfect efficiency over a broad band — a direct application of the WKB connection formulas and the geometric-optics ray picture (§9.4–9.6): rays are trapped and never return, the analogue of a black-hole event horizon for sound (→ D10/D08-adjacent; Level B for experimental status — demonstrated in laboratory settings, not yet deployed technology).

**Precision spectroscopy and neutron scattering.** The Rydberg formula's successors (two-photon spectroscopy, frequency combs → D19) test QED to 12 significant figures; neutron scattering lengths (the bound-state scattering lengths tabulated for every element — the Fermi pseudopotential −(2πℏ²/m)a_sδ(r) whose Fourier transform is constant, giving isotropic scattering → D20/D41) are measured to ~0.1% and used as standards in neutron optics. Level A for the methods' precision; Level B for current experimental status.

**Photonic crystals.** The band-structure mathematics of §8.11 (Mathieu equation → Bloch's theorem → allowed bands and forbidden gaps) predicts photonic bandgaps in periodic dielectric structures — materials that forbid light propagation in frequency ranges, verified by transmission measurements (→ D14/D26); the same mathematics describes electron bands in solids (→ D26) — *one equation, two physical realizations, both experimentally confirmed*. Level A [D03-B43], [D03-B51]; Level A for the physics → D26/D14.

## 17.4 Numerical experiment as verification

**Methodology.** Numerical solutions of PDEs are verified by: (i) **manufactured solutions** — pick a smooth u_exact, compute the source term f = Lu_exact, solve Lu = f numerically, and compare — the error must decrease at the theoretical rate (order of accuracy test); (ii) **mesh-refinement studies** — halve the mesh spacing and check the error decreases as h^p for the expected order p; (iii) **conservation checks** — energy, momentum, charge, entropy must be conserved to machine precision or the scheme's order; (iv) **benchmark comparisons** — against analytic solutions (the special functions of Ch. 8) or established benchmarks (DLMF test cases → D42). Level A as methodology [D03-B42-note]; the domain D42 owns the numerical details.

**The role in mathematical physics.** Numerical experiment is the *third leg* of the stool alongside proof and physical measurement: it can falsify conjectures (a claimed theorem failing numerically is a red flag), guide proofs (numerical evidence for spectral conjectures), and explore regimes where analysis is impossible (turbulence, quantum chaos → D20/D42). The discipline's epistemics: numerical results are evidence, not proof — they guide but do not establish. Level A.

## 17.5 Error structure of asymptotic approximations

**When WKB fails and how we know.** The WKB approximation (§9.5–9.6) fails at: turning-point coalescence (double wells — the two turning points merge, Airy connection breaks down → Pearcey-type uniform approximations needed, §19.6), near-degenerate levels (tunneling splits them exponentially — WKB misses the splitting), and classically chaotic systems (no global action-angle variables — the EBK quantization is approximate at best). The experimental signature of WKB failure: energy levels deviate from Bohr–Sommerfeld predictions by more than the expected O(ℏ²) correction — measurable in molecular spectroscopy (→ D18) and in microwave billiard experiments (→ D20). Level A [D03-B23], [D03-B24]; Level B for the experimental specifics.

**Optimal truncation and beyond-all-orders.** The divergent asymptotic series of §9.1/§9.11 have optimal truncation error ~e^{−S/ℏ}-type — exponentially small but nonzero; detecting these residuals experimentally (e.g., tunneling splittings in microwave cavities → D20) is a direct probe of beyond-all-orders physics. Level A [D03-B23], [D03-B24].

## 17.6 Reproducibility and standards

**DLMF as reference standard.** The NIST Digital Library of Mathematical Functions [D03-B51] is the authoritative computational reference — every special function's values, zeros, and asymptotics are tabulated to ~20 digits and independently verified; it is the "periodic table" against which all implementations are checked. Software libraries (mpmath, SciPy, GSL, Mathematica) are validated against DLMF values; inter-library comparisons at the 10⁻¹⁴ level are routine → D42. Level A [D03-B51].

**NIST and inter-laboratory comparisons.** NIST maintains standard reference data (physical constants, spectral lines, scattering lengths) used to calibrate instruments worldwide; inter-laboratory comparisons of special-function evaluation (e.g., the periodic "special functions" comparisons organized through the CWI/ACM communities) verify that different implementations agree — the metrological infrastructure that makes precision physics possible. Level A [D03-B51]; Level B for the comparison-program details (bibliography gap — no dedicated metrology reference in BIBLIOGRAPHY; flag for Part 15).

---

# PART 9 — APPLICATIONS & TECHNOLOGICAL IMPLEMENTATIONS

# Chapter 18 — Where the Machinery Earns Its Keep

*Scope note:* this chapter is a survey — each application section states the mathematical problem, the D03 machinery used, and the domain treatise that owns the physics. Depth is deferred to the cited domains.

## 18.1 Acoustics and vibration

Room acoustics (eigenmode analysis of enclosures → D10), structural vibration (modal analysis of buildings/bridges — the eigenvalue problem of §16.1 with damping → D08), sonar (rangefinding via arrival times = domain-of-dependence checks, Problem 16.10; beamforming = array signal processing → D10/D42), and musical acoustics (string harmonics vs drum inharmonics — the spectral fingerprint of geometry → D10/D14-adjacent). The mathematical core: eigenfunction expansions, Green's functions for rooms, and the wave equation's geometric-optics limit. Level A for the mathematics; → D10/D08 for physics.

## 18.2 Optics and photonics

Diffraction (Fraunhofer/Fresnel integrals — Fourier optics → D14), fiber modes (weakly guiding approximation → LP modes from the scalar wave equation → D14/D15), laser resonators (Fox–Li round-trip matrix analysis = geometric-optics stability → D14), holography (interference + Fourier reconstruction → D14), and metamaterial design (effective-medium homogenization → D26). The mathematics: Helmholtz equation, Fourier optics, WKB in graded-index media, band-structure theory of photonic crystals (§8.11 → D14/D26). → D14/D15.

## 18.3 Electromagnetics

Antenna theory (Mie series for spherical scatterers — the exact solution of §16.5's scattering problem for a dielectric sphere → D11/D12; physical-optics approximation = Kirchhoff integral → D12), waveguides (mode decomposition in hollow pipes — Bessel-function modes §8.2 → D12), EMC (crosstalk = coupled transmission lines → D12), and plasma-wave interactions (→ D36). The mathematics: vector Helmholtz, Mie coefficients, dyadic Green's functions. → D11/D12.

## 18.4 MEMS/NEMS and microscale devices

Eigenfrequency design (resonator dimensions set by the eigenvalue problem — the "lab-on-chip" mechanical filters → D26-adjacent), stiction (adhesion at contact — surface-force balance → D26), squeeze-film damping (gas-film lubrication — the Reynolds equation, a degenerate parabolic PDE → D26/D08-adjacent). The mathematics: scaled eigenvalue problems, lubrication approximation (asymptotic reduction → §9), contact mechanics. → D26.

## 18.5 Signal processing and communications

Fourier/Laplace operational methods (filter design = transfer-function pole placement → §7.3), spectral estimation (periodogram/Welch = DFT applications → D42), wavelets (time-frequency localization beyond Fourier → D42), and channel equalization (deconvolution = inverse filtering → D42). The mathematics: transform theory of Ch. 7, sampling theorem (Nyquist — the Fourier dual of bandlimiting), uncertainty principles (§9.4's stationary-phase connection to Heisenberg → D20). → D42.

## 18.6 Quantum chemistry and atomic/molecular structure

Hartree–Fock equations (the nonlinear eigenvalue problem for molecular orbitals — a mean-field reduction of the many-body Schrödinger equation → D18/D19/D26), basis-set methods (expansion in Gaussian/Laguerre-type orbitals — the special functions of Ch. 8 as computational basis → D26), density-functional theory (Kohn–Sham equations — an effective single-particle problem → D18/D19). The mathematics: spectral theory of self-adjoint operators (Ch. 10), variational principles (Ch. 12), asymptotic analysis of electron correlation. → D18/D19/D26.

## 18.7 Inverse imaging and tomography

Radon transform (line integrals → X-ray CT reconstruction — the Fourier-slice theorem connects projections to the 2D Fourier transform → D41), EIT/Calderón problem (recover conductivity from boundary voltage measurements — the inverse problem whose stability is logarithmic, a Millennium-adjacent open problem → Part 10 §19.3), and seismic tomography (travel-time inversion → D36/D37). The mathematics: integral transforms (Ch. 7), ill-posed inverse problems (Hadamard's criteria §4.2 — inverse problems are *the* canonical ill-posed problems), regularization. → D41.

## 18.8 Plasma and geophysical wave problems

MHD waves (Alfvén, magnetosonic, slow modes — the eigenmodes of the ideal-MHD equations linearized about equilibrium → D36), seismic waves (P/S body waves + surface waves — the elastodynamic wave equation with layered media → D36/D37), and atmospheric wave propagation (gravity waves, Rossby waves → D36). The mathematics: hyperbolic systems (§5), eigenmode decomposition in stratified media (Airy-type turning points in the atmosphere/ocean — the "ducting" of sound in the ocean is a turning-point phenomenon → D36). → D36/D37.

## 18.9 QFT formalism usage

Distributions on Fock space (field operators are operator-valued distributions — the Wightman axioms make this precise → D21), propagators (the Green's functions of Ch. 6 in relativistic form — Feynman propagator = time-ordered Green's function → D21), and Feynman diagrams as distributions (each diagram is a distribution-valued integral — the ultraviolet divergences are distribution singularities requiring renormalization, the physical descendant of §10.2's no-product theorem → D21). The mathematics: distribution theory (Ch. 10), spectral theory, asymptotic analysis of Feynman integrals (dimensional regularization → D21/D42). → D21.

## 18.10 Future applications

Metamaterials math (effective-medium theory, transformation optics — designing materials by coordinate transformations → D26/D14), topological wave physics (topologically protected edge states — the band theory of §8.11 with topology → D26/D14), quantum simulation verification (using quantum simulators to test many-body physics — the mathematical problem of certifying quantum advantage → D20/D42), and AI-for-science (machine-learned surrogates for PDE solutions — the mathematical question of when learned models preserve the conservation laws and symmetries of Ch. 11–12 → D42). Level B for the forward-looking claims (emerging areas, Level C/D epistemics flagged).

**Synthesis of Parts 8–9.** The validation chapter (17) established that mathematical physics earns confidence through physical problems, numerical benchmarks, and exactly solvable calibrations — not through direct experiment; the applications chapter (18) surveyed ten domains where the machinery is load-bearing, each deferring physics to its domain treatise while D03 owns the mathematics. The pattern across all ten: the same small set of tools (spectral theory, Green's functions, transforms, special functions, asymptotics, symmetry) recurs — the machinery of Part 4 is genuinely universal. All citation keys `[D03-Bnn]` resolve against `plan/BIBLIOGRAPHY.md`.

**Figure 18.1 (described).** A "validation-and-application" two-panel figure. Panel (a): the three-legged validation stool — physical validation (room-mode measurement photo-style schematic with microphone and spectrum), numerical validation (convergence plot error vs mesh size h on log-log with slope p), internal consistency (harmonic-oscillator WKB exactness checkmark); caption "three channels: model, algorithm, implementation." Panel (b): an application map — ten domain icons arranged around a central hub labeled "Part-4 machinery," each connected by arrows naming the tool used (e.g., optics→Helmholtz+Fourier, MEMS→eigenvalue+lubrication, QFT→distributions+propagators); the recurring tools highlighted in a legend. The figure visualizes the chapter's thesis: one toolkit, many applications, three validation channels.

---

## SESSION CONTINUITY RECORD (Installment 15)

```
CURRENT DEPARTMENT:    I — Foundations of Physics
CURRENT DOMAIN:        03 — Mathematical Physics
CURRENT DOCUMENT ID:   PHYS-D03
CURRENT PART:          8+9 — Experimental Foundations & Applications
                       (Ch. 17–18 — complete this installment)
CURRENT CHAPTER:       Ch. 17 complete; Ch. 18 complete
COMPLETED SECTIONS:    Ch.17 §17.1 three validation channels
                       (physical/numerical/internal-consistency)
                       + methods-discipline epistemics;
                       §17.2 historical validations — room/
                       church acoustics eigenmodes (rectangular
                       formula + few-% agreement), Helmholtz
                       resonator f=(c/2π)√(A/Vl), Fraunhofer
                       diffraction = FT of aperture (Airy rings
                       §8.3), spectral lines Rydberg 1e-8
                       precision (Lamb shift →D20); §17.3
                       modern — whispering-gallery modes
                       (WKB+Airy corrections, Q>1e10), acoustic
                       black holes (WKB connection/ray trapping,
                       Level B status), precision spectroscopy/
                       neutron scattering lengths (Fermi
                       pseudopotential −(2πℏ²/m)a_sδ →D20/D41),
                       photonic crystals (Mathieu→Bloch bands
                       §8.11 verified →D14/D26); §17.4 numerical
                       verification — manufactured solutions,
                       mesh refinement h^p, conservation checks,
                       DLMF benchmarks →D42, evidence-not-proof
                       epistemics; §17.5 asymptotic error
                       structure — WKB failure modes
                       (coalescing turning points, near-
                       degenerate tunneling splitting, chaos),
                       experimental signatures in molecular
                       spectroscopy/microwave billiards, optimal
                       truncation residuals →D20; §17.6
                       reproducibility — DLMF [B51] as standard,
                       inter-library 1e-14 comparisons, NIST
                       reference data, metrology bibliography
                       gap flagged. Ch.18 §18.1–18.10 survey:
                       acoustics/vibration/sonar (eigenmodes,
                       Green's rooms, array beamforming →D10/D08);
                       optics/photonics (diffraction FT, fiber
                       LP modes, Fox–Li resonators, holography,
                       metamaterials →D14/D15/D26); electromag-
                       netics (Mie series, physical optics,
                       waveguide Bessel modes, EMC →D11/D12);
                       MEMS/NEMS (eigenfrequency design,
                       stiction, squeeze-film Reynolds eq →D26);
                       signal processing (transfer functions,
                       spectral estimation, wavelets, equalization,
                       sampling/Nyquist →D42); quantum chemistry
                       (Hartree–Fock nonlinear eigenproblem,
                       Gaussian/Laguerre basis sets, DFT
                       Kohn–Sham →D18/D19/D26); inverse imaging
                       (Radon/CT Fourier-slice, EIT/Calderón
                       logarithmic stability, seismic tomography
                       →D41/D36); plasma/geophysical waves
                       (MHD modes, seismic P/S/surface, gravity/
                       Rossby waves, ocean ducting=turning points
                       →D36/D37); QFT formalism (operator-
                       valued distributions Wightman, Feynman
                       propagator=time-ordered Green's fn,
                       Feynman diagrams=distribution integrals,
                       UV divergences→renormalization →D21);
                       future (metamaterials transformation
                       optics, topological wave states, quantum
                       simulation certification, AI-for-science
                       conservation-law preservation →D42);
                       synthesis + Figure 18.1 two-panel
                       description.
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 10 Ch.19 advanced topics COMPLETE
                       SCOPE (§19.1–19.10): integrable systems
                       (Painlevé property, Lax pairs, solitons,
                       IST KdV/NLS/sG →D49); Painlevé transcendents
                       + isomonodromic deformations; inverse
                       problems (Calderón, Gel'fand inverse
                       spectral, uniqueness vs stability);
                       spectral geometry (Kac 1966 "hear the
                       shape", Weyl law, inverse spectral);
                       microlocal analysis intro (wavefront sets,
                       propagation of singularities, ψDOs);
                       advanced asymptotics (uniform beyond
                       WKB, coalescing saddles, Pearcey/caustic
                       integrals, hyperasymptotics/resurgence
                       statement); singular perturbation rigorous
                       status + homogenization; catastrophe
                       theory (Thom elementary catastrophes,
                       unfoldings, caustics/diffraction
                       catastrophes); elliptic integrals/
                       functions research level + theta/modular;
                       open research programs (NS regularity,
                       YM mass gap, quantum chaos math, inverse
                       uniqueness low regularity). Then Parts
                       11–15 (comparison, open problems,
                       reference archive, synthesis,
                       bibliography).
REMAINING SECTIONS (Part 3 residual): §3.8 special-functions concept
                       entry still optional pending audit
APPROXIMATE WORD COUNT: 3,475 (wc -w); cumulative
                       77,188 of 80,000 target
SOURCES CONSULTED:     Morse–Feshbach [B22]; Arfken [B19]; Boas
                       [B20]; Riley [B21]; Bender–Orszag [B23];
                       Olver 1974 [B24]; DLMF [B51]; Courant–
                       Hilbert [B06]; Bateman project [B14];
                       Whittaker–Watson [B07]; Andrews–Askey–Roy
                       [B43]; Evans [B27]; John [B28]; Strauss
                       [B29]; Reed–Simon [B30]; Drazin–Johnson
                       [B45]; Ablowitz–Clarkson [B42]; Calogero–
                       Degasperis [B48]; Ladyzhenskaya [B46];
                       Temam [B47]; Whittaker history [B56];
                       Gel'fand–Shilov [B11]; Schwartz [B10]
EQUATIONS DOCUMENTED:  Helmholtz resonator f=(c/2π)√(A/Vl);
                       rectangular room modes f_{nml}=(c/2)
                       √((n/Lx)²+(m/Ly)²+(l/Lz)²); Fraunhofer
                       =|FT(aperture)|²; Rydberg E_n=−13.6/n² eV;
                       WGM ω≈(c/a)(l+½+α(l/2)^{1/3}); Fermi
                       pseudopotential −(2πℏ²/m)a_sδ(r);
                       manufactured solution f=Lu_exact; h^p
                       convergence; WKB failure modes;
                       application-tool mapping table implicit.
IMPORTANT CONCEPTS ESTABLISHED: three validation channels
                       (physical/numerical/internal); methods-
                       discipline epistemics (theorems proved,
                       applications tested); historical
                       validations (Helmholtz/room modes/
                       Fraunhofer/Rydberg precision); modern
                       validations (WGM/acoustic black holes/
                       spectroscopy/neutron lengths/photonic
                       crystals); numerical verification
                       methodology; asymptotic error detection;
                       DLMF/NIST standards; ten application
                       domains each mapped to Part-4 tools +
                       domain treatise.
UNRESOLVED RESEARCH QUESTIONS: (carried) NS regularity; YM mass
                       gap; Calderón stability; inverse spectral;
                       low-regularity well-posedness; quantum
                       unique ergodicity; resurgence gap; NEW:
                       metrology/special-function comparison
                       bibliography gap flagged.
KNOWN ERRORS REQUIRING REVIEW: none in Inst-15; earlier
                       artifacts corrected pre-finalization
EXACT NEXT GENERATION TASK: Write PHYS-D03-Inst-16.md —
                       Part 10 Ch.19 ADVANCED TOPICS (§19.1–
                       19.10): integrable systems at research
                       level (Painlevé property as integrability
                       detector, Lax pairs, solitons KdV/NLS/sG,
                       IST as nonlinear Fourier →D49); Painlevé
                       transcendents + isomonodromic
                       deformations; inverse problems (Calderón
                       uniqueness/log-stability, Gel'fand
                       spectral, low-regularity frontier);
                       spectral geometry (Kac's drum question,
                       heat-kernel coefficients, inverse
                       spectral theory); microlocal analysis
                       intro (wavefront sets, propagation of
                       singularities, pseudodifferential ops —
                       Hörmander [B15] anchor); advanced
                       asymptotics (uniform expansions beyond
                       WKB, coalescing saddles Pearcey, hyper-
                       asymptotics/resurgence statement — Level
                       C/D care + bibliography gap); singular
                       perturbation rigorous status +
                       homogenization; catastrophe theory
                       (Thom's elementary catastrophes, universal
                       unfoldings, diffraction catastrophes —
                       Milnor [B44] + Arnold-not-in-bibliography
                       gap flagged); elliptic functions research
                       level + theta/modular forms intro;
                       open programs (NS, YM, quantum chaos,
                       inverse uniqueness). Target ~5.5k words —
                       the research-frontier chapter, Level
                       C/D claims explicitly flagged.
                       Then Parts 11–15 in Inst-17/18.
```