---
title: "PHYSICS DOMAIN 20 — QUANTUM MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D20-quantum-mechanics/installments/PHYS-D20-Inst-02.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D20
department: "IV — Modern Physics and Relativity"
domain_number: 20
domain_title: Quantum Mechanics
version: 1.1
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "100,000"
actual_word_count: "~5,700 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 2 (multi-volume; see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Linear algebra; complex numbers; differential equations;"
---
# PHYSICS DOMAIN 20 — QUANTUM MECHANICS

```
DOCUMENT ID:            PHYS-D20
DEPARTMENT:             IV — Modern Physics and Relativity
DOMAIN NUMBER:          20
DOMAIN TITLE:           Quantum Mechanics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.1
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      100,000
ACTUAL WORD COUNT:      ~5,700 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 2 (multi-volume; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Linear algebra; complex numbers; differential equations;
                        elementary Fourier analysis; classical mechanics (D01);
                        Hamiltonian formalism (D02); special relativity basics (D16)
PRIMARY SUBJECTS:       Quantum mechanics formalism, Hilbert space, operators,
                        exactly solvable systems, scattering, relativistic wave equations
RELATED DOMAINS:        PHYS-D01–D03, PHYS-D16, PHYS-D18–D19, PHYS-D21–D26,
                        PHYS-D44, PHYS-D49
MATHEMATICAL REQUIREMENTS: Functional analysis (Hilbert space, spectral theorem),
                        linear algebra, complex analysis, distributions, group theory (intro)
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES:        Planck 1900/01; Einstein 1905/1907; Bohr 1913; de Broglie 1924/25;
                        Heisenberg 1925; Born–Jordan 1926; Born–Heisenberg–Jordan 1926;
                        Schrödinger 1926; Born 1926; Dirac 1926/28/1930; von Neumann 1932;
                        EPR 1935; Bohr reply 1935; Bell 1964
SECONDARY SOURCES:      Sakurai–Napolitano; Shankar; Griffiths; Cohen-Tannoudji;
                        Landau–Lifshitz; Merzbacher; Jammer; Kragh; Mehra–Rechenberg;
                        Beller; Pais; Kuhn
KNOWN LIMITATIONS:      Installments 3–40 pending; Parts 4–15 incomplete;
                        interpretations and Bell analysis deferred to PHYS-D25;
                        second quantization/QFT deferred to PHYS-D21
NEXT INSTALLMENT:       PHYS-D20-Inst-03.md
```

**Installment:** 02 · **Parts covered:** Part 2 §§2.2–2.4 expanded to full depth; Part 3 §§3.1–3.6 complete · **Evidence classification:** Levels A–E marked where relevant.

**Coverage note.** Installment 01 compressed Part 2 §§2.2–2.4 into a bridge summary. This installment replaces that summary with the expanded historical treatment required by the plan: de Broglie matter waves and diffraction, matrix–wave equivalence, Dirac transformation theory, the Dirac equation, von Neumann's axioms, EPR/Bell as historical statements, second quantization and decoherence as boundary previews, and historical controversies. It then completes the terminology layer of Part 3, including the bridge concepts of Hilbert space, operator algebra, commutators, compatible observables, complete sets of commuting observables, and representation theory. No interpretation is adjudicated; measurement foundations remain owned by PHYS-D25.

---

# PART 2 — COMPLETE HISTORICAL DEVELOPMENT (EXPANDED §§2.2–2.4)


![PHYS-D20 Quantum Mechanics: Infinite square well eigenfunctions](assets/plots/square_well.png) <!-- asset:PHYS-D20-square_well.png -->
## 2.2 From the quantum hypothesis to matter waves

### 2.2.1 Planck's radiation law and the meaning of quantization

Planck's 1900–1901 work remains the cleanest example of a conservative solution becoming a revolutionary one. Facing the blackbody spectrum, he sought a formula interpolating between Wien's short-wavelength law and the Rayleigh–Jeans equipartition law. The decisive step was to treat the cavity oscillators as exchanging energy in finite units of size
\[
\varepsilon = h\nu, \qquad h = 6.62607015\times10^{-34}\ \mathrm{J\,s},
\]
with \(\nu\) the oscillator frequency in hertz [D20-B01]. In the mature formulation the oscillator energies occur in multiples \(E_n=n h\nu\), \(n=0,1,2,\ldots\); Planck's original 1900 derivation was thermodynamic and combinatorial, and later historiography has rightly resisted the simple story that he had already formulated modern photon theory [D20-B60].

The distinction matters physically. Planck quantized the *matter oscillators* or the allowed energy exchanges, while the electromagnetic field itself was still treated as a classical wave. Einstein's 1905 paper made the more radical move by treating radiation itself as composed of localized quanta [D20-B02]. Thus the term "quantum hypothesis" covers two historically distinct stages: Planck's discreteness of energy exchange and Einstein's particle hypothesis for light. Level A evidence supports the resulting spectrum; Level C applies to Planck's original interpretation as a merely formal device.

### 2.2.2 Einstein's light quanta and lattice vibrations

Einstein's 1905 paper *Über einen die Erzeugung und Verwandlung des Lichtes betreffenden heuristischen Gesichtspunkt* argued that light of frequency \(\nu\) consists of quanta of energy \(h\nu\), later called photons; the momentum associated with a light quantum is \(h\nu/c\) [D20-B02]. The photoelectric law followed naturally: an electron can be emitted only if \(h\nu\) exceeds the material work function \(\phi\), and the maximum kinetic energy is \(K_{\max}=h\nu-\phi\). Millikan's 1916 measurements verified the linear frequency dependence and measured \(h\) to about half a percent [D20-B19]. Compton scattering in 1923 supplied independent collision kinematics in which X-ray quanta behave as particles with energy and momentum [D20-B21].

Einstein's 1907 paper extended the quantum idea to solids. Treating lattice vibrations as oscillators with level spacing \(h\nu\), he showed that high-frequency modes freeze out at low temperature, producing the observed fall of specific heat below the classical Dulong–Petit value [D20-B03]. The quantitative refinement came later with Debye's continuum of vibrational modes, but the qualitative mechanism was Einstein's. This episode is important methodologically: quantization first appeared as a rule about allowed energies, not yet as a complete wave or operator theory.

### 2.2.3 Bohr's atom and the correspondence principle

Bohr's 1913 model combined Rutherford's nuclear atom with Planck's quantum. Electrons occupy stationary states with quantized angular momentum,
\[
mvr = n\hbar,\qquad n=1,2,3,\ldots,
\]
and radiate or absorb energy only in transitions satisfying
\[
h\nu_{mn}=|E_m-E_n|.
\]
The model reproduced the Balmer and Rydberg series quantitatively and predicted lines later observed in Pickering-series spectra [D20-B04]. Franck and Hertz provided a direct experimental check in 1914: electrons lose fixed amounts of energy in collisions with mercury atoms, exciting discrete atomic levels [D20-B20].

Two interpretive features must be kept distinct. First, Bohr's orbits are classical circular motions; there is no wavefunction, no superposition, and no operator algebra. Second, the **correspondence principle** was a heuristic requirement: quantum formulas should approach classical formulas at large quantum numbers. It guided construction of the new mechanics but was not a derivation of it. The actual classical bridge is Ehrenfest's theorem and wave-packet analysis in Part 7. The Bohr model is therefore a Level C semi-classical precursor, not quantum mechanics proper.

### 2.2.4 de Broglie matter waves and the wave–particle synthesis

De Broglie's 1924 thesis *Recherches sur la nature des quanta* proposed that matter has wave properties just as Einstein had proposed that light has particle properties [D20-B05]. A particle of momentum \(p\) is associated with a phase wave of wavelength
\[
\lambda = \frac{h}{p},\qquad k=\frac{2\pi}{\lambda}=\frac{p}{\hbar},
\]
where \(k\) is the wave number. The reduced wavelength is \(\bar\lambda=\hbar/p\); confusing \(\lambda\) with \(\bar\lambda\) is a common convention error.

For a Bohr orbit of radius \(r\), the standing-wave condition \(2\pi r=n\lambda\) gives
\[
p = \frac{nh}{2\pi r}=\frac{n\hbar}{r},
\]
or \(mvr=n\hbar\), reproducing Bohr's quantization rule geometrically. This was heuristic—de Broglie's wave was not yet a solution of a dynamical equation—but it identified the missing bridge: quantization could arise from boundary conditions on waves.

The decisive experimental confirmations came in 1927. Davisson and Germer scattered electrons from a nickel crystal and observed intensity maxima at angles satisfying the Bragg condition for de Broglie wavelengths [D20-B17]. Independently, G. P. Thomson passed electrons through thin foils and obtained ring diffraction patterns [D20-B18]. These experiments are Level A evidence for matter waves. Stern and Gerlach had already shown in 1922 that silver atoms in an inhomogeneous magnetic field split into discrete beams, direct evidence for space quantization later understood as spin-1/2 [D20-B16]. The wave–particle synthesis was therefore experimental before it was axiomatic: light showed particle properties, matter showed wave properties, and both were unified only by the formalism of 1925–1926.

## 2.3 Matrix mechanics, wave mechanics, and probability

### 2.3.1 Heisenberg's matrix mechanics

In September 1925 Heisenberg, convalescing on Heligoland, abandoned unobservable electron orbits and recast mechanics in terms of transition frequencies and intensities—the quantities actually present in spectra [D20-B06]. Born and Jordan recognized that the multiplication law for these quantities was matrix multiplication, producing a noncommutative algebra. In matrix mechanics, observables are represented by matrices, states by vectors, and energy eigenvalues by eigenvalues of the energy matrix. The correspondence principle became an algebraic rule: matrix elements reduce to classical quantities in the appropriate limit [D20-B07, B08].

The noncommutativity was not a defect but the mathematical origin of quantization and incompatibility. Canonical variables obeyed relations equivalent to
\[
[\hat x,\hat p]=i\hbar,
\]
so position and momentum could not simultaneously possess definite sharp values in the quantum sense. Heisenberg's 1927 uncertainty paper made this into a physical principle, later sharpened mathematically by Kennard and by the Robertson–Schrödinger theorem.

### 2.3.2 Schrödinger's wave mechanics

Schrödinger's four papers in *Annalen der Physik* introduced the wave equation now written schematically as
\[
i\hbar\frac{\partial\psi}{\partial t}=\hat H\psi,\qquad
\hat H=-\frac{\hbar^2}{2m}\nabla^2+V(\mathbf r)
\]
for a nonrelativistic particle [D20-B09]. For bound states, \(\hat H\psi=E\psi\) becomes an eigenvalue problem; requiring normalizable solutions quantizes \(E\). The equation reproduced the Bohr spectrum and gave continuous wavefunctions rather than discrete orbits.

Schrödinger initially interpreted \(\psi\) as a real matter wave, analogous to a classical field. That interpretation failed for scattering and for the statistical character of individual detection events. Born's 1926 scattering analysis replaced wave intensity with probability density: the probability of finding a particle in a volume element is proportional to \(|\psi|^2\,d^3x\) [D20-B11]. The Born rule is therefore a postulate of the formalism, not a theorem derived inside nonrelativistic quantum mechanics.

### 2.3.3 Equivalence of matrix and wave mechanics

Schrödinger's 1926 paper argued that matrix mechanics and wave mechanics are equivalent formulations of one theory [D20-B10]. The modern proof idea is representation theory. Matrix mechanics uses an abstract vector space with operators; wave mechanics uses functions on position or momentum space. A unitary transformation—most transparently the Fourier transform—maps position eigenstates to momentum eigenstates and converts operator kernels into integral kernels. Both formulations satisfy the same canonical commutation relations and produce the same spectra.

Dirac's 1926 transformation theory generalized this observation: changing representation is a change of basis in one abstract Hilbert space, not a change of physical theory [D20-B12]. Thus matrix mechanics and wave mechanics are not rival ontologies but two coordinate systems for the same mathematical structure. A detailed proof is deferred to the Installment 34 supplement; the conceptual point is fixed here.

### 2.3.4 Dirac transformation theory and the bra-ket formalism

Dirac's bra-ket notation made the abstract structure explicit. A state is a ket \(|\psi\rangle\), its dual is a bra \(\langle\psi|\), and the inner product \(\langle\phi|\psi\rangle\) supplies amplitudes and probabilities. Observables act as operators between states; matrix elements \(\langle a|\hat A|b\rangle\) are representation-dependent while the operator's spectrum is not [D20-B12, B14].

This formalism also clarified why different pictures—position, momentum, energy—are unitarily equivalent. The same abstract state can be expanded in any complete basis; the coefficients change, but probabilities and expectation values do not. Dirac's *The Principles of Quantum Mechanics* (1930) gave the canonical axiomatic presentation still used in graduate texts [D20-B14].

### 2.3.5 Experimental confirmation of the new mechanics

The experimental program of 1925–1927 tested three distinct predictions. First, matter-wave diffraction confirmed de Broglie's wavelength quantitatively [D20-B17, B18]. Second, Stern–Gerlach space quantization revealed discrete magnetic sublevels and, after spin theory matured, the two-valued nature of spin-1/2 [D20-B16]. Third, atomic spectra and scattering experiments tested the eigenvalue structure of Hamiltonians. These results moved quantum mechanics from a formal unification to an experimentally constrained theory. Detailed experimental methodology is reserved for Part 8.

## 2.4 Axiomatization, relativity, EPR/Bell, and modern boundaries

### 2.4.1 The Dirac equation and relativistic boundary

The Klein–Gordon equation relativized the Schrödinger equation but, read as a single-particle wave equation, produced negative probabilities and negative-energy solutions. Dirac's 1928 equation avoided the negative-probability problem by introducing a four-component spinor satisfying, in one common convention,
\[
\left(i\hbar\gamma^0\frac{\partial}{\partial t}
+i\hbar c\,\gamma^i\nabla_i-mc^2\right)\psi=0,
\]
with the metric and \(\gamma\)-matrix convention to be fixed in Part 6 [D20-B13]. The equation described spin-1/2 particles, predicted the correct leading magnetic moment, and made special relativity and quantum mechanics consistent at the single-particle level.

Its negative-energy solutions could not be dismissed within single-particle quantum mechanics. Hole theory and ultimately quantum field theory resolved them by treating antiparticles as excitations of the same field. The full treatment belongs to PHYS-D21; this treatise states the Dirac equation only at boundary level. Level B applies to the equation's empirical success; the field-theoretic completion is Level A within QFT but outside D20's scope.

### 2.4.2 von Neumann's axiomatic formulation

Von Neumann's *Mathematische Grundlagen der Quantenmechanik* (1932) placed quantum mechanics on Hilbert-space foundations [D20-B15]. States are rays—one-dimensional subspaces—in a complex Hilbert space; observables are self-adjoint operators; possible outcomes are spectral values; time evolution is a strongly continuous one-parameter unitary group generated by the Hamiltonian; measurement is represented by projection-valued spectral measures.

The book also contained a careful analysis of measurement. Von Neumann showed that if the apparatus is treated quantum mechanically, the composite system evolves unitarily into an entangled state; extracting a single outcome requires an additional rule. His conclusion was not that quantum mechanics is wrong but that the formalism does not by itself provide a universally accepted ontology of collapse. That issue is owned by PHYS-D25. Mathematical subtleties—unbounded operators, domains, self-adjoint extensions—are developed in Part 4 and the Installment 33 supplement.

### 2.4.3 EPR, Bohr's reply, and Bell's theorem

Einstein, Podolsky, and Rosen's 1935 paper asked whether the quantum-mechanical description of physical reality can be considered complete [D20-B22]. Their argument used an entangled two-particle state—now called the singlet state—schematically
\[
|\Psi^-\rangle=\frac{|\uparrow\downarrow\rangle-|\downarrow\uparrow\rangle}{\sqrt2}.
\]
A measurement on one particle allows a definite prediction for a correlated measurement on the distant particle. EPR argued that if quantum mechanics cannot assign definite values to both particles before measurement, then either the theory is incomplete or the assumption of locality must fail. They preferred incompleteness.

Bohr's reply rejected the EPR separation of system and apparatus [D20-B23]. In his view, the measured quantities are defined only within the whole experimental arrangement; one cannot combine results from mutually exclusive arrangements into a single classical picture. Historians continue to debate how much Bohr's complementarity resolved versus restated the problem [D20-B56, B57].

Bell's 1964 paper transformed the dispute into a testable mathematical statement [D20-B24]. For local hidden-variable theories satisfying factorizable joint probabilities, the CHSH combination of correlation functions obeys
\[
\left|E(a,b)-E(a,b')+E(a',b)+E(a',b')\right|\le 2,
\]
where \(a,a'\) and \(b,b'\) label alternative measurement settings. Quantum mechanics predicts violations for entangled states, reaching \(2\sqrt2\) for the ideal singlet in the CHSH configuration. This is the Bell-inequality statement only; derivations, experimental loopholes, and modern tests are deferred to PHYS-D25. The historical significance is that EPR's dilemma became quantitative rather than rhetorical.

**Figure 2.2 — EPR singlet and locality schematic.** Two particles separate to spacelike-separated regions. Alice chooses setting \(a\) or \(a'\), Bob chooses \(b\) or \(b'\). In a local hidden-variable model, each particle's outcome depends only on its local setting and shared hidden variables; in quantum mechanics, the singlet state predicts correlations violating the CHSH bound of 2. The figure labels outcomes \(\pm1\), settings, and the no-signaling direction; it does not depict a mechanism for collapse.

### 2.4.4 Second quantization, decoherence, and the modern era

Second quantization emerged because fixed-particle-number wavefunctions become inefficient when particle number changes. Photons in blackbody radiation, electrons in pair production, and phonons in solids required operators that create and annihilate quanta. The resulting Fock-space formalism—field operators, canonical commutation or anticommutation relations, and particle-number sectors—is the language of quantum field theory [D20-B14, B27]. It is previewed here only as a boundary: full development belongs to PHYS-D21, with condensed-matter applications in PHYS-D26–D30.

Decoherence is another boundary preview. When a quantum system interacts with an environment, correlations spread into environmental degrees of freedom; the reduced density matrix of the system loses interference terms in the pointer basis. This explains why macroscopic superpositions are not observed in practice, but it does not by itself select one outcome. Its role in measurement interpretations is reserved for PHYS-D25. The formalism is Level B; interpretive claims about solving the measurement problem remain Level D/E.

Modern quantum mechanics continues to be tested at extraordinary precision: atomic clocks, matter-wave interferometers, precision spectroscopy, and Bell tests probe different sectors of the theory [D20-B26, B50]. QED-level tests such as the electron magnetic moment and Lamb shift belong primarily to PHYS-D21/D22. AMO experiments belong to PHYS-D44; quantum-information applications to PHYS-D24. D20 supplies the nonrelativistic formalism and states boundary results without absorbing neighboring domains.

### 2.4.5 Interpretive labels and historical controversies

The formalism is Level A within its domain. Interpretations are not equivalent in evidential status:

- **Copenhagen/orthodox operational view** — Level C as a working practice: states are preparation procedures, observables are measurement procedures, and the projection rule is an axiom. It is not a single unique ontology.
- **Many-worlds** — Level D/E: a mathematically consistent proposal in which unitary evolution continues for all branches; it makes no distinct nonrelativistic prediction requiring new parameters, but its ontology is not empirically selected.
- **Bohmian/pilot-wave mechanics** — Level D/E: a deterministic hidden-variable theory reproducing nonrelativistic predictions in standard settings; its nonlocal ontology and extension to relativistic/QFT domains remain interpretive research.
- **QBism and relational views** — Level D/E: agent-centered or relation-centered reconstructions; useful for clarifying the formalism but not established as unique physical ontology.

Historical myths requiring correction include:

1. Planck did not announce the modern photon in 1900; he quantized energy exchange.
2. The Bohr model is a semi-classical precursor, not quantum mechanics.
3. Matrix mechanics and wave mechanics were not rival physical theories.
4. The Born rule is postulated, not derived from classical probability.
5. Uncertainty is not merely measurement clumsiness; the state-preparation and Robertson–Schrödinger readings must be distinguished.
6. Collapse is a formal rule, not an established physical mechanism.
7. EPR did not prove incompleteness; it posed a dilemma later made quantitative by Bell.
8. Bell's theorem does not rule out every hidden-variable theory—only the local factorizable class analyzed in D25.
9. Second quantization is not "quantizing twice"; it is the Fock-space formulation of variable particle number.
10. Correspondence is not a derivation; Ehrenfest's theorem is the actual bridge.

These corrections are consistent with Jammer, Kragh, Mehra–Rechenberg, Kuhn, Pais, and Beller [D20-B56–B62].

---

# PART 3 — FUNDAMENTAL CONCEPTS AND TERMINOLOGY

Part 3 fixes the working vocabulary of the treatise. The postulates will be stated in canonical form in Part 5; here each object is defined, given physical meaning, conditions of applicability, mathematical representation, an example, and its principal misconception. Interpretive questions are flagged but not adjudicated.

## 3.1 State vectors, rays, superposition, and state preparation

**Definition.** A pure quantum state is represented by a ket \(|\psi\rangle\) in a complex Hilbert space \(\mathcal H\). A Hilbert space is a vector space over \(\mathbb C\) equipped with an inner product \(\langle\phi|\psi\rangle\), linear in the second argument in the convention used here, and complete under the induced norm. Completeness means Cauchy sequences converge; it is what allows limits, spectral decompositions, and continuous bases. Physical states are actually **rays**: \(|\psi\rangle\) and \(e^{i\theta}|\psi\rangle\), \(\theta\in\mathbb R\), represent the same state because all probabilities depend on \(|\langle a|\psi\rangle|^2\).

**Physical meaning.** The state encodes all possible measurement statistics for the system. It is not a point in phase space and does not specify a trajectory. In position representation, \(\psi(x)=\langle x|\psi\rangle\); in momentum representation, \(\phi(p)=\langle p|\psi\rangle\). These are different coordinate descriptions of the same abstract vector.

**Superposition.** If \(|a\rangle\) and \(|b\rangle\) are orthonormal states, a generic normalized state is
\[
|\psi\rangle=\alpha|a\rangle+\beta|b\rangle,\qquad
|\alpha|^2+|\beta|^2=1.
\]
The complex numbers \(\alpha,\beta\) are probability amplitudes. Their relative phase is physical: changing \(\beta\to e^{i\phi}\beta\) leaves probabilities in the \(\{|a\rangle,|b\rangle\}\) basis unchanged but changes interference in other bases.

**Mixed versus pure states.** A pure state is a ray and can be written \(\rho=|\psi\rangle\langle\psi|\). A mixed state is an ensemble \(\rho=\sum_i p_i|\psi_i\rangle\langle\psi_i|\) with \(p_i\ge0\), \(\sum_i p_i=1\), and cannot generally be represented by a single ket. Mixed states are formalized in Part 10; the key distinction is that classical ignorance about which pure state was prepared is different from quantum superposition.

**State preparation.** Preparation is an operational procedure—filtering, cooling, a projective measurement, or controlled evolution—that selects a ray or ensemble. Conditions include isolation from uncontrolled interactions and enough control to specify the relevant degrees of freedom. Example: a spin-1/2 particle prepared as \(|+\rangle_z=(|\uparrow\rangle+|\downarrow\rangle)/\sqrt2\) has equal probabilities for \(S_z=\pm\hbar/2\), but the relative phase determines whether it is an eigenstate of \(S_x\) instead.

**Misconception.** A superposition is not a classical mixture. In a mixture, each member has one definite pure state; in a superposition, interference terms can appear in observables outside the chosen basis. Likewise, the global phase is unobservable; only relative phases matter.

## 3.2 Observables, self-adjoint operators, eigenvalues, and expectation values

**Definition.** An observable is a measurable quantity represented by a self-adjoint operator \(\hat A\) on \(\mathcal H\). For bounded operators, self-adjointness is equivalent to Hermiticity plus completeness of the domain; for unbounded operators such as position and momentum, domain issues are essential and are treated in Part 4. The possible outcomes of an ideal measurement of \(\hat A\) are the points of its spectrum.

**Eigenvalue equation.** Discrete outcomes satisfy
\[
\hat A|a_n\rangle=a_n|a_n\rangle,\qquad a_n\in\mathbb R.
\]
Continuous spectra use generalized eigenstates normalized by Dirac deltas, e.g. \(\langle x|x'\rangle=\delta(x-x')\). The spectral theorem guarantees a resolution of identity in terms of eigenprojectors or spectral measures; the physics-level statement is that any state can be expanded in the observable's eigenbasis.

**Expectation value and variance.** For normalized \(|\psi\rangle\),
\[
\langle\hat A\rangle_\psi=\langle\psi|\hat A|\psi\rangle,
\qquad
(\Delta A)^2=\left\langle(\hat A-\langle\hat A\rangle)^2\right\rangle
=\langle\hat A^2\rangle-\langle\hat A\rangle^2.
\]
The expectation value is an ensemble average, not necessarily a possible single outcome. The variance measures spread in repeated ideal measurements.

**Compatible observables and CSCOs.** Two observables are compatible when their operators commute,
\[
[\hat A,\hat B]=\hat A\hat B-\hat B\hat A=0,
\]
and, under the usual spectral conditions, they possess a common eigenbasis. A **complete set of commuting observables** (CSCO) is a maximal set whose simultaneous eigenvalues uniquely label a basis. Example: in the spin Hilbert space of a spin-1/2 particle, \(\{\hat S_z\}\) is already complete because the eigenvalue \(m_s=\pm1/2\) specifies the spin state up to phase; if spatial degrees of freedom are present, a larger CSCO is required. For a one-dimensional particle, \(\hat x\) or \(\hat p\) alone labels a continuous basis.

**Operators versus observables.** Every observable is represented by an operator, but not every mathematically convenient operator is automatically an observable; it must correspond to a physically measurable quantity and satisfy the appropriate self-adjointness/domain conditions. Hermitian matrices are a finite-dimensional special case.

**Worked example — eigenvalue versus expectation.** Let \(\hat E\) have eigenstates \(|E_1\rangle,|E_2\rangle\) with eigenvalues \(E_1=1.0\ \mathrm{eV}\) and \(E_2=3.0\ \mathrm{eV}\), and let
\[
|\psi\rangle=\sqrt{\frac13}|E_1\rangle+\sqrt{\frac23}|E_2\rangle.
\]
Then
\[
\langle E\rangle=\frac13(1.0)+\frac23(3.0)=\frac73\ \mathrm{eV}\approx2.333\ \mathrm{eV}.
\]
The variance is
\[
(\Delta E)^2=p_1p_2(E_2-E_1)^2=\frac13\cdot\frac23\cdot(2.0\ \mathrm{eV})^2
=\frac89\ \mathrm{eV}^2,
\]
so \(\Delta E=2\sqrt2/3\ \mathrm{eV}\approx0.943\ \mathrm{eV}\). A single ideal measurement can return only \(1.0\) or \(3.0\ \mathrm{eV}\); the expectation value \(2.333\ \mathrm{eV}\) is not itself an outcome. This distinction is central to all statistical predictions.

**Misconception.** \(\langle\hat A\rangle\) is not the value the system "has" before measurement in every interpretation; it is the average predicted by the state. Also, noncommuting observables cannot share a complete set of simultaneous eigenstates when the commutator has no zero-eigenvalue sector.

## 3.3 Time evolution, the Schrödinger equation, and operator dynamics

**Definition.** For an isolated system with Hamiltonian \(\hat H\), the state evolves by the Schrödinger equation
\[
i\hbar\frac{d}{dt}|\psi(t)\rangle=\hat H|\psi(t)\rangle.
\]
If \(\hat H\) is time-independent,
\[
|\psi(t)\rangle=e^{-i\hat Ht/\hbar}|\psi(0)\rangle,
\]
where the exponential is defined by its spectral decomposition. In position representation this becomes \(i\hbar\,\partial_t\psi(\mathbf r,t)=\hat H\psi\). The evolution operator is unitary, preserving normalization and inner products.

**Physical meaning.** Time evolution is deterministic and continuous at the state-vector level: probabilities evolve unitarily until a measurement rule is invoked. Stationary states \(\hat H|E_n\rangle=E_n|E_n\rangle\) acquire only a phase \(e^{-iE_nt/\hbar}\), so their probability densities are time-independent.

**Time-dependent Hamiltonians.** When \(\hat H=\hat H(t)\), the formal solution is a time-ordered exponential,
\[
|\psi(t)\rangle=\mathcal T\exp\left[-\frac{i}{\hbar}\int_0^t\hat H(t')\,dt'\right]|\psi(0)\rangle.
\]
Time ordering matters because \(\hat H(t_1)\) and \(\hat H(t_2)\) need not commute. Perturbative treatments are developed in Part 7.

**Pictures.** In the Schrödinger picture states evolve and operators are fixed unless explicitly time-dependent. In the Heisenberg picture states are fixed and operators evolve:
\[
\frac{d\hat A_H}{dt}=\frac{i}{\hbar}[\hat H,\hat A_H]+\frac{\partial\hat A_H}{\partial t}.
\]
The interaction picture splits \(\hat H=\hat H_0+\hat V(t)\), letting states evolve under \(\hat V\) while operators evolve under \(\hat H_0\). The pictures are unitarily equivalent and make identical predictions.

**Ehrenfest theorem.** For a particle with \(\hat H=\hat p^2/2m+V(\hat{\mathbf r})\),
\[
\frac{d}{dt}\langle\hat{\mathbf r}\rangle=\frac{\langle\hat{\mathbf p}\rangle}{m},\qquad
\frac{d}{dt}\langle\hat{\mathbf p}\rangle=-\langle\nabla V(\hat{\mathbf r})\rangle.
\]
For narrow wave packets these resemble Hamilton's equations, providing the correspondence bridge. They do not prove that every quantum state follows a classical trajectory.

**Uncertainty from commutators.** The Robertson inequality states, for any two observables,
\[
\Delta A\,\Delta B\ge \frac12\left|\langle[\hat A,\hat B]\rangle\right|.
\]
The stronger Robertson–Schrödinger relation includes the covariance term,
\[
(\Delta A)^2(\Delta B)^2\ge
\frac14\left|\langle[\hat A,\hat B]\rangle\right|^2
+\frac14\left|\left\langle\{\hat A-\langle\hat A\rangle,\hat B-\langle\hat B\rangle\}\right\rangle\right|^2 .
\]
For position and momentum, \([\hat x,\hat p]=i\hbar\), so the Robertson bound gives
\[
\Delta x\,\Delta p\ge \frac{\hbar}{2}.
\]
Heisenberg's original formulation emphasized measurement limitations; Kennard gave the state-preparation form; Robertson–Schrödinger generalized it to arbitrary observables and included covariance terms [D20-B27, B28, B31]. Detailed derivations and entropic extensions are deferred to Installment 32.

**Worked example — minimum-uncertainty Gaussian.** A normalized Gaussian position wave packet centered at \(x=0\) with position width \(\sigma_x\) has momentum width \(\sigma_p=\hbar/(2\sigma_x)\), hence
\[
\sigma_x\sigma_p=\frac{\hbar}{2}.
\]
This saturates the position–momentum bound. Narrowing the position distribution broadens the momentum distribution through the Fourier transform; this is a statement about state preparation and statistics, not a claim that every measurement necessarily disturbs the system in the same way.

**Misconception.** Unitary evolution does not mean the particle follows a classical trajectory; it means probabilities and amplitudes evolve by a norm-preserving linear map. The Schrödinger, Heisenberg, and interaction pictures are not different physical theories.

## 3.4 The measurement postulate and collapse

**Definition.** An ideal projective measurement of \(\hat A\) on normalized \(|\psi\rangle\) has two parts:

1. **Outcome rule.** The probability of obtaining eigenvalue \(a_n\) is \(P(a_n)=|\langle a_n|\psi\rangle|^2\), with the continuous-spectrum analogue \(dP=|\langle a|\psi\rangle|^2da\).
2. **State-update rule.** If outcome \(a_n\) occurs, the state is projected onto the corresponding eigenspace and renormalized,
\[
|\psi\rangle\longrightarrow \frac{\hat P_n|\psi\rangle}{\sqrt{\langle\psi|\hat P_n|\psi\rangle}},
\]
where \(\hat P_n\) is the orthogonal projector onto that eigenspace; for a nondegenerate eigenvalue, \(\hat P_n=|a_n\rangle\langle a_n|\) and the result is \(|a_n\rangle\).

**Physical meaning.** The first rule connects the formal state to frequencies in an ensemble; the second gives the selective update for a single run. If the outcome is not recorded, the nonselective state is the mixture \(\rho'=\sum_n \hat P_n\rho\hat P_n\), equivalently a decohered ensemble at the formal level.

**Conditions.** The projection postulate is an idealization. Real measurements have finite resolution, imperfect efficiency, detector backaction, and quantum apparatus degrees of freedom. Generalized measurements, POVMs, and weak measurements are introduced later; interpretation is deferred to PHYS-D25.

**Collapse.** The term "collapse" names the selective state update. It is a rule of the formalism, not an established physical mechanism. Whether it is a real dynamical process, an effective description of decoherence, or an update of information is an interpretive question outside D20. The safe statement is: unitary Schrödinger evolution applies to isolated systems between measurements; the projection rule is an additional postulate for ideal measurement outcomes.

**Example.** If \(|\psi\rangle=\sqrt{1/3}|E_1\rangle+\sqrt{2/3}|E_2\rangle\) is measured for energy, the possible outcomes are \(E_1\) and \(E_2\) with probabilities \(1/3\) and \(2/3\). If \(E_2\) is obtained, the state becomes \(|E_2\rangle\); an immediate repetition returns \(E_2\) with probability one in the idealized model.

**Misconception.** Measurement does not require a conscious observer; it requires a physical interaction that correlates the system with a record. Nor does collapse prove that the wavefunction is a literal material wave that physically shrinks.

## 3.5 Symmetry concepts: parity, time reversal, and permutation symmetry

**Parity.** The parity operator \(\hat P\) acts on position eigenstates by \(\hat P|\mathbf r\rangle=|-\mathbf r\rangle\), equivalently \(\hat P\psi(\mathbf r)=\psi(-\mathbf r)\). It is unitary and satisfies \(\hat P^2=1\). Observables even under parity commute with \(\hat P\); states can be chosen as parity eigenstates with eigenvalues \(\pm1\). Parity is a useful symmetry for central potentials, though it is violated by weak interactions.

**Time reversal.** Time reversal \(\hat T\) is antiunitary: it reverses momenta and angular momenta and, in many conventions, complex-conjugates the state. Because it is antiunitary, \(\hat T^2\) can be \(-1\) for half-integer spin, leading to Kramers degeneracy. Time reversal is not merely "running the movie backward"; it is a symmetry operation whose implementation depends on the system.

**Permutation symmetry.** For identical particles, relabeling particles must not change physical predictions. The symmetrization postulate requires the total state to be symmetric for integer-spin bosons and antisymmetric for half-integer-spin fermions. This yields Pauli exclusion and exchange effects. Its deeper justification through relativistic causality and spin-statistics is deferred to PHYS-D21/D25; in nonrelativistic QM it is a postulate.

**Physical meaning and conditions.** Symmetries constrain dynamics and spectra. If a unitary or antiunitary operator \(\hat U\) commutes with \(\hat H\), it generates conserved quantities or degeneracies; Wigner's theorem and group-theoretic methods are developed in Part 10. Conditions matter: parity is a good symmetry only for parity-invariant Hamiltonians; time reversal requires appropriate magnetic-field and spin conditions; permutation symmetry applies only to truly identical particles.

**Misconception.** A symmetry of the Hamiltonian does not mean every state is invariant; it means the dynamics respects the transformation. A state may be an eigenstate, a mixture of eigenstates, or break the symmetry spontaneously.

## 3.6 Terminology, operator algebra, representations, and misconceptions

### 3.6.1 Foundational bridge: commutators, CSCOs, and representations

This subsection consolidates concepts needed before Part 4. The **commutator** \([\hat A,\hat B]=\hat AB-\hat BA\) measures whether two operations depend on order. Its physical role is threefold: it generates time evolution in the Heisenberg picture, it controls uncertainty through Robertson–Schrödinger, and it determines compatibility of observables. The canonical relation \([\hat x_i,\hat p_j]=i\hbar\delta_{ij}\) is the seed of quantization.

A **complete set of commuting observables** supplies a unique basis label. Once a CSCO is chosen, every state has a unique expansion in its joint eigenstates. **Representation theory** is the statement that the same abstract state and operators can be expressed in different bases—position, momentum, energy, angular momentum—related by unitary transformations. Position and momentum bases are related by Fourier transformation; energy eigenstates diagonalize \(\hat H\); angular-momentum bases diagonalize compatible angular-momentum operators. Unitary equivalence means probabilities and expectation values are representation-independent. Full spectral theory is Part 4; transformation theory is Part 6.

### 3.6.2 Terminology distinctions

- **State versus observable:** a state specifies probabilities; an observable specifies possible outcomes and their operator.
- **Eigenvalue versus expectation value:** an eigenvalue is one possible outcome; an expectation value is an average.
- **Amplitude versus probability:** amplitudes are complex and can interfere; probabilities are nonnegative and additive.
- **Operator versus observable:** every observable is an operator, but an operator is observable only when it corresponds to a measurable self-adjoint quantity.
- **Wavefunction versus state vector:** \(\psi(x)\) is one representation of \(|\psi\rangle\), not the state itself.
- **Superposition versus mixture:** superposition retains phase coherence; mixture is classical statistical ignorance.
- **Collapse versus decoherence:** collapse is the ideal selective update; decoherence is environmental entanglement that suppresses interference in reduced descriptions. Neither alone settles interpretation.
- **\(h\) versus \(\hbar\):** \(h=2\pi\hbar\); de Broglie wavelength uses \(h/p\), while canonical commutators use \(\hbar\).
- **\(\lambda\) versus \(\bar\lambda\):** \(\lambda=h/p\) and \(\bar\lambda=\hbar/p=\lambda/2\pi\).
- **Uncertainty versus measurement error:** uncertainty is a property of the state and observable statistics; instrumental error is a property of apparatus.
- **Level A formalism versus Level D/E interpretation:** the equations and postulates are established; what they "mean" ontologically is not adjudicated here.

### 3.6.3 Misconception catalog

| # | Misconception | Correct statement |
|---|---|---|
| 1 | The wavefunction is always a classical matter wave. | It is a state representation whose interpretation is not settled; Schrödinger's literal wave picture failed. |
| 2 | Global phase is physically observable. | Only relative phases affect probabilities and interference. |
| 3 | Superposition is the same as classical ignorance. | A mixture lacks fixed relative phases and does not produce the same interference. |
| 4 | Expectation value is a possible measurement outcome. | It is an average; outcomes are eigenvalues/spectral values. |
| 5 | Every observable has a definite pre-existing value. | That is a hidden-variable assumption, not part of the minimal formalism; implications → D25. |
| 6 | Measurement always reveals a pre-existing value. | Ideal projective measurement updates the state; ontology is deferred. |
| 7 | Collapse is a proven physical mechanism. | It is a formal postulate; mechanism/ontology → D25. |
| 8 | Consciousness is required for measurement. | Measurement requires physical correlation with a record; "observer" need not be conscious. |
| 9 | Uncertainty is only measurement disturbance. | Robertson–Schrödinger also constrains state preparation and statistics. |
| 10 | The classical limit is simply \(\hbar\to0\). | Classical behavior emerges for localized wave packets and appropriate observables; naive limits fail. |
| 11 | The Bohr atom is quantum mechanics. | It is a semi-classical precursor, Level C. |
| 12 | Spin is a spinning charged ball. | Spin is intrinsic angular momentum with no classical mechanical model. |
| 13 | Identical particles can be labeled and tracked classically. | Exchange symmetry imposes bosonic/fermionic state constraints. |
| 14 | The Born rule is derived. | It is postulated in nonrelativistic QM. |
| 15 | Matrix and wave mechanics are different theories. | They are unitarily equivalent representations. |
| 16 | EPR proved QM incomplete as settled fact. | EPR posed a dilemma; Bell made it quantitative; adjudication → D25. |
| 17 | Bell's theorem disproves all hidden variables. | It constrains local factorizable models under stated assumptions. |
| 18 | Second quantization means quantizing twice. | It is the Fock-space formulation for variable particle number → D21. |
| 19 | Any Hermitian operator is automatically an observable. | It must represent a measurable quantity and satisfy domain/self-adjointness conditions. |
| 20 | Unitary evolution applies unchanged through measurement. | Ideal selective measurement is described by projection, not by the same unitary branch alone; interpretation → D25. |
| 21 | Continuous eigenstates are ordinary normalizable vectors. | They are generalized eigenstates/distributions requiring delta-function normalization. |

---

*Installment 2 ends at the boundary between Part 3 terminology and Part 4 functional analysis. Part 4 will develop Hilbert-space completeness, bounded/unbounded operators, adjoints, spectral theorem, tensor products, and the mathematics deferred here.*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        20 — Quantum Mechanics
CURRENT DOCUMENT ID:   PHYS-D20
CURRENT PART:          2 (expanded §§2.2–2.4 complete) and Part 3 (§§3.1–3.6 complete)
CURRENT CHAPTER:       Ch. 2–3 (Parts 2–3)
COMPLETED SECTIONS:    Part 2 expanded: Planck/Einstein/Bohr/de Broglie detail;
                       matrix mechanics; Schrödinger wave mechanics; equivalence
                       proof ideas; Born rule; Dirac transformation theory;
                       Stern–Gerlach/Davisson–Germer/G.P. Thomson; Dirac equation
                       1928 boundary; von Neumann 1932; EPR/Bell statement;
                       second quantization and decoherence previews; interpretive
                       labels and controversies. Part 3: state/ray/superposition,
                       mixed vs pure, preparation, observables, self-adjoint
                       operators, eigenvalues/eigenstates, expectation/variance,
                       compatible observables/CSCO, time evolution and pictures,
                       Ehrenfest, uncertainty (Heisenberg/Kennard/Robertson–
                       Schrödinger), measurement postulate/collapse flag,
                       parity/time reversal/permutation symmetry, terminology and
                       misconception catalog.
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 4 onward (see TOC_AND_ALLOCATION.md); Parts 4–15
APPROXIMATE WORD COUNT: ~10,000 cumulative of 100,000 target (~10%); this file
                       wc -w recorded in metadata
SOURCES CONSULTED:     plan/TOC_AND_ALLOCATION.md; plan/RECONNAISSANCE.md;
                       plan/BIBLIOGRAPHY.md; MASTER_DIRECTIVE.md §5–§7;
                       PHYS-D20-Inst-01.md continuity record
EQUATIONS DOCUMENTED:  ε=hν; λ=h/p, k=p/ħ, λbar=ħ/p; Bohr mvr=nħ;
                       hν=|Em−En|; Schrödinger iħ∂tψ=Hψ; U=e^{−iHt/ħ};
                       Heisenberg dA/dt=(i/ħ)[H,A]+∂A/∂t; Ehrenfest equations;
                       Robertson–Schrödinger ΔAΔB≥½|⟨[A,B]⟩|; ΔxΔp≥ħ/2;
                       projection postulate; CHSH Bell statement |…|≤2;
                       Dirac equation boundary form
WORKED EXAMPLES:       energy eigenvalue vs expectation/variance for
                       |ψ⟩=√(1/3)|E1⟩+√(2/3)|E2⟩ (⟨E⟩=7/3 eV,
                       ΔE≈0.943 eV); minimum-uncertainty Gaussian
                       σxσp=ħ/2
FIGURES:               Fig 2.2 EPR singlet/locality schematic (described);
                       Part 3 measurement/state pipeline implicit in §3.4
IMPORTANT CONCEPTS ESTABLISHED: ray vs state vector; relative vs global phase;
                       pure vs mixed state; self-adjoint observable; spectral
                       theorem preview; expectation vs eigenvalue; CSCO;
                       unitary equivalence/representations; projection postulate;
                       collapse = formal rule only; interpretations Level D/E;
                       Born rule postulated; Bohr model Level C
CROSS-REFERENCES CREATED: PHYS-D01/D02/D03, PHYS-D15, PHYS-D16, PHYS-D18,
                       PHYS-D19, PHYS-D21–D26, PHYS-D42, PHYS-D44, PHYS-D49
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: none known; Part 2 expansion and Part 3 bridge
                       concepts were compressed in plan installments and are now
                       consolidated earlier than TOC schedule
EXACT NEXT GENERATION TASK: Write PHYS-D20-Inst-03.md — begin Part 4
                       §4.1–4.2 (linear algebra → abstract Hilbert space;
                       inner product, bases, completeness, tensor products;
                       operators, adjoints, self-adjoint/unitary/projection
                       operators, spectral theorem at physics level).
```
