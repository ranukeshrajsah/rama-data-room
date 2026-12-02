---
title: "D056 — Solution Thermodynamics and Solvation"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D056_solution_thermodynamics_solvation.md
document_type: document
last_reviewed: 2026-11-24
---
# D056 — Solution Thermodynamics and Solvation
- Domain ID: D056
- Department: XII — Solutions, Interfaces and Colloidal Systems
- Version: 0.4
- Created: 2026-11-24
- Updated: 2026-11-24 (v0.4 expansion: Π/c osmotic molar-mass
  inversion, ideal solubility from ΔG_fus + γ₂, osmotic coefficient
  from a_w, Donnan membrane equilibrium, hydrate/anhydrous
  dissociation pressure)
- Authoring agent: L
- Status: draft
- Cross-references: D004, D005, D028, D052, D057, D058, D060

## 1. Definition and scope

Solution thermodynamics treats the thermodynamic description of homogeneous
mixtures — from ideal dilute solutions to concentrated electrolytes and
non-electrolytes — and the energetics of transferring a solute from the gas
phase or a pure phase into solvent. The core quantities are the chemical
potential, activity, excess Gibbs energy, osmotic pressure, and the solvation
free energy ΔG_solv, together with the statistical-mechanical theories
(Debye–Hückel, Kirkwood–Buff, scaled particle theory) that link molecular
structure to macroscopic solution properties.

## 2. Historical development

- Van 't Hoff (1887) established the colligative relations for dilute
  solutions and osmotic pressure ΠV = nRT; he received the 1901 Nobel Prize.
- Raoult's law (1887–1888) gave the vapor-pressure depression of solvents.
- Arrhenius (1884–1887) introduced the dissociation factor i for electrolytes.
- Debye and Hückel (1923) derived the limiting-law expressions for activity
  coefficients of strong electrolytes, founding electrolyte theory.
- Lewis and Randall (1923) introduced mean ionic activity and the concept of
  activity; the IUPAC standardized a_±, γ_±, and the standard state.
- Bjerrum introduced the ion-pair concept (1926); Fuoss and Onsager refined it.
- Modern solvational free energies derive largely from the Ben-Naim
  convention and hydration free-energy databases (Ben-Naim 1978; Marcus
  reviews).

## 3. Fundamental equations

### 3.1 Chemical potential
For component i in a solution at constant T and p:

    μ_i(T, p, x_i) = μ_i°(T, p, x_i = 1) + RT ln a_i

where a_i is the activity. For an ideal mixture, a_i = x_i (mole fraction),
and the ideal mixing free energy is

    ΔG_mix^ideal = RT Σ_i n_i ln x_i

which is always ≤ 0. The excess (non-ideal) part is

    G^E = G − G^ideal = RT Σ_i n_i ln γ_i,
    ln γ_i = (μ_i − μ_i^ideal)/RT

with the Gibbs–Duhem constraint Σ_i x_i d ln γ_i = 0 at constant T, p.

### 3.2 Standard states and activity conventions
For a solute in dilute aqueous solution the common scale is molality:

    a_i = γ_m,i m_i / m°   (m° = 1 mol kg⁻¹)

For electrolytes, the mean ionic activity is

    a_± = (a_+^ν+ a_-^ν-)^(1/ν),   ν = ν+ + ν-
    γ_± defined analogously;   a_± = γ_± m_±/m°,
    m_± = (m_+^ν+ m_-^ν-)^(1/ν)

For ideal-dilute reference a_± = m_±/m° (γ_± → 1 as m → 0). The conversion
between scales: m ≈ 1000 c/(ρ) for dilute aqueous solutions with c in mol L⁻¹;
exact conversions use density data.

### 3.3 Colligative properties
For a nonelectrolyte solute in an ideal dilute solution:

    ΔT_b = K_b · m · i        (boiling-point elevation)
    ΔT_f = K_f · m · i        (freezing-point depression)
    Π = i · c · RT            (osmotic pressure, c in mol per volume of solvent)
    ΔP = x_2 · p*            (vapor-pressure lowering, Raoult)

with i the van 't Hoff factor (i → ν for full dissociation, reduced by
ion pairing). Typical water constants at 1 atm: K_b = 0.512 K kg mol⁻¹,
K_f = 1.86 K kg mol⁻¹ (established; conditions: pure water, 101.325 kPa).

### 3.4 Debye–Hückel limiting law
For a single ion i of charge z_i in a solvent of dielectric constant ε_r
and density ρ at temperature T:

    log₁₀ γ_i = −A z_i² √I / (1 + B a_i √I)

limiting law (a_i → 0, I → 0):

    log₁₀ γ_i = −A z_i² √I

where the ionic strength is

    I = ½ Σ_i m_i z_i²      (mol kg⁻¹)

and the Debye–Hückel constants (molality scale) are

    A = (1/ln 10) · (2π N_A ρ)^(1/2) · (e² / (4π ε₀ ε_r k_B T))^(3/2)
    B = (8π N_A ρ)^(1/2) · (e² / (4π ε₀ ε_r k_B T))^(1/2)

At 25 °C in water (ε_r ≈ 78.4): A ≈ 0.509 mol⁻¹ᐟ² kg¹ᐟ²,
B ≈ 0.328 Å⁻¹ mol⁻¹ᐟ² kg¹ᐟ² (established values; the extended-Debye–Hückel
form with fitted ion-size parameter a_i is the Davies/extended treatment).

The Debye–Hückel limiting law is exact only as I → 0 (I ≲ 10⁻³ mol kg⁻¹);
at I ≈ 0.01–0.1 it is already approximate, motivating Pitzer-type or
specific-interaction models (see §9).

### 3.5 Bjerrum length and ion pairing
The Bjerrum length

    λ_B = e² / (4π ε₀ ε_r k_B T)

sets the distance at which the Coulomb energy between two elementary charges
equals k_BT. In water at 25 °C, λ_B ≈ 0.714 nm. Two ions form a Bjerrum pair
when their separation r satisfies the association criterion; the Bjerrum
association constant K_A = 4π N_A ∫₀^a [exp(e²/(4π ε₀ ε_r k_B T r)) − 1] r² dr
diverges at the lower limit — the physical cutoff is the contact distance.
Practical Bjerrum lengths for common solvents at 25 °C (approx., unverified
unless noted): water 0.714 nm; methanol ~0.5–0.6 nm; acetonitrile ~1.0 nm;
benzene (ε_r ≈ 2.3) ≈ 24 nm, making ion pairing severe in low-ε media.

### 3.6 Solvation free energy
The solvation (transfer) free energy of species i is

    ΔG_solv,i = μ_i(solution) − μ_i(gas)

evaluated at the same T and (for the gas reference) at unit fugacity.
It partitions into cavity formation, solute–solvent dispersion, and
specific interactions:

    ΔG_solv = ΔG_cav + ΔG_disp + ΔG_spec

Hydration free energies of ions cannot be measured directly (no macroscopic
amount of a single ion can be dissolved); absolute single-ion values are
convention-dependent. The conventional hydration free energy of H⁺ is set to
zero (or −1100 kJ mol⁻¹ on some absolute scales); reported single-ion values
are therefore "conventional" — the sum over all ions of a neutral salt is
convention-free and measurable.

Standard hydration free energies (kJ mol⁻¹, 25 °C, conventional scale;
values are representative literature magnitudes — verify against Marcus,
Chem. Rev. 2009, or Ben-Naim compilations before quoting in print):

| ion | ΔG_hyd° (kJ mol⁻¹, approx.) |
|-----|----------------------------|
| Li⁺ | −520 |
| Na⁺ | −405 |
| K⁺ | −340 |
| Mg²⁺ | −1920 |
| Ca²⁺ | −1590 |
| Cl⁻ | −350 |
| SO₄²⁻ | −1090 |

(These are order-of-magnitude check values; per-ion values vary by ~tens of
kJ mol⁻¹ between compilations — mark unverified.)

### 3.7 Hydrophobic effect and solubility
The solubility of a nonelectrolyte obeys, in the ideal-dilute limit,

    ln x_2 = −ΔG_fus/(RT) + ln(γ₂) ... → for a pure solid: ln x_sat = −ΔG_solv-related terms

more practically, the Setschenow equation for salting-out/in of a neutral
solute by electrolyte:

    log₁₀(S₀/S) = K_s · c_salt

where S₀, S are solubilities in pure solvent and salt solution,
c_salt the salt molarity, K_s the Setschenow constant (mol⁻¹ L). Positive K_s
= salting out; negative = salting in.

## 4. Physics of solutions

- Solvation is driven by competition: breaking solvent–solvent hydrogen bonds
  (cost) versus forming solute–solvent interactions (gain). For ions the
  electrostatic term dominates; for polar molecules dipole–dipole and H-bond
  terms dominate; for nonpolar solutes dispersion and cavity terms dominate.
- The hydrophobic effect: transfer of a nonpolar solute from water to a
  nonpolar phase is entropically driven at room temperature (large negative
  ΔS for cavity formation ordering nearby water), with the famous
  temperature-dependent sign of ΔCp (large negative heat-capacity change on
  hydration of hydrophobes) — established qualitatively; quantitative ΔCp
  values are solute-specific.
- Kirkwood–Buff theory relates solution composition fluctuations to pair
  correlation functions, providing an exact statistical-mechanical route to
  activity coefficients from g_ij(r):

    G_ij = ρ ∫₀^∞ [g_ij(r) − 1] 4π r² dr   (Kirkwood–Buff integrals)

  with ln γ_i expressible through the matrix of G_ij. Used in modern
  simulations to validate force fields.

## 5. Atomic/molecular picture of solvation shells

- Primary (inner) solvation shell: water molecules directly coordinating the
  ion. First-shell coordination numbers (approx., established ranges):
  Li⁺ 4–5 (tetrahedral), Na⁺ 6 (octahedral), K⁺ 7–8, Cs⁺ 8+, Mg²⁺ 6,
  Ca²⁺ 8 (unverified exact values depend on technique — neutron/X-ray
  diffraction and AIMD).
- Second shell: partially ordered water out to ~0.5–1 nm; residence times of
  first-shell waters range from picoseconds (K⁺) to nanoseconds or longer
  (Mg²⁺, strongly hydrated "structure-making" ions). Mg²⁺ water-exchange
  lifetime ≈ 10⁵–10⁶ s at 25 °C (unverified; literature values ~10⁵ s range);
  Na⁺ ≈ 10⁻⁹–10⁻¹⁰ s scale (unverified).
- "Structure-making" (kosmotropic, e.g., Li⁺, Mg²⁺, SO₄²⁻) vs
  "structure-breaking" (chaotropic, e.g., I⁻, ClO₄⁻) ions — Hofmeister series
  ordering: SO₄²⁻ > HPO₄²⁻ > F⁻ > Cl⁻ > NO₃⁻ > Br⁻ > I⁻ ≈ ClO₄⁻ for protein
  precipitation effectiveness (established ordering; molecular origin still
  debated).

## 6. Classification of solution models

- Ideal: Raoult/Dalton/Henry laws; activities = concentrations.
- Margules/Redlich–Kister: empirical G^E expansions in mole fraction.
- Local-composition: Wilson, NRTL, UNIQUAC — binary/ternary parameters
  fitted to VLE/LLE data; standard in process simulators.
- Electrolyte: Debye–Hückel family (extended, Pitzer, SIT, Bromley);
  mean-spherical approximation (MSA) for primitive-model electrolytes.
- Molecular simulation: force-field MD with explicit solvent; free-energy
  methods (TI, FEP, umbrella sampling) for ΔG_solv; implicit-solvent models
  (GBSA, PBSA, COSMO-RS).

## 7. Laws and principles

- Gibbs phase rule applied to solutions; Le Chatelier for solubility shifts.
- Henry's law for sparingly soluble gases: p_i = H_i x_i (H_i = Henry's
  constant, depends strongly on T and solvent).
- Kirchhoff/van 't Hoff temperature dependence:
  d ln K / dT = ΔH°/(RT²); analogously d ln γ_i / dT = −H̄_i^E/(RT²),
  where H̄_i^E is the partial excess enthalpy — measured calorimetrically
  (solution calorimetry, isothermal titration calorimetry, ITC).

## 8. Thermodynamics of mixing and phase separation

- ΔG_mix = ΔH_mix − TΔS_mix; for ideal ΔH_mix = 0. Regular-solution model
  (one-parameter):

    G^E = Ω x₁x₂,   ln γ₁ = (Ω/RT) x₂²

  with Ω = z w N_A (z coordination number, w interchange energy). Phase
  separation when Ω/RT > 2 (critical point at x = 0.5, T_c = Ω/(2R)
  for symmetric regular solution).
- Liquid–liquid equilibria: distribution coefficient K_D = a_i(phase A)/
  a_i(phase B); Nernst distribution law holds when species is the same in
  both phases.
- Solubility product for sparingly soluble salts:

    K_sp = a_+^ν+ a_-^ν- = (γ_+ m_+)^ν+ (γ_- m_-)^ν- / (m°)^ν

  e.g., for AgCl(s) ⇌ Ag⁺ + Cl⁻: K_sp ≈ 1.8 × 10⁻¹⁰ at 25 °C
  (established literature value; verify against current CODATA/IUPAC tables).

## 9. Advanced and quantitative models

- Pitzer equations: excess Gibbs energy written as virial expansion in
  molalities with second- and third-virial coefficients β⁽⁰⁾, β⁽¹⁾, C^φ;
  parameters tabulated for hundreds of electrolytes (Pitzer & Mayorga 1973
  and later compilations). State of the art for concentrated aqueous
  electrolytes up to ~6 mol kg⁻¹.
- Mean spherical approximation: exact solution of primitive model
  (hard-sphere ions + dielectric continuum) — gives analytic γ±, used in
  electrolyte-SAFT and polymer-SAFT.
- Scaled particle theory (Reiss–Frisch–Lebowitz): cavity formation free
  energy in hard-sphere fluid — analytic ΔG_cav as function of cavity radius;
  basis of modern implicit-solvent free energies.
- COSMO-RS: conductor-like screening model computes σ-profiles and
  solvation free energies from DFT electron densities — widely used for
  solvent screening in industry.
- Kirkwood–Buff integrals from MD/AIMD give exact activity coefficients for
  mixtures; increasingly used to test classical force fields.

### 9.1 Worked example — ionic strength and activity coefficients

A mixed electrolyte contains NaCl at 0.100 mol kg⁻¹ and CaCl₂ at
0.050 mol kg⁻¹ (dilute aqueous; assume complete dissociation, molality ≈
molarity). The ionic strength is

    I = ½[(0.100)(1²) + (0.100)(1²) + (0.050)(2²) + (0.100)(1²)]
      = ½(0.500) = 0.250 mol kg⁻¹

where the last Cl⁻ term is 0.100 mol kg⁻¹ from CaCl₂ (2 × 0.050).

At 25 °C in water, A = 0.509 and B = 0.328 Å⁻¹ mol⁻¹ᐟ² kg¹ᐟ²,
so √I = 0.500. Applying the Debye–Hückel **limiting law**
log₁₀ γ_i = −A z_i² √I gives log γ_i = −0.2545 z_i², i.e.
γ(Na⁺) = γ(Cl⁻) = γ(Ca²⁺ at z=2) would be 10^(−0.2545·4) = 0.095 —
clearly absurd. This failure is expected: the limiting law is valid only
for I ≲ 10⁻³ mol kg⁻¹, and I = 0.25 is far outside its domain.

Using the extended Debye–Hückel form with an effective ion-size
parameter a_i = 4 Å (typical alkali halide value; actual a_i is fitted,
not fundamental):

    log γ_±(1:1) = −0.509(0.500)/(1 + 0.328·4·0.500) = −0.2545/1.656
                  = −0.1536  →  γ_± = 0.702

The Davies equation (a_i fixed at ~3.3–4.5 Å empirical value,
log γ = −Az²[√I/(1+√I) − 0.3I]) gives
log γ = −0.509(0.333 − 0.075) = −0.131 → γ = 0.739. The spread
between extended-DH (0.70) and Davies (0.74) reflects genuine model
dependence at I = 0.25; Pitzer parameters would be needed for a
defensible number (see §9).

Sanity check at genuinely dilute I: for 0.001 mol kg⁻¹ NaCl,
√I = 0.0316 and log γ_± = −0.0161 → γ_± = 0.964, so
a_± = γ_± m_±/m° = 9.64×10⁻⁴ — within 4% of ideality, as required.

### 9.2 Worked example — osmotic pressure and the van 't Hoff factor

For 0.050 mol L⁻¹ NaCl at 25 °C, full dissociation would give i = 2.
Real NaCl solutions have an osmotic coefficient φ ≈ 0.93–0.95 at this
concentration (order-of-magnitude literature value; verify in
Robinson & Stokes), so i_eff = νφ ≈ 1.87. The osmotic pressure is

    Π = i_eff · c · RT,   c = 50 mol m⁻³
    Π = 1.87 × 50 × 8.314 × 298.15 ≈ 232 kPa ≈ 2.29 atm

versus 248 kPa for the ideal i = 2 estimate — a ~7% reduction that is
the macroscopic signature of γ_± < 1 (ion–ion correlations lower the
effective particle activity). This is why cryoscopy/osmometry for
molar-mass determination of electrolytes must apply an i correction or
use the osmotic coefficient directly.

### 9.3 Worked example — Born solvation vs measured hydration free energy

The Born equation gives the purely electrostatic contribution to ion
solvation:

    ΔG_Born = −(N_A z² e² / 8π ε₀ a_i)(1 − 1/ε_r)

For Na⁺ (z = 1) with an effective Born radius a_i = 0.20 nm
(literature values for alkali ions range ~0.16–0.23 nm — unverified
exact value here):

    N_A e²/(8π ε₀ a_i) = (6.022×10²³)(1.1535×10⁻²⁸ J·m)/(2.0×10⁻¹⁰ m)
                       ≈ 3.47×10⁵ J mol⁻¹
    ΔG_Born = −3.47×10⁵ × (1 − 1/78.4) ≈ −3.43×10⁵ J mol⁻¹
            = −343 kJ mol⁻¹

The conventional hydration free energy of Na⁺ is ≈ −405 kJ mol⁻¹
(see §3.6 table). The Born model recovers ~85% of the total; the
remaining ~60 kJ mol⁻¹ comes from terms Born theory omits — cavity
formation against water structure, dielectric saturation in the first
solvation shell (ε_r near the ion is far below 78), dispersion, and
charge-transfer/polarization details. Born theory also scales as z²/a_i,
so it works semiquantitatively for comparing ions of similar size but
cannot be used for absolute single-ion values — hence the cluster-ion
thermochemistry program (§13) that measures absolute hydration free
energies of ions attached to neutral clusters.

### 9.4 Worked example — K_sp with activity coefficients

For AgCl(s) ⇌ Ag⁺ + Cl⁻, K_sp = 1.8×10⁻¹⁰ (25 °C). In pure water the
ionic strength is so low that γ_± ≈ 1 and s = √K_sp ≈ 1.34×10⁻⁵ mol kg⁻¹.

Now dissolve AgCl in 0.10 mol kg⁻¹ NaNO₃ (no common ion, but I ≈ 0.10).
From the Davies equation: √I = 0.316, √I/(1+√I) = 0.240,
log γ_± = −0.509(0.240 − 0.030) = −0.107 → γ_± = 0.782.
Then

    K_sp = (γ_± s)²  →  s = √K_sp/γ_± = 1.34×10⁻⁵/0.782 = 1.71×10⁻⁵ mol kg⁻¹

The solubility is ~28% higher than in pure water even though the
concentration product of *activities* is unchanged — the increased
dissolved concentration is exactly offset by γ_± < 1. This is the
standard demonstration that solubility is not a concentration product.

### 9.5 Worked example — Setschenow salting-out estimate

For a sparingly soluble neutral solute with Setschenow constant
K_s = 0.10 L mol⁻¹ (illustrative value — real constants are solute/
salt specific), adding 1.0 mol L⁻¹ NaCl gives

    log₁₀(S₀/S) = K_s c_salt = 0.10 → S/S₀ = 10^(−0.10) = 0.79

i.e., a 21% solubility decrease. At 4 mol L⁻¹ (concentrated brine),
the same linear law predicts S/S₀ = 0.40 — in practice the linear
Setschenow law breaks down well before that, and Pitzer-based
calculations are required (§9).

### 9.6 Worked example — freezing-point depression as an activity measurement

A 0.100 mol kg⁻¹ NaCl solution freezes 0.372 °C below pure water
(measured). With K_f = 1.86 K kg mol⁻¹:

    i_eff = ΔT_f/(K_f·m) = 0.372/(1.86 × 0.100) = 2.00

Full dissociation (i = 2) is confirmed within experimental error —
ion pairing is negligible for NaCl at this dilution. For comparison,
0.100 mol kg⁻¹ MgSO₄ typically gives i_eff ≈ 1.7–1.8 (stronger ion
pairing of the 2:2 electrolyte; unverified exact value, order of
magnitude). This is the operational meaning of "activity": cryoscopy
measures Σm_i·(effective particle count), i.e., the osmotic coefficient
φ = i_eff/ν.

### 9.7 Worked example — water activity and food preservation

The isopiestic relation for the solvent (water) is

    ln a_w = −φ·ν·m·M_w/1000,   M_w = 18.015 g mol⁻¹

For 1.0 mol kg⁻¹ NaCl with osmotic coefficient φ ≈ 0.93:

    ln a_w = −0.93 × 2 × 1.0 × 18.015/1000 = −0.0335
    a_w = 0.967

Microbial growth is essentially arrested below a_w ≈ 0.60 (general
food-science guideline; specific organisms vary — e.g., most bacteria
need a_w > 0.90, xerophilic fungi down to ~0.61). Saturated NaCl
brine (≈ 6 mol kg⁻¹, a_w ≈ 0.75) is therefore insufficient alone to
preserve food; combined hurdles (a_w plus pH, temperature, preservatives)
are used — connecting directly to D077.

### 9.8 Worked example — conventional vs absolute hydration free energies

Hydration free energies of individual ions cannot be measured because
no macroscopic quantity of a single ion can be transferred. The
conventional scale sets ΔG_hyd°(H⁺) = 0 (or −1100 kJ mol⁻¹ on the
"absolute" TATB-type scale — convention choice is arbitrary). What is
measurable is the sum for a neutral combination. For NaCl:

    ΔG_hyd°(NaCl) = ΔG_hyd°(Na⁺) + ΔG_hyd°(Cl⁻)
                  ≈ (−405) + (−350) = −755 kJ mol⁻¹

This sum is convention-free and can be checked against the
Born–Haber-type cycle

    ΔG_dissolution ≈ ΔG_lattice(NaCl→g) + ΔG_hyd(NaCl)

With lattice energy ≈ +786 kJ mol⁻¹ (established magnitude for NaCl;
lattice *free* energy differs slightly from enthalpy — flag), the
cycle gives ΔG_dissolution ≈ +31 kJ mol⁻¹ *before* the entropy of
dissolution (dilution of ions into water, ΔS > 0, −TΔS ≈ −20 to −30
kJ mol⁻¹ at 1 molal standard state) is included — bringing the net to
a few kJ mol⁻¹ endergonic at 1 M standard state, consistent with the
observed ~6 M solubility once equilibrium activities (≫ 1 M) are
accounted for. The agreement is only schematic here because the cycle
mixes enthalpy and free-energy quantities; rigorous cycles (e.g.,
Tissandier's absolute hydration scale) resolve each term separately.
This example illustrates why single-ion values are reported with a
convention and why only neutral sums are quotable as facts.

### 9.9 Worked example — regular-solution phase separation

For a symmetric regular solution, G^E = Ωx₁x₂ and the critical point is
at x = 0.5 with T_c = Ω/(2R). Take two partially miscible solvents
with Ω = 10 kJ mol⁻¹ → T_c = 10000/(2×8.314) ≈ 601 K. At T = 350 K,
Ω/RT = 10000/(8.314×350) = 3.44 > 2 → the homogeneous mixture is
unstable near x = 0.5; a miscibility gap opens. Equating the chemical
potential μ₁ = μ₁° + RT ln x₁ + Ωx₂² across the two phases gives the
binodal condition

    ln(x/(1−x)) = −(Ω/RT)(1 − 2x)   for the x < 0.5 branch

(derived from RT ln(x_α/x_β) = Ω(x_β'² − x_α'²); substituting
x = 0.041, Ω/RT = 3.44 gives ln(0.0428) = −3.15 ≈ −3.44(0.918) = −3.16 ✓).
At Ω/RT = 3.44 the numerical roots are x ≈ 0.04 and x ≈ 0.96 — a wide
miscibility gap, as expected well above the critical value 2. This is
the simplest mean-field model of liquid–liquid
equilibrium; real systems need two-parameter (Margules) or
local-composition (UNIQUAC/NRTL) models (§6).

### 9.10 Worked example — Pitzer model structure (no computation)

For concentrated electrolytes the excess Gibbs energy per kilogram of
solvent is written as a virial expansion in ionic molalities:

    G^E/(w_w RT) = f(I) + Σ_c Σ_a m_c m_a [2β⁽⁰⁾_{ca} + 2β⁽¹⁾_{ca} g(α_{ca}√I)
                   + m_c m_a C^φ_{ca}] + ...

with f(I) the Debye–Hückel term −(4A_φ I/3)√I/(1+1.2√I) and
g(x) = 2[1 − (1+x)e^{−x}]/x² the Pitzer damping function
(α ≈ 2 kg^½ mol^−½). The β⁽⁰⁾, β⁽¹⁾, C^φ parameters are fitted per
electrolyte pair to osmotic/activity data and tabulated (Pitzer &
Mayorga 1973 onward). A worked evaluation requires the parameter
tables — not reproduced here — but the structure shows why Pitzer
theory is the standard for brines, hydrometallurgy, and battery
electrolytes up to ~6 mol kg⁻¹ (see D040/D073).

### 9.11 Worked example — mean ionic activity for a 2:2 electrolyte

For MgSO₄ (fully dissociated, m_+ = m_- = m, z = 2 each), the mean ionic
molality is

    m_± = (m² · m²)^{1/4} = m

and the mean ionic activity

    a_± = γ_± m/m°

At m = 0.01 mol kg⁻¹, I = ½(0.01·4 + 0.01·4) = 0.04 mol kg⁻¹,
√I = 0.20. Limiting law: log γ_± = −0.509·4·0.20 = −0.407 →
γ_± = 0.392 — again outside validity (I = 0.04 ≫ 10⁻³). Extended-DH
with a_i ≈ 4 Å: log γ_± = −0.407/(1 + 0.328·4·0.20) = −0.407/1.262
= −0.322 → γ_± = 0.476. Davies: log γ = −0.509·4(0.20/1.20 − 0.012)
= −2.036(0.155) = −0.315 → γ_± = 0.484 — the two corrections agree
well here. Then a_± = 0.484 × 0.01 = 4.84×10⁻³. For the solubility
product of a hypothetical 2:2 salt, K_sp = a_±⁴ — the ν = 4 exponent
makes divalent salts exquisitely sensitive to activity coefficients,
which is why gypsum (CaSO₄·2H₂O) solubility calculations need
γ_± at the ionic strength of the specific water, not infinite
dilution values.

### 9.12 Worked example — Henry's law and gas solubility with salting-out

Oxygen solubility in pure water at 25 °C is ≈ 1.3 mmol L⁻¹ atm⁻¹
(Henry constant H ≈ 1.3×10⁻³ mol L⁻¹ atm⁻¹; established order of
magnitude — verify per temperature tables). At air-equilibrium
p_O₂ = 0.21 atm:

    c(O₂) = H·p = 1.3×10⁻³ × 0.21 ≈ 0.27 mmol L⁻¹ ≈ 8.7 mg L⁻¹

In seawater the dissolved O₂ is lower by the Setschenow salting-out
effect: for dissolved gases K_s ≈ 0.1–0.15 L mol⁻¹ (typical for small
nonpolar gases; unverified for O₂ specifically). At an effective salt
concentration of ~0.7 mol L⁻¹ (seawater ionic strength ~0.7):

    log(S₀/S) = 0.12 × 0.7 ≈ 0.084 → S/S₀ ≈ 0.82

→ ~20% less dissolved O₂ — a real contribution to why marine
organisms have higher-affinity respiratory pigments than their
freshwater relatives (D044/D031 cross-refs). Note the Setschenow law
is empirical and strictly linear only at low salt; at seawater
concentrations it is approximate.

### 9.13 Worked example — activity coefficient from a partition experiment

The Nernst distribution law: for a neutral solute distributing
between two immiscible solvents A and B at equilibrium,

    K_D = a_A/a_B = (γ_A x_A)/(γ_B x_B) = const (T, p fixed)

If the thermodynamic K_D (defined on activities, known from an
independent measurement) is 3.2 but the measured concentration ratio
at dilute conditions is c_A/c_B = 4.0: K_D = a_A/a_B = γ_A c_A/(γ_B c_B), so
c_A/c_B = K_D·(γ_B/γ_A). Setting c_A/c_B = 4.0 and K_D = 3.2 gives
γ_B/γ_A = 4.0/3.2 = 1.25, i.e., the solute's activity coefficient in
phase B exceeds that in A by 25% — activity coefficients encode
exactly the nonidealities that a bare concentration ratio hides.
This is the practical route by which distribution experiments between
solvents (e.g., water/alkane, water/ether) extract activity coefficients
of nonelectrolytes — the basis of the classic Hansch π/logP
hydrophobicity scales in medicinal chemistry (D033 cross-ref).

### 9.14 Worked example — excess Gibbs energy of a binary mixture

For a binary mixture with a one-parameter Margules/regular-solution
excess term G^E = Ωx₁x₂, the activity coefficients are
ln γ₁ = (Ω/RT)x₂² and ln γ₂ = (Ω/RT)x₁². Take Ω/RT = 2.0 (moderately
nonideal) at x₁ = x₂ = 0.5:

    ln γ₁ = ln γ₂ = 2.0 × 0.25 = 0.50 → γ₁ = γ₂ = 1.65

The total Gibbs energy of mixing:

    ΔG_mix = RT[x₁ ln x₁ + x₂ ln x₂] + G^E
           = RT[0.5 ln 0.5 + 0.5 ln 0.5] + 2.0RT(0.25)
           = RT[−0.693] + 0.5RT = −0.19 RT per mole of mixture

— still miscible (ΔG_mix < 0), but barely. If Ω/RT were 2.77 the two
terms would cancel at x = 0.5; above Ω/RT = 2 the symmetric mixture is
unstable at the critical composition (§9.9). This is the quantitative
origin of the "like dissolves like" rule: Ω is large (unfavorable
interchange energy) when the two components have very different
cohesive energies — the solubility parameter concept of Hildebrand
connects Ω to (δ₁ − δ₂)², the squared difference of solubility
parameters (established framework; δ values tabulated for solvents).

### 9.15 Worked example — Henry's-law solubility, van't Hoff T-dependence, and salting-out

For a sparingly soluble gas, Henry's law in the mole-fraction
convention is x₂ = p₂/H₂ with H₂ in atm (large H = poor solubility).
For O₂ in water at 25 °C, H ≈ 4.4×10⁴ atm (order-of-magnitude
literature value — exact H depends on the convention and data source,
flag). At pO₂ = 0.21 atm:

    x_O2 = 0.21/4.4×10⁴ ≈ 4.8×10⁻⁶
    n per litre of water ≈ 55.5 mol × 4.8×10⁻⁶ ≈ 2.7×10⁻⁴ mol
    ≈ 8.5 mg L⁻¹ O₂

— the right ballpark for dissolved oxygen in air-equilibrated water
(~8–9 mg L⁻¹; established). The temperature dependence follows the
van't Hoff form. Since H ∝ 1/K where K is the dissolution equilibrium
constant, d ln H/d(1/T) = ΔH_sol/R with ΔH_sol the (negative)
enthalpy of solution. For O₂, ΔH_sol ≈ −12 kJ mol⁻¹ (approximate):

    ln(H_310/H_298) = (ΔH_sol/R)(1/310 − 1/298)
                    = (−12000/8.314)(0.003226 − 0.003356)
                    = (−1443)(−1.30×10⁻⁴) ≈ +0.19
    → H increases ~21 % on warming 25 → 37 °C

— H rising means solubility falls ~17 %, which is why warm water holds
less oxygen and why gas solubility in blood/tissues drops with fever
(D044/D031 cross-refs).

Salting-out is captured empirically by the Setchenow relation
log₁₀(S₀/S) = K_s·c_s, where S is gas solubility and c_s the salt
concentration. For O₂ in 1 M NaCl, K_s ≈ 0.11 L mol⁻¹ (literature
range 0.1–0.16, flag):

    log₁₀(S₀/S) = 0.11 × 1.0 = 0.11 → S/S₀ = 10^−0.11 ≈ 0.78

— seawater's ~3.5 % salinity depresses O₂ solubility by roughly a
quarter relative to fresh water, a quantitatively important correction
in aquatic chemistry and in blood-gas physiology (D044).

### 9.16 Worked example — chemical potential from a concentration-cell EMF

A copper concentration cell
Cu|Cu²⁺(a₁)||Cu²⁺(a₂)|Cu (a₁ > a₂) develops

    E_cell = (RT/2F) ln(a₁/a₂)

At 25 °C, RT/F = 0.02569 V, so for a₁ = 1 and a₂ = 0.01:

    E = (0.02569/2)·ln(100) = 0.01285 × 4.605 ≈ 0.059 V

— measurable with a millivolt-resolution voltmeter, which is exactly
how single-ion activities are accessed operationally (see §10). The
same number gives the chemical-potential difference of Cu²⁺ between the
half-cells:

    Δμ_Cu2+ = μ° + RT ln a₂ − (μ° + RT ln a₁)
            = RT ln(0.01) = 8.314 × 298 × (−4.605)
            ≈ −11.4 kJ mol⁻¹

— dilution by two orders of magnitude in activity stabilizes the ion
by ~11 kJ mol⁻¹. This is the microscopic content of Nernst's equation
and of why equilibrium constants expressed in concentrations must be
written in activities whenever γ deviates from unity (§3).

### 9.17 Worked example — osmotic pressure of a polymer solution (virial expansion)

For a polymer solution the osmotic pressure is expanded in the polymer
mass concentration c:

    Π = RT (c/M_n + A₂c² + A₃c³ + …)

with c in g mL⁻¹, A₂ in mol mL g⁻² (the second virial coefficient,
proportional to the excluded-volume interaction), and M_n the number-
average molar mass. Take atactic polystyrene in toluene (good solvent,
illustrative values): M_n = 1.0×10⁵ g mol⁻¹, c = 0.010 g mL⁻¹
(= 10 g L⁻¹), A₂ ≈ 4×10⁻⁴ mol mL g⁻² (typical literature magnitude for
PS/toluene, flag). The overlap concentration is
c* ≈ 1/(A₂M_n) ≈ 0.025 g mL⁻¹, so c/c* ≈ 0.4 — the solution is
semi-dilute and the third-virial term is no longer negligible
(order 10–20 % of the second, flag).

    Π_ideal = RT·c/M_n = 8.314 × 298 × (1.0×10⁻⁷ mol mL⁻¹)
            ≈ 0.25 kPa   (per mL→m³ conversion ×10⁶ included)
    Π₂/Π_ideal = A₂ M_n c = 4×10⁻⁴ × 1.0×10⁵ × 0.010 = 0.40

so Π ≈ 0.25 × (1 + 0.40 + ~0.15) ≈ 0.39 kPa. Two lessons: (i) the
ideal van 't Hoff value underestimates Π by ~50 % even at modest
concentration because excluded-volume interactions add entropy of
mixing; (ii) the sign of A₂ is the thermodynamic signature of solvent
quality — A₂ > 0 (good solvent) gives positive deviation, A₂ → 0 at
the θ temperature where the chain becomes ideal and Π returns to the
van 't Hoff value. Osmotic-pressure measurement of Π/c vs c is the
classical absolute route to M_n and A₂ for polymers (D037/D052
cross-refs).

### 9.18 Worked example — Flory–Huggins χ and UCST/LCST phase boundaries

For a polymer–solvent mixture, Flory–Huggins theory gives the critical
interaction parameter

    χ_c = ½(1 + 1/√N)²

For N = 1000 repeat units: χ_c = ½(1 + 0.0316)² ≈ 0.532 — only slightly
above the infinite-chain limit χ_c → 0.5. A common two-parameter form
is χ(T) = A + B/T; the sign of B decides the phase diagram topology.

UCST case (B > 0, e.g., PS/cyclohexane): χ decreases with T. Writing
χ(T) = 1.40 + 220/T (illustrative), χ = χ_c solves
1.40 + 220/T = 0.532 → T = 220/0.868… i.e. χ falls through χ_c on
heating, and below that temperature the mixture demixes — the
upper critical solution temperature.

LCST case (B < 0, entropically driven demixing on heating — the
mechanism behind PNIPAM/water and related thermoresponsive polymers,
flag as mechanism-level): χ = 1.60 − 330/T gives χ = χ_c at
T ≈ 1.60−0.532 → 330/T = 1.068 → T ≈ 309 K ≈ 36 °C, in the observed
range for PNIPAM's cloud point (~32 °C, order of magnitude — the real
χ(T) is more complex, flag). Below the LCST the polymer is hydrated
and miscible; above it, χ > χ_c and the chain collapses — the basis of
thermally triggered drug release and microgel actuators (D060 cross-ref).

The practical use of this example is diagnostic: if a mixture demixes
on cooling it is UCST-type (enthalpy-dominated χ), if on heating it is
LCST-type (entropy-of-mixing deficit, often hydrogen-bonded aqueous
systems). A single χ(T) fit cannot capture both, which is why real
polymer phase diagrams require χ(T, φ) surfaces, not a constant.

### 9.19 Worked example — cryoscopy: freezing-point depression as an activity measurement

For a dilute solution the cryoscopic equation (derived from the
Clausius–Clapeyron condition on the solvent) is

    ln a₁ = (ΔH_fus/R)(1/T_f* − 1/T_f)

with T_f* the pure-solvent freezing point and T_f the solution's. For
the dilute limit this reduces to ΔT_f ≈ K_f·m (K_f = 1.86 K kg mol⁻¹
for water). Take a 0.5 mol kg⁻¹ NaCl solution with an effective
van't Hoff factor i ≈ 1.8 (activity-corrected at this concentration,
flag):

    ΔT_f = 1.86 × 1.8 × 0.5 ≈ 1.67 K → T_f ≈ 271.48 K

Inverting the exact form gives the solvent activity directly:

    ln a_w = (6006/8.314)(1/273.15 − 1/271.48)
           = 722.4 × (−2.23×10⁻⁵) ≈ −0.0161 → a_w ≈ 0.984

Self-consistency check: the ideal Raoult prediction for 1.0 mol of
particles per kg is −ln a_w ≈ νmM_w/1000 = 0.0180, so the implied
osmostic coefficient φ = 0.0161/0.0180 ≈ 0.89 — the same nonideality
that made i_eff = 1.8 rather than 2. This illustrates the general
strategy: colligative measurements do not measure "concentration" but
particle activity, and every quantitative conversion passes through a
model (i, φ, or an activity-coefficient scheme) whose assumptions must
be stated.

### 9.20 Worked example — regular-solution Ω from a UCST, then activity coefficients

The symmetric regular-solution model G^E = Ωx₁x₂ (§9.14) predicts a
critical point at Ω/RT_c = 2 for a symmetric binary. For a real
partially miscible pair, the measured UCST gives Ω directly:
Ω = 2RT_c. For cyclohexane–aniline (a classic partially miscible
system with UCST near room temperature, T_c ≈ 303 K, flag exact
value):

    Ω = 2 × 8.314 × 303 ≈ 5.0 kJ mol⁻¹

At 25 °C (298 K), x₁ = 0.5:

    ln γ₁ = ln γ₂ = (Ω/RT)x² = (5030/(8.314×298)) × 0.25
           = 2.03 × 0.25 ≈ 0.51 → γ ≈ 1.66

— the same order of nonideality as the Ω/RT = 2 example in §9.14.
Above T_c the mixture is homogeneous but still nonideal: γ ≠ 1
means activity coefficients must be used in any equilibrium or
partition calculation (D005 cross-ref), and the divergence of γ as
T → T_c from above is what makes near-critical mixtures extraordinarily
sensitive to composition — exploited in near-critical extraction and
the basis of the "miscibility gap" phase diagrams of partially
miscible solvents.

### 9.21 Worked example — water activity of a concentrated sugar solution

Water activity governs microbial stability in foods: most bacteria
require a_w > ~0.90, yeasts ~0.88, molds ~0.80 (general textbook
thresholds, flag organism-dependent). For an ideal-dilute estimate,
−ln a_w ≈ νmM_w/1000 where m is molality of solute particles. Take a
jam-like syrup that is 70 wt % sucrose: per kg of water there are
700/342 ≈ 2.05 mol sucrose per 0.30 kg water → m ≈ 6.8 mol kg⁻¹.
Then

    −ln a_w ≈ 6.8 × 0.018 ≈ 0.123 → a_w ≈ 0.885

(the osmotic coefficient φ < 1 at this concentration reduces the
estimate slightly — real jams at ~65–70 % soluble solids sit near
a_w ≈ 0.80–0.85, flag). The point: reaching a_w ≈ 0.85 — the
preservation threshold — requires roughly 6–7 mol of solute per kg
of water, which is why sugar, salt, and glycerol preservation all
operate through the same colligative lever. Raising temperature
lowers a_w slightly (solute activity coefficients shift) but the
dominant control is solute molality; this is why "water activity"
meters — which measure equilibrium RH — are the standard instrument
in food/pharma QC rather than moisture-content measurements (D036/
D034 cross-refs).

### 9.22 Worked example — Raoult's law and relative volatility in a binary distillation

For an ideal binary, Raoult's law gives partial pressures
p_i = x_i·p_i* and total P = Σx_i p_i*. For benzene–toluene at
80 °C (p*_benzene ≈ 95 kPa, p*_toluene ≈ 29 kPa — approximate
literature values at this T, flag): at liquid composition
x_benzene = 0.40:

    P = 0.40(95) + 0.60(29) = 38 + 17.4 = 55.4 kPa
    y_benzene = 38/55.4 ≈ 0.69

The vapor is enriched from 40 % to ~69 % benzene — the entire basis
of fractional distillation. The relative volatility
α = (y_b/x_b)/(y_t/x_t) = p*_b/p*_t = 95/29 ≈ 3.3 for an ideal pair,
which enters the Fenske equation for minimum stage count
N_min = ln[(x_D/(1−x_D))·((1−x_B)/x_B)]/ln α. Real mixtures deviate:
positive deviations (γ > 1) raise P above Raoult's prediction and
can produce a minimum-boiling azeotrope (ethanol–water at ~95.6 wt %
ethanol, 78.2 °C — established), while negative deviations (γ < 1,
hydrogen-bonded pairs like acetone–chloroform) can produce a
maximum-boiling azeotrope. Recognizing whether a mixture is ideal,
azeotropic, or partially miscible is the first classification step
in any distillation design (D024/D036 cross-refs).

### 9.23 Worked example — partition coefficient and transfer free energy

When a solute distributes between two immiscible solvents at
equilibrium, the Nernst distribution coefficient is
K = c₂/c₁ = a₂/a₁ (activities, strictly). For a solute with
logP(octanol/water) = 2.0 — i.e., K ≈ 100 favoring octanol —
equilibrating equal volumes V of water and octanol with initial
total concentration giving c_water = 0.001 M at equilibrium:

    c_oct = 100 × 0.001 = 0.10 M
    fraction in octanol = (0.10 × V)/(0.10V + 0.001V) ≈ 99 %

The standard Gibbs free energy of transfer is

    ΔG°_tr = −RT ln K = −8.314 × 298 × ln(100)
           ≈ −11.4 kJ mol⁻¹

— favorable by ~11 kJ mol⁻¹, enough to drive essentially complete
extraction in a single stage. This is the thermodynamic engine of
liquid–liquid extraction, of the Hansch π/logP hydrophobicity scale
in medicinal chemistry (§9.13), and of why lipophilic drugs
cross membranes passively while hydrophilic ones need transporters
(D032/D033 cross-refs). Two caveats that make real systems deviate:
K is concentration-dependent when γ ≠ 1 (the activity form above is
the correct one), and K varies strongly with temperature through
ΔH_tr — extractants are chosen precisely because ΔG_tr is large
and negative for the target solute but small for interferents
(D049 green-chemistry solvent selection cross-ref).

### 9.24 Worked example — excess volume and partial molar volume in ethanol–water

Real solutions do not mix volumetrically ideally: the volume of a
mixture is V = Σn_iV̄_i with partial molar volumes V̄_i ≠ pure molar
volumes. Ethanol–water is the classic case — hydrogen bonding
contracts the mixture by up to ~3–4 % near 50 vol %. Take 50 cm³
water (2.775 mol, ρ = 1.000) + 50 cm³ ethanol (0.789 mol,
ρ = 0.789 g cm⁻³): ideal volume = 100 cm³; the actual 50/50 vol%
mix has ρ ≈ 0.913 g cm⁻³ → V ≈ 89.45/0.913 ≈ 98.0 cm³, an excess
volume ΔV_mix ≈ −2 cm³. The partial molar volume of ethanol in the
mixture is therefore smaller than its pure value — it "disappears"
into water's hydrogen-bond network. Consequences: (i) solution
densities must be measured, not computed from pure densities
(why alcohol–water tables are empirical); (ii) partial molar
volumes are concentration-dependent, entering apparent molar
volume analyses V_φ = (V − n_wV̄_w)/n_s used in electrolyte
thermodynamics; (iii) volume contraction correlates with strong
intermolecular association — the same signature as negative
excess Gibbs energy and negative deviations from Raoult's law
(γ < 1, §9.22). This is why "like dissolves like" has a
thermodynamic, not just intuitive, basis: favorable unlike-molecule
interactions simultaneously lower ΔH_mix, raise density, and
contract volume.

### 9.25 Worked example — osmotic pressure of a concentrated electrolyte

The van 't Hoff law generalizes to electrolytes through the osmotic
coefficient φ and the full speciation: Π = φ·Σc_i·RT where the sum
runs over all solute species. For 0.5 mol kg⁻¹ NaCl (fully
dissociated, ν = 2) with φ ≈ 0.93 (activity-corrected, flag):

    c_osmotic = φ·ν·m ≈ 0.93 × 2 × 0.5 = 0.93 mol kg⁻¹
    Π ≈ 930 mol m⁻³ × 8.314 × 298 ≈ 2.3×10⁶ Pa ≈ 23 bar

— over twenty atmospheres of osmotic pressure from a half-molar salt
solution, which is why even modest salinity differences across a
semipermeable membrane generate enormous driving forces (reverse
osmosis operates against ~10–80 bar for seawater, D041/D044
cross-refs). Note the nonideality: the ideal estimate
(ν·m = 1.0 mol kg⁻¹ → Π ≈ 25 bar) overestimates by ~8 % because
φ < 1 — ion pairing and the ionic atmosphere reduce the effective
particle count, the same nonideality that made i_eff = 1.8 rather
than 2 in §9.19. At higher concentrations speciation itself changes
(HSO₄⁻ formation in sulfate solutions, Mg²⁺ ion pairing) and the
simple ν-counting fails entirely — the regime where Pitzer-type
models (§3) become necessary.

### 9.26 Worked example — molar mass from an osmotic-pressure measurement (Π/c method)

§9.17 wrote the virial expansion; here it is inverted the way it is
actually used. Osmotic pressure of an atactic polystyrene sample in
toluene at 298 K is measured at several mass concentrations c (g L⁻¹),
and Π/c is plotted against c. Dividing the virial series by c gives

    Π/c = RT (1000/M_n + A₂·10⁶·c + …)

(a straight line at low c when c is in g L⁻¹, Π in Pa, A₂ in
mol m³ g⁻²). Suppose the measured points are

    c = 2 g L⁻¹ → Π/c = 26.77 Pa·L g⁻¹
    c = 4 g L⁻¹ → Π/c = 28.76 Pa·L g⁻¹
    c = 6 g L⁻¹ → Π/c = 30.74 Pa·L g⁻¹

A least-squares line gives intercept ≈ 24.79 Pa·L g⁻¹ and slope
≈ 0.99 Pa·L² g⁻² (illustrative data constructed from
M_n = 1.0×10⁵ g mol⁻¹, A₂ = 4.0×10⁻⁴ mol mL g⁻² = 4.0×10⁻¹⁰
mol m³ g⁻² — literature-magnitude values for PS/toluene, flag).
Back-substitution:

    M_n = RT·10³/intercept = 8.314×298×10³/24.79
        ≈ 1.0×10⁵ g mol⁻¹
    A₂ = slope/(RT·10⁶) = 0.99/(2.479×10⁹)
       ≈ 4.0×10⁻¹⁰ mol m³ g⁻²

Three practical points. First, the intercept is only reachable at
c → 0: at c = 6 g L⁻¹ the second-virial term already contributes
~24 % of Π/c, so fitting Π/c against a *single* high concentration
would overestimate M_n badly — the dilution series is the method,
not a luxury. Second, the sign of the slope diagnoses solvent
quality directly: A₂ > 0 in a good solvent (toluene for PS), A₂ → 0
at the θ temperature, and A₂ < 0 in a poor solvent where the third
virial coefficient turns positive and the series may fail to
converge at all. Third, membrane osmometry at 298 K reaches
Π/c ~ 10⁻³ Pa·L g⁻¹ at best, limiting M_n determination to ≲10⁶ g mol⁻¹ in practice; light scattering is
the complementary absolute method for higher molar masses
(D010/D052 cross-refs).

### 9.27 Worked example — ideal solubility of a crystalline solid from its fusion free energy

For a sparingly soluble crystalline solid in an ideal (or idealized)
solvent, solid–liquid equilibrium gives x_s = a_s = p*/p*_pure, and
writing the fusion free energy at temperature T as

    ΔG_fus(T) = ΔH_fus (1 − T/T_m)

(with ΔC_p ≈ 0 and ΔS_fus = ΔH_fus/T_m) yields the ideal mole-fraction
solubility

    ln x₂ = −ΔH_fus/R · (1/T − 1/T_m)

Take naphthalene, T_m = 353.3 K, ΔH_fus ≈ 19.1 kJ mol⁻¹ (literature
magnitude, flag). At T = 298.15 K:

    1/T − 1/T_m = (353.3 − 298.15)/(298.15 × 353.3) = 5.235×10⁻⁴ K⁻¹
    ln x₂ = −(19100/8.314) × 5.235×10⁻⁴ = −1.20
    x₂(ideal) ≈ 0.30

At 333.15 K (60 °C): 1/T − 1/T_m = 1.712×10⁻⁴ → ln x₂ = −0.393 →
x₂ ≈ 0.68. The ideal model thus predicts solubility roughly doubling
per ~17 °C near room temperature — a van't Hoff-type steepness set
entirely by ΔH_fus/T_m. Real solvents deviate through γ₂: the true
solubility satisfies ln(x₂γ₂) = ln x_ideal, so a measured aqueous
solubility of naphthalene of order 2×10⁻⁴ mol L⁻¹ (≈ 31 mg L⁻¹,
flag) corresponds to x₂ ≈ 4×10⁻⁶ and

    ln γ₂ = ln x_ideal − ln x_real ≈ −1.20 − (−12.35) ≈ 11.1
    γ₂ ≈ 7×10⁴

— an enormous activity coefficient that is the thermodynamic price of
forcing a hydrophobic solute into water (the hydrophobic effect,
D031/D056 cross-refs). The framework is general: it converts a
measured solubility into γ₂, and a measured γ₂ (e.g., from vapor
pressure or partition, §9.13) into a solubility prediction.

### 9.28 Worked example — osmotic coefficient from a water-activity measurement

The osmotic coefficient φ is defined by

    ln a_w = −φ · (M_w/1000) · Σm_i

with M_w = 18.015 g mol⁻¹ and Σm_i the sum of solute molalities
(e.g., νm for a fully dissociated electrolyte). Vapor-pressure
osmometry or isopiestic measurement on 1.0 mol kg⁻¹ NaCl at 25 °C
gives a_w ≈ 0.967 (literature-magnitude value, flag). Then

    φ = −ln(0.967) × 1000/(18.015 × 2.0)
      = 0.0336 × 27.76 ≈ 0.93

i.e., the real solution behaves as if ~7 % fewer particles existed
than ideal counting predicts — the same nonideality that enters the
freezing-point relation (−ln a_w = K_f m φ). The osmotic coefficient
is the bridge between colligative observables and the mean ionic
activity coefficient: for a single electrolyte,
ln γ± = φ − 1 + ln(1 + b m/m°) − (2/ν)ln(1 + ν m ν̄/(ν m°)) in the
standard Pitzer-free approximation (flag for exact convention). The
measurement lesson: φ is a *ratio* of two small numbers — both
−ln a_w and Σm_i — so a_w must be known to ~10⁻³ absolute to get
φ to ~5 %; cryoscopy and vapor-pressure osmometry are the two
classical routes (§10), and modern dew-point hygrometers measure
a_w directly to ±0.0002.

### 9.29 Worked example — Donnan equilibrium across a charged membrane

A membrane bearing fixed negative charge at concentration c_f
(mol per litre of pore water) separates two NaCl solutions. At
electrochemical equilibrium each mobile ion obeys
μ_in = μ_out, i.e., its electrochemical potential including the
Donnan potential ψ_D is equal on both sides. For a symmetric
1:1 electrolyte this reduces to the two conditions

    [Na⁺]_in · [Cl⁻]_in = [Na⁺]_out · [Cl⁻]_out
    [Na⁺]_in − [Cl⁻]_in = c_f          (electroneutrality inside)

Take c_f = 0.10 M and outside solution 0.10 M NaCl (ideal-dilute
approximation). Writing x = [Cl⁻]_in:

    (x + 0.10)·x = 0.10 × 0.10 = 0.010
    x² + 0.10x − 0.010 = 0 → x = (−0.10 + √0.05)/2 ≈ 0.0618 M

so inside the pores [Cl⁻] = 0.062 M (38 % exclusion of the co-ion)
and [Na⁺] = 0.162 M (62 % enrichment of the counterion). The Donnan
potential follows from the Na⁺ balance:

    E_D = (RT/F) ln([Na⁺]_out/[Na⁺]_in)
        = 0.0257 × ln(0.10/0.162) ≈ −12 mV

(negative inside relative to outside, consistent with the fixed
negative charge). The salt partition coefficient for NaCl is
x·[Na⁺]_in/(0.10²) = 1 by construction — Donnan exclusion acts on the
*ions*, not the neutral salt pair; the membrane still "sees" the
full external salinity for osmotic purposes only through the excess
counterions, which is why charged membranes also generate an osmotic
pressure difference Π_Donnan = RT(Σm_in − Σm_out) ≈ RT(0.224 − 0.20)
≈ 0.06 bar here — small at 0.1 M but growing roughly ∝ c_f at low
external salt. This idealized calculation underlies reverse-osmosis
and electrodialysis design (D080 cross-ref); real membranes add
steric (sieving) exclusion on top of Donnan exclusion, which is the
actual basis of nanofiltration selectivity (flag: ion activities and
membrane swelling corrections neglected).

### 9.30 Worked example — hydrate/anhydrous salt equilibrium (deliquescence framework)

A hydrated salt M·nH₂O(s) in contact with water vapor obeys

    M·nH₂O(s) ⇌ M(s) + n H₂O(g),     K = a_M · a_H2O^n / a_hydrate = (p_H2O/p°)^n

since the pure solids have unit activity. The equilibrium water
vapor pressure over the hydrate/anhydrous pair is therefore a
constant — the "dissociation pressure" p_d — at fixed T; above p_d
the hydrate is the stable phase, below it the anhydrous salt is.
For an illustrative pair with n = 10 and p_d ≈ 1.2 kPa at 25 °C
(flag: real values vary per salt and hydrate step — Na₂SO₄, CaCl₂,
and MgSO₄ each have multi-step hydrate ladders), the critical
relative humidity is

    RH_crit = p_d/p_sat(25 °C) ≈ 1.2/3.17 ≈ 0.38  (38 % RH)

So in laboratory air (~50 % RH) the decahydrate is thermodynamically
stable and will not effloresce, while a drying oven at 30 % RH will
drive it to the anhydrous form — and re-exposure to humid air
re-forms the hydrate, often as a solution droplet first (deliquescence
occurs only above the salt's deliquescence RH, a different and higher
threshold; flag the distinction). Two kinetic caveats complete the
picture: (i) the transition requires nucleation of the new solid
phase, so supersaturated salt solutions persist below their
crystallization RH for long times (efflorescence hysteresis — the
same nucleation barrier physics as §11.24 of D058, D030 cross-ref);
(ii) the equilibrium is per hydrate *step* — a decahydrate may pass
through monohydrate or heptahydrate intermediates, each with its own
p_d, so a real T–RH phase diagram is a staircase, not a single line.

### 9.31 Worked example — free energy of micellization from the cmc

Micelle formation is a mass-action equilibrium: n monomers ⇌ aggregate.
In the pseudo-phase approximation the standard free energy per
monomer transferred into a micelle is

    ΔG°_mic = RT ln X_cmc          (nonionic surfactant)

with X_cmc the cmc expressed as a mole fraction. For SDS at 25 °C,
cmc ≈ 8.2 mmol L⁻¹ → X_cmc ≈ 8.2×10⁻³/55.5 ≈ 1.5×10⁻⁴:

    ΔG°_mic = 8.314×298×ln(1.5×10⁻⁴) ≈ −21.8 kJ mol⁻¹

For a 1:1 ionic surfactant the mass-action expression acquires the
counterion-binding factor: with degree of counterion binding β
(fraction of micellar charge neutralized by bound counterions,
β ≈ 0.7–0.8 for SDS, flag),

    ΔG°_mic ≈ (2 − β)·RT ln X_cmc ≈ 1.2 × (−21.8) ≈ −26 kJ mol⁻¹

— the accepted literature range for SDS is roughly −21 to −39
kJ mol⁻¹ depending on convention and β (flag). The thermodynamic
reading: micellization is driven by the hydrophobic effect
(transfer of the hydrocarbon tail out of water) while opposed by
head-group repulsion and the loss of translational entropy; the
cmc is where these balance. Adding salt screens head-group repulsion
(β effectively rises and electrostatic contributions shrink),
lowering cmc — the Setschenow-like salting-out of §9.5 seen from
the aggregation side. This connects solution thermodynamics to
surfactant science (D057/D058 cross-refs) and shows why cmc
measurements (surface tension break, conductivity break, fluorescence
probe) all report the same underlying equilibrium constant.

### 9.32 Worked example — cryohydrate eutectic from cryoscopic data

The NaCl–H₂O phase diagram ends the liquidus at the cryohydrate
eutectic (ice + halite + solution) near −21.1 °C and ~26 wt % NaCl.
The freezing-point-depression machinery of §9.6 lets us *predict*
this from dilute-solution data alone. Saturated NaCl at 25 °C is
~26.4 wt % → molality m = (26.4/58.44)/(0.736 kg) ≈ 6.14 mol kg⁻¹.
The cryoscopic constant of water is K_f = 1.86 K kg mol⁻¹, and the
effective van't Hoff factor at this concentration is i_eff ≈ 1.85
(from φ ≈ 0.93 of §9.28 applied as i_eff = φν = 1.86 — flag the
approximation, since at 6 m speciation is no longer simple):

    ΔT = K_f · i_eff · m = 1.86 × 1.86 × 6.14 ≈ 21.2 K

predicting a eutectic temperature of ≈ −21 °C — within ~0.5 °C of
the measured −21.1 °C, remarkable agreement for an extrapolation
from the dilute limit over three orders of magnitude in concentration.
The message is twofold: (i) colligative thermodynamics is
quantitatively predictive even into the concentrated regime *when*
nonideality is carried through φ (or a Pitzer model); (ii) the same
calculation shows why NaCl cannot be frozen out of water below
−21 °C by simple cooling — the eutectic is the thermodynamic floor,
which is why freeze-concentration processes (freeze-drying,
ice desalination) hit a hard limit set by the salt's eutectic
composition rather than by kinetics (D041/D049 cross-refs).

## 10. Experimental and analytical methods

- Vapor-pressure osmometry, cryoscopy (freezing-point depression) —
  classic colligative measurements; isopiestic method for water activity
  a_w: ln a_w = −φ ν m M_w/(1000) with M_w = 18.015 g mol⁻¹
  (see worked example §9.7).
- Electrochemistry: glass electrodes + ISE measure single-ion activities
  vs reference (operationally defined, not absolute).
- Solution calorimetry: dissolution enthalpies; ITC for binding/solvation
  enthalpies.
- Spectroscopy probing solvation: UV–Vis solvatochromism (ET-30, Reichardt's
  dye), NMR chemical shifts (donor/acceptor numbers, Gutmann scale), Raman
  OH-stretch for water structure, X-ray/neutron diffraction + EPSR/AIMD for
  hydration shells.
- Simulation: FEP/TI for hydration free energies; commonly validated against
  the FreeSolv / Minnesota hydration free-energy databases (established
  community benchmarks).

## 11. Applications

- Desalination and water activity control in foods/pharma.
- Formulation science: solubility enhancement (salt forms, cocrystals,
  amorphous solid dispersions — see D037/D034 cross-refs).
- Electrolyte design for batteries (solvation structure of Li⁺ in carbonate
  electrolytes — see D040/D073).
- Protein folding/hydrophobic effect (D031/D032), Hofmeister effects in
  bioprocessing.
- Geochemistry: mineral solubility, speciation (D042).

## 12. Safety

- Concentrated acids/bases and cryogenic baths used in colligative work
  require standard corrosive/cold-hazard controls; hydrate salts can be
  violently exothermic when dissolved — add acid to water, never reverse.
- No operational detail for hazardous synthesis is provided here; consult
  institutional SOPs and SDS.

## 13. Frontier research

- Ab initio molecular dynamics of solvation shells and charge transfer at
  interfaces (D058 cross-ref).
- Data-driven force fields and ML potentials for electrolyte solutions.
- Absolute hydration free energies via cluster-ion thermochemistry
  (Keister, Armentrout, Poutsma, Bierbaum) — approaching convention-free
  single-ion values.
- Hofmeister mechanism: recent work supports surface-tension and ion-pairing
  contributions over pure water-structure ordering (still debated).

## 14. Cross-disciplinary links

- D004 thermodynamics foundations; D005 equilibrium; D052 statistical
  mechanics; D028 electrochemistry; D057/D058/D059 interfaces;
  D060 rheology of complex fluids; D031 biochemistry (protein solvation);
  D042 geochemistry.

## 15. Glossary

- Activity a_i: effective concentration; a_i = γ_i c_i/c°.
- Ionic strength I = ½ Σ m_i z_i² (mol kg⁻¹).
- Bjerrum length λ_B: distance where Coulomb energy = k_BT.
- Colligative property: depends on solute particle number, not identity.
- Debye–Hückel limiting law: ln γ_i ∝ −z_i² √I as I → 0.
- Excess Gibbs energy G^E: deviation from ideal mixing.
- Henry's law constant: p_i = H_i x_i for dilute solutes.
- Hydration free energy ΔG_hyd: transfer free energy gas → aqueous.
- Kirkwood–Buff integral: fluctuation integral of g_ij(r) − 1.
- Mean ionic activity a_±: geometric-mean activity of electrolyte ions.
- Osmotic pressure Π: pressure needed to stop solvent flow through membrane.
- Setschenow constant K_s: salting-out coefficient.
- Solvation free energy ΔG_solv: gas → solution transfer free energy.
- Standard state: 1 mol kg⁻¹ (molality) or 1 mol L⁻¹ (molarity) convention.

## 16. Major equations summary

| Quantity | Equation |
|----------|----------|
| Chemical potential | μ_i = μ_i° + RT ln a_i |
| Ideal mixing | ΔG_mix^id = RT Σ n_i ln x_i |
| Excess Gibbs | G^E = RT Σ n_i ln γ_i |
| Ionic strength | I = ½ Σ m_i z_i² |
| Debye–Hückel (limiting) | log₁₀ γ_i = −A z_i² √I |
| Debye–Hückel (extended) | log₁₀ γ_i = −A z_i² √I / (1 + B a_i √I) |
| Bjerrum length | λ_B = e²/(4πε₀ε_r k_B T) |
| Colligatives | ΔT_b = K_b m i; Π = i c R T |
| Raoult | p = x₁ p₁* |
| Henry | p₂ = H₂ x₂ |
| Setschenow | log₁₀(S₀/S) = K_s c_salt |
| K_sp | K_sp = Π a_i^νi |
| van 't Hoff | d ln K/dT = ΔH°/(RT²) |
| Gibbs–Duhem | Σ x_i d ln γ_i = 0 |
| Solvation | ΔG_solv = μ_i(soln) − μ_i(gas) |
| Regular solution | ln γ₁ = (Ω/RT) x₂² |

## 17. Bibliography (canonical sources)

- Debye, P. & Hückel, E. (1923), Phys. Z. 24, 185 — limiting law.
- Lewis, G. N. & Randall, M. (1923), Thermodynamics and the Free Energy of
  Chemical Substances — activity concept.
- Pitzer, K. S. & Mayorga, G. (1973), J. Phys. Chem. 77, 2300 — Pitzer model.
- Ben-Naim, A. (1978), Water and Aqueous Solutions — solvation convention.
- Marcus, Y. (2009), Chem. Rev. 109, 1346 — ion solvation volumes/energies
  (review).
- Robinson, R. A. & Stokes, R. H. (1959), Electrolyte Solutions — standard
  text.
- Zemaitis, R. et al., Handbook of Aqueous Electrolyte Thermodynamics.
- IUPAC Green Book (Compendium of Chemical Terminology), activity and
  standard-state definitions.
