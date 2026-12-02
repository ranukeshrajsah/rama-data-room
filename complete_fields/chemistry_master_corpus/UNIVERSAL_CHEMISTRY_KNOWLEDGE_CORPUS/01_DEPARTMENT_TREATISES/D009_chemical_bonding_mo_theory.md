---
title: "D009 — Chemical Bonding and Molecular Orbital Theory"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D009_chemical_bonding_mo_theory.md
document_type: document
last_reviewed: 2026-11-24
---
# D009 — Chemical Bonding and Molecular Orbital Theory
- Domain ID: D009
- Department: II — Atomic, Molecular and Quantum Chemistry
- Version: 0.4
- Created: 2026-11-24
- Authoring agent: B
- Last revised: 2026-11-24 (v0.4 expansion — added §4.7, §5.3, §6.3, §7.2, §9.2, §10.3, EX-B13–B18, +2 equations, +3 glossary entries, +2 bibliography entries; removed duplicated EDA bullet; fixed stale v0.2 footer)
- Status: draft
- Cross-references: D006, D007, D008, D010, D017, D018, D051, D053, D056, D057

## 1. Definition and Scope

Chemical bonding is the net attraction that holds atoms together in molecules, ions, and extended solids — the phenomenon that makes chemistry possible. Molecular orbital (MO) theory is the quantum-mechanical framework that describes bonding through the formation of molecular orbitals: linear combinations of atomic orbitals delocalized over the whole molecule, filled according to the Pauli principle. This treatise covers the two principal bonding paradigms — valence bond (VB) theory and molecular orbital theory — plus ionic and metallic bonding, multicenter bonding, bond order and dissociation energies, modern topological bonding analysis, and the relationship between bonding and molecular properties.

## 2. Historical Development

The quantum theory of bonding began with Heitler and London's 1927 treatment of H₂, which wrote the wavefunction as a symmetrized product of hydrogen 1s orbitals and showed the singlet state is bound while the triplet is repulsive. Hund and Mulliken (1928–1932) developed molecular orbital theory: atomic orbitals combine into delocalized molecular orbitals; electrons fill them by Aufbau/Hund rules. Pauling's valence-bond theory (1930s) emphasized localized electron-pair bonds, hybridization, and resonance — enormously influential in organic chemistry. The MO picture proved superior for spectroscopy, magnetism, and delocalized systems, while VB retained explanatory value for localized bonding, reaction mechanisms, and electron pairs.

Lennard-Jones (1929) introduced the promotion/hybridization concept; Mulliken formalized bond order and population analysis; Mulliken, Roothaan, and others built the SCF machinery (D007). Modern bonding analysis — atoms in molecules (Bader, QTAIM), electron localization function (ELF), noncovalent interaction index (NCI), energy decomposition analysis (EDA) — provides chemically meaningful quantities without recourse to Lewis-style pictures.

## 3. Valence Bond Theory

In VB theory, a bond is a shared electron pair described by a wavefunction built from atomic orbitals on the bonded atoms. For H₂ the simplest VB function is:

Ψ_VB = N [1s_A(1)1s_B(2) + 1s_B(1)1s_A(2)] (singlet, symmetric)

The two terms describe electron 1 on A/electron 2 on B and vice versa; their interference (resonance) produces binding. The triplet combination (antisymmetric spin) gives a repulsive state. Key VB concepts:

- **Hybridization:** atomic orbitals mix (sp, sp², sp³, …) to give directed orbitals matching observed geometry (D008).
- **Promotion:** energy cost to excite an atom to a valence state enabling more bonds (e.g., C 2s²2p² → 2s¹2p³ for four bonds); recovered by bond formation energy.
- **Resonance:** when no single electron-pairing pattern suffices, the true function is a combination of VB structures — the origin of aromaticity, hypervalency descriptions, and partial bonds. Resonance is a mathematical superposition, not physical oscillation; modern view uses ionic-covalent mixing (e.g., H–F has significant ionic character).
- **Spin coupling and exchange:** VB naturally describes bond breaking — the singlet correlates to two doublet atoms at dissociation, avoiding the unrestricted-HF spin-contamination problem (though spin-pure multireference methods are needed in practice).

VB strengths: intuitive localized bonds, reaction-mechanism arrows (D016, D019), electron-pair bookkeeping. Weaknesses: size-consistency issues in truncated CI, difficult to extend to metals and delocalized solids, modern implementations (exponentially localized orbitals, XVB) are less standard than MO-based methods.

### 3.2 Ionic–covalent resonance and bond polarity

Every polar bond sits on a continuum between pure covalent sharing and pure ionic transfer. In VB language this is **ionic–covalent resonance**: the true wavefunction mixes a covalent structure (A–B) with ionic structures (A⁺B⁻ and A⁻B⁺). The mixing coefficient — and hence bond polarity — is set by the energy cost of charge separation versus the energy gain from orbital overlap. Pauling's electronegativity difference parameterizes this (§5.1); the modern view is that the "ionic character" is really the asymmetry of the electron density along the bond axis, measurable as the bond dipole and computable exactly in DFT (D007).

This picture resolves several apparent paradoxes: HF's bond is ~60% ionic by population analysis yet still has a large covalent contribution to its bond energy; LiF is ~90% ionic but retains a finite covalent resonance energy; and even "nonpolar" bonds like C–C have small ionic-covalent mixing that contributes to their dipole moments in asymmetric environments. The resonance language also explains why bond energies are not additive: each structure's energy depends on the others through the mixing coefficients, so bond energies are molecular properties, not transferable pair properties — a point of practical importance for bond-energy bookkeeping in thermochemistry (D026).

### 3.1 The Heitler–London function and Coulson–Fischer points

The simplest quantitative VB treatment of H₂ writes the singlet wavefunction as a linear combination of covalent and ionic structures:

Ψ = N[c(1s_A(1)1s_B(2) + 1s_B(1)1s_A(2)) + i(1s_A(1)1s_A(2) + 1s_B(1)1s_B(2))]

where c weights the covalent (electron-sharing) terms and i the ionic (H⁻H⁺/H⁺H⁻) terms. At equilibrium the optimum has i/c ≈ 0.2–0.25 (both atoms contribute to the ionic-covalent resonance), and the energy minimum (~4.75 eV binding at R ≈ 1.4 a₀) is close to experiment — the ionic terms supply exactly the left-right electron correlation that minimal-basis MO lacks. As R → ∞ the correct function requires i → c (equal weights), the "Coulson–Fischer point" where the wavefunction switches from molecular-orbital-like to valence-bond-like character. This illustrates a deep point: the "right" bonding description is distance-dependent — at equilibrium the two pictures are nearly equivalent; at dissociation only VB (or multireference MO) remains correct.

## 4. Molecular Orbital Theory

In MO theory, N electrons occupy molecular orbitals ψ_i that are linear combinations of atomic orbitals (LCAO):

ψ_i = Σ_μ c_{μi} χ_μ

Coefficients c_{μi} are determined by solving the Hartree–Fock or Kohn–Sham equations (D007) or by qualitative symmetry-based construction. MO theory's decisive advantages:

- **Delocalization:** orbitals span the molecule, naturally describing aromaticity, conjugation, metals, and charge transfer.
- **Orbital energies:** ε_i relate (via Koopmans-type arguments) to ionization potentials and electron affinities — directly probed by photoelectron spectroscopy (D010).
- **Multiplicity:** open-shell states (triplet O₂, radicals) emerge naturally from Aufbau filling.
- **Symmetry:** MOs transform as irreducible representations of the molecular point group (D051), giving rigorous selection rules.

### 4.1 Qualitative MO construction

Rules for LCAO-MO diagrams:

1. Combine only atomic orbitals of compatible symmetry (same irreducible representation) and similar energy.
2. In-phase combination (same sign) → bonding MO, lower energy; out-of-phase → antibonding MO, higher energy.
3. Nonbonding MOs retain atomic-orbital energy.
4. Fill MOs by Aufbau (lowest first) and Hund (maximize parallel spin within degenerate sets), respecting the Pauli limit of 2 electrons per MO.
5. Bond order = ½(N_bonding − N_antibonding electrons); correlates with bond strength, though not perfectly (bond order ≠ bond energy directly).

### 4.2 Diatomic molecules

- **H₂:** σ1s bonding filled → bond order 1; σ*1s empty.
- **He₂:** σ1s²σ*1s² → bond order 0; no bond (Pauli repulsion dominates).
- **Li₂ through N₂:** σ2s, σ*2s filled similarly; the ordering switches at O₂: for B₂, C₂, N₂ the π2p bonding orbitals lie below σ2p; for O₂, F₂ the σ2p is below π2p (established ordering). This inversion explains B₂ and C₂ paramagnetism and N₂'s diamagnetism vs O₂'s triplet ground state.
- **O₂:** (σ2s)²(σ*2s)²(σ2p_z)²(π2p_x)²(π2p_y)²(π*2p_x)¹(π*2p_y)¹ → bond order 2, two unpaired electrons in degenerate π* orbitals → triplet ³Σ_g⁻ ground state (Hund's rule), paramagnetic — a triumph of MO theory over Lewis/VB pictures.
- **F₂:** σ2p filled, π2p filled, π*2p with 4 electrons → bond order 1.

Bond orders: H₂ 1, N₂ 3, O₂ 2, F₂ 1 — matching Lewis bond orders but deriving from orbital filling.

### 4.4 The second-row ordering and its chemical consequences

The switching of the σ2p and π2p ordering between N₂ and O₂ is the most important subtlety in diatomic MO theory. For B₂, C₂, N₂ the ordering is σ2s < σ*2s < π2p < σ2p < π*2p < σ*2p; for O₂ and F₂ it is σ2s < σ*2s < σ2p < π2p < π*2p < σ*2p. The cause is s–p mixing: in lighter atoms the σ2s and σ2p orbitals share σg symmetry and mix, pushing σ2p upward (and σ2s downward); by O₂ the 2s–2p energy gap is large enough that mixing becomes negligible and σ2p drops below π2p. Consequences:

- B₂ and C₂ have two electrons in the degenerate π2p pair → triplet ground states (paramagnetic), confirmed by electron paramagnetic resonance.
- N₂: all bonding MOs filled through σ2p, no antibonding electrons → bond order 3, diamagnetic, very short strong bond (D_e ≈ 945–955 kJ/mol, R_e ≈ 1.10 Å).
- O₂: the two electrons in π*2p occupy separate degenerate orbitals with parallel spins (Hund) → triplet ³Σ_g⁻ ground state, paramagnetic, bond order 2 (D_e ≈ 498–503 kJ/mol, R_e ≈ 1.21 Å).
- F₂: π*2p fully occupied → bond order 1, diamagnetic, weak bond (D_e ≈ 158 kJ/mol, R_e ≈ 1.42 Å).
- Ne₂: σ*2p filled as well → bond order 0, no stable molecule. This sequence — paramagnetism, bond order, bond strength all falling N₂→F₂ — is the cleanest quantitative success of simple MO theory.

The MO diagram energies themselves are not equally spaced: the gap between bonding and antibonding partners widens as the constituent AOs interact more strongly (larger overlap S), which is why F₂'s π gap is smaller than O₂'s despite similar orbital energies — overlap falls faster than energy separation as Z increases across the period.

### 4.5 Heteronuclear diatomics: unequal atoms, unequal coefficients

When the two atoms differ, the simple symmetric/antisymmetric combinations no longer apply. The general 2×2 secular problem for orbitals χ_A, χ_B with energies α_A ≠ α_B and resonance integral β gives bonding/antibonding MOs ψ_± = c_Aχ_A ± c_Bχ_B with |c_A| ≠ |c_B|: the bonding MO concentrates more amplitude on the *more electronegative* (lower-energy) atom, and the antibonding MO concentrates on the less electronegative one. Consequences:

- **CO (10 valence electrons, isoelectronic with N₂):** fills through σ2p with bond order ~3, but the HOMO is a weakly antibonding σ orbital localized mainly on carbon — this lone-pair-like HOMO donates into metal d orbitals (synergistic bonding in metal carbonyls, D012/D013). CO's tiny experimental dipole (μ = 0.112 D) has its negative end on carbon, opposite to the naive expectation from electronegativity; MO theory explains this as the balance between σ donation (C→O) and π back-donation (O→C lone pairs into π*CO), with the σ lone pair winning slightly.
- **NO (11 valence electrons):** one electron occupies π* → bond order 2.5, doublet ground state (²Π_{1/2} ground due to spin–orbit splitting), paramagnetic — a radical with a bond order between O₂'s 2 and N₂'s 3.
- **HF:** the bonding σ MO is mostly F 2p with some H 1s admixture — MO theory naturally produces the large ionic character (≈60% by population analysis; Pauling's formula gives ~41%, showing its limits for very polar bonds) that VB describes through resonance with H⁺F⁻.

The heteronuclear case also underlies ligand-field theory: metal–ligand bonding is treated by the same LCAO machinery with d orbitals on the metal (D012).

### 4.3 MO diagrams for polyatomics

- **CO:** isoelectronic with N₂ (10 valence electrons); σ donation C→O and π back-donation O→C create the triple bond plus polarity (C⁻O⁺ formal charges in Lewis terms; MO theory gives bond order ~3 with dipole C⁻–O⁺ direction — note the small dipole direction was historically debated).
- **NO:** 11 valence electrons; one electron in π* → bond order 2.5, doublet ground state.
- **BF₃:** trigonal planar; empty p_z on B accepts electron density — Lewis acid behavior explained by an unoccupied low-lying orbital.
- **Aromatic systems:** benzene's 6 π electrons fill bonding MOs (a₂u + degenerate e₁g) giving bond order 1.5 per C–C bond and a diamagnetic ring current (NMR evidence, D087).
- **Allyl cation/radical/anion:** 2/3/4 π electrons in three π MOs; the radical's unpaired electron in a nonbonding MO delocalized over terminal carbons.

### 4.6 MO theory for π systems: allyl, butadiene, and charged species

The same LCAO machinery extends to conjugated π systems, where only the p orbitals perpendicular to the framework participate (the σ framework is treated separately):

- **Allyl system (CH₂=CH–CH₂):** three p orbitals combine into three π MOs with energies α + √2β (bonding), α (nonbonding, node at central carbon), α − √2β (antibonding). The allyl cation (2 π e⁻) fills only the bonding MO → stabilization √2|β|; the radical (3 e⁻) adds one electron to the nonbonding orbital, delocalized equally over the two terminal carbons → equal C–C bond lengths and unpaired density on C1/C3; the anion (4 e⁻) fills bonding + nonbonding → total π energy 2√2|β|, greater stabilization than two isolated ethylene bonds would give. This is why allylic cations/radicals/anion are resonance-stabilized and why SN1 reactions proceed through allylic carbocations (D019).
- **Butadiene (CH₂=CH–CH=CH₂):** four p orbitals → four π MOs; 4 π electrons fill the two bonding MOs → HOMO is ψ₂ with a node between C2–C3, explaining the slightly longer central bond and the chemistry of Diels–Alder reactions (the HOMO/LUMO symmetry match that makes [4+2] cycloadditions allowed, D019/D030).
- **Cyclopentadienyl anion C₅H₅⁻:** five p orbitals in a ring → MOs at α + 2β cos(2πk/5); 6 π electrons fill the three bonding MOs completely → closed-shell aromatic stabilization (Hückel 4n+2 with n = 1). The neutral radical C₅H₅· has 5 π electrons — one in a degenerate antibonding pair → Jahn–Teller distortion and high reactivity; the cation C₅H₅⁺ has 4 π electrons → antiaromatic destabilization. This series is the cleanest demonstration that aromaticity is an electron-count property, not a structural one.

The pattern generalizes: any cyclic conjugated system with 4n+2 π electrons is aromatic (closed-shell, diamagnetic, stabilized); 4n electrons are antiaromatic (open-shell or distorted, destabilized). This is the MO-theoretic content of the Hückel rule used throughout organic chemistry (D016, D017).

### 4.7 MO diagrams for small polyatomics: O₃, NO₂, CO₂

The same LCAO machinery extends to triatomic π systems, where symmetry and electron count determine geometry and magnetism:

- **Ozone O₃ (18 valence electrons, bent C₂v):** the three O 2p orbitals perpendicular to the molecular plane form three π MOs — bonding, nonbonding, antibonding. Four π electrons fill bonding + nonbonding → bond order 1.5 per O–O bond. MO theory *naturally* gives both O–O distances equal (1.28 Å, established) — no resonance hybrid needed, unlike the Lewis picture which requires two equivalent structures. O₃ is diamagnetic (all electrons paired). The molecule's absorption in the UV (Hartley band ~250–310 nm) arises from a π→π* transition that would be forbidden in a symmetric linear geometry but is allowed by the bent structure.
- **NO₂ (17 valence electrons, bent C₂v):** one electron occupies the π* antibonding orbital → bond order ~1.5, O–N–O angle 134° (established), N–O distance 1.19 Å. The unpaired electron makes NO₂ a doublet radical (²A₁ ground state) — paramagnetic, reactive, and a key atmospheric species (D043). MO theory predicts its magnetism directly; Lewis structures require an awkward odd-electron bookkeeping.
- **CO₂ (16 valence electrons, linear D∞h):** the πu bonding orbitals are filled (4 π electrons) and πg* empty → bond order 2, diamagnetic. The symmetric stretch is Raman-active but IR-inactive (mutual exclusion rule, D010), and the molecule has no dipole by symmetry — all consequences of the MO filling pattern, not just the Lewis double bonds.

These three molecules demonstrate MO theory's decisive advantage over Lewis structures: it predicts bond *equality* (O₃), *magnetism* (NO₂), and *spectroscopic selection rules* (CO₂) directly from electron counting — no ad-hoc rules needed.

## 5. Ionic and Metallic Bonding

**Ionic bonding:** complete electron transfer from electropositive to electronegative atoms; cohesion is Madelung electrostatics, not orbital sharing. Lattice energy approximated by the Born–Landé equation:

U_L = −(N_A M z⁺z⁻ e² / 4πε₀r₀) (1 − 1/n)

with Madelung constant M, ion charges z±, nearest-neighbor distance r₀, Born exponent n ≈ 9. This explains why ionic solids are hard, brittle, high-melting insulators until molten/aqueous (D056, D015).

**Metallic bonding:** valence electrons delocalized over the lattice form bands of MOs; the band structure (filling of bonding/antibonding states across k-space) explains conductivity, malleability, ductility, and the metal/nonmetal divide. Band theory is developed in solid-state physics and applied in materials chemistry (D015, D038); Hückel/tight-binding models are the molecular-scale version.

**Coordinate (dative) bonding:** both electrons from one atom — NH₃→BF₃, metal–ligand bonds in coordination chemistry (D012). MO theory treats it as ordinary covalent bonding once formed; the distinction is historical/semantic.

### 5.1 Pauling's ionic-covalent scale — worked example

Pauling related bond ionic character to electronegativity difference Δχ:

% ionic character = [1 − exp(−Δχ²/4)] × 100

For NaCl (χ_Na = 0.93, χ_Cl = 3.16 Pauling → Δχ = 2.23): %IC = 1 − e^{−1.24} ≈ 71%. For HCl (Δχ ≈ 0.96): ≈ 21%. For H₂ (Δχ = 0): 0%. This single formula captures the VB resonance picture — every "polar covalent" bond is a resonance hybrid of covalent and ionic structures, with weights set by electronegativity difference. It is semi-empirical (fitted to dipole data), not derivable from first principles, but remarkably predictive for main-group bonds. Caveat: it breaks down for bonds with strong d-orbital or multicenter character.

### 5.2 From molecular orbitals to energy bands

The MO picture extends naturally to solids by letting the number of atoms N → Avogadro-scale. Each atomic orbital in a crystal of N atoms splits into N molecular orbitals spanning a continuous **band** of energies; the width of the band is set by the interatomic overlap integral β (larger overlap → wider band → more bonding stabilization for the bottom of the band). Filling these bands by the Pauli principle gives three cases:

- **Band insulator / semiconductor:** bands completely filled below a gap to empty bands (diamond, silicon — every band holds 2 electrons per k-point spin pair, and the gap prevents promotion). The gap size E_g = E_conduction,min − E_valence,max determines conductivity via σ ∝ e^{−E_g/2kT}.
- **Metal:** a partially filled band — the Fermi level cuts through allowed states, so electrons move freely in response to a field. This is the MO theory of metallic bonding made quantitative: conductivity is high because there are always empty states infinitesimally close in energy to occupied ones.
- **Band overlap / semimetal:** valence and conduction bands overlap slightly (graphite, bismuth) — small but nonzero conductivity.

The tight-binding model — the solid-state generalization of Hückel theory — writes band energies as E(k) = α + 2βΣ cos(k·R) over nearest neighbors; for a 1D chain this gives E(k) = α + 2β cos(ka), bandwidth 4|β|. This is the same LCAO machinery as §4, with the discrete sum over atoms replaced by an integral over the Brillouin zone (D015, D038 develop the solid-state consequences).

### 5.3 Born–Landé lattice energy worked: NaCl and MgO

The ionic lattice energy (§5) can be computed quantitatively. For NaCl (rock-salt structure, M = 1.74756, r₀ = 2.82 Å, Born exponent n ≈ 9, z = ±1):

U_L = −N_A·M·z⁺z⁻·e²·(1 − 1/n)/(4πε₀r₀)

Per ion pair: e²/(4πε₀r₀) = 2.307×10⁻²⁸ J·m / 2.82×10⁻¹⁰ m = 8.18×10⁻¹⁹ J. Times M = 1.7476 → 1.43×10⁻¹⁸ J. Times N_A → 8.61×10⁵ J/mol = 861 kJ/mol. Times (1 − 1/9) = 0.889 → **U_L ≈ 766 kJ/mol**. The experimental lattice energy (from the Born–Haber cycle) is ~787 kJ/mol — the simple model is low by ~3%, remarkably good for a formula with one fitted parameter (n).

For MgO (same structure, r₀ = 2.10 Å, z = ±2, n ≈ 7): the z² = 4 factor and shorter distance dominate. Direct computation: e²/(4πε₀r₀) = 2.307×10⁻²⁸/2.10×10⁻¹⁰ = 1.10×10⁻¹⁸ J; ×M×z² = 1.7476×4 → 7.68×10⁻¹⁸ J; ×N_A → 4.63×10⁶ J/mol = 4630 kJ/mol; ×(1−1/7) = 0.857 → **U_L ≈ 3970 kJ/mol**. Experimental ~3795 kJ/mol — now ~5% high. The model brackets experiment from both sides, and the z²/r₀ scaling explains why MgO's lattice energy is ~5× NaCl's: double the charges and 25% shorter distance multiply to a huge increase — which is why MgO melts at 2852 °C vs NaCl's 801 °C, and why oxide ceramics are so refractory (D039).

## 6. Beyond Two-Center Bonds

- **Three-center two-electron (3c–2e) bonds:** electron-deficient bonding in B₂H₆ (two bridging H atoms), Al₂Cl₆, protonated species (H₃⁺). MO treatment: three atomic orbitals combine into bonding/nonbonding/antibonding MOs; only the bonding MO is filled.
- **Multicenter bonding:** aromaticity (cyclic delocalization satisfying Hückel 4n+2 rule — though modern criteria include energetic and magnetic tests), metal clusters, Zintl phases.
- **Aromaticity criteria:** cyclic, planar, fully conjugated, 4n+2 π electrons (Hückel); antiaromatic 4n systems destabilized (cyclobutadiene, highly reactive).
- **Hypervalency:** modern MO/ionic-covalent resonance views explain SF₆, PF₅ without invoking d-orbital participation (D008 notes the older view).

### 6.1 Hückel π theory applied to benzene — worked example

The simplest quantitative aromatic model treats each carbon's p_z orbital as a basis function coupled to neighbors by the resonance integral β (β < 0 for bonding combinations). For benzene's cyclic 6-center system the six π MO energies are:

E_k = α + 2β cos(2πk/6),  k = 0, ±1, ±2, 3

giving α + 2β (one orbital, holds 2 e⁻), α + β (doubly degenerate, holds 4 e⁻), and α − β (doubly degenerate, empty). Total π energy = 6α + 8β. Compare three isolated ethylene π bonds: 6α + 6β. The stabilization, 2|β|, is the Hückel aromatic stabilization energy — with |β| ≈ 2–3 eV from spectroscopic fits (unverified exact value depends on parametrization), this is ≈ 100–150 kJ/mol of extra stability, consistent with benzene's observed unreactivity. Cyclobutadiene (4 π e⁻) fills α+2β and the degenerate α pair with one electron each → two unpaired electrons, a triplet diradical, and *no* stabilization — the antiaromatic counterpart, consistent with its extreme reactivity. Hückel theory is crude (it neglects σ framework, overlap explicitly, and electron repulsion) but correctly predicts which cyclic systems are aromatic: it is the ancestor of all modern π-electron methods.

### 6.2 Hypervalency without d orbitals

The textbook explanation of SF₆ and PF₅ invoked sp³d² and sp³d hybrids — but modern calculations show the 3d orbitals of second-row atoms lie far too high in energy to participate meaningfully. The correct MO description is simpler: the "extra" bonds are 3-center-4-electron (3c–4e) interactions, essentially ionic-covalent resonances where the central atom bears significant positive charge and the ligands bear negative charge. Electron counting supports this: SF₆ has 48 valence electrons, and the six S–F bonds can be described as three 3c–4e units plus three normal 2c–2e bonds, with formal charges S(+2)/F(−1 each, resonance-averaged). The geometry is still octahedral because VSEPR-like repulsion of six bonding domains dominates — but the bonding is predominantly ionic-covalent resonance, not literal d-orbital hybridization (D008 §4). This revision, established by quantitative calculations since the 1980s, is a case study in how qualitative models get corrected by computation.

### 6.3 Hückel theory beyond benzene: polyenes and annulenes

The Hückel machinery of §6.1 generalizes to any conjugated π system. Two instructive cases:

**Linear butadiene (4 p orbitals).** The four π MO energies are α + 1.618β, α + 0.618β, α − 0.618β, α − 1.618β (the eigenvalues of the 4×4 tridiagonal Hückel matrix). With 4 π electrons filling the two bonding MOs: total π energy = 4α + 4.472|β| (since 2×1.618 + 2×0.618 = 4.472). Compare two isolated ethylene π bonds: 4α + 4|β|. The delocalization stabilization is 0.472|β| — with |β| ≈ 2–3 eV for C 2p (unverified parametrization), roughly 90–140 kJ/mol. This is real stabilization but much smaller per electron than benzene's 2|β| per 6 electrons — conjugation helps, but cyclic aromaticity helps more. The HOMO (α + 0.618β) has a node between C2–C3, which is why the central C–C bond is longer than the terminal ones and why butadiene undergoes Diels–Alder reactions (the HOMO/LUMO symmetry match, D019).

**Cyclooctatetraene C₈H₈ (8 π electrons).** Hückel theory predicts a planar ring would be antiaromatic: 8 π electrons fill bonding MOs through a degenerate nonbonding pair, leaving 4 electrons unpaired in degenerate orbitals — a diradical like cyclobutadiene doubled. The molecule avoids this by **tub distortion** (D₂d symmetry): it puckers out of planarity, splitting the degenerate levels and pairing all electrons — diamagnetic, with alternating single/double bond lengths (~1.34/1.46 Å, approximate). This is antiaromaticity avoided by geometry — the same Jahn–Teller logic that distorts cyclobutadiene, but here the distortion is large enough to restore stability. Hückel theory thus predicts not just aromaticity but *when* molecules will distort to escape it — a powerful structural prediction.

**Pyridine** is the heterocyclic analog: 6 π electrons in a benzene-like ring, but one p orbital comes from nitrogen. The N lone pair lies in the molecular plane (sp²), *not* in the π system — so it is available for protonation (pyridine is a base, pK_a of the conjugate acid ~5.2) while the π system remains aromatic. This in-plane vs out-of-plane distinction is the MO explanation of why pyridine's lone pair is basic but its π system is still benzene-like — a subtlety Lewis structures handle only with careful bookkeeping.

## 7. Bond Order, Bond Energies, and Dissociation

- **Bond order** (MO): ½(bonding − antibonding electrons); qualitative ranking of bond strength within a series, not an energy.
- **Bond dissociation energy (BDE):** energy to break a bond homolytically to radicals; measurable by spectroscopy, calorimetry, or computed (D026). Average BDEs: C–H ~413 kJ/mol, O–H ~463, C=O ~745 (order-of-magnitude established values; exact values depend on molecule).
- **Dissociation curves:** E(R) for bond stretching is anharmonic (Morse potential V(r) = D_e(1 − e^{−a(r−r_e)})²); supports vibrational levels converging to dissociation. Multiple electronic states give avoided crossings and predissociation.

### 7.1 Bond energies: definitions and thermochemical cycles

"Bond energy" is used loosely for several distinct quantities; precision matters:

- **Bond dissociation energy (BDE):** energy for the homolytic cleavage A–B → A· + B· at 0 K (or 298 K including ZPE/thermal corrections) — a molecular property of the specific bond in its specific environment.
- **Average bond enthalpy:** mean over a series of molecules containing the bond type (e.g., "average C–H BDE ≈ 413 kJ/mol") — useful for estimation, not exact.
- **Atomization energy:** total energy to break all bonds to separated atoms — the sum of all BDEs, used in computational thermochemistry benchmarks.

Because BDEs are not additive, thermochemical cycles are used to extract them indirectly: e.g., the C–H BDE in methane is obtained from ΔH_combustion(CH₄) plus the atomization energies of the products and reactants — a Hess cycle. Isodesmic and homodesmotic reactions (D026, D007) exploit bond-energy cancellation to compute reaction energies with small errors. The practical consequence for this treatise: quoting a "bond energy" without specifying the molecule and the thermochemical convention is meaningless — the tables in the archives (06, 08) carry the definitions.

### 7.2 Morse potential worked: vibrational levels of H₂ and I₂

The Morse potential V(r) = D_e(1 − e^{−a(r−r_e)})² introduced in §7 supports an analytic vibrational spectrum. Its exact bound-state energies are:

E_v = ħω_e(v + ½) − [ħω_e(v + ½)]²/(4D_e)

— a harmonic ladder with a quadratic anharmonic correction that makes the level spacing shrink as v increases, exactly as observed. Two worked cases:

**H₂ (the benchmark diatomic).** D_e ≈ 4.75 eV ≈ 38 300 cm⁻¹, ω_e ≈ 4401 cm⁻¹, ω_e x_e ≈ 121 cm⁻¹ (established spectroscopic constants). The zero-point level v = 0 lies at E₀ ≈ ½(4401) − ¼(121) ≈ 2175 cm⁻¹ ≈ 26.0 kJ/mol — so the *measured* dissociation energy D₀ = D_e − ZPE ≈ 4.48 eV, the value tabulated for bond dissociation. The number of bound vibrational levels is roughly 2D_e/(ħω_e) − ½ ≈ 2×38300/4401 − 0.5 ≈ 17 — H₂ supports ~15–17 bound vibrational states before the continuum, each probed by electronic spectroscopy.

**I₂ (the heavy, floppy limit).** D_e ≈ 1.56 eV ≈ 12 600 cm⁻¹, ω_e ≈ 214.5 cm⁻¹, ω_e x_e ≈ 0.61 cm⁻¹. The tiny anharmonicity means the levels are nearly harmonic over most of the well — solving the Morse level formula gives roughly 70 bound vibrational levels before the continuum (v ≈ 0–72). This is why heavy dimers like I₂ and Br₂ show rich vibrational progressions in electronic spectra and why their bond dissociation energies are best measured by spectroscopic extrapolation (Birge–Sponer plots of ΔG(v+½) vs v, or LeRoy–Bernstein long-range analysis for the highest levels) rather than the simple two-point estimates that suffice for H₂.

The Morse model thus connects three observables — D_e (well depth), ω_e (curvature at minimum), and the vibrational level count — into a single two-parameter function. Its failure at very large r (the exponential repulsive wall is too soft) is corrected by more flexible potentials (Morse/long-range, Varshov, RKR inversion from experimental term values), but for most chemical purposes the Morse form captures the essential physics: bonding wells are anharmonic, finite, and support a finite number of bound states.

## 8. Modern Bonding Analysis

- **QTAIM (Atoms in Molecules):** Bader's theory; bond critical points and Laplacian of electron density quantify bonding topologically; ∇²ρ < 0 at BCPs indicates covalent character, > 0 closed-shell/ionic.
- **ELF (electron localization function):** measures electron pair localization; distinguishes covalent, ionic, metallic, van der Waals regimes.
- **NCI (noncovalent interaction index):** reveals hydrogen bonds, dispersion, steric clashes from reduced density gradients — visualizes supramolecular structure (D048, D057).
- **EDA (energy decomposition analysis):** partitions interaction energy into electrostatic, Pauli repulsion, orbital interaction, dispersion terms — quantifies why bonds form.
- **Valence bond modern methods:** spin-coupled VB, breathing-orbital VB — quantitative VB at ab initio accuracy.
- **Bond-valence models:** empirical sums of bond valences matching observed coordination; widely used in mineralogy/solid-state chemistry (D015). The bond valence of a bond of length R is s = exp[(R₀ − R)/b] with b ≈ 0.37 Å (universal constant), and the sum of bond valences at an atom equals its formal oxidation state — a powerful structure-checking tool in crystallography.

### 8.1 Bond valence worked example

For Fe³⁺–O bonds in a typical oxide (R₀(Fe³⁺–O) ≈ 1.759 Å, b = 0.37 Å — tabulated parameters, unverified exact values vary by tabulation), an Fe–O distance of 2.00 Å gives s = exp[(1.759 − 2.00)/0.37] = exp(−0.65) ≈ 0.52 valence units per bond; six such bonds sum to ≈ 3.1 ≈ Fe³⁺ oxidation state — the bond-valence sum validates the assignment self-consistently. This is routinely used to detect wrong oxidation-state assignments or misplaced atoms in crystal structures.

### 8.2 ELF and delocalization indices — reading the density directly

Two modern descriptors quantify bonding without orbital pictures:

- **ELF (electron localization function):** ELF(r) = 1/(1 + [D(r)/D_h(r)]²) where D is the excess kinetic energy density over the homogeneous electron gas. ELF ≈ 1 indicates localized pairs (bonds, lone pairs); ELF ≈ 0.5 indicates delocalized/metallic character. Basin analysis of ELF basins assigns electrons to atoms/bonds — the modern, quantitative version of "electron bookkeeping."
- **Delocalization indices (DIs):** from the pair density, δ(A,B) measures the number of electron pairs shared between atoms A and B — a direct, continuous bond order that reduces to the classical bond order for single bonds and fractional values for delocalized systems (aromatic C–C ≈ 1.5).

These tools answer questions that Lewis and simple MO pictures cannot: "how many electrons are really shared in this bond?" (DI), "is this region covalent, ionic, or metallic?" (ELF), "where are the lone pairs?" (ELF basins). They require only the electron density — computable at DFT cost — and have become standard in bonding analysis papers (D007, D053).

## 9. Bonding in Special Contexts

- **Hydrogen bonds:** X–H···Y interactions, ~10–40 kJ/mol (strong O–H···O ~20–30 kJ/mol; weak C–H···O ~5–10 kJ/mol; charge-assisted or short-strong H-bonds up to ~80 kJ/mol in extreme cases), direction-dependent; crucial in water, DNA, proteins (D031, D083), materials (D070). Not true covalent bonds; partial charge-transfer character — MO/EDA analyses show the covalent contribution grows with acidity/basicity matching.
- **Halogen bonds, pnictogen bonds, chalcogen bonds:** σ-hole interactions analogous to H-bonds (D048); the σ-hole is a region of depleted electron density along the extension of a polar bond, visible in electrostatic potential maps.
- **Metallic and cluster bonding:** Wade–Mingos rules for boranes and clusters (n+1 skeletal electron pairs for closo clusters).
- **Bonding in excited states:** photochemistry changes bond orders (e.g., π→π* excitation weakens π bonds; D030, D055).
- **Bonding under pressure:** pressure-induced metallization, exotic phases (D015, D038).

### 9.1 Zintl phases and polar intermetallic bonding

Between ionic salts and intermetallic alloys lies a rich chemistry of **Zintl phases** — compounds of electropositive metals (alkali, alkaline earth) with p-block elements (Si, Ge, Sn, P, As, Sb) where charge transfer creates polyanionic networks with covalent bonding inside. The Zintl–Klemm concept treats the polyanion as isoelectronic with a classical molecule: e.g., [Si₄]⁴⁻ is isoelectronic with P₄ (tetrahedral); [Sn₉]⁴⁻ adopts a tricapped trigonal prism analogous to known cluster geometries. Wade–Mingos rules (§9, D053) predict skeletal electron counts: closo clusters need n+1 skeletal electron pairs. These phases demonstrate that MO theory is not restricted to small molecules — the same orbital counting governs bonding in extended inorganic networks, and the resulting structures are catalogued in the solid-state archive (D015, D038).

### 9.2 Hydrogen bonds and σ-holes: energetic bookkeeping

The noncovalent interactions of §9 have a consistent energetic structure that MO/EDA analysis makes quantitative:

**Hydrogen bonds (X–H···Y).** Typical strengths: weak C–H···O ~5–10 kJ/mol, moderate O–H···O/N ~10–25 kJ/mol, strong charged-assisted (salt bridges, HF-bonded systems) up to ~80 kJ/mol. The energy decomposes into: (i) electrostatic attraction between the δ+ H and δ− acceptor (dominant for strong bonds); (ii) covalent n(Y)→σ*(X–H) donation (~10–30% of the total, growing with acidity/basicity matching); (iii) dispersion; minus (iv) exchange repulsion at short range. Geometry is directional: D···A distances ~2.7–3.0 Å for O···O, D–H···A angles ~150–180° — the near-linearity is the signature of the σ* acceptor orbital's directional character. Cooperativity is the key emergent property: each H-bond polarizes the donor/acceptor, strengthening neighboring bonds — this is why protein folding and ice are stabilized networks, not isolated dimers (D031, D048).

**σ-holes and halogen bonds.** A polar covalent bond X–Y has a region of depleted electron density (positive electrostatic potential) on the extension of the bond opposite to the more electronegative atom — the σ-hole. A Lewis base Z can donate into this region, forming a halogen bond Y–X···Z that is directional along the σ-hole axis and comparable in strength to a weak H-bond (5–40 kJ/mol). σ-holes are largest for heavy halogens (I > Br > Cl) because the bonding pair is more diffuse — which is why C–I and C–Br groups are the best halogen-bond donors in crystal engineering and drug design (D048). The MO picture is the same n→σ* donation as H-bonding, with the roles of donor/acceptor reversed: the lone pair of Z donates into the σ* of X–Y.

**Case study — why water is special.** Water's H-bond strength (~20 kJ/mol) sits at the sweet spot where the bond is strong enough to order the liquid but weak enough to break and reform on picosecond timescales — giving water its unique combination of high boiling point, density maximum at 4 °C, and biological compatibility. The MO/EDA decomposition explains *why* ~20 kJ/mol is the magic number: it is the energy scale where electrostatic attraction, covalent donation, and thermal energy (kT ≈ 2.5 kJ/mol at 298 K) balance — a structure→property→function chain from §9 to §11.

## 10. Relationship Between Bonding Theories

VB and MO are not rivals but complementary representations of the same wavefunction: modern "orbital-invariant" analyses show the two pictures connect through orbital localization (Edmiston–Ruedenberg, Pipek–Mezey). MO excels for delocalized/electronic properties; VB for localized/mechanistic reasoning. Both are approximations to the exact many-electron wavefunction — the "true" bonding is the electron density and its topology (QTAIM), which neither Lewis dots nor any single orbital picture fully captures.

### 10.1 What each theory gets right and wrong — a summary table

| Phenomenon | VB/Heitler–London | Simple MO (LCAO) | Modern correlated MO/DFT |
|---|---|---|---|
| H₂ bond energy | good (~4.7 eV) | poor (~3 eV, no correlation) | exact |
| O₂ paramagnetism | needs resonance/ionic terms | natural (Hund filling) | natural |
| Benzene aromaticity | resonance hybrid | delocalized π MOs | both, plus ring-current NMR |
| Bond dissociation | correct spin coupling | restricted HF fails | UHF/CC/CASSCF handle it |
| Metals/bands | poor | natural | natural |
| Reaction mechanisms | intuitive arrows | less intuitive | ELF/NCI analyses |

The practical lesson: use VB-style reasoning for mechanism arrows and localized bond bookkeeping, MO/DFT for quantitative energies, and topological analysis (QTAIM/ELF/NCI) when the question is "what does the electron density actually look like."

### 10.2 Choosing a bonding description for a given question

A decision guide, complementary to the method-selection table in D007:

| Question | Best description |
|---|---|
| "Why is this reaction allowed/forbidden?" | VB arrows + orbital symmetry (Woodward–Hoffmann, D019/D030) |
| "What are the bond energies/orders?" | MO/DFT total energies; bond order as index only |
| "Is this bond polar/ionic?" | Electron density / dipole / QTAIM; Pauling formula for estimate |
| "What is the geometry?" | MO/Hückel for π systems; VSEPR for σ framework (D008); DFT for precision |
| "Why is this molecule aromatic?" | MO filling (4n+2) + ring current (NMR) + energetic criterion |
| "How does this bond break?" | VB spin coupling + multireference MO (CASSCF); curve-crossing analysis |
| "What holds this crystal together?" | Band theory / ionic Madelung / metallic delocalization (§5) |

The unifying point: all descriptions are projections of the same correlated electron density. When they disagree, the density (and its topology) is the arbiter — which is why modern bonding analysis increasingly bypasses orbital pictures entirely (QTAIM, ELF, NCI; §8).

### 10.3 Wade–Mingos rules applied: predicting cluster geometry from electron count

The Wade–Mingos rules (§9, EX-B11) are not just qualitative — they make falsifiable geometric predictions. For a borane cluster B_nH_n²⁻, the skeletal electron pair count SEP = n + 1 predicts a closo (deltahedron), nido (deltahedron missing one vertex), arachno (missing two), or klado (missing three) geometry:

- **closo-B₆H₆²⁻:** SEP = 7 = n + 1 → closo octahedron (established structure, octahedral B₆ core).
- **nido-B₅H₉:** SEP = 6 = n → nido square pyramid (established — the structure is a square pyramid, one vertex missing from an octahedron).
- **arachno-B₄H₁₀:** SEP = 5 = n − 1 → arachno butterfly structure (established — a butterfly-shaped B₄ core).

The electron count literally dictates the shape: each missing vertex corresponds to one fewer skeletal electron pair. This is one of the most successful predictive schemes in cluster chemistry — it correctly predicted the structures of dozens of boranes and carboranes before they were synthesized (D013, D015), and it extends to transition-metal carbonyl clusters where the isolobal analogy maps {Fe(CO)₃} fragments onto {BH} units.

## 11. Applications

Bonding theory underlies: all of organic and inorganic chemistry (D011–D020, D061–D070); materials design (D038, D070); catalysis mechanism analysis (D029); drug–target interactions (D033); spectroscopy interpretation (D010); and conceptual frameworks like electronegativity and HSAB (D001, D053).

## 12. Safety

Bonding descriptions themselves are non-hazardous; reactive bonding motifs (peroxides, azides, acetylides) carry documented hazards catalogued in D093 and the safety archive. No operational synthetic detail is given here.

## 13. Frontier Research

- Quantitative VB and orbital-free DFT developments.
- Bonding in strongly correlated and excited states.
- Machine-learned bonding descriptors and bond-order metrics.
- Bonding under extreme conditions (high pressure, plasmas, superheavy elements).
- Direct experimental imaging of chemical bonds (AFM with CO tips, D090).
- Quantitative VB at production scale — breathing-orbital and spin-coupled implementations rivaling MO methods for mechanism studies.
- Bonding descriptors learned directly from electron density (machine-learned ELF/NCI analogs) for automated bonding classification.

## 14. Cross-Disciplinary Connections

Bonding theory connects atomic structure (D006), quantum methods (D007), molecular geometry (D008), spectroscopy (D010), inorganic chemistry (D011–D015), organic chemistry (D016–D020), and materials (D038, D070). Symmetry (D051) provides the selection rules that make MO diagrams predictive.

## 15. Synthesis

Chemical bonding is quantum mechanics made chemical: antisymmetric wavefunctions, exchange stabilization, and electrostatic balance produce the linkages that chemistry manipulates. Whether described by localized electron pairs (VB) or delocalized orbitals (MO), the underlying reality is the correlated electron density — and modern analysis tools let us see it directly.

## 16. Worked Examples

**EX-B1 — H₂ LCAO-MO quantitatively.** Two H 1s orbitals at R = 1.4 a₀ have overlap S ≈ 0.66 (computed, depends on exponent). With α = E(1s) = −0.5 Eh and β the resonance integral, bonding σg: ψ_+ = (1s_A + 1s_B)/√(2(1+S)), antibonding σu*: ψ_− = (1s_A − 1s_B)/√(2(1−S)). Filling σg² gives a bond order of 1. Simple minimal-basis MO predicts D_e ≈ 2.7–3.2 eV vs the accurate value 4.75 eV — the shortfall is correlation energy (the MO determinant lacks left-right correlation; see §10 and D007). The Heitler–London VB function gives a better dissociation curve because it includes ionic terms c_A² + c_B² explicitly.

**EX-B2 — O₂ MO configuration written out.** (σ2s)²(σ*2s)²(σ2p)²(π2p)⁴(π*2p)² → bonding 8, antibonding 4, bond order 2. The two π* electrons are unpaired in degenerate orbitals → total spin S = 1, term ³Σ_g⁻. This predicts (correctly) that liquid O₂ is paramagnetic — a prediction impossible from Lewis structures, which would give all electrons paired.

**EX-B3 — Bond-order table sanity check.** H₂ 1, N₂ 3, O₂ 2, F₂ 1, Ne₂ 0, CO ~3, NO 2.5, CN⁻ 3 (isoelectronic with CO/N₂). Bond orders correctly rank bond strengths *within* a homologous series but fail across different atom pairs — e.g., C–H (BO ~1, BDE ~413 kJ/mol) vs C–C (BO ~1, BDE ~347 kJ/mol) — because bond energy also depends on orbital size and overlap, not just electron counting. This is why bond order is a useful index, not an energy.

**EX-B4 — Pauling ionic character sweep.** Δχ = 0 → 0%; Δχ = 1 → 22%; Δχ = 2 → 63%; Δχ = 3 → 89%. The steep rise near Δχ ≈ 2 marks the covalent→ionic crossover: below it bonds are "polar covalent," above it essentially ionic. HF (Δχ ≈ 1.9 Pauling) sits near the boundary — consistent with its anomalously high BDE (~565 kJ/mol) for a "single" bond.

**EX-B5 — 3c–2e bond in diborane.** B₂H₆ has 2 terminal B–H bonds on each B (normal 2c–2e) plus 2 bridging H atoms. Each bridge combines three orbitals (B sp³ lobe on each B + H 1s) into three MOs: bonding, nonbonding, antibonding. Only the bonding MO is occupied (2 e⁻) → the two B–H–B connections share one electron pair; each B–H contact carries ~half a bond order. Electron counting: 2×3 (B) + 6×1 (H) = 12 valence electrons; terminal bonds use 8, bridges use 4 — all accounted for without violating the octet on boron (each B sees 8 electrons including bridge contributions).

**EX-B6 — Metallic bonding estimate.** For sodium metal (1 valence electron per atom, bcc), the 3s-derived band is half-filled → the Fermi level cuts through the band, giving a metal. The cohesive energy (~1.1 eV/atom, approximate) is the band energy lowering from filling bonding combinations — much smaller per atom than covalent bond energies, which is why metals are malleable: no directional bonds to break along specific planes.

**EX-B7 — Allyl cation stabilization quantitatively.** In Hückel theory the allyl π energies are α + √2β (bonding), α (nonbonding), α − √2β (antibonding). The allyl cation (2 π e⁻) occupies only the bonding MO: π energy = 2(α + √2β) = 2α + 2√2β. A hypothetical localized description (both electrons confined to one C=C π bond) would give 2(α + β) = 2α + 2β. The delocalized MO is lower by 2(√2 − 1)|β| ≈ 0.83|β| — with |β| ~ 2–3 eV for C 2p (unverified parametrization), a stabilization of ~100–250 kJ/mol. This is the MO-theoretic origin of allylic cation stability: it lowers the activation barrier for SN1 ionization at allylic positions (D019). The nonbonding MO has a node at C2, so the unpaired electron density in the radical sits on C1 and C3 — the structural signature of allylic radicals.

**EX-B8 — Cyclopentadienyl series as aromaticity test.** C₅H₅⁻ (6 π e⁻): all three bonding MOs filled → aromatic, diamagnetic, unusually stable (pKa of cyclopentadiene ≈ 15 — remarkably acidic for a hydrocarbon, because the anion is aromatic). C₅H₅· (5 π e⁻): one electron in degenerate antibonding pair → Jahn–Teller distortion, reactive radical. C₅H₅⁺ (4 π e⁻): open-shell antiaromatic → highly unstable. This three-member series isolates the electron-count variable while holding the skeleton fixed — the cleanest experimental demonstration that aromaticity is a filling property, not a geometric one.

**EX-B9 — Band gap estimate for a 1D tight-binding chain.** For a linear chain of N atoms with nearest-neighbor hopping β, E(k) = α + 2β cos(ka), k ∈ [−π/a, π/a]. With 2 electrons per k-state (spin) and N atoms contributing N valence electrons, a half-filled band (1 electron/atom) gives a metal (Na); a completely filled band (2 electrons/atom, e.g., a chain with 2 valence electrons per atom) gives an insulator if a gap separates it from the next band. The bandwidth 4|β| sets the metallic cohesion scale — for typical β ~ 1–3 eV, band widths are ~4–12 eV, matching the observed valence-band widths of simple metals (established order of magnitude).

**EX-B10 — Bond order vs bond energy caveat worked.** HF has bond order 1 (MO filling) and BDE ~565 kJ/mol; F₂ has bond order 1 and BDE ~158 kJ/mol; N₂ has bond order 3 and BDE ~945 kJ/mol; O₂ has bond order 2 and BDE ~498 kJ/mol. The ordering by bond order (N₂ > O₂ > HF > F₂) roughly matches BDE ordering *within the same row*, but HF vs F₂ shows the failure: same bond order, 3.6× different BDE because F₂'s π* electrons introduce node-induced antibonding and lone-pair repulsion that bond order counts only crudely. Bond order ranks; it does not quantify.

**EX-B11 — Wade–Mingos electron counting for a borane cluster.** For closo-B_nH_n²⁻ clusters, count skeletal electron pairs: each BH unit contributes 2 skeletal electrons (the B–H bond uses 2 of B's 3 valence electrons plus H's 1, leaving 2 for skeletal bonding), and the 2− charge adds 2 more. Total skeletal pairs = n + 1 — exactly the closo requirement. For B₆H₆²⁻: 6 BH units give 6 pairs + charge gives 1 pair = 7 = n+1 → closo octahedron (established structure). Removing the charge (B₆H₆) gives 6 pairs = n → nido geometry (pentagonal pyramid missing one vertex) — the electron count literally predicts the shape, the power of Wade's rules for cluster chemistry (D013, D015).

**EX-B12 — 3c–4e bonding in SF₆.** Sulfur hexafluoride has 48 valence electrons (6 + 6×7). A fully ionic-covalent resonance description uses three normal 2c–2e S–F bonds plus three 3-center-4-electron units (each involving S and two trans F atoms). In a 3c–4e unit, three orbitals combine into bonding, nonbonding, and antibonding MOs; the nonbonding orbital is filled with a lone pair localized mainly on the terminal atoms — giving each "hypervalent" S–F contact a bond order of ~0.5 while maintaining the octahedral geometry. This description requires no d orbitals and correctly predicts that SF₆ is inert (all bonding and antibonding MOs filled in a closed-shell configuration) — the thermodynamic and kinetic stability of the most inert common molecule.

**EX-B13 — Born–Landé lattice energy of NaCl.** Using §5.3: M = 1.74756, r₀ = 2.82 Å, n = 9, z = ±1. U_L = −N_A·M·e²(1−1/n)/(4πε₀r₀) = −(6.022×10²³)(1.7476)(2.307×10⁻²⁸ J·m)(0.889)/(2.82×10⁻¹⁰ m) ≈ −766 kJ/mol. Experimental (Born–Haber) ≈ −787 kJ/mol — 3% low. For MgO the same formula with z = ±2, r₀ = 2.10 Å, n = 7 gives ≈ −3970 kJ/mol vs experimental ≈ −3795 kJ/mol — 5% high. The model brackets experiment from both sides; its value is the z²/r₀ scaling that explains why doubly charged, short-distance ionic solids are so much more strongly bound.

**EX-B14 — Bond valence for Mg²⁺–O.** Using s = exp[(R₀ − R)/b] with R₀(Mg²⁺–O) ≈ 1.693 Å (tabulated parameter, approximate) and b = 0.37 Å: for an Mg–O distance of 2.05 Å, s = exp[(1.693 − 2.05)/0.37] = exp(−0.965) ≈ 0.38 valence units per bond. Six such bonds (octahedral MgO₆) sum to ≈ 2.3 — close to the expected Mg²⁺ oxidation state of 2, validating the assignment. This is the same bond-valence method as §8.1 applied to a different cation — the tool is universal across ionic crystals (D015).

**EX-B15 — Hückel butadiene stabilization.** For butadiene's four π MOs (α + 1.618β, α + 0.618β, α − 0.618β, α − 1.618β), the 4 π electrons fill the two bonding orbitals: total π energy = 4α + 4.472|β|. Two isolated ethylene π bonds give 4α + 4|β|. Delocalization stabilization = 0.472|β| ≈ 90–140 kJ/mol (|β| ≈ 2–3 eV, unverified). Compare benzene's 2|β| per 6 electrons ≈ 100–150 kJ/mol — aromaticity is more stabilizing per electron than simple conjugation, which is why benzene is far less reactive than butadiene despite both having delocalized π systems.

**EX-B16 — Morse oscillator for H₂.** With D_e ≈ 38 300 cm⁻¹, ω_e ≈ 4401 cm⁻¹, ω_ex_e ≈ 121 cm⁻¹ (§7.2): E₀ ≈ ½(4401) − ¼(121) ≈ 2175 cm⁻¹ ≈ 26.0 kJ/mol ZPE. D₀ = D_e − ZPE ≈ 4.48 eV — the spectroscopic bond dissociation energy. Level count ≈ 2D_e/ω_e − ½ ≈ 17 bound vibrational states. The Birge–Sponer plot (ΔG(v+½) vs v) extrapolates linearly to D_e — the classic experimental determination of bond dissociation energies before direct thermochemistry was routine.

**EX-B17 — Pauling ionic character for LiF vs NaCl.** Δχ(Pauling): Li 0.98, F 3.98 → Δχ = 3.00 → %IC = 1 − e^{−9/4} = 1 − e^{−2.25} ≈ 89%. Na 0.93, Cl 3.16 → Δχ = 2.23 → %IC ≈ 71% (as §5.1). The formula correctly ranks LiF as more ionic than NaCl, but underestimates LiF's true ionic character (~95%+ by population analysis) — Pauling's formula is a useful interpolation, not a quantitative measure for very polar bonds.

**EX-B18 — 3c–4e bonding in I₃⁻.** The triiodide ion I₃⁻ has 22 valence electrons (3×7 + 1). The symmetric linear structure (I–I–I, both bonds equal ~2.9 Å) is described as one 3-center-4-electron unit spanning all three iodines plus four lone pairs: the 3c–4e unit contributes 4 electrons in a bonding MO (bond order 0.5 per I–I contact), and the lone pairs account for 18 electrons (central I: 3 lone pairs; each terminal I: 3 lone pairs) — total 22 ✓. The equal bond lengths are the signature: a localized 2c–2e picture would give alternating short/long bonds, but the delocalized 3c–4e description gives symmetric bonds — exactly what diffraction shows. This is the same physics as §4.5 heteronuclear MO: unequal atoms share a bond, but here three centers share four electrons.

## 17. Glossary

- **LCAO:** linear combination of atomic orbitals.
- **Bond order:** ½(bonding − antibonding electrons) in simple MO counting.
- **Bonding/antibonding MO:** orbital lower/higher in energy than constituent AOs.
- **Nonbonding orbital:** MO with approximately atomic-orbital energy.
- **Resonance:** superposition of VB structures; not physical oscillation.
- **3c–2e bond:** three-center two-electron bond for electron-deficient systems.
- **Aromaticity:** cyclic delocalization stabilizing 4n+2 π systems.
- **Hypervalent:** formally exceeding the octet (modern: ionic-covalent resonance).
- **QTAIM:** quantum theory of atoms in molecules; topological bonding analysis.
- **ELF/NCI:** electron localization / noncovalent interaction indices.
- **Madelung energy:** ionic lattice electrostatic energy.
- **σ/π bonds:** head-on vs lateral orbital overlap.
- **Ionic–covalent resonance:** VB mixing of covalent and ionic structures; sets bond polarity.
- **Energy band:** continuum of MOs in a solid; width set by interatomic overlap.
- **Bond dissociation energy (BDE):** homolytic bond cleavage energy; molecular property, not transferable.
- **Zintl phase:** polyanionic network isoelectronic with a classical molecule; charge-transfer bonding.
- **Aromatic stabilization energy (ASE):** extra π stabilization of 4n+2 cyclic systems vs localized reference.
- **Antibonding orbital:** MO higher in energy than constituent AOs; populated electrons weaken the bond.
- **Morse potential:** V(r) = D_e(1 − e^{−a(r−r_e)})²; anharmonic bond-dissociation curve with analytic vibrational levels.
- **σ-hole:** region of depleted electron density on the extension of a polar bond; enables halogen bonding.
- **Tub distortion:** out-of-plane puckering that relieves antiaromatic destabilization (e.g., cyclooctatetraene).
- **Born–Landé equation:** analytic estimate of ionic lattice energy from Madelung constant, charges, and Born exponent.

## 18. Key Equations (Quick Reference)

| ID | Equation | Symbols / units |
|----|----------|-----------------|
| EQN-B01 | ψ_i = Σ_μ c_{μi}χ_μ | LCAO molecular orbital; c dimensionless |
| EQN-B02 | BO = ½(N_b − N_ab) | bond order from MO electron counts |
| EQN-B03 | V_Morse = D_e(1 − e^{−a(r−r_e)})² | bond dissociation curve; D_e depth, r_e equilibrium |
| EQN-B04 | U_L = −N_A M z⁺z⁻e²(1−1/n)/(4πε₀r₀) | ionic lattice energy; J/mol |
| EQN-B05 | Hückel rule: 4n+2 π electrons | aromatic stabilization criterion |
| EQN-B06 | %IC = [1 − exp(−Δχ²/4)]×100 | Pauling ionic character; Δχ Pauling electronegativity difference |
| EQN-B07 | E(k) = α + 2βΣ cos(k·R) | tight-binding band energy; α on-site, β hopping integral |
| EQN-B08 | s = exp[(R₀ − R)/b] | bond valence; b ≈ 0.37 Å universal constant |
| EQN-B09 | E_v = ħω_e(v+½) − [ħω_e(v+½)]²/(4D_e) | Morse oscillator vibrational levels; ω_e, D_e spectroscopic constants |
| EQN-B10 | U_L = −N_A·M·z⁺z⁻e²(1−1/n)/(4πε₀r₀) | Born–Landé lattice energy; M Madelung constant, n Born exponent, r₀ in m |

## 19. Bibliography

- T. A. Albright, J. K. Burdett, M. D. Whangbo, *Orbital Interactions in Chemistry*, 2nd ed., Wiley (2013).
- R. McWeeny, *Coulson's Valence*, 3rd ed., Oxford (1979).
- F. L. Pilar, *Elementary Quantum Chemistry*, 2nd ed., Academic Press (1990).
- L. Pauling, *The Nature of the Chemical Bond*, 3rd ed., Cornell (1960) — classic VB.
- R. G. Parr, *Quantum Theory of Molecular Electronic Structure*, Benjamin (1963).
- R. F. W. Bader, *Atoms in Molecules: A Quantum Theory*, Oxford (1990).
- D. L. Cooper and N. L. Allan (eds.), *The Chemical Bond*, Wiley (2002).
- H. F. Schaefer III (ed.), *Molecules without Bonds*, Oxford (1995).
- IUPAC Gold Book, "chemical bond", "molecular orbital", "bond order" — terminology.
- H. A. Bethe, "Quantum theory of the two-electron atom", Z. Phys. 57, 815 (1929) — early variational treatment.
- R. Hoffmann, *Solids and Surfaces: A Chemist's View of Bonding in Extended Structures*, VCH (1988) — extended bonding.
- T. R. Walsh and D. J. Wales, "Quantitative insights into bond breaking and formation", Faraday Discuss. (2019) — modern bonding analysis review.
- IUPAC Gold Book, "hydrogen bond", "halogen bond", "σ-hole" — terminology.

*End of D009 treatise (v0.4, draft). Word count recorded in PROGRESS_REGISTER.md.*
