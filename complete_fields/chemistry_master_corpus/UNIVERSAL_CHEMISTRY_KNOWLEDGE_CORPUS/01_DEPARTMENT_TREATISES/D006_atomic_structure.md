---
title: "D006 — Atomic Structure and Atomic Chemistry"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D006_atomic_structure.md
document_type: document
last_reviewed: 2026-11-24
---
# D006 — Atomic Structure and Atomic Chemistry
- Domain ID: D006
- Department: II — Atomic, Molecular and Quantum Chemistry
- Version: 0.4
- Created: 2026-11-24
- Authoring agent: B
- Last revised: 2026-11-24 (v0.4 expansion — added §3.7, §4.7, §7.5, §8.6, §10.2, EX-A20–A25, +2 equations, +2 glossary entries, +2 bibliography entries; fixed stale v0.2 footer)
- Status: draft
- Cross-references: D001, D002, D007, D008, D009, D010, D016, D042, D045

## 1. Definition and Scope

Atomic structure concerns the internal composition of atoms: the nucleus (protons and neutrons) and the surrounding electron cloud, and the quantum-mechanical states those electrons occupy. Atomic chemistry is the subfield that uses this understanding to explain and predict how atoms behave chemically — ionization energies, electron affinities, atomic radii, spectroscopy, the periodic law, and the pathways by which atoms lose, gain, or share electrons to form ions, molecules, and extended solids.

This treatise covers the experimentally established framework: nuclear composition and mass; the Bohr–Sommerfeld models and their failures; the quantum-mechanical wave mechanics of hydrogen-like atoms; multi-electron atoms and the Pauli exclusion, Aufbau and Hund rules; the periodic table as an electronic-structure phenomenon; atomic spectra and their analysis; ionization, electron capture, photoionization, and charge-exchange processes; and the isotopic dimension of atomic chemistry. The mathematical machinery of quantum chemistry proper — molecular Hamiltonians, basis sets, correlated wavefunctions — is deferred to D007, but the atomic Hamiltonian treated here is the foundation on which D007 is built.

## 2. History of Atomic Theory

The atomic hypothesis descends from the *atomos* of Leucippus and Democritus (5th century BCE), but it remained a metaphysical claim until the 19th century. Dalton's atomic theory (1808) gave atoms chemical reality: discrete, indivisible particles each with a characteristic mass, combining in fixed ratios. Cannizzaro's 1858 distinction between atomic and equivalent weights rescued Avogadro's hypothesis and fixed atomic weights on a consistent scale.

The discovery of the electron by J. J. Thomson (1897, cathode rays) proved atoms were divisible. Rutherford's α-particle scattering experiments (1911) revealed the nuclear atom: a tiny, dense, positively charged nucleus containing nearly all the mass, surrounded by electrons. Niels Bohr's model (1913) quantized hydrogen's orbits and reproduced the Balmer series; Sommerfeld added elliptical orbits and fine structure. These models were nonetheless empirical. The decisive transition came in 1925–1926: Heisenberg's matrix mechanics and Schrödinger's wave mechanics unified into quantum mechanics, explaining atomic spectra from first principles. Pauli (1925) supplied the exclusion principle; Dirac (1928) predicted the positron and the electron's intrinsic spin and magnetic moment; and Uhlenbeck and Goudsmit (1925) gave spin a mechanical picture.

The nuclear side progressed in parallel: Chadwick discovered the neutron (1932), and accelerator-based mass spectrometry (Bainbridge, Aston) established isotopic masses with high precision. Atomic number Z, not atomic weight, is the true ordering principle of the periodic table — Moseley (1913) demonstrated this through characteristic X-ray frequencies, which scale approximately as Z².

## 3. Mathematical Foundation: The One-Electron Atom

### 3.1 The Hamiltonian

For a nucleus of charge Ze fixed in space, the non-relativistic Hamiltonian of a hydrogen-like atom (one electron) is:

Ĥ = −(ħ²/2mₑ)∇² − Ze²/(4πε₀r)

where ħ is the reduced Planck constant (ħ = h/2π ≈ 1.054 571 817×10⁻³⁴ J·s), mₑ is the electron mass (9.109 383 7×10⁻³¹ kg), ε₀ is the vacuum permittivity, r is the electron–nucleus distance, and ∇² is the Laplacian in spherical coordinates. The first term is the kinetic energy operator, the second the Coulomb attraction. This Hamiltonian is separable in spherical coordinates because of the 1/r form of the potential.

Separating the wavefunction as ψ(r,θ,φ) = R(r)Θ(θ)Φ(φ) yields three ordinary differential equations whose solutions are the hydrogenic orbitals:

ψ_{nlm}(r,θ,φ) = R_{nl}(r) · Y_{lm}(θ,φ)

- R_{nl}(r) is the radial function; n (principal quantum number) = 1, 2, 3, … determines energy; l (azimuthal/angular momentum quantum number) = 0, 1, …, n−1.
- Y_{lm}(θ,φ) are spherical harmonics, labeled by l and the magnetic quantum number m = −l, …, +l.
- An additional quantum number s = ±½ (spin) is required; spin does not appear in the non-relativistic Schrödinger equation but follows from the Dirac equation and is confirmed experimentally (Stern–Gerlach, electron paramagnetic resonance).

### 3.2 Energy levels

The bound-state energies of hydrogen-like ions depend only on n:

E_n = − (mₑ e⁴ / (8 ε₀² h²)) · Z² / n² = −13.605 693 122 eV · Z² / n²

For hydrogen (Z = 1), E₁ = −13.606 eV (ionization energy), E₂ = −3.4015 eV, etc. In wavenumbers, the Rydberg formula follows:

1/λ = R_∞ Z² (1/n_f² − 1/n_i²),   R_∞ = mₑe⁴/(8ε₀²hc) ≈ 109 737.315 7 cm⁻¹

with finite nuclear-mass correction replacing R_∞ by R_M = R_∞·M/(M+mₑ) ≈ R_∞(1 − mₑ/M) for nuclear mass M.

Relativistic corrections (fine structure), electron spin–orbit coupling, and Lamb shift (QED) split levels that share n: the fine-structure splitting scales as α² E_n Z⁴ (α = 1/137.036 ≈ fine-structure constant). The Lamb shift — the 2s–2p₁/₂ splitting of about 1058 MHz in hydrogen — requires quantum electrodynamics and was a landmark precision test.

### 3.3 Radial wavefunctions and nodes

The hydrogenic radial function is:

R_{nl}(r) = N_{nl} e^{−ρ/2} ρ^l L_{n−l−1}^{2l+1}(ρ),   ρ = 2Zr/(na₀)

where N_{nl} is a normalization constant, a₀ = 4πε₀ħ²/(mₑe²) ≈ 5.291 772 1×10⁻¹¹ m is the Bohr radius, and L are the associated Laguerre polynomials. The number of radial nodes is n − l − 1; total nodes (radial + angular) = n − 1. Expectation values ⟨r⟩_{nl} scale as n²a₀/Z; ⟨1/r⟩ = Z/(a₀n²), which explains why inner-shell penetration and shielding matter for multi-electron atoms.

### 3.4 Angular momentum and selection rules

Atomic eigenstates carry orbital angular momentum quantum number l with magnitude √(l(l+1))ħ and projection mħ on the quantization axis. Photon absorption/emission electric-dipole selection rules are:

Δl = ±1,   Δm = 0, ±1

(Δn unrestricted; spin is unchanged to first order because the photon carries one unit of angular momentum, ħ). Violations (forbidden lines) occur via magnetic-dipole, electric-quadrupole, or two-photon transitions, or through configuration mixing in heavy atoms. The selection rules are derived in D010 and used throughout atomic spectroscopy.

### 3.5 Radial expectation values and the shape of hydrogenic orbitals

A small set of closed-form expectation values characterizes how far a hydrogenic electron typically sits from the nucleus:

- ⟨1/r⟩_{nl} = Z/(a₀n²) — independent of l, which is why orbital energies depend only on n in the pure Coulomb problem.
- ⟨r⟩_{nl} = (a₀/2Z)[3n² − l(l+1)] — mean radius; grows as n² for fixed l.
- ⟨r²⟩_{nl} = (a₀²n²/2Z²)[5n² + 1 − 3l(l+1)] — mean-square radius (1s gives 3a₀²; 2s gives 42a₀², consistent with ⟨r⟩ = 6a₀), used for polarizabilities and van der Waals coefficients.
- Virial theorem for a Coulomb potential: ⟨T⟩ = −E and ⟨V⟩ = 2E, so half the binding energy is kinetic and half potential on average.

Worked numbers (Z = 1 unless stated):

- H 1s: ⟨r⟩ = 1.5a₀ ≈ 0.794 Å; the most probable radius (maximum of r²|R_{10}|²) is exactly a₀ ≈ 0.529 Å. The radial probability distribution is broad — only P(r < a₀) = 1 − 5e⁻² ≈ 0.323 of the electron density lies inside one Bohr radius, while P(r < 2a₀) = 1 − 13e⁻⁴ ≈ 0.762. "Atomic radius" is therefore a convention, not a sharp boundary.
- He⁺ (Z = 2) 1s: every length scale contracts by 1/Z, so ⟨r⟩ ≈ 0.397 Å — hydrogenic orbitals shrink inversely with nuclear charge, and energies grow as Z².
- H 2s vs 2p: both have n = 2 but ⟨r⟩_{2s} = 6a₀ > ⟨r⟩_{2p} = 5a₀; more importantly, 2s has a radial node (n − l − 1 = 1) at r = 2a₀/Z, so part of its amplitude lies close to the nucleus. This penetration lowers the energy of 2s below 2p in multi-electron atoms (§4.5) and underlies the Madelung (n + l) filling rule.

The hydrogenic results are exact only for one-electron systems; in multi-electron atoms the same functions serve as a basis for Hartree–Fock and correlated calculations (D007), and deviations (non-integer effective quantum numbers) are absorbed into the self-consistent potential.

### 3.6 The radial equation, the centrifugal barrier, and quantum defects

Writing R_{nl}(r) = u_{nl}(r)/r removes the first-derivative term and gives the radial Schrödinger equation in one-dimensional form:

−(ħ²/2mₑ) d²u/dr² + V_eff(r) u = E u,   V_eff(r) = ħ²l(l+1)/(2mₑr²) − Ze²/(4πε₀r)

The first term of V_eff is the **centrifugal barrier**: an angular-momentum-dependent repulsion that classically forbids an electron with l > 0 from reaching the nucleus. It has a minimum at r* = l(l+1)a₀/Z (for hydrogenic scaling), and for l > 0 the barrier's inner wall sits at energies above the bound-state energies — an electron can only occupy a state inside the barrier by quantum tunneling. This is the microscopic origin of "penetration": s electrons (l = 0, no barrier) reach the nucleus freely, p electrons tunnel through a small barrier, d and f electrons see a barrier so high and wide that they are effectively excluded from the core region. The penetration ordering s > p > d > f thus follows directly from the centrifugal term — it is not an empirical rule.

The same physics explains why hydrogenic energies E_n ∝ 1/n² fail quantitatively in multi-electron atoms. An outer (Rydberg) electron in an alkali atom orbits a compact, nearly spherical core of charge +e (ion core). The core electrons' penetration modifies the effective potential inside, and the level energies are better described by the **quantum-defect formula**:

E_{n,l} ≈ −R_M/(n − δ_l)²

where δ_l (the quantum defect) measures the non-Coulomb phase shift accumulated in the core. Defects are largest for s (δ ~ 1–2 for alkali metals) and decrease rapidly with l, approaching zero for high-l (hydrogenic) orbitals; approximate alkali values include Na δ_s ≈ 1.35, δ_p ≈ 0.86, δ_d ≈ 0.01 (literature values; consult NIST for precision). Each Rydberg series (fixed l) converges to the ionization limit as n → ∞ because a highly excited electron spends almost all its time outside the core where the potential is pure Coulomb — the series limit is the ionization energy itself, a direct experimental proof of the shell model. Quantum defects thus encode, in a single number per l, the entire non-hydrogenic core structure.

### 3.7 Node counting, radial probability maxima, and worked orbital geometry

Three bookkeeping rules let one reconstruct a hydrogenic orbital's shape without plotting it:

- **Nodes:** radial nodes = n − l − 1; angular nodes = l (in θ) plus |m| (in φ). Total nodes = n − 1.
- **Most probable radius:** for "circular" states (l = n − 1, no radial nodes) the radial probability density r²|R|² peaks at r_mp = n²a₀/Z — the Bohr-orbit radius recovered quantum-mechanically. For H 3d this is 9a₀ ≈ 4.76 Å; the expectation value ⟨r⟩_{3d} = (a₀/2Z)[3·9 − 6] = 10.5a₀/Z ≈ 5.56 Å is larger still, because the distribution carries a long tail.
- **Inner probability:** the cumulative probability inside radius R for 1s is P(r < R) = 1 − e^{−2Zρ}(1 + 2Zρ + 2(Zρ)²) with ρ = R/a₀ — a closed form useful for estimating penetration: at Zρ = 1, P = 1 − 5e⁻² ≈ 0.323; at Zρ = 2, P = 1 − 13e⁻⁴ ≈ 0.762.

Worked check — the 4f orbital (n = 4, l = 3): zero radial nodes, three angular nodes, ⟨r⟩ = (a₀/2Z)[3·16 − 12] = 18a₀/Z, ⟨1/r⟩ = Z/(16a₀). In a lanthanide atom the 4f orbitals are buried inside the filled 5s/5p "xenon core" — which is why 4f electrons are chemically inert (the nucleus is poorly shielded, so the contracted orbitals feel a high effective charge) and why lanthanide chemistry is uniformly +3 (D068). The same node-counting logic applied to transition-metal d orbitals explains why (n−1)d penetrates poorly and why ns electrons ionize before (n−1)d despite the lower n.

## 4. Multi-Electron Atoms

### 4.1 The central-field approximation and screening

For atoms with N electrons the Hamiltonian gains electron–electron repulsion:

Ĥ = Σᵢ [−(ħ²/2mₑ)∇ᵢ² − Ze²/(4πε₀rᵢ)] + Σ_{i<j} e²/(4πε₀rᵢⱼ)

The rᵢⱼ terms prevent exact solution. The central-field approximation replaces the interelectronic potential by an effective spherically symmetric field V_eff(rᵢ) ≈ −Ze²/(4πε₀rᵢ) + Σⱼ⟨e²/(4πε₀rᵢⱼ)⟩; each electron then occupies a hydrogenic-like orbital with non-integer effective principal quantum number. This yields the familiar shells and subshells and is the basis of the periodic table's structure.

Screening: inner electrons partially cancel the nuclear charge. A simple, widely used parametrization of screening is Slater's rules (below), but accurate shielding factors come from Hartree–Fock or correlated calculations (D007).

### 4.2 Slater's rules (empirical screening model)

For an electron in a group (ns, np): electrons in the same (ns,np) group contribute 0.35 each (0.30 for 1s); electrons in the n−1 shell contribute 0.85; electrons in shells n−2 and lower contribute 1.00. For nd/np (d- or f-electrons): same-group 0.35, all inner electrons 1.00. The effective nuclear charge is Z_eff = Z − S. The Slater orbital energy is then approximated as:

E_{n*} ≈ −13.6 eV · (Z − S)² / n*²,  n* = 1,2,3,4,5,6 → 1,2,3,3.7,4.0,4.2

Slater's rules are semi-empirical — they reproduce valence ionization trends reasonably but are not quantitatively accurate for core or transition-metal states.

### 4.5 Penetration, shielding, and a worked Slater example

The reason orbitals with the same n but different l do not share one energy in multi-electron atoms is penetration: an orbital with radial nodes (e.g., 2s, 3s, 3p) has amplitude near the nucleus where it feels the nearly unscreened nuclear charge, lowering its energy relative to a nodeless orbital at the same n. s orbitals penetrate more than p, p more than d — this single effect explains the (n + l) filling rule and most periodic anomalies.

**Worked example — shielding constants.** For the outermost electron of sodium (1s²2s²2p⁶3s¹), the 3s electron sees: 8 electrons in the n = 2 shell at 0.85 each (6.80), 2 electrons in 1s at 1.00 each (2.00), and the other n = 3 electron at 0.35 (none here — sodium has only one 3s electron, so no same-group contribution). Total S = 8.80, Z_eff = 11 − 8.80 = 2.20, and n* = 3, giving E ≈ −13.6(2.20)²/9 ≈ −7.3 eV — the right ballpark for the first ionization energy of Na (5.14 eV; the Slater estimate overbinds because the orbital energy is not exactly the ionization energy, and relaxation is neglected).

For chlorine (1s²2s²2p⁶3s²3p⁵), a 3p electron is shielded by the other 3s²3p⁴ electrons (6 × 0.35 = 2.10), the n = 2 shell (8 × 0.85 = 6.80), and 1s² (2 × 1.00 = 2.00): S = 10.90, Z_eff = 17 − 10.90 = 6.10. The trend Z_eff(Na 3s) < Z_eff(Cl 3p) < Z_eff(Ar 3p) mirrors rising ionization energies across period 3 — the periodic law in miniature.

**Why Be and N are anomalies:** beryllium's 2s² and nitrogen's half-filled 2p³ configurations are exchange-stabilized closed subshells, so removing an electron costs more than the smooth trend predicts; boron and oxygen, which break those stable configurations, have lower-than-trend ionization energies. These anomalies are direct signatures of exchange energy and subshell stability — not failures of the model.

### 4.3 Pauli exclusion, Aufbau, Hund

The Pauli exclusion principle — no two electrons may share all four quantum numbers (n, l, m_l, m_s) — limits each subshell to 2(2l+1) electrons: s = 2, p = 6, d = 10, f = 14. Maximum occupancy per shell n².

The Aufbau principle fills orbitals in order of increasing energy. Strictly, orbital filling follows energy minimization of the whole atom, not a rigid one-electron ordering; exceptions exist (Cr: 4s¹3d⁵; Cu: 4s¹3d¹⁰). Hund's first rule states that within a subshell, electrons maximize total spin S (parallel spins) to minimize Coulomb exchange repulsion; this explains why carbon's ground state is ³P, not ¹D or ¹S.

Term symbols: atomic states are labeled ^{2S+1}L_J where S is total spin, L the total orbital angular momentum (S,P,D,F… for L = 0,1,2,3…), and J = |L−S|…L+S the total angular momentum. Carbon ground term ³P; nitrogen ⁴S; oxygen ³P; halogens ²P_{3/2}. LS coupling (Russell–Saunders) is valid for light atoms; intermediate and jj coupling apply to heavier atoms.

### 4.4 Configuration interaction and correlation

The single-configuration picture fails for degenerate or near-degenerate states (e.g., transition metals, excited states). Configuration interaction (CI) mixes determinants; electron correlation — the residual Coulomb correlation beyond the mean-field exchange — lowers the true energy below the Hartree–Fock limit by amounts that are small per atom but essential for chemical accuracy. Atomic benchmarks: the non-relativistic energy of the helium atom is −79.005 eV (i.e., −2.903 724 hartree relative to He²⁺ + 2e⁻ at rest, an established benchmark value); the Hartree–Fock limit is −2.861 68 hartree, so correlation contributes ≈ 0.042 hartree ≈ 1.14 eV (established).

### 4.6 Angular-momentum coupling: LS, jj, and Hund's rules worked

Open-shell atoms require coupling the individual electron angular momenta into total quantum numbers. Two limiting schemes exist:

- **LS (Russell–Saunders) coupling:** valid when interelectronic repulsion dominates over spin–orbit coupling — light atoms and most of the periodic table's chemistry. Total spin S = Σsᵢ and total orbital L = Σlᵢ couple first; then J = |L−S|…L+S.
- **jj coupling:** valid when spin–orbit coupling dominates — heavy atoms (roughly Z ≳ 80) and highly ionized species, where individual j = l ± s are good quantum numbers. Intermediate coupling blends the two.

Hund's three rules, in order of decreasing energy scale, determine the lowest term: (1) maximize S; (2) for fixed S, maximize L; (3) for less-than-half-filled subshells take the smallest J = |L−S|, for more-than-half-filled take the largest J = L+S.

**Worked example — the oxygen atom.** Ground configuration 2p⁴. The four p electrons obey Pauli in the three m_l ∈ {−1,0,+1} orbitals with two spins each. Maximizing S: place one electron in each of three orbitals with parallel spins and pair the fourth → S = 1 (triplet). Possible terms from p⁴: ³P, ¹D, ¹S. Hund rule 1 puts ³P lowest; for p⁴ — *more* than half filled — Hund rule 3 selects the largest J, so J = L+S = 1+1 = 2. The ground state is ³P₂ — confirmed by atomic-beam magnetic-resonance and optical spectroscopy, and the reason atomic oxygen has a nonzero magnetic moment (three unpaired-spin-equivalent electrons, total spin projection |M_S| = 1).

This term structure has direct chemical consequences: O's ³P ground state means O₂'s bonding MO analysis (D009) must conserve spin, and the ¹D and ¹S excited terms of atomic oxygen (at ~1.97 eV and ~4.19 eV above ground, established values) are spin-forbidden from the ground term yet accessible by electron impact — they dominate auroral red/green emission lines (D043).

### 4.7 Worked Slater shielding across the transition series

Slater's rules become more interesting — and less accurate — for transition metals, where the (n−1)d subshell sits between the valence ns and the noble-gas core. Two worked cases show both the utility and the limits.

**Iron atom, 4s electron (ground configuration [Ar]3d⁶4s²).** For a 4s electron the same-(ns,np) group contains the other 4s electron (0.35); the n−1 shell (n = 3: 3s²3p⁶3d⁶ = 14 electrons) contributes 0.85 each → 11.90; the n = 2 shell (8 electrons) contributes 1.00 each → 8.00; the 1s² contributes 2.00. Total S = 0.35 + 11.90 + 8.00 + 2.00 = 22.25, so Z_eff(4s) = 26 − 22.25 = 3.75. With n* = 3.7 for n = 4: E ≈ −13.6(3.75)²/(3.7)² ≈ −14.0 eV.

**Iron atom, 3d electron.** For a 3d electron the rules differ: same-group (3d) electrons shield 0.35 each → 5 × 0.35 = 1.75 for the other five d electrons; *all* electrons in shells to the left contribute 1.00 — that is 3s²3p⁶ (8), 4s² (2), and everything below (10) = 20 electrons → 20.00. Total S = 21.75, Z_eff(3d) = 26 − 21.75 = 4.25. (Slater's d-rule counts the 4s electrons as fully shielding, which is an approximation — in reality 4s penetrates outside 3d and shields it only partially.)

**Interpretation.** Z_eff(4s) ≈ 3.75 < Z_eff(3d) ≈ 4.25 even though n is smaller for 3d — the 4s orbital penetrates closer to the nucleus through the 3d shell, so it is *less* shielded in practice and ionizes first. This is the same penetration physics as §3.6, now applied to explain why transition metals lose ns before (n−1)d electrons, and why successive ionization energies jump when the d count becomes half- or fully-filled. The quantitative failure is instructive too: the experimental first ionization energy of Fe is 7.90 eV, roughly half the Slater estimate — orbital energies are not ionization energies (relaxation and correlation are neglected), a caveat that applies to every Slater calculation in this treatise.

**Across the series:** the same exercise for Cr ([Ar]3d⁵4s¹, IE₁ = 6.77 eV) vs Mn ([Ar]3d⁵4s², IE₁ = 7.43 eV) shows why Cr's anomalous configuration costs less to ionize — removing the 4s electron leaves a stable half-filled 3d⁵ core. The half-filled and filled d-subshell stability that produces the Cr/Cu configuration anomalies (§4.3) is the same exchange stabilization visible in the anomalous first ionization energies of Fe (7.90 eV, dip), Co (7.88 eV, dip), and Ni (7.64 eV, dip) relative to their neighbors — established periodic anomalies, reproduced qualitatively by exchange arguments and quantitatively only by correlated calculations (D007).

## 5. Isotopes, Nuclear Structure, and Atomic Mass

### 5.1 Nuclear composition

A nucleus of mass number A contains Z protons and N = A − Z neutrons. Nuclear mass M_nuc = Zm_p + Nm_n − B/c² where B is the binding energy; atomic mass includes Z electrons minus ionization energy contributions (~keV scale). Isotopes share Z but differ in N; isobars share A; isotones share N.

### 5.2 Isotopic masses and mass spectrometry

Mass spectrometry measures mass-to-charge ratio m/z with parts-per-billion to parts-per-trillion precision (D086, D087). The atomic mass unit u = 1.660 539 066 60×10⁻²⁷ kg is defined as 1/12 the mass of a neutral ¹²C atom. Standard atomic weights are weighted averages over terrestrial isotopic abundances and carry uncertainties reflecting natural variation. Isotope ratios (e.g., ¹³C/¹²C, ¹⁸O/¹⁶O) are measured relative to Vienna Pee Dee Belemnite (VPDB) for carbon and VSMOW for hydrogen/oxygen; δ notation:

δ¹³C (‰) = [(¹³C/¹²C)_sample / (¹³C/¹²C)_std − 1] × 1000

### 5.3 Radioisotopes

Unstable nuclei decay by α, β⁻, β⁺, electron capture, or spontaneous fission with characteristic half-lives. Nucleosynthesis pathways (pp chain, CNO cycle, s-process, r-process, supernovae) set the cosmic isotopic distribution; see D042 and D045. Trace isotope analysis is fundamental to geochemistry, cosmochemistry, forensic science, and nuclear chemistry.

### 5.4 Mass defect, binding energy, and isotopic abundance

Because nucleons bound together have less mass than free nucleons, a nucleus of mass M(A,Z) satisfies M(A,Z) = Zm_p + Nm_n − B(A,Z)/c². The binding energy per nucleon B/A peaks near iron-56 (~8.8 MeV/nucleon) and falls for both lighter and heavier nuclei — which is why fusion releases energy below iron and fission above it. For deuterium (²H), B = 2.224 566 MeV — the smallest bound nucleus and the energy released when two protons and a neutron fuse. Isotopic abundances vary naturally: hydrogen is ~99.985% ¹H and ~0.015% ²H (natural abundance; the exact figure varies with source, so cite standard tables when precision matters); carbon is 98.93% ¹²C and 1.07% ¹³C. These abundance differences produce measurable mass differences between otherwise identical molecules — the physical basis of isotope-ratio mass spectrometry and isotope effects on reaction rates (D017, D045).

### 5.5 Nuclear shell structure and the semi-empirical mass formula

Just as electrons fill atomic shells, protons and neutrons fill nuclear shells — but with strong spin–orbit coupling that reorganizes the level ordering. The resulting **magic numbers** N or Z = 2, 8, 20, 28, 50, 82, 126 (and predicted 184) mark nuclei of exceptional stability: doubly magic ⁴He, ¹⁶O, ⁴⁰Ca, ²⁰⁸Pb, ⁷⁸Ni have anomalously high binding energies per nucleon, very small neutron/proton capture cross sections, and long lifetimes. The shell model (Mayer and Jensen, Nobel 1963) explains this by j-j coupling of nucleon orbitals analogous to atomic spin–orbit splitting; the residual pairing interaction makes even–even nuclei more bound than odd-A neighbors, producing the characteristic odd–even staggering of masses.

On a macroscopic scale, binding energies are smooth enough to be described by the **Weizsäcker semi-empirical mass formula**, a liquid-drop model:

B(A,Z) ≈ a_v A − a_s A^{2/3} − a_c Z(Z−1)/A^{1/3} − a_a (A−2Z)²/A + δ(A,Z)

with terms for volume binding (a_v ≈ 15.8 MeV), surface tension (a_s ≈ 18.3 MeV), Coulomb repulsion (a_c ≈ 0.714 MeV), neutron–proton asymmetry (a_a ≈ 23.2 MeV), and a pairing term δ (≈ ±12 MeV/√A). The coefficients are fitted to masses, not derived from first principles. The formula reproduces the parabolic isobaric mass chains (why β decay moves nuclei toward stability), the fission barrier (~5–6 MeV for actinides), and the fusion energetics of light nuclei — and its failures near magic numbers are precisely what revealed shell structure. Nuclear physics thus feeds directly back into atomic mass metrology: the atomic mass evaluation (AME) underlies every isotopic mass quoted in this treatise and in D086/D087.

## 6. The Periodic Law and Electron Configuration

The periodic table (Mendeleev 1869; Moseley's atomic-number basis 1913) is an empirical ordering that becomes a consequence of quantum mechanics: elements with the same valence configuration recur periodically because orbital energies and degeneracies repeat each shell. Periodicity is strongest for main-group elements; transition metals show the Aufbau filling of (n−1)d and ns orbitals with near-degeneracy, giving variable oxidation states and paramagnetism. Lanthanides and actinides fill f orbitals.

Periodic trends follow directly from shell structure:

- Atomic/ionic radius decreases across a period (increasing Z_eff at constant shell) and increases down a group (increasing n).
- Ionization energy generally increases across a period, decreases down a group; anomalies (Group 13 and 16 dips) reflect subshell stability (e.g., Be 2s² and N half-filled p³ resist ionization).
- Electron affinity peaks near halogens; noble gases have negative (unbound) affinities.
- Electronegativity (Pauling scale, or Allred–Rochow/Zhang electronegativity) tracks valence electron attraction; see D001 for the operational definition and D053 for modern formulations.

These trends are explained, not merely catalogued, by the shielding and penetration effects derived above: s orbitals penetrate closer to the nucleus than p orbitals at the same n, making ns electrons more tightly bound than np — the origin of the n+l (Madelung) filling rule: orbitals fill in order of increasing (n+l), then increasing n (1s; 2s,2p; 3s,3p; 4s,3d,4p; 5s,4d,5p; 6s,4f,5d,6p; 7s,5f,6d,7p).

## 7. Atomic Spectra

### 7.1 Emission and absorption

Atoms emit line spectra at discrete wavelengths corresponding to differences between bound-state energies: hν = E_u − E_l. Series are named for the lower level: Lyman (→n=1, UV), Balmer (→n=2, visible), Paschen (→n=3, IR), Brackett (→n=4), Pfund (→n=5). Absorption spectra show the same lines in reverse; continuum absorption begins at the ionization limit.

### 7.2 Fine and hyperfine structure

Fine structure (spin–orbit + relativistic corrections, ~10⁻⁵ relative) splits terms; hyperfine structure (nuclear spin–electron interactions, ~10⁻⁷ relative) splits levels further — the basis of atomic clocks (e.g., the 133Cs hyperfine transition defines the SI second). Mössbauer spectroscopy exploits recoilless γ emission from nuclei in solids (D010).

### 7.3 Plasma and astrophysical spectra

Stellar spectra encode composition, temperature, and ionization state; the Saha equation relates ionization fractions to temperature and electron density. Atomic line lists (NIST Atomic Spectra Database; Kurucz line lists) are essential infrastructure for astrophysics and analytical atomic spectrometry.

### 7.4 Line broadening and detection in analytical atomic spectrometry

In analytical instruments (flames, furnaces, ICP plasmas — see §10), atomic lines are broadened far beyond their natural width. The dominant mechanisms are Doppler broadening (Gaussian, ~0.002–0.01 nm at optical wavelengths for light elements) and pressure/collisional broadening (Lorentzian, from neutral and charged-particle interactions in the plasma or flame). Self-absorption — reabsorption of emitted light by ground-state atoms in the cooler outer layers of a flame or plasma — distorts line shapes and limits linearity at high concentrations; self-reversal can even split a line into a doublet when the source is optically thick. These instrumental realities mean that analytical atomic spectroscopy measures not just energy levels but a convolution of atomic physics with plasma physics: excitation temperature (Boltzmann distribution over levels), electron density (Saha ionization balance), and optical depth all enter the calibration. Practical detection limits (~ppb–ppm for AAS/OES; ppt for ICP-MS, D086) reflect this convolution rather than the intrinsic transition strengths — which is why plasma-source methods dominate modern trace analysis (D021–D022).

### 7.5 Line shapes quantitatively: Doppler and collisional widths

The observed profile of an atomic line is a convolution (Voigt profile) of a Gaussian Doppler core and Lorentzian collisional wings. The two widths can be estimated from first principles:

- **Doppler (Gaussian) FWHM:** Δλ_D = (λ₀/c)·√(8k_BT ln 2 / m). For the Na D₂ line (λ₀ = 589.0 nm, m = 22.99 u ≈ 3.82×10⁻²⁶ kg) in a 2000 K flame: √(8kT ln2/m) = √(8×1.381×10⁻²³×2000×0.693/3.82×10⁻²⁶) ≈ 2000 m/s, giving Δλ_D ≈ (589×10⁻⁹/3×10⁸)×2000 ≈ 0.004 nm — matching the "~0.002–0.01 nm" scale quoted above and confirming that Doppler width scales as λ₀√(T/m): heavy elements and IR lines are narrower, light elements and UV lines broader.
- **Collisional (Lorentzian) FWHM:** Δν_L = 1/(πτ_c) with τ_c = 1/(nσv̄) the mean time between perturbing collisions. In an ICP at n_e ≈ 10¹⁶–10¹⁸ m⁻³ with σ ~ 10⁻¹⁹ m² and thermal velocities ~10³–10⁴ m/s for heavy atoms, τ_c ~ 10⁻⁷–10⁻⁹ s, giving Δν_L ~ 10⁷–10⁸ Hz — comparable to or exceeding the Doppler width, which is why ICP lines are often Lorentzian-dominated. In low-pressure flames the Lorentzian width is much smaller and the Gaussian core dominates.

**Why the distinction matters:** Gaussian wings fall as e^{−x²} (fast decay) while Lorentzian wings fall as 1/x² (slow decay) — so collisional broadening produces measurable far-wing absorption that Doppler alone cannot. Self-absorption (§7.4) exploits exactly this: optically thick lines develop flat-topped or self-reversed profiles because the line-center photons are reabsorbed while wing photons escape. High-resolution Fourier-transform spectroscopy can resolve the Gaussian core and extract the collisional width directly — the basis of pressure and temperature diagnostics in plasmas and combustion.

## 8. Atomic Processes and Reactions

### 8.1 Ionization

- Direct ionization by electron impact: e⁻ + A → A⁺ + 2e⁻, threshold = ionization energy.
- Photoionization: hν + A → A⁺ + e⁻, threshold hν ≥ I; cross-sections show Cooper minima and resonances.
- Autoionization: a doubly excited state above the ionization limit decays spontaneously.
- Penning ionization: A* + B → A + B⁺ + e⁻ when E(A*) exceeds B's ionization energy.

The Saha equation for a plasma gives the ionization equilibrium:

n_e n_{i+1}/n_i = (2π mₑ kT/h²)^{3/2} · 2(Z_{i+1}/Z_i) · e^{−I_i/kT}

(in the classical limit; partition functions included in general).

### 8.2 Electron attachment and negative ions

Atoms with positive electron affinity bind an extra electron: A + e⁻ → A⁻ + EA. Halogens have large EAs (Cl ≈ 3.61 eV, F ≈ 3.40 eV); most main-group atoms bind at least weakly. Photodetachment thresholds equal the electron binding energy — measured precisely by photoelectron spectroscopy.

### 8.3 Charge exchange and collisions

Resonant charge exchange A⁺ + B → A + B⁺ is near-resonant when ionization energies match; it dominates ion–neutral equilibria in interstellar clouds and plasma walls. Other atomic collision processes — excitation, dissociative recombination (e⁻ + AB⁺ → A + B), radiative association — are catalogued in reaction and kinetic archives (04, D026).

### 8.4 Atomic transitions in chemistry

In condensed phases, atomic orbitals hybridize into molecular orbitals (D009); but atomic energy-level concepts remain vital for core-level spectroscopy (XPS, Auger), ligand-field theory (D012), and understanding why transition metals display variable oxidation states.

### 8.5 Inner-shell processes: photoionization, Auger decay, and satellites

Removal of a *core* electron (1s, 2s, 2p, …) rather than a valence electron creates a deep core hole with a very large relaxation energy. The resulting ion relaxes by one of two competing channels:

- **X-ray fluorescence:** a higher electron drops into the hole and the energy difference is emitted as a characteristic photon (e.g., Cu Kα at 8.05 keV; see EX-A4). Fluorescence yield rises steeply with Z.
- **Auger effect:** instead of emitting a photon, a higher electron fills the hole and the released energy ejects a third electron. Auger electron energies are element-specific fingerprints used in Auger electron spectroscopy (AES) for surface analysis (D090) — e.g., the carbon KLL Auger spectrum distinguishes sp³, sp², and sp carbon environments.

The fluorescence/Auger branching is governed by Z: light elements (C, N, O) decay almost purely by Auger emission (fluorescence yields ~0.1–1%), which is why soft X-ray photoelectron spectroscopy is dominated by core-hole decay effects for light elements. Relaxation can also eject additional electrons (**shake-up/shake-off** satellites in the photoelectron spectrum) or leave the ion in an excited state — all resolvable in high-resolution XPS and resonant photoemission (D090, D086). Inner-shell absorption edges (K-edge, L-edge) probe unoccupied electronic states and are the basis of X-ray absorption spectroscopy used for speciation and coordination chemistry (D042, D090). Core binding energies increase roughly as (Z−σ)² per shell — the same hydrogenic scaling that Moseley exploited — and are tabulated per element and chemical environment in the NIST XPS database.

### 8.6 Charge-exchange equilibria: a quantitative interstellar case study

Resonant charge exchange (A⁺ + B → A + B⁺) proceeds at near-gas-kinetic rates (~10⁻⁹ cm³/s for favorable resonances, established order of magnitude) whenever the ionization energies of A and B are similar — the near-resonance condition makes the process efficient because little energy must be deposited into translation. The timescale is τ = 1/(k·n):

- In a diffuse interstellar cloud (n_H ≈ 10–100 cm⁻³), τ ≈ 1/(10⁻⁹ × 30) ≈ 3×10⁷ s ≈ 1 year for a resonant pair — vastly shorter than the cloud's chemical lifetime (~10⁵–10⁷ yr), so charge exchange maintains **ion–neutral equilibrium**: the ratio n(X⁺)/n(X) tracks the cosmic-ray ionization balance rather than freezing at formation.
- In a dense molecular cloud core (n ≈ 10⁴–10⁶ cm⁻³), τ drops to days–hours, and freeze-out onto dust grains begins to compete — the ionization fraction is set by the balance of cosmic-ray ionization, charge exchange, and recombination (dissociative recombination e⁻ + AB⁺ → A + B, §8.1).
- In laboratory plasmas (n ~ 10¹⁸–10²¹ m⁻³) charge exchange is essentially instantaneous on chemical timescales and dominates the neutral species distribution at plasma boundaries (divertor physics, D028-adjacent plasma chemistry).

This single atomic process — near-resonant electron transfer — is therefore the rate-limiting step in interstellar chemistry: it converts atomic ions into molecular ions (via reactions like C⁺ + H₂ → CH₂⁺ + H, initiated by charge exchange with H), which then drive the ion–molecule reaction networks that build interstellar molecules (D042, D043). Atomic collision physics thus sets the timescale of astrochemistry.

## 9. Atomic Chemistry in the Periodic Context

### 9.1 s-block and p-block chemistry

s-block elements lose their ns electrons readily; chemistry is dominated by ionic M⁺/M²⁺ bonding (D066). p-block chemistry involves ns/np valence electrons with inert-pair effects for heavy elements (Tl, Pb, Bi) due to relativistic contraction of s orbitals — a quantum relativistic effect with direct chemical consequences (e.g., Au's color and noble-metal character).

### 9.2 d- and f-block chemistry

Transition metals add (n−1)d electrons; the near-degeneracy of (n−1)d and ns makes ionization energetically accessible across several oxidation states (Ti²⁺…Ti⁴⁺). Lanthanides' 4f orbitals are core-like (poorly shielded, radially contracted), so chemistry resembles Sr/Ba with almost constant +3 state (D068). Actinides show more variable 5f participation.

### 9.3 Relativistic effects

For heavy atoms, inner-shell electrons reach relativistic speeds; Dirac–Fock calculations show s and p₁/₂ contraction and d/f expansion. These effects explain mercury's liquidity, gold's yellow color, and platinum-group catalytic properties — established quantum-chemical results with chemical consequences.

## 10. Experimental Methods (Atomic)

- **Emission spectroscopy:** arcs/sparks/ICP excite atoms; line positions/intensities give composition. ICP-OES is a workhorse of analytical chemistry (D021–D022).
- **Atomic absorption spectrometry (AAS):** measures absorption at characteristic lines; Beer–Lambert calibration.
- **Laser-induced breakdown spectroscopy (LIBS):** pulsed laser ablation → plasma emission; field-portable elemental analysis.
- **Mass spectrometry:** isotope-resolved atom counting; Accelerator Mass Spectrometry (AMS) for ¹⁴C dating and cosmogenic nuclides.
- **Photoelectron spectroscopy (PES/XPS):** measures orbital binding energies directly — atomic and molecular ionization potentials (D086, D090).
- **Mössbauer spectroscopy:** nuclear γ transitions; isomer shifts and quadrupole splittings probe oxidation state and coordination.
- **Atomic clocks and frequency combs:** hyperfine/optical transitions as precision standards.

### 10.1 Choosing an atomic method — figures of merit

The atomic methods above trade off sensitivity, selectivity, sample throughput, and matrix tolerance:

| Method | Information | Typical LOD | Key limitation |
|---|---|---|---|
| Flame AAS | element concentration at one line | ~ppm–ppb | single-element, sequential |
| ICP-OES | multi-element emission | ~ppb–ppm | spectral interferences, matrix effects |
| ICP-MS | isotope-resolved ions (D086) | ~ppt | polyatomic interferences, cost |
| LIBS | rapid elemental screening | ~ppm–% | matrix-dependent calibration |
| XPS/AES | core-level states / surfaces | surface-sensitive | ultra-high vacuum required |
| AMS | rare isotopes (¹⁴C, ¹⁰Be) | attomole-scale | specialized facility |

The choice is governed by whether the question is "how much element" (AAS/OES/MS), "what isotope ratio" (MS/AMS), "what oxidation state or coordination" (XPS/Mössbauer/XAS), or "what is the surface composition" (AES/XPS/LEIS). Atomic structure supplies the fingerprints in every case; the instrument supplies the sensitivity.

### 10.2 Worked calibration: AAS detection limits and Beer–Lambert arithmetic

Flame AAS converts atomic absorption into concentration through Beer–Lambert law A = ε·b·c, where the effective path length b is set by the flame geometry (total-consumption burners give an effective path of order 1 cm, not the physical burner width). A representative worked example:

- For Ca determination at the 422.7 nm line, calibration curves in clean matrix typically give slopes of ~0.05–0.2 absorbance units per mg/L (ppm) depending on flame conditions — the value varies with fuel/oxidant ratio, so it must be calibrated, not assumed.
- The detection limit is conventionally the concentration giving A ≈ 0.004 (3σ criterion with baseline noise ~0.001–0.002 AU, established practice): at a slope of 0.1 AU per ppm this corresponds to ~0.04 ppm = 40 ppb — consistent with the "~ppb–ppm" range quoted in §10.1.
- A 10% matrix effect — e.g., phosphate suppressing Ca atomization by forming refractory calcium phosphates in the flame — shifts the slope by the same fraction and is corrected by standard additions or matrix matching, not by the atomic-physics model. This illustrates the recurring theme: the atomic transition supplies the *selectivity* (only Ca absorbs at 422.7 nm), but the *sensitivity* is set by atomization efficiency and matrix chemistry — physics in §7–§8 meets chemistry in the flame.

## 11. Safety

Several elements have severe atomic-level hazards (radioactivity, heavy-metal toxicity); these are treated in D093 and the safety archive (15). Atomic structure itself has no operational hazards, but ionizing-radiation sources used in atomic/mass spectrometry require standard radiation-safety protocols.

## 12. Frontier Research

- Precision tests of bound-state QED in highly charged ions (e.g., H-like uranium) probe physics beyond the Standard Model.
- Antihydrogen spectroscopy (ALPHA, ATRAP collaborations) tests CPT symmetry.
- Exotic atoms (muonic, pionic) probe nuclear structure and fundamental constants.
- Superheavy elements extend the periodic table; relativistic calculations predict chemistry (D100).
- Ultracold Rydberg atoms enable quantum simulation and single-photon nonlinear optics.
- Nuclear clocks based on the ²²⁹Th nuclear transition (~8.4 eV, established) and highly charged-ion clocks probe fundamental constants with unprecedented precision; both exploit the same quantized-level physics treated here, at vastly different energy scales.

## 13. Cross-Disciplinary Connections

Atomic structure underpins nuclear physics (D045), astrophysics (D042), analytical chemistry (D021–D025), materials (D038), and the quantum theory that D007 develops formally. The element archive (02) operationalizes this domain into per-element records.

## 14. Synthesis

Atomic structure is the bridge between the nuclear and chemical worlds. Its framework — quantized bound states, exclusion-limited filling, shielding-driven periodicity — explains why chemistry is discrete and periodic. The equations of this treatise are the same ones used, in extended form, for molecules in D007–D009.

## 15. Worked Examples

This section collects quantitative applications of the formulas above so they can be checked numerically. Constants used: R_∞ = 109 737.315 7 cm⁻¹, R_H = 109 677.58 cm⁻¹ (hydrogen, reduced-mass corrected), hc = 1.986 445 86×10⁻²³ J·cm, 1 eV = 1.602 176 634×10⁻¹⁹ J.

**EX-A1 — Hydrogen Lyman-α.** The n = 2 → n = 1 transition:
ΔE = 13.6057(1 − 1/4) = 10.2043 eV; λ = hc/ΔE = 121.567 nm. This line is the first member of the Lyman series and is strongly absorbed by interstellar hydrogen — the Gunn–Peterson trough in quasar spectra probes cosmic reionization (D042, D043).

**EX-A2 — Hydrogen Balmer-α (Hα).** n = 3 → n = 2: ΔE = 13.6057(1/4 − 1/9) = 1.889 eV; λ = 656.28 nm — the red line dominating emission nebulae spectra (D043).

**EX-A3 — Series limit check.** As n_f → ∞ the Rydberg formula gives the ionization limit for Lyman: 1/λ = R_H → λ = 91.18 nm, corresponding to 13.606 eV = the ionization energy. Series convergence to the ionization limit is direct experimental proof that bound levels become continuum.

**EX-A4 — Rydberg formula for a hydrogen-like ion.** For He⁺ (Z = 2), the n = 2 → 1 transition has ΔE = 13.6057·Z²(1 − 1/4) = 40.82 eV, λ = 30.38 nm. Observed He⁺ spectra confirm the Z² scaling — the basis of Moseley's law for characteristic X-rays: for a Kα transition (n = 2 → 1 of the inner shell with screening, often approximated with effective Z − σ where σ ≈ 1), Cu (Z = 29) gives λ ≈ 0.154 nm, matching the measured Kα₁ line at 0.15406 nm (established). Moseley's plot of √ν vs Z is linear — proof that atomic number, not mass, orders the elements.

**EX-A5 — Slater shielding, continued.** For argon (1s²2s²2p⁶3s²3p⁶), a 3p electron: S = 6(0.35) + 8(0.85) + 2(1.00) = 11.90; Z_eff = 18 − 11.90 = 6.10. Note chlorine and argon 3p electrons have nearly identical Z_eff — Slater's rules capture the saturation of screening within a shell poorly, which is why they are qualitative.

**EX-A6 — Selection-rule application: the sodium D-lines.** Na (3s¹) excited to 3p gives the famous doublet at 589.0/589.6 nm (D₂/D₁). The transition is 3p → 3s: Δl = 1, Δm = 0,±1 allowed; the doublet splitting is the 3p fine structure (²P_{3/2} vs ²P_{1/2}), ~17.2 cm⁻¹ apart — a direct measure of spin–orbit coupling scaling with Z⁴.

**EX-A7 — Hyperfine structure and the SI second.** The 133Cs ground-state hyperfine splitting (F = 3 ↔ F = 4 of the 6s ²S_{1/2} level) is exactly 9 192 631 770 Hz by definition of the second. This transition is magnetic-dipole allowed — an example of a transition that is "forbidden" for electric-dipole yet perfectly usable because its frequency is ultra-stable.

**EX-A8 — Isotope mass and chemistry.** Atomic masses: ¹H = 1.007 825 u, ²H = 2.014 102 u, ¹²C = 12 u exactly (definition). Deuterium's mass excess over ¹H is ~0.1013 u; D₂O's molar mass is 20.028 g/mol vs 18.015 for H₂O — an 11% difference that makes heavy water biologically toxic and measurably changes reaction rates through zero-point energy (D017).

**EX-A9 — Penetration order.** For the same n, penetration decreases s > p > d > f because fewer angular nodes mean amplitude closer to the nucleus. Consequence: in transition-metal atoms the (n−1)d orbitals penetrate poorly and are shielded by the ns electrons — one reason d-electrons are chemically active (variable oxidation states, D009/D012).

**EX-A10 — Forbidden line example.** The 2s → 1s transition in hydrogen is electric-dipole forbidden (Δl = 0) but proceeds by two-photon emission with lifetime ~1/8 s — the basis of the 2s two-photon decay used in antimatter experiments (ALPHA, §12).

**EX-A11 — Spin–orbit splitting trend.** Fine-structure splitting scales roughly as Z⁴α². For hydrogen 2p, the ²P_{3/2}–²P_{1/2} splitting is ~0.365 cm⁻¹ (10.9 GHz); for Na 3p it is ~17.2 cm⁻¹; for heavy alkali-like ions it grows rapidly — Cs 6p splitting is ~554 cm⁻¹. This Z⁴ scaling is why spin–orbit coupling becomes chemically decisive only for heavy elements (inert-pair effect, relativistic contraction, D009/D068).

**EX-A12 — Electron affinity worked check.** Halogen electron affinities (energy released, positive): F 3.40 eV, Cl 3.61 eV, Br 3.36 eV, I 3.06 eV (established values, ~±0.02 eV). The non-monotonic trend (Cl > F) reflects the balance between nuclear attraction and electron–electron repulsion in the added p⁵→p⁶ shell — added electron enters a compact 2p orbital in F (high repulsion) vs a diffuse 3p in Cl.

**EX-A13 — Rydberg series limit.** For sodium, the np series converges to the first ionization limit at 5.139 eV (241.2 nm). Members n = 10, 11, 12… approach this limit with spacing shrinking as n⁻³ — the Rydberg formula in action for a multi-electron atom, where quantum defects (l-dependent shifts from core penetration) replace the pure 1/n² hydrogenic form.

**EX-A14 — Balmer series limit.** The Balmer series converges as n_f → ∞ with n_i = 2: 1/λ = R_H(1/4 − 0) → λ = 4/R_H = 364.6 nm. This is the "Balmer limit," the wavelength below which the Balmer lines merge into the hydrogen absorption continuum. In stellar atmospheres the Balmer jump at 364.6 nm is a standard temperature diagnostic because the bound-free absorption coefficient changes discontinuously there — a thermodynamic probe built entirely on atomic energy levels (D042).

**EX-A15 — Ionization energy of He⁺.** Hydrogenic scaling gives I(He⁺) = 13.6057×Z² = 54.42 eV for removing the last electron — versus 24.59 eV for neutral He (two-electron system; the first IE is much smaller because of electron–electron repulsion and relaxation). The 54.42 eV value is exact within the one-electron model and is confirmed by photoionization measurements — a clean test that E ∝ Z² holds only once a single electron remains.

**EX-A16 — Paschen series wavelength.** For H, n = 4 → n = 3 (Paschen-α): ΔE = 13.6057(1/9 − 1/16) = 0.660 eV. Using λ = 1239.84/ΔE(nm) gives λ ≈ 1878 nm — deep infrared. Higher Paschen members converge on the n = 3 limit at 1/λ = R_H(1/9) → λ = 820.4 nm; the series spans IR into the near-IR and underlies hydrogen-cell windows in IR spectroscopy (any H₂ in the beam path absorbs there — a practical nuisance, not just an example).

**EX-A17 — Photoionization threshold of atomic oxygen.** Oxygen's first ionization energy is 13.62 eV → λ_threshold = 1239.84/13.62 ≈ 91.0 nm, in the vacuum UV. This single number explains two facts: (i) atomic oxygen cannot be ionized by ordinary discharge lamps or sunlight at sea level — plasma sources or synchrotrons are required; (ii) O 2p photoionization cross-sections show a Cooper minimum near ~40–50 eV photon energy (established feature of p-shell photoionization) where the p-wave continuum amplitude vanishes by a node — direct evidence that photoionization measures orbital wavefunction amplitude, not just energy (D090, D086).

**EX-A18 — Quantum defect applied to sodium.** For the Na np Rydberg series with δ_p ≈ 0.86 (approximate), the binding energy of level n measured from the ionization limit is E_bind(n) = R_∞/(n−0.86)². For n = 10: E_bind ≈ 109 677.6/(9.14)² ≈ 1314 cm⁻¹ ≈ 0.163 eV. The transition from the 3s ground state therefore lies at ≈ 5.139 − 0.163 ≈ 4.98 eV (≈249 nm), not at the hydrogenic 5.14 eV — the quantum defect shifts the whole series measurably. Series members converge to 241.2 nm (EX-A13) because E_bind → 0 as n → ∞: the convergence point is independent of δ_l, while every finite member carries the defect's fingerprint.

**EX-A19 — Reduced-mass correction to the Rydberg constant.** R_M = R_∞·M/(M+mₑ). For hydrogen, the nuclear mass is M ≈ 1836.15 mₑ (proton mass), so R_H = R_∞·1836.15/1837.15 = R_∞×0.999456 ≈ 109 677.6 cm⁻¹ — the tabulated Rydberg constant for hydrogen. For He⁺ (M ≈ 7294 mₑ) the correction is ~4× smaller, R_He ≈ 109 722 cm⁻¹. This reduced-mass shift (~60 cm⁻¹ for H, ~15 cm⁻¹ for He⁺) is what spectroscopists use to infer nuclear masses from optical spectra — the original route to precise isotopic masses before mass spectrometry (D086).

**EX-A20 — 4f orbital geometry check.** For the 4f orbital of a lanthanide (n = 4, l = 3): radial nodes = n − l − 1 = 0, angular nodes = 3. ⟨r⟩ = (a₀/2Z)[3n² − l(l+1)] = (a₀/2Z)(48 − 12) = 18a₀/Z — for a lanthanide with Z_eff ≈ 10–12 in the valence region this gives ~1.5–1.8a₀ ≈ 0.08–0.10 nm, well inside the xenon core radius (~0.1 nm). The 4f orbitals are thus core-like: chemically inert, magnetically active (unpaired f electrons give the strong paramagnetism of lanthanide ions), and spectroscopically sharp because they barely interact with ligands — the structural explanation of why lanthanide spectra show narrow f–f lines while transition-metal d–d bands are broad (D012, D068).

**EX-A21 — Slater energies for Fe 4s vs 3d.** Using §4.7: Fe 4s electron sees S = 22.25 → Z_eff = 3.75 with n* = 3.7, giving E(4s) ≈ −13.6(3.75)²/(3.7)² ≈ −14.0 eV; Fe 3d electron sees S = 21.75 → Z_eff = 4.25 with n* = 3, giving E(3d) ≈ −13.6(4.25)²/9 ≈ −27.3 eV. The higher Z_eff *and* the smaller n* both bind the 3d electron more strongly — Slater predicts the 4s electron is removed first, matching experiment. The quantitative failure is instructive too: the experimental first ionization energy of Fe is 7.90 eV, roughly half the 4s orbital-energy estimate, because orbital energies are not ionization energies (relaxation and correlation are neglected). The *ordering* is robust even when the absolute values are not.

**EX-A22 — Saha ionization fraction of hydrogen, worked table.** The Saha equation (§8.1) for hydrogen gives n_{H⁺}n_e/n_H = 2(2πm_ekT/h²)^{3/2}e^{−I/kT}. At n_e = 10¹⁰ cm⁻³ fixed, the ionization fraction x = n_{H⁺}/n_H,total solves x²/(1−x) = Saha/n_e. Evaluating the Saha factor (≈8.3×10⁹ cm⁻³ at 6000 K, ≈9.4×10¹² at 8000 K, ≈6.7×10¹⁴ at 10⁴ K — order-of-magnitude values from the formula): at 6000 K, x²/(1−x) ≈ 0.83 → x ≈ 0.59; at 8000 K, x²/(1−x) ≈ 940 → x ≈ 0.999; at 10⁴ K, x ≈ 1.000. Hydrogen goes from ~59% ionized to fully ionized between 6000 and 8000 K — the steep exponential sensitivity (e^{−I/kT}) that makes stellar spectra such precise thermometers (D042): a 2000 K change flips the dominant species.

**EX-A23 — Moseley's law as a quantitative Kα test.** For Kα emission (effective transition n = 2 → 1 with screening σ ≈ 1), Moseley's law gives E ∝ (Z − 1)². Check Cu (Z = 29) vs Zn (Z = 30): predicted ratio E_Zn/E_Cu = (30−1)²/(29−1)² = 841/784 = 1.073. Measured Kα energies: Cu 8.05 keV, Zn 8.64 keV → ratio 1.073. The agreement is exact to three figures — direct experimental proof that inner-shell transition frequencies scale with (Z−σ)² and that Z, not atomic mass, is the ordering parameter (D007 develops the quantum origin).

**EX-A24 — Doppler width of the Na D line.** Using §7.5: Δλ_D = (λ₀/c)√(8k_BT ln2/m). For λ₀ = 589.0 nm, m = 22.99 u, T = 2000 K: Δλ_D ≈ (589×10⁻⁹/3×10⁸)·√(8×1.381×10⁻²³×2000×0.693/3.82×10⁻²⁶) ≈ (1.96×10⁻¹⁵ s)·(2000 m/s) ≈ 0.004 nm ≈ 0.11 cm⁻¹ FWHM. This is the *minimum* width — any observed Na line in a flame is broader due to collisional and self-absorption effects, which is why AAS uses low-resolution continuum sources and measures total absorbance rather than resolving the line profile.

**EX-A25 — δ-notation isotope example.** A carbonate sample with δ¹³C = −25‰ relative to VPDB has ¹³C/¹²C = 0.975 × (VPDB ratio = 0.0112372, established reference value). The absolute ratio is therefore 0.010956 — a 2.5% depletion in heavy carbon typical of C₃-plant (Calvin cycle) biomass, which discriminates against ¹³C in the carboxylation step. This is the physical basis of δ¹³C paleoclimate proxies and food-authentication tests (D042, D017): isotope ratios are measured to ~0.01‰ precision, resolving mixing of two carbon sources whose δ values differ by just 1‰.

## 16. Glossary

- **Bohr radius (a₀):** 5.291 772 1×10⁻¹¹ m; characteristic atomic length scale.
- **Rydberg constant (R_∞):** 109 737.315 7 cm⁻¹; sets hydrogen spectral spacing.
- **Fine-structure constant (α):** ≈ 1/137.036; ratio of relativistic to Coulomb effects.
- **Ionization energy:** minimum energy to remove an electron; positive for bound states.
- **Electron affinity:** energy released on adding an electron; positive when bound.
- **Term symbol:** ^{2S+1}L_J notation for atomic states.
- **Isotope:** nuclide with same Z, different N.
- **Shielding/screening:** partial cancellation of nuclear charge by inner electrons.
- **Configuration interaction:** mixing of electron configurations to approximate the true state.
- **Lamb shift:** QED splitting of hydrogenic levels with same n and j.
- **Quantum defect:** non-integer shift δ_l in the Rydberg energy formula, encoding core penetration.
- **Centrifugal barrier:** l(l+1)ħ²/(2mr²) repulsion term excluding high-l electrons from the nucleus.
- **Auger effect:** radiationless core-hole decay ejecting an Auger electron; complements X-ray fluorescence.
- **Magic number:** nucleon number with closed nuclear shell; exceptionally stable nuclei.
- **jj coupling:** angular-momentum coupling scheme dominant in heavy atoms where spin–orbit wins.
- **Voigt profile:** convolution of Gaussian (Doppler) and Lorentzian (collisional) line shapes.
- **Saha equation:** ionization equilibrium in a plasma relating n_e, temperature, and partition functions.
- **Resonant charge exchange:** near-resonant A⁺ + B → A + B⁺ electron transfer at ~gas-kinetic rates.
- **Quantum defect δ_l:** non-integer shift in the Rydberg formula encoding core penetration per angular momentum l.

## 17. Key Equations (Quick Reference)

| ID | Equation | Symbols / units |
|----|----------|-----------------|
| EQN-A01 | E_n = −13.6057 eV · Z²/n² | n principal quantum number (dimensionless) |
| EQN-A02 | 1/λ = R Z²(1/n_f² − 1/n_i²) | R ≈ 109 737.32 cm⁻¹; λ in cm |
| EQN-A03 | ψ = R_{nl}(r)Y_{lm}(θ,φ) | R radial, Y spherical harmonic |
| EQN-A04 | δ = [(ratio)_sample/(ratio)_std − 1]×1000 | isotope delta, ‰ |
| EQN-A05 | Z_eff = Z − S (Slater) | S empirical screening constant |
| EQN-A06 | n* mapping: 1,2,3,3.7,4.0,4.2 | Slater effective principal number |
| EQN-A07 | V_eff(r) = ħ²l(l+1)/(2mr²) − Ze²/(4πε₀r) | radial effective potential; V_eff minimum at r* = l(l+1)a₀/Z |
| EQN-A08 | E_{n,l} ≈ −R_M/(n−δ_l)² | quantum-defect (Rydberg) formula for outer electrons; δ_l dimensionless |
| EQN-A09 | B(A,Z) ≈ a_vA − a_sA^{2/3} − a_cZ(Z−1)A^{−1/3} − a_a(A−2Z)²/A + δ | Weizsäcker semi-empirical mass formula; B in MeV |
| EQN-A10 | Δλ_D = (λ₀/c)√(8k_BT ln2/m) | Doppler FWHM; λ₀ in m, m in kg, T in K |
| EQN-A11 | n_{i+1}n_e/n_i = 2(2πm_ekT/h²)^{3/2}(Z_{i+1}/Z_i)e^{−I_i/kT} | Saha ionization equilibrium; densities in consistent units |

## 18. Bibliography

- C. J. Foot, *Atomic Physics*, Oxford University Press (2005) — established textbook.
- E. U. Condon and G. H. Shortley, *The Theory of Atomic Spectra*, Cambridge (1935) — classic.
- B. H. Bransden and C. J. Joachain, *Physics of Atoms and Molecules*, 2nd ed., Pearson (2003).
- NIST Atomic Spectra Database (NIST ASD) — online atomic data; established resource.
- CODATA 2018 recommended constants (NIST Special Publication 961) — constants source.
- M. W. P. Strandberg, *Rydberg Constants and Related Constants*, Phys. Scripta (1988) — precision constants review.
- G. Herzberg, *Atomic Spectra and Atomic Structure*, 2nd ed., Dover (1944) — classic on series, terms, quantum defects.
- H. A. Bethe and E. E. Salpeter, *Quantum Mechanics of One- and Two-Electron Atoms*, Springer (1957) — definitive hydrogenic theory.
- M. G. Mayer and J. H. D. Jensen, *Elementary Theory of Nuclear Shell Structure*, Wiley (1955) — nuclear shell model.
- W. F. Meggers et al., *Tables of Spectral-Line Intensities*, NBS Monograph 306 (1975).
- IUPAC Standard Atomic Weights (current interval tables, ciaaw.org) — metrology reference.
- G. W. F. Drake (ed.), *Springer Handbook of Atomic, Molecular, and Optical Physics*, 2nd ed., Springer (2006) — comprehensive reference for precision atomic data.
- D. R. Lide (ed.), *CRC Handbook of Chemistry and Physics*, 104th ed., CRC Press (2023) — standard data compendium.

*End of D006 treatise (v0.4, draft). Word count recorded in PROGRESS_REGISTER.md.*
