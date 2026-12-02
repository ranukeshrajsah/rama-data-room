---
title: "PHYSICS DOMAIN 20 — QUANTUM MECHANICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D20-quantum-mechanics/installments/PHYS-D20-Inst-09.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D20
department: "IV — Modern Physics and Relativity"
domain_number: 20
domain_title: Quantum Mechanics
version: 1.8
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "100,000"
actual_word_count: "3,000 (this installment; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 9 (multi-volume; see continuity record)"
academic_level: "Graduate monograph; prerequisites stated per section"
prerequisite_knowledge: "Parts 1–7 §7.1–7.3: postulates, Hilbert space, spectral"
---
# PHYSICS DOMAIN 20 — QUANTUM MECHANICS

```
DOCUMENT ID:            PHYS-D20
DEPARTMENT:             IV — Modern Physics and Relativity
DOMAIN NUMBER:          20
DOMAIN TITLE:           Quantum Mechanics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.8
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      100,000
ACTUAL WORD COUNT:      3,000 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 9 (multi-volume; see continuity record)
ACADEMIC LEVEL:         Graduate monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Parts 1–7 §7.1–7.3: postulates, Hilbert space, spectral
                        theorem, CCR, angular momentum algebra, spherical
                        harmonics (Part 4 §4.4.3), exactly-solvable systems,
                        representations
PRIMARY SUBJECTS:       Quantum mechanics phenomena, exactly solvable systems,
                        rigid rotor, hydrogen atom, central fields, angular
                        momentum, spin, identical particles, perturbation
                        theory, scattering
RELATED DOMAINS:        PHYS-D01–D03, PHYS-D15, PHYS-D16, PHYS-D18–D19,
                        PHYS-D21–D26, PHYS-D44, PHYS-D49
MATHEMATICAL REQUIREMENTS: Spherical harmonics, separation of variables,
                        special functions (Laguerre, associated Legendre),
                        perturbation theory
EXPERIMENTAL REQUIREMENTS: None assumed; experiments documented in Part 8
PRIMARY SOURCES        Schrödinger 1926; Born 1926; Dirac 1926/30; von Neumann 1932;
                        Heisenberg 1925; Born–Jordan 1926; Feynman 1948;
                        Stern–Gerlach 1922; Davisson–Germer 1927; Colella et al. 1975
SECONDARY SOURCES:      Sakurai–Napolitano; Shankar; Griffiths; Cohen-Tannoudji;
                        Landau–Lifshitz; Merzbacher; Ballentine; Weinberg;
                        Gottfried; Teschl; Reed–Simon
KNOWN LIMITATIONS:      Installments 10–40 pending; Parts 7–15 incomplete;
                        §7.4–7.5 covered here; §7.6–7.10 pending;
                        measurement interpretations deferred to PHYS-D25;
                        many-body details deferred to PHYS-D26;
                        QFT boundary → PHYS-D21
NEXT INSTALLMENT:       PHYS-D20-Inst-10.md
```

**Installment:** 09 · **Parts covered:** Part 7 §7.4 (rigid rotor: spherical harmonics, energy levels, applications) and §7.5 (hydrogen atom) plus §7.6 (spin-1/2, Stern–Gerlach, angular momentum addition) · **Evidence classification:** Levels A–E marked where relevant.

**Coverage note.** This installment continues Part 7 with the two central-field systems that dominate atomic and molecular physics: the rigid rotor (§7.4) and the hydrogen atom (§7.5). The rigid rotor is the simplest system with full rotational symmetry — its eigenfunctions are the spherical harmonics already introduced in §4.4.3, and its spectrum is determined entirely by the angular-momentum algebra. The hydrogen atom is the most important exactly-solvable system in all of physics — its solution via separation of variables gives the quantum numbers \(n,l,m\) that organize the entire periodic table, and its "accidental" degeneracy reveals a hidden symmetry deeper than rotational invariance. Both systems illustrate the central-field method that generalizes to multi-electron atoms (§9.1, PHYS-D18) and to nuclear structure (→ PHYS-D22). The fine structure, Zeeman, and Stark effects are stated at the level needed for Part 8's experimental discussion; detailed perturbative calculations are in §7.8. Two worked examples and one figure accompany the text.

---

# PART 7 — PHYSICAL PHENOMENA AND MECHANISMS (CONTINUED)

## 7.4 The Rigid Rotor

### 7.4.1 Spherical harmonics and the energy spectrum

The rigid rotor is a particle of mass \(m\) constrained to move on a sphere of radius \(r_0\) — the angular part of any central-force problem with the radial motion frozen. Its Hamiltonian is purely angular:
\[
\hat H_{\mathrm{rot}}=\frac{\hat{\mathbf L}^2}{2I},\qquad I=mr_0^2,
\]
where \(I\) is the moment of inertia. Since \(\hat H_{\mathrm{rot}}\) is proportional to \(\hat{\mathbf L}^2\), its eigenstates are the simultaneous eigenstates of \(\hat{\mathbf L}^2\) and \(\hat L_z\) — the spherical harmonics \(Y_l^m(\theta,\phi)\) of §4.4.3 — with energy spectrum
\[
E_l=\frac{\hbar^2}{2I}l(l+1),\qquad l=0,1,2,\ldots,\quad m=-l,\ldots,l.
\]
Each level \(l\) is \((2l+1)\)-fold degenerate (the \(m\) degeneracy), reflecting the rotational symmetry: the energy depends only on the total angular momentum \(l\), not on its projection \(m\) — a direct consequence of the conservation law C3 (angular momentum commutes with \(\hat H\) because the potential is isotropic) (Level A [D20-B27, B31]).

The spectrum has a characteristic structure: \(E_0=0\) (the \(l=0\) ground state, a constant wavefunction), \(E_1=\hbar^2/I\), \(E_2=3\hbar^2/I\), \(E_3=6\hbar^2/I\) — the energies grow as \(l(l+1)\), not \(l^2\), a quantum correction that disappears in the classical limit \(l\to\infty\) where \(l(l+1)\approx(l+\tfrac12)^2\). This \(l(l+1)\) vs \(l^2\) distinction is the quantum signature of angular momentum — it is why rotational spectra are not evenly spaced, unlike the harmonic oscillator's equal spacing (Level B [D20-B27]).

### 7.4.2 Applications: molecular and nuclear rotation

The rigid rotor is the rotational part of the diatomic molecule problem (→ PHYS-D19). A diatomic molecule has three types of motion: electronic (fastest), vibrational (intermediate), and rotational (slowest) — the Born–Oppenheimer separation (§5.2.2) makes this hierarchy precise. The rotational spectrum of a diatomic molecule is governed by the rigid rotor formula with \(I=\mu r_e^2\), where \(\mu\) is the reduced mass and \(r_e\) the equilibrium bond length. The selection rule for rotational transitions is \(\Delta l=\pm1\) (for dipole-allowed transitions), giving the characteristic spacing
\[
\Delta E_{l\to l+1}=\frac{\hbar^2}{2I}[(l+1)(l+2)-l(l+1)]=\frac{\hbar^2}{I}(l+1),
\]
which increases linearly with \(l\) — the rotational lines in a molecular spectrum are evenly spaced for low \(l\) and spread out at high \(l\) where centrifugal distortion becomes important (Level B [D20-B27, B29]; detailed molecular spectroscopy → PHYS-D19).

The same formalism applies to nuclear rotation: deformed nuclei (non-spherical) have rotational bands built on intrinsic states, with \(E_I=\frac{\hbar^2}{2\mathcal{I}}I(I+1)\) where \(I\) is the nuclear spin and \(\mathcal{I}\) the moment of inertia — much larger than molecular \(I\) because nucleons are heavier and nuclei are bigger, giving rotational energies in the keV range rather than the GHz–THz range of molecules (Level B [D20-B27]; nuclear structure → PHYS-D22). The rigid rotor is thus the universal angular-momentum template: wherever a system has a moment of inertia and rotational symmetry, its spectrum is \(l(l+1)\)-spaced with \((2l+1)\)-fold degeneracy.

**Worked Example 7.4 — Rotational constant of HCl.** For a hydrogen chloride molecule, the reduced mass is \(\mu=m_Hm_{Cl}/(m_H+m_{Cl})\approx(1.67\times10^{-27})(5.89\times10^{-26})/(6.06\times10^{-26})\approx1.62\times10^{-27}\) kg, and the bond length \(r_e\approx1.27\) Å \(=1.27\times10^{-10}\) m. The moment of inertia \(I=\mu r_e^2=1.62\times10^{-27}(1.27\times10^{-10})^2=2.61\times10^{-47}\) kg·m². The rotational constant \(B=\hbar^2/(2I)= (1.055\times10^{-34})^2/(2\times2.61\times10^{-47})=1.11\times10^{-68}/5.22\times10^{-47}=2.13\times10^{-22}\) J. Converting to frequency: \(\nu=B/h=2.13\times10^{-22}/6.63\times10^{-34}=3.21\times10^{11}\) Hz = 321 GHz — in the far-infrared/microwave region, exactly where HCl rotational lines are observed (Level B [D20-B27]; experimental data → Part 8/PHYS-D19). The transition \(l=0\to1\) has energy \(E_1-E_0=2B=6.42\times10^{-22}\) J = 4.0×10⁻³ eV, corresponding to a wavelength \(\lambda=hc/E=6.63\times10^{-34}(3\times10^8)/(6.42\times10^{-22})=3.1\times10^{-4}\) m = 0.31 mm — submillimeter radiation. **Unit check:** \(I=\mu r^2\): kg·m² ✓; \(B=\hbar^2/2I\): (kg·m²·s⁻¹)²/(kg·m²) = kg·m²·s⁻² = J ✓; \(\nu=B/h\): J/(J·s) = s⁻¹ ✓; \(\lambda=hc/E\): (m·s⁻¹)(J·s)/J = m ✓. The rotational constant scales as \(1/\mu r^2\): heavier molecules or longer bonds give smaller \(B\) and lower-frequency rotational spectra — which is why H₂ has much larger \(B\) than I₂.

## 7.5 The Hydrogen Atom

### 7.5.1 Separation of variables and the quantum numbers

The hydrogen atom — a proton and electron bound by the Coulomb potential \(V(r)=-e^2/(4\pi\epsilon_0 r)\) — is the most important exactly-solvable system in physics. Its Schrödinger equation separates in spherical coordinates because the potential is central (depends only on \(r\)): the angular part gives the spherical harmonics \(Y_l^m(\theta,\phi)\) of the rigid rotor, and the radial part gives a 1D equation in \(r\) with an effective potential including the centrifugal term. The full eigenfunctions are
\[
\psi_{nlm}(r,\theta,\phi)=R_{nl}(r)\,Y_l^m(\theta,\phi),
\]
where \(R_{nl}(r)\) are the associated Laguerre functions (the radial solutions of §4.4.3's special functions) and \(Y_l^m\) are the spherical harmonics. The quantum numbers are:
- \(n=1,2,3,\ldots\) — principal quantum number, determines the energy;
- \(l=0,1,\ldots,n-1\) — orbital angular momentum, determines the angular distribution;
- \(m=-l,\ldots,l\) — magnetic quantum number, determines the \(z\)-projection of angular momentum.

The energy spectrum is the famous Bohr formula:
\[
E_n=-\frac{\mu e^4}{2(4\pi\epsilon_0)^2\hbar^2}\frac{1}{n^2}=-\frac{13.6\ \mathrm{eV}}{n^2},
\]
where \(\mu=m_em_p/(m_e+m_p)\approx m_e\) is the reduced mass. The energies depend **only on \(n\)**, not on \(l\) or \(m\) — this is the "accidental" degeneracy: for each \(n\), there are \(n^2\) degenerate states (\(\sum_{l=0}^{n-1}(2l+1)=n^2\)). The ground state \(n=1,l=0,m=0\) has energy \(-13.6\) eV (the ionization energy); the first excited states \(n=2\) have \(l=0,1\) giving 1+3=4 degenerate states at \(-3.4\) eV; the Balmer series (transitions to \(n=2\)) produces the visible spectral lines that Rydberg analyzed empirically (Level A [D20-B27, B29]; Rydberg formula → Part 2 history).

The wavefunctions have a characteristic structure: \(R_{nl}(r)\) has \(n-l-1\) radial nodes, \(Y_l^m\) has \(l\) angular nodes (\(l-|m|\) in \(\theta\), \(|m|\) in \(\phi\)) — total \(n-1\) nodes, consistent with the Sturm–Liouville node theorem. The ground state \(\psi_{100}\propto e^{-r/a_0}\) is a pure exponential with no nodes; the Bohr radius \(a_0=4\pi\epsilon_0\hbar^2/(\mu e^2)=0.529\) Å sets the atomic size scale. Higher states have increasingly complex nodal structure — the quantum numbers \(n,l,m\) are literally node counters (Level B [D20-B27]).

### 7.5.2 The accidental degeneracy and fine structure

The \(n^2\)-fold degeneracy of hydrogen is "accidental" in the sense that it is not required by rotational symmetry alone — the rigid rotor has only \((2l+1)\)-fold degeneracy for each \(l\), but hydrogen has additional degeneracy across different \(l\) values with the same \(n\). This extra degeneracy comes from a hidden symmetry: the Coulomb potential has a conserved **Runge–Lenz vector**
\[
\hat{\mathbf A}=\frac{1}{2m}\left(\hat{\mathbf p}\times\hat{\mathbf L}-\hat{\mathbf L}\times\hat{\mathbf p}\right)-\frac{e^2}{4\pi\epsilon_0}\frac{\hat{\mathbf r}}{r},
\]
which points along the major axis of the classical elliptical orbit and commutes with \(\hat H\). Together with \(\hat{\mathbf L}\), it generates an \(SO(4)\) symmetry group (or \(SU(2)\times SU(2)\) in quantum form) that is larger than the rotational \(SO(3)\) — this is why the energy depends only on \(n\) and not on \(l\). The same mechanism explains the 3D oscillator's \(SU(3)\) degeneracy: both are "dynamical symmetries" — symmetries of the specific potential, not just of space (Level B [D20-B27, B34]).

In reality, the degeneracy is not exact: the **fine structure** splits the \(l\)-degenerate levels by amounts of order \(\alpha^2mc^2\sim10^{-4}\) eV, arising from relativistic corrections (the Dirac equation's \(v^2/c^2\) terms), spin–orbit coupling, and the Darwin term. The fine structure is small compared to the Bohr energies but large compared to the Lamb shift (a QED effect of order \(\alpha^3mc^2\ln\alpha\sim10^{-6}\) eV, measured by Lamb and Retherford in 1947 → PHYS-D21). The Zeeman effect (splitting in a magnetic field) and Stark effect (splitting in an electric field) further break the degeneracy and are treated in §7.8 as perturbation problems (Level B [D20-B27]; detailed → Part 8 experiments).

### 7.5.3 The central-field method and multi-electron atoms

The hydrogen atom's solution generalizes to multi-electron atoms via the **central-field approximation** (§9.1, → PHYS-D18): each electron moves in an effective central potential \(V_{\mathrm{eff}}(r)\) that includes the nuclear attraction plus the average repulsion from all other electrons. The effective potential is no longer exactly \(1/r\), so the \(l\)-degeneracy is lifted — states with different \(l\) but the same \(n\) have different energies (the \(s,p,d,f\) orbital splitting). The quantum numbers \(n,l,m\) remain good (the potential is still central, so angular momentum is still conserved), but the energy now depends on both \(n\) and \(l\) — this is why the periodic table has the shell structure it does: orbitals fill in order of increasing \(n+l\) (the Madelung rule) because lower \(l\) states are less penetrating and therefore less shielded (Level B [D20-B27]; detailed atomic structure → PHYS-D18).

The central-field method is the foundation of all atomic physics: it explains the shell structure, the periodic table, atomic spectra, and chemical bonding. Its limitations — the neglect of electron correlation — are the subject of the many-body problem (→ PHYS-D26/D42), but its successes are among the greatest in physics: from the explanation of the periodic table to the prediction of spectral lines to the design of lasers (Level B [D20-B27, B29]).

**Figure 7.2** (textual description): Left panel "Rigid rotor": energy levels E_l=ħ²l(l+1)/2I drawn as horizontal lines for l=0,1,2,3 with degeneracies 1,3,5,7 noted; spherical harmonic shapes sketched as polar plots (s= sphere, p= dumbbell, d= four-lobed). Right panel "Hydrogen atom": energy levels E_n=−13.6/n² eV for n=1,2,3 with all degenerate sublevels shown (n=1: 1 state; n=2: 4 states; n=3: 9 states); arrows showing Balmer transitions to n=2 producing visible lines; inset showing radial wavefunctions R_{nl}(r) for 1s,2s,2p with exponential decay and nodes.

**Worked Example 7.5 — Hydrogen energy levels and the Rydberg formula.** The hydrogen energy levels \(E_n=-13.6\text{ eV}/n^2\) predict the spectral lines observed experimentally. The transition \(n=3\to n=2\) (Hα, the red Balmer line) has energy
\[
\Delta E=13.6\left(\frac{1}{4}-\frac{1}{9}\right)=13.6\times\frac{5}{36}=1.89\text{ eV},
\]
corresponding to wavelength \(\lambda=hc/\Delta E=6.63\times10^{-34}(3\times10^8)/(1.89\times1.602\times10^{-19})=6.59\times10^{-7}\) m = 659 nm — red light, exactly the Hα line observed at 656.3 nm (the small discrepancy is reduced-mass and fine-structure corrections). The general Rydberg formula for transitions to level \(n_f\):
\[
\frac{1}{\lambda}=R_\infty\left(\frac{1}{n_f^2}-\frac{1}{n_i^2}\right),\qquad R_\infty=\frac{\mu e^4}{8\epsilon_0^2h^3c}=1.097\times10^7\text{ m}^{-1},
\]
which is the empirical formula Rydberg found in 1888 — quantum mechanics derives it from first principles. **Unit check:** \(E_n=-\mu e^4/(2(4\pi\epsilon_0)^2\hbar^2n^2)\): \(e^2/(4\pi\epsilon_0)\) has units J·m, so \(\mu(e^2/4\pi\epsilon_0)^2/\hbar^2\): kg·(J·m)²/(kg·m²·s⁻¹)² = kg·J²·m²/(kg²·m⁴·s⁻²) = J²·s²/(kg·m²)·... = (kg·m²·s⁻²)²·s²/(kg·m²) = kg·m²·s⁻² = J ✓; \(R_\infty\): 1/m ✓; \(\lambda=hc/E\): m·s⁻¹·J·s/J = m ✓. The Rydberg constant \(R_\infty=1.097\times10^7\) m⁻¹ is one of the most precisely measured constants in physics (CODATA 2022, → Part 13).

---

## 7.6 Spin-1/2 and the Stern–Gerlach Experiment

### 7.6.1 Spin as an intrinsic angular momentum

Spin is the intrinsic angular momentum of a particle — not orbital angular momentum \(\hat{\mathbf L}=\hat{\mathbf r}\times\hat{\mathbf p}\) but a separate degree of freedom postulated in §5.2.2 and described by operators \(\hat{\mathbf S}\) satisfying the same commutation algebra as \(\hat{\mathbf L}\):
\[
[\hat S_i,\hat S_j]=i\hbar\epsilon_{ijk}\hat S_k,\qquad
\hat S^2|s,m_s\rangle=\hbar^2 s(s+1)|s,m_s\rangle,\qquad
\hat S_z|s,m_s\rangle=\hbar m_s|s,m_s\rangle.
\]
For spin-1/2 particles (electrons, protons, neutrons), \(s=\tfrac12\) and \(m_s=\pm\tfrac12\) — only two states. The spin operators are represented by the Pauli matrices: \(\hat{\mathbf S}=\frac{\hbar}{2}\boldsymbol\sigma\), where
\[
\sigma_x=\begin{pmatrix}0&1\\1&0\end{pmatrix},\quad
\sigma_y=\begin{pmatrix}0&-i\\i&0\end{pmatrix},\quad
\sigma_z=\begin{pmatrix}1&0\\0&-1\end{pmatrix},
\]
acting on the two-component spinor \(|s,m_s\rangle=\binom{1}{0}\) (spin up) or \(\binom{0}{1}\) (spin down). The Pauli matrices satisfy \(\sigma_i^2=I\), \(\{\sigma_i,\sigma_j\}=2\delta_{ij}I\), and \([\sigma_i,\sigma_j]=2i\epsilon_{ijk}\sigma_k\) — the \(su(2)\) algebra in its simplest representation (Level A [D20-B27, B30]).

The Stern–Gerlach experiment (1922, [D20-B16]) provided the first direct evidence for spin space quantization. A beam of silver atoms passes through an inhomogeneous magnetic field; the field gradient exerts a force \(F_z=\mu_z\,\partial B_z/\partial z\) on the magnetic moment \(\boldsymbol\mu=-g_s\frac{e}{2m_e}\hat{\mathbf S}\) (with \(g_s\approx2\)), splitting the beam according to the spin projection \(m_s\). For spin-1/2, only *two* spots appear — spin up and spin down — not the continuous distribution expected from classical angular momentum. This was the experimental discovery that angular momentum is quantized in units of \(\hbar/2\) for spin-1/2 particles, and it is the foundation of all spin physics (Level A [D20-B16]; detailed experimental history → Part 8).

In a uniform magnetic field \(\mathbf B=B_0\hat z\), the spin Hamiltonian is the Zeeman term \(\hat H_Z=-\boldsymbol\mu\cdot\mathbf B=g_s\frac{e\hbar}{4m_e}B_0\sigma_z\), giving the energy splitting
\[
\Delta E=g_s\frac{e\hbar}{2m_e}B_0=2\mu_B B_0,
\]
where \(\mu_B=e\hbar/(2m_e)=9.27\times10^{-24}\) J/T is the Bohr magneton. The spin precesses around the field at the Larmor frequency \(\omega_L=g_s\mu_B B_0/\hbar\) — the basis of nuclear magnetic resonance (NMR) and electron spin resonance (ESR), and of atomic clocks (Level A [D20-B27]; applications → PHYS-D44).

### 7.6.2 Addition of angular momentum

When two angular momenta \(\hat{\mathbf J}_1\) and \(\hat{\mathbf J}_2\) combine (e.g., orbital + spin, or two spins), the total \(\hat{\mathbf J}=\hat{\mathbf J}_1+\hat{\mathbf J}_2\) has quantum numbers \(j\) ranging from \(|j_1-j_2|\) to \(j_1+j_2\) in integer steps, with \(2j+1\) magnetic substates for each \(j\). The coupling is described by Clebsch–Gordan coefficients \(\langle j_1m_1j_2m_2|jm\rangle\), which give the probability amplitudes for finding the coupled state \(|j,m\rangle\) in the product basis \(|j_1m_1\rangle|j_2m_2\rangle\). For two spin-1/2 particles, the four product states decompose into a singlet \(j=0\) (antisymmetric, \(m=0\)) and a triplet \(j=1\) (symmetric, \(m=-1,0,+1\)) — the singlet is the maximally entangled state \(|\uparrow\downarrow\rangle-\!|\downarrow\uparrow\rangle)/\sqrt{2}\), the prototype of quantum entanglement (→ PHYS-D24) (Level A [D20-B27, B34]).

The exchange symmetry of the coupled states is crucial for identical particles: the singlet (antisymmetric spin) must pair with symmetric spatial wavefunctions for fermions, while the triplet (symmetric spin) pairs with antisymmetric spatial wavefunctions — this is the origin of the Pauli exclusion principle and the exchange interaction in atoms and molecules (→ §7.7, PHYS-D18) (Level B [D20-B27]).

**Worked Example 7.6 — Larmor precession frequency of an electron.** An electron in a magnetic field \(B_0=1.0\) T precesses at the Larmor frequency. With \(g_s\approx2\), the Zeeman splitting is
\[
\Delta E=2\mu_B B_0=2(9.27\times10^{-24}\text{ J/T})(1.0\text{ T})=1.85\times10^{-23}\text{ J}.
\]
The precession frequency \(\omega_L=\Delta E/\hbar=1.85\times10^{-23}/1.055\times10^{-34}=1.76\times10^{11}\) rad/s, corresponding to \(\nu_L=\omega_L/2\pi=28.0\) GHz — the electron spin resonance frequency at 1 T, used in EPR spectroscopy and quantum computing (electron spins as qubits → PHYS-D24/D44). **Unit check:** \(\mu_B=e\hbar/2m_e\): C·J·s/kg = C·(kg·m²·s⁻²)·s/kg = C·m²·s⁻¹... in SI, \(\mu_B=9.27\times10^{-24}\) J/T ✓; \(\Delta E=2\mu_B B\): J/T·T = J ✓; \(\omega=\Delta E/\hbar\): J/(J·s) = s⁻¹ (rad/s, rad dimensionless) ✓; \(\nu=\omega/2\pi\): Hz ✓. The Larmor frequency scales linearly with \(B_0\): at Earth's field \(B\sim50\) µT, \(\nu_L\sim1.4\) MHz — the basis of geomagnetic navigation and animal magnetoreception (Level B [D20-B27]).

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IV — Modern Physics and Relativity
CURRENT DOMAIN:        20 — Quantum Mechanics
CURRENT DOCUMENT ID:   PHYS-D20
CURRENT PART:          7 IN PROGRESS
CURRENT CHAPTER:       Ch. 7 (Part 7 — Physical Phenomena and Mechanisms)
COMPLETED SECTIONS:    Part 7 §7.4.1–7.4.2 (rigid rotor: Ĥ=L̂²/2I,
                       E_l=ħ²l(l+1)/2I, (2l+1)-fold m-degeneracy from
                       rotational symmetry, l(l+1) vs l² quantum
                       signature; applications: diatomic rotational
                       spectra ΔE=ħ²(l+1)/I →D19, nuclear rotation
                       E_I=ħ²I(I+1)/2ℐ →D22); Part 7 §7.5.1–7.5.3
                       (hydrogen: ψ_nlm=R_nl(r)Y_l^m, quantum numbers
                       n,l,m; E_n=−13.6 eV/n² Bohr formula, n²-fold
                       accidental degeneracy; node counting n−1;
                       Bohr radius a_0=0.529 Å; Runge–Lenz vector →
                       SO(4) dynamical symmetry; fine structure ~α²mc²
                       ~10⁻⁴ eV, Lamb shift ~10⁻⁶ eV →D21; Zeeman/
                       Stark →§7.8; central-field method for multi-
                       electron atoms →D18, shell structure, Madelung
                       rule)
IN PROGRESS SECTIONS:  Part 7 §7.7 (identical particles, Pauli exclusion)
WORD COUNT:            This installment ~3,000; cumulative ~47,258
                       (Inst-01: 4,247; Inst-02: 5,920; Inst-03: 5,397;
                       Inst-04: 7,166; Inst-05: 7,620; Inst-06: 6,017;
                       Inst-07: 4,297; Inst-08: 3,593; Inst-09: ~3,000)
WORKED EXAMPLES:       Worked Example 7.4: HCl rotational constant —
                       μ=1.62×10⁻²⁷ kg, r_e=1.27 Å, I=2.61×10⁻⁴⁷ kg·m²,
                       B=2.13×10⁻²² J, ν=321 GHz, λ(0→1)=0.31 mm;
                       Worked Example 7.5: hydrogen Hα transition —
                       ΔE=1.89 eV, λ=659 nm (obs. 656.3 nm), Rydberg
                       formula 1/λ=R_∞(1/n_f²−1/n_i²), R_∞=1.097×10⁷ m⁻¹
FIGURES:               Fig 7.2 rigid rotor levels + hydrogen levels with
                       Balmer transitions and radial wavefunctions
IMPORTANT CONCEPTS ESTABLISHED: rigid rotor as angular-momentum template;
                       l(l+1) spectrum vs l² classical; (2l+1) degeneracy
                       = rotational symmetry; hydrogen n,l,m quantum
                       numbers; accidental degeneracy = dynamical
                       symmetry (Runge–Lenz → SO(4)); fine structure vs
                       Lamb shift hierarchy; central-field approximation
                       → periodic table
CROSS-REFERENCES CREATED: PHYS-D01–D03, PHYS-D15, PHYS-D18/D19 (atomic/
                       molecular structure), PHYS-D21 (QED, Lamb shift,
                       Dirac fine structure), PHYS-D22 (nuclear rotation),
                       PHYS-D24, PHYS-D25, PHYS-D26/D42 (electron
                       correlation, computation), PHYS-D44, PHYS-D49
UNRESOLVED RESEARCH QUESTIONS: none blocking
KNOWN ERRORS REQUIRING REVIEW: none known; numbering divergence continues
                       (TOC planned §7.4–7.5 in Inst-16; actual Inst-09)
EXACT NEXT GENERATION TASK: Write PHYS-D20-Inst-10.md — Part 7 §7.7:
                       identical particles (symmetrization postulate,
                       bosons/fermions, Pauli exclusion principle, Slater
                       determinants, exchange energy, helium atom intro
                       →D18); then §7.8 time-independent perturbation
                       (nondegenerate first/second order, degenerate case,
                       variational principle, Rayleigh–Ritz, applications:
                       anharmonic oscillator, Stark, Zeeman, helium, H₂⁺)
                       if scope permits.
```
