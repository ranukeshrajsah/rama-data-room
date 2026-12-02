---
title: "D057 — Colloid Chemistry"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D057_colloid_chemistry.md
document_type: document
last_reviewed: 2026-11-24
---
# D057 — Colloid Chemistry
- Domain ID: D057
- Department: XII — Solutions, Interfaces and Colloidal Systems
- Version: 0.4
- Created: 2026-11-24
- Updated: 2026-11-24 (v0.4 expansion: Fuchs stability ratio W →
  shelf life, Rayleigh turbidity numerics, electroosmosis/streaming
  potential, barometric sedimentation scale height, Richardson–Zaki
  hindered settling)
- Authoring agent: L
- Status: draft
- Cross-references: D005, D056, D058, D059, D060, D029, D037, D080

## 1. Definition and scope

Colloid chemistry concerns dispersions in which one phase is dispersed in
another at a scale of roughly 1 nm–1 µm — small enough that Brownian motion
keeps particles suspended, large enough that the dispersed phase has bulk-like
interior properties. The science spans lyophilic/lyophobic sols, emulsions,
foams, aerosols, gels, and biological colloids, and unifies thermodynamics,
surface chemistry, and fluid mechanics.

## 2. Classification

By dispersed-phase state:
- Sols: solid in liquid (paint, ink, sols of metals/oxides, sols like the
  Faraday gold sol).
- Emulsions: liquid in liquid (o/w, w/o; e.g., milk, mayonnaise).
- Foams: gas in liquid or solid (whipped cream, metal foams).
- Aerosols: liquid or solid in gas (fog, smoke, sprays).
- Gels: network spanning medium (jelly, silica gel, hydrogels).

By interaction:
- Lyophobic colloids (e.g., metal sols, latex): thermodynamically unstable
  without surface charge/stabilizer; stabilized kinetically.
- Lyophilic colloids (e.g., starch, proteins, soaps micelles): stabilized by
  solvation; swelling rather than coagulation.
- Association colloids (micelles, vesicles): formed by amphiphiles above the
  critical micelle concentration (CMC); equilibrium between monomers and
  aggregates described by mass-action models (Israelachvili wedge geometry
  predicts packing parameter P = v/(a₀ l_c) selects sphere/micelle/vesicle/
  bilayer morphology).

## 3. Historical development

- Graham (1861) coined "colloid" (Greek kolla, glue) and classified colloids
  vs crystalloids by dialysis.
- Faraday (1857) prepared and studied gold sols — the classic lyophobic
  colloid; noted coagulation by electrolytes and the Faraday "gold number"
  of protective colloids.
- Zsigmondy developed the ultramicroscope (1903; Nobel 1925) to observe
  particles below optical resolution; ultracentrifugation followed.
- Hardy, Perrin, Freundlich, and Overbeek built the DLVO framework
  (see §5) during 1900–1940.
- Schulze–Hardy rule (coagulation power ∝ counterion charge^~6).
- Modern: light scattering (DLS, SLS), cryo-TEM, synchrotron SAXS for
  in-situ structure.

## 4. Thermodynamic stability

- A colloidal dispersion is never thermodynamically stable (interfacial area
  increases Gibbs energy). It is *kinetically* stable: the energy barrier to
  aggregation exceeds k_BT·(many).
- Stability criteria: DLVO potential (below) gives barrier height; secondary
  minimum vs primary minimum aggregation; critical coagulation concentration
  (CCC) depends on counterion valence.
- Ostwald ripening: larger particles grow at expense of smaller via
  solubility difference Δc/c₀ = 2γV_m/(rRT); driven by Kelvin equation.
- Phase separation/volume-fraction effects: at high φ, jamming (random close
  packing φ ≈ 0.64 for hard spheres) arrests flow — connection to D060.
- The protective colloid action observed by Faraday: a small amount of
  lyophilic colloid (e.g., gelatin, albumin) coats lyophobic particles and
  prevents coagulation — the basis of photographic emulsion technology and
  the "gold number" test.
- Biological colloids are ubiquitous: blood is a dispersion of cells
  (erythrocytes ~7–8 µm, at the upper colloid limit) in plasma proteins;
  casein micelles in milk (~50–500 nm); lipoproteins and viruses span the
  colloid size range. Their stability is governed by the same DLVO/steric
  principles plus specific biomolecular recognition.
- Aggregation in biological systems is sometimes functional: fibrin
  clotting, amyloid formation, and platelet aggregation are controlled
  colloidal phase transitions with medical relevance (D032/D085 cross-refs).
- Coagulation kinetics follow second-order behavior at early times:
  dn/dt = −k n²; the coagulation half-life t_1/2 = 1/(k n₀) for fast
  (diffusion-limited) coagulation.

## 5. DLVO theory — quantitative core

For two spherical particles radius a in electrolyte, interaction free energy
per unit area between flat plates (or potential V(r) between spheres):

Electrostatic repulsion (linearized Poisson–Boltzmann, constant potential,
κa >> 1 limit):

    V_el(r) = 64 π ε₀ ε_r (k_BT/e)² tanh²(zeψ₀/4k_BT) · (a²/r) exp(−κ(r−2a))

between two spheres of radius a at surface separation h = r − 2a; the
standard Hogg–Healy–Fuerstenau result for dissimilar spheres is more general.
Debye screening length (aqueous, 25 °C):

    κ⁻¹ = sqrt(ε₀ ε_r k_B T / (2 N_A e² · 1000 · I))   [I in mol L⁻¹]

approx κ⁻¹ (nm) ≈ 0.304 / sqrt(I [mol L⁻¹]) in water at 25 °C.

van der Waals attraction (non-retarded, two spheres):

    V_vdW(r) = −(A_H a / 12 h)      for h << a

with Hamaker constant A_H (typical aqueous media: 10⁻²⁰–10⁻¹⁹ J;
A_H ≈ 6.5×10⁻²¹ J for polystyrene–water–polystyrene (unverified exact value;
commonly cited ~1×10⁻²⁰ J)). Retardation reduces attraction at h ≳ 10 nm.

Total V(h) = V_el + V_vdW gives a repulsive barrier; coagulation occurs
rapidly when the barrier height ≲ ~15–25 k_BT (i.e., essentially when barrier
→ 0; CCC defined at barrier disappearance in the simple picture).

DLVO limitations: assumes linear superposition, ignores ion-specific effects,
dispersion forces details, hydrodynamic interactions, surface roughness,
non-DLVO forces (steric, hydration, hydrophobic).

## 6. Stabilization mechanisms

- Electrostatic: surface charge (ionization of surface groups, specific
  adsorption) creates double layer; repulsion ∝ ψ₀², screened by κ.
- Steric: adsorbed polymers (nonionic or polyelectrolyte) provide entropy
  penalty on overlap; thickness δ gives repulsion range ~2δ.
- Electrosteric: charged brushes combine both (e.g., SDS-stabilized
  polystyrene latex: electrostatic + steric from sulfate headgroups).
- DLVO-incompatible stabilization: depletion flocculation (non-adsorbing
  polymer induces attraction — Asakura–Oosawa), bridging (adsorbed polymer
  bridges particles), hydrophobic attraction.

## 7. Emulsions

- Bancroft's rule: the phase that preferentially wets the emulsifier becomes
the continuous phase. o/w emulsions stabilized by hydrophilic surfactants
(lecithin, soaps); w/o by lipophilic (Span-type).
- Stability against creaming (density separation, Stokes law:
  v = 2a²Δρg/(9η)) and coalescence; Ostwald ripening for emulsions driven by
  solubility of dispersed phase in continuous phase.
- HLB (hydrophilic–lipophilic balance) scale ~1–20 correlates emulsifier
  type with emulsion type (established heuristic; Davies group-contribution
  method computes HLB from surfactant structure).

## 8. Gels and networks

- Gel = percolating network with solvent; elasticity from network strands.
- Rubber elasticity theory: G ≈ ν_e k_BT (phantom network) or with
  front factor; swelling governed by Flory–Rehner theory:

    ln(1−φ₂) + φ₂ + χφ₂² + V₁ ν_e/V_m (φ₂^(1/3) − φ₂/2) = 0

  relating swelling ratio to crosslink density ν_e and interaction parameter
  χ (D037 polymer cross-ref).
- Gel point: percolation at ~50–70% conversion for step-growth (Carothers);
  Flory–Stockmayer statistics for branching.
- Thixotropy, syneresis, and aging are common gel phenomena.

## 9. Foams and aerosols

Foams are gas-in-liquid or gas-in-solid dispersions whose stability depends
on Plateau rules: minimal surfaces meet at 120° and Plateau borders at ~109.5°
(in equal surface tensions). Film drainage follows Reynolds lubrication
approximation; rupture at the critical thickness ~ tens of nm. Foam stability
is controlled by surfactant Gibbs elasticity

    E = −dγ/d ln A = RT Γ (1 + ...)   (surface elasticity)

which resists stretching; foam collapse mechanisms include disproportionation
(Ostwald ripening of bubbles) and coalescence.

Aerosols follow the same interfacial physics in gas phase; key quantities are
the diffusion coefficient (Stokes–Einstein)

    D = k_B T / (6π η a)

Brownian coagulation coefficient β ≈ 8k_BT/(3η) (Smoluchowski), sedimentation
velocity from Stokes law, and deposition on surfaces. Inhalation health effects
of aerosols are a major environmental-health interface (D079/D085 cross-refs).

## 10. Phase behavior and self-assembly

- Colloidal phase diagrams map fluid, crystal, glass, and gel states as
  functions of volume fraction φ and interaction strength (e.g., Yukawa
  potential for charged colloids: V(r) ∝ exp(−κr)/r).
- Hard-sphere freezing at φ ≈ 0.494, melting at φ ≈ 0.545 (computer-
  simulation established values; experiments on PMMA hard spheres agree).
- Charged colloids form body-centered-cubic (bcc) crystals at low φ — the
  classic interaction-driven crystallization demonstrated in Pusey–van Megen
  experiments (Nature 1986, unverified exact citation details).
- Patchy particles and DNA-coated colloids realize valence-limited assembly —
  "colloidal molecules" and open lattices (frontier, D048/D098 cross-refs).
- Two-dimensional colloidal crystals at interfaces (water–air, water–oil)
  serve as model systems for grain boundaries and 2D melting.

## 11. Experimental methods

- Light scattering: DLS measures hydrodynamic radius and polydispersity
  index; SLS gives molar mass (Zimm plots for polymers).
- Microscopy: optical (dark-field, phase contrast), TEM/SEM for dried
  samples, cryo-TEM for native state, AFM force spectroscopy for
  interaction potentials directly.
- Zeta potential (electrophoretic mobility, Smoluchowski:
  u_E = ε_r ε₀ ζ/η for κa >> 1; Henry function f(κa) general form) —
  operational measure of surface charge.
- Turbidimetry for coagulation kinetics; ultracentrifugation; pore-size
  distribution in gels via thermoporometry.
- Stability testing: accelerated aging, centrifugation, temperature cycling.

## 12. Quantitative treatment

- Smoluchowski fast coagulation rate: k = 8 k_BT/(3η) per unit volume for
  equal spheres (diffusion-limited aggregation); slow coagulation rate
  k_slow = k_fast · exp(−V_max/k_BT) in the barrier-crossing approximation.
- Critical coagulation concentration scales as CCC ∝ z⁻⁶ for
  counterion valence z (Schulze–Hardy rule, empirical).
- Colloid osmotic pressure Π_colloid = cRT/M (van 't Hoff for independent
  particles; nonideal at high φ — Carnahan–Starling EOS gives
  Z = (1+φ+φ²−φ³)/(1−φ)³ for hard spheres).
- Einstein viscosity increment: η = η₀(1 + 2.5 φ) for dilute hard spheres —
  bridge to D060.
- Surface charge density from zeta potential (Grahame equation for flat
  surface): σ = sqrt(8 ε₀ ε_r k_B T c) sinh(zeψ_d/2k_BT) for symmetric
  electrolyte of bulk number density c (approximate, planar, point-ion).
- Settling of colloidal suspensions follows hindered-settling corrections:
  Richardson–Zaki v = v₀ (1−φ)^n with n ≈ 4.65 for Re < 0.2 (empirical).

### 12.1 Worked example — Debye length and DLVO barrier for 100 nm spheres

System: aqueous electrolyte at 25 °C, ε_r = 78.4, k_BT = 4.11×10⁻²¹ J.
Monodisperse latex spheres of radius a = 100 nm, surface potential
ψ₀ = 50 mV (ζ ≈ ψ₀ is reasonable when κa >> 1), Hamaker constant
A_H = 1.0×10⁻²⁰ J (representative for polystyrene–water–polystyrene;
unverified to ±50%).

Step 1 — screening length. κ⁻¹ ≈ 0.304/√I nm with I in mol L⁻¹.

    I = 1.0×10⁻³ M: κ⁻¹ = 9.6 nm, κ = 1.04×10⁸ m⁻¹, κa = 10.4 >> 1 ✓
    I = 0.10 M:     κ⁻¹ = 0.96 nm, κ = 1.04×10⁹ m⁻¹, κa = 104 >> 1 ✓

Step 2 — electrostatic prefactor. With z = 1,
zeψ₀/(4k_BT) = 0.050/(4×0.02569) = 0.487 → tanh = 0.452, tanh² = 0.204.

    64πε₀ε_r = 64π(8.854×10⁻¹²)(78.4) = 1.395×10⁻⁷ F m⁻¹
    C_el = 64πε₀ε_r (k_BT/e)² tanh²(...) = 1.395e-7 × 6.60e-4 × 0.204
         ≈ 1.88×10⁻¹¹ J
    a²/r ≈ a/2 = 5.0×10⁻⁸ m at r ≈ 2a
    V_el(h) = C_el·(a²/r)·e^{−κh} ≈ 9.4×10⁻¹⁹ e^{−κh} J
            ≈ 229 k_BT·e^{−κh}

Step 3 — scan the total potential V(h) = V_el + V_vdW.

At I = 1 mM, h = 2 nm: κh = 0.21 → V_el ≈ 229·0.81 ≈ +186 k_BT;
V_vdW = −A_H a/(12h) = −(1e-20·1e-7)/(2.4e-8) = −4.2×10⁻²⁰ J ≈ −10 k_BT.
Net ≈ +176 k_BT — essentially no aggregation possible; the dispersion
is stable for geological timescales. This is the everyday regime of a
well-formulated latex or ink.

At I = 0.10 M:

    h = 1 nm: e^{−1.04} = 0.35 → V_el ≈ +81 k_BT;
              V_vdW ≈ −20 k_BT → V ≈ +61 k_BT
    h = 3 nm: e^{−3.1} = 0.045 → V_el ≈ +10 k_BT;
              V_vdW ≈ −7 k_BT → V ≈ +3 k_BT   (barrier top)
    h = 5 nm: e^{−5.2} = 0.0055 → V_el ≈ +1.3 k_BT;
              V_vdW ≈ −4 k_BT → V ≈ −3 k_BT   (secondary minimum)

The barrier has collapsed to a few k_BT, comparable to thermal energy —
particles aggregate on observable timescales. The exact CCC lies between
1 and 100 mM for this system; DLVO predicts it scales roughly as z^{−6}
(§12.2). Caveats: the formula assumes constant-potential, linearized
PB, point ions, and non-retarded vdW; at h < ~1 nm a Born/steric wall
(not in DLVO) cuts off the divergent vdW attraction, and the primary
minimum depth is therefore not quantitatively meaningful.

### 12.2 Worked example — Schulze–Hardy scaling of the CCC

The Schulze–Hardy rule states CCC ∝ z^{−6} for counterion valence z
(empirical; exponents 2–6 observed depending on surface chemistry).
Taking an illustrative monovalent CCC of 0.15 M for a carboxylated
latex:

    z = 2: CCC ≈ 0.15/64 ≈ 2.3 mM
    z = 3: CCC ≈ 0.15/729 ≈ 0.21 mM

This is why trace multivalent ions (Ca²⁺, Al³⁺ in water treatment,
§14) are vastly more effective coagulants than Na⁺ — and why hard water
destabilizes soap and latex dispersions. The valence enters through the
tanh²(zeψ₀/4k_BT) factor and through the Debye length (I includes z²),
giving a much steeper dependence than the naive z² of ionic strength.

### 12.3 Worked example — zeta potential, electrophoretic mobility, charge density

A silica sol shows ζ = −45 mV in 1 mM KCl. Smoluchowski mobility
(κa >> 1, Henry f(κa) ≈ 1.5 correction is small here):

    u_E = ε_rε₀ζ/η = (6.94×10⁻¹⁰)(−0.045)/(8.9×10⁻⁴)
        = −3.5×10⁻⁸ m² V⁻¹ s⁻¹

At applied field E = 100 V m⁻¹ the electrophoretic velocity is
v = u_E E = −3.5×10⁻⁶ m s⁻¹ (3.5 µm/s toward the anode — easily
measured by microelectrophoresis; sign convention: negative ζ moves
 toward the anode).

The Grahame equation for a planar diffuse layer in 1:1 electrolyte,
n = 6.02×10²⁶ ions m⁻³ (1 mol m⁻³ each ion), gives

    σ = √(8ε₀ε_r k_BT n)·sinh(zeψ_d/2k_BT)
      = √(0.0137)·sinh(0.045/(2×0.02569))
      ≈ 0.117 × sinh(0.876) ≈ 0.117 × 0.99 ≈ 0.12 C m⁻²

≈ 12 µC cm⁻² — a plausible magnitude for silica (typical values
1–20 µC cm⁻²). Two caveats: ψ_d is the diffuse-layer potential, which
equals ζ only in the absence of a Stern layer, and the planar Grahame
form neglects curvature for small particles (use HHF spherical
form for a < κ⁻¹).

### 12.4 Worked example — creaming of an emulsion droplet

Milk-fat globules: radius a = 1.0 µm, Δρ ≈ 60 kg m⁻³ (fat vs skim),
η ≈ 2.0×10⁻³ Pa·s. Stokes creaming velocity:

    v = 2a²Δρg/(9η) = 2(1e-6)²(60)(9.81)/(9×2e-3)
      = 1.18×10⁻⁹/0.018 ≈ 6.5×10⁻⁸ m s⁻¹ ≈ 5.6 mm per day

A 1 cm cream layer forms in ~2 days if unhomogenized — which is why
homogenization reduces droplet size below ~1 µm and why added
emulsifiers/proteins slow creaming further (they do not change v via
Stokes but suppress coalescence and enable steric hindrance of close
approach). Note Stokes law fails when Re > ~0.1 or when droplet
deformation matters (large drops flatten, reducing v).

### 12.5 Derivation — Smoluchowski coagulation half-life

For diffusion-limited coagulation of equal spheres, solving the
steady-state diffusion equation around a sink of radius 2a gives the
collision kernel k₁₁ = 8k_BT/(3η) (per pair, m³ s⁻¹). The number density
then obeys dn/dt = −k₁₁n² (early times, before depletion of the size
distribution matters), giving

    1/n − 1/n₀ = k₁₁ t   →   t_{1/2} = 1/(k₁₁ n₀)

For a latex at n₀ = 10¹⁵ particles m⁻³ (≈ 10⁹ L⁻¹, ~0.01 wt% for 100 nm
particles):

    k₁₁ = 8(4.11×10⁻²¹)/(3×8.9×10⁻⁴) = 1.23×10⁻¹⁷ m³ s⁻¹
    t_{1/2} = 1/(1.23×10⁻¹⁷ × 10¹⁵) ≈ 81 s

Fast coagulation halves the particle count in ~80 s; with a DLVO
barrier of V_max the rate is suppressed by ≈ exp(−V_max/k_BT) in the
simplest barrier-crossing picture, so a 20 k_BT barrier stretches the
half-life by ~e²⁰ ≈ 5×10⁸ — the kinetic stability of colloids is
exponential in barrier height, which is why small changes in salt or
pH can switch a dispersion from "stable for years" to "coagulates in
seconds".

### 12.6 Worked example — packing parameter selects aggregate morphology

Israelachvili's packing parameter P = v/(a₀ l_c) predicts the
self-assembled morphology of an amphiphile (approximate molecular
parameters from Tanford's formulas; values unverified to ±20%):

SDS (single C₁₂ tail): v ≈ 0.35 nm³, l_c ≈ 1.67 nm (fully extended
C₁₂ chain), headgroup area a₀ ≈ 0.50 nm² at the CMC →

    P = 0.35/(0.50 × 1.67) ≈ 0.42 → P < 1/3? No: 0.33 < P < 0.5
    → cylindrical-to-spherical micelles ✓ (SDS forms spherical/
      slightly elongated micelles, N_agg ≈ 60–80)

Dioleoylphosphatidylcholine (DOPC, double C₁₈ tails): v ≈ 1.0 nm³,
l_c ≈ 1.75 nm, a₀ ≈ 0.65 nm² →

    P = 1.0/(0.65 × 1.75) ≈ 0.88 → 1/2 < P < 1
    → bilayers and vesicles ✓ (liposomes)

Squalene or single-tail lipids with very small headgroups (P > 1)
would form inverted structures. The criterion makes morphology
predictable from molecular dimensions alone — it is one of the most
successful simple models in soft matter (established).

### 12.7 Worked example — Ostwald ripening rate estimate

Two populations of nearly-insoluble particles (e.g., a hydrophobic
solute precipitate or emulsion droplets) with γ = 0.05 J m⁻²,
molar volume V_m = 1.0×10⁻⁴ m³ mol⁻¹ at 298 K. The Kelvin equation gives
the solubility ratio between particles of radius r₁ = 50 nm and
r₂ = 500 nm:

    ln(c₁/c₂) = 2γV_m/RT · (1/r₁ − 1/r₂)
              = 2(0.05)(1e-4)/(8.314 × 298) · (2.0×10⁷ − 2.0×10⁶)
              = 4.04×10⁻⁹ × 1.8×10⁷ ≈ 0.073

→ the 50 nm particles are ~7.6% more soluble than the 500 nm ones.
Matter diffuses from small to large particles until the small ones
vanish — ripening times scale steeply with size (Lifshitz–Slyozov:
⟨r³⟩ grows linearly in t for diffusion-controlled ripening), which is
why emulsion and nanoparticle formulations add ripening inhibitors
(e.g., mixed oils of different solubility — the "Lifshitz trick").

### 12.8 Worked example — Flory gel point by Carothers' criterion

For step-growth polymerization, gelation occurs at extent of reaction
p_c = 2/f_avg where f_avg is the average functionality weighted by
functional groups. Example: a resin of 2 mol of difunctional diol
(f = 2) plus 1 mol of trifunctional triol (f = 3):

    total functional groups = 2(2) + 1(3) = 7
    total molecules = 3 → f_avg = 7/3 = 2.33
    p_c = 2/2.33 = 0.857

Gel forms only at ~86% conversion — high because the mixture is mostly
difunctional. Pure trifunctional monomer (f = 3): p_c = 0.667. Pure
difunctional (f = 2): p_c = 1.0 — never gels (just chains). This is
the simplest quantitative predictor of network formation; Flory–
Stockmayer statistics refine it for rings and loops (which delay
percolation slightly — established corrections of order a few %).

### 12.9 Worked example — Asakura–Oosawa depletion attraction estimate

Non-adsorbing polymer coils of radius of gyration R_g exclude centers
of two colloidal spheres from a depletion layer of thickness ~R_g. For
spheres of radius a = 50 nm in a polymer solution, the attractive
potential depth at contact is of order

    V_dep(min) ≈ −Π_p × V_overlap

where Π_p is the polymer osmotic pressure and V_overlap ≈ (4π/3)
[R_g³-ish overlap volume]. For an entangled/semi-dilute polymer
solution at Π_p ≈ 10³ Pa (rough estimate for ~1 wt% of M_w ~ 10⁵
da polymer — unverified), V_overlap for two 50 nm spheres at contact
with R_g = 10 nm is of order 10⁻²³–10⁻²⁴ m³, giving
V_dep ≈ −10³ × few×10⁻²⁴ ≈ few×10⁻²¹ J ≈ 1–5 k_BT — enough to cause
reversible flocculation ("depletion flocculation") but not permanent
aggregation, consistent with the observed phase behavior of
polymer–colloid mixtures (§10). The effect is purely entropic:
overlap of depletion zones increases polymer translational entropy.

### 12.10 Worked example — barrier height vs ionic strength (CCC scan)

Continuing the system of §12.1 (a = 100 nm, ψ₀ = 50 mV, A_H = 10⁻²⁰ J),
evaluate the DLVO barrier maximum at several ionic strengths. The
procedure is: compute κ⁻¹ = 0.304/√I nm, then scan h for the maximum
of V_el(h) + V_vdW(h), where

    V_el(h) = 9.4×10⁻¹⁹·exp(−h/κ⁻¹) J   (prefactor fixed by ψ₀ = 50 mV)
    V_vdW(h) = −(A_H·a/12)/h = −8.3×10⁻²⁰/h[nm] J

Representative results (order-of-magnitude; positions of maxima are
approximate since h is scanned continuously):

    I (mol L⁻¹)   κ⁻¹ (nm)   V_max (k_BT)    regime
    10⁻³          9.6        ≫100            permanently stable
    0.03          1.75       ~10–12          very slow coagulation
    0.05          1.36       ~5–8            hours–days timescale
    0.07          1.15       ~2–4            fast-ish coagulation
    0.10          0.96       ~3 (at h≈3 nm)  observable coagulation

The barrier falls below the ~15–25 k_BT stability criterion between
~0.02 and ~0.05 M — the practical CCC for this system is of order
0.05 M, consistent with the Schulze–Hardy estimate of §12.2 when
normalized to the same counterion. This table is the standard way a
formulation scientist reads a DLVO calculation: not "stable/unstable"
but "how many k_BT of barrier, hence what coagulation timescale".

### 12.11 Derivation sketch — Hamaker constant from pairwise summation

The non-retarded Hamaker constant for two like media (1) interacting
across medium (3) can be written as a sum over all molecular pairs of
London dispersion energies:

    A_H = π² C ρ₁ ρ₂   (for media 1 = 2 across vacuum; general form
                       involves the Hamaker pair constants and number
                       densities of both media and the intervening
                       medium)

For two different materials the more useful Lifshitz result expresses
A_H through the dielectric functions ε(iξ) at imaginary frequencies,
avoiding the pairwise approximation entirely:

    A_H = (3/2)k_BT Σ'_n [(ε₁(iξ_n)−ε₃(iξ_n))/(ε₁(iξ_n)+ε₃(iξ_n))]
          ·[(ε₂(iξ_n)−ε₃(iξ_n))/(ε₂(iξ_n)+ε₃(iξ_n))]

with ε_j(iξ_n) the dielectric functions of media j at the Matsubara
frequencies ξ_n = 2πnk_BT/ħ and the prime denoting half-weight of the
n = 0 term.

This is why Hamaker constants are tabulated per material triplet
(e.g., polystyrene–water–polystyrene, gold–water–gold ≈ 4×10⁻²⁰ J —
order of magnitude) rather than computed from first principles in
every problem: the Lifshitz sum requires full dielectric spectra.
Retardation (finite light speed) reduces A_H effectively at h > ~10 nm,
which is why the simple −A_Ha/12h law overestimates attraction between
large particles at long range.

### 12.12 Worked example — steric brush repulsion estimate

For particles coated with end-grafted polymer brushes of thickness L,
the steric repulsion between two brushes at separation h < 2L is
approximately

    V_steric(h) ≈ 2π a k_BT σ L · f(h/2L)

with σ the grafting density and f a decaying function (Alexander–de
Gennes brush theory gives f(x) ~ power-law or logarithmic forms
depending on solvent quality; exact form varies — flag). For
σ = 0.5 chains nm⁻², L = 10 nm, a = 50 nm:

    2π a k_BT σ L = 2π(5×10⁻⁸)(4.11×10⁻²¹)(5×10¹⁷)(1×10⁻⁸)
                  ≈ 6.5×10⁻¹⁸ J ≈ 1600 k_BT   (full-overlap prefactor)

The dimensionless overlap factor f(h/2L) reduces this to ~10²–10³ k_BT
at near-contact — orders of magnitude above any electrostatic barrier,
which is why sterically stabilized latexes remain stable even at
0.5 M NaCl where electrostatic stabilization alone would fail. The
trade-off:
brushes cost osmotic penalty on compression and can bridge particles
if the polymer adsorbs rather than grafts (§6).

### 12.13 Worked example — colloid osmotic pressure beyond ideality

The van 't Hoff law Π = cRT/M assumes independent particles. At φ = 0.30
for hard spheres the Carnahan–Starling compressibility factor is

    Z = (1 + φ + φ² − φ³)/(1 − φ)³
      = (1 + 0.30 + 0.09 − 0.027)/(0.70)³
      = 1.363/0.343 ≈ 3.97

so the osmotic pressure is ~4× the ideal value — particle crowding
already matters well below jamming. For φ = 0.50:
Z = (1 + 0.5 + 0.25 − 0.125)/(0.5)³ = 1.625/0.125 = 13 → Π is 13×
ideal. This divergence as φ → ~0.64 (random close packing) underlies
both the sharp viscosity rise (§5, Krieger–Dougherty) and the glassy/
jammed state of dense suspensions — one EOS connects osmotic pressure,
phase behavior, and flow resistance, a rare unification in soft matter.

### 12.14 Worked example — Brownian motion, DLS decay rate, and displacement

The Stokes–Einstein diffusion coefficient of a sphere is
D = k_BT/(6πηa). For a 100 nm-diameter polystyrene latex (a = 50 nm)
in water at 25 °C (η = 1.0×10⁻³ Pa s):

    D = 4.11×10⁻²¹/(6π × 10⁻³ × 5×10⁻⁸)
      = 4.11×10⁻²¹/(9.42×10⁻¹⁰) ≈ 4.4×10⁻¹² m² s⁻¹

Dynamic light scattering measures the field correlation function
which decays as g₁(τ) ~ exp(−Γτ) with decay rate Γ = Dq². For a
typical 90° geometry (λ₀ = 632.8 nm in air, solvent n ≈ 1.33):

    q = (4πn/λ₀) sin(θ/2) = (4π × 1.33/6.328×10⁻⁷) × 0.707
      ≈ 1.87×10⁷ m⁻¹
    Γ = Dq² = 4.4×10⁻¹² × 3.5×10¹⁴ ≈ 1.5×10³ s⁻¹

— a correlation decay on the ~0.7 ms timescale, accessible with
photon-correlation spectroscopy. The same D sets the mean-square
displacement: in t = 1 s the particle wanders
√⟨x²⟩ = √(2Dt) = √(8.8×10⁻¹²) ≈ 3 µm — hundreds of diameters — which
is why Brownian motion is the suspension mechanism for colloids and
why it competes with gravity (§12.13 creaming).

### 12.15 Worked example — electrophoretic mobility to zeta potential

For a nonconducting particle in the Smoluchowski regime (κa >> 1, thin
double layer), the electrophoretic mobility u_E and zeta potential
are related by u_E = εζ/η. For aqueous colloids at 25 °C,
ε = ε_r ε₀ ≈ 78.5 × 8.854×10⁻¹² ≈ 7.0×10⁻¹⁰ F m⁻¹ and η = 10⁻³ Pa s,
so a measured mobility u_E = 2×10⁻⁸ m² V⁻¹ s⁻¹ gives

    ζ = ηu_E/ε = 10⁻³ × 2×10⁻⁸/7.0×10⁻¹⁰ ≈ 0.029 V ≈ 29 mV

— a typical stable-latex value. Because ζ sits at the shear plane,
this number already folds in the specifically adsorbed-ion layer; it
is an operational measure of effective charge, not the bare surface
potential ψ₀. For κa < ~10 (nanoparticles at low ionic strength) the
Henry function correction applies — u_E = (2εζ/3η)f(κa) with f
between 1 and 1.5 — a ~50 % correction that must not be neglected for
small particles (established; see D028 cross-ref).

### 12.16 Worked example — DLVO barrier height at a given ionic strength

Take monodisperse silica spheres a = 25 nm, ζ = 25 mV, in 0.01 M
1:1 electrolyte at 25 °C. The Debye length is
κ⁻¹ ≈ 0.304/√I(nm) ≈ 3.0 nm. Using the linear-superposition form
V_R(h) ≈ 2πεaζ²e^(−κh) at contact-adjacent separations (weak-overlap
approximation, flag):

    V_R(0) ≈ 2π × 7.0×10⁻¹⁰ × 2.5×10⁻⁸ × (0.025)²
           ≈ 6.9×10⁻²⁰ J ≈ 17 kT

The van der Waals attraction at h₀ ≈ 0.3 nm separation:

    V_A ≈ −Aa/(12h₀) = −(1×10⁻²⁰ × 2.5×10⁻⁸)/(12 × 3×10⁻¹⁰)
        ≈ −6.9×10⁻²⁰ J ≈ −17 kT

So the near-contact well depth is ~17 kT — deep enough that two
particles that reach primary contact essentially never separate —
while the repulsive barrier at h ~ κ⁻¹ scale reaches ~10–17 kT for
this ζ. Reducing ζ to ~15 mV (higher ionic strength compressing the
double layer and/or specific adsorption of counterions) collapses
V_R by the factor (15/25)² ≈ 0.36, dropping the barrier below the
~10–15 kT needed for kinetic stability on experimental timescales —
the quantitative statement of "salt destabilizes colloids". The same
calculation inverted is the CCC estimate: setting the maximum of
V_R + V_A to zero and solving for I gives the critical coagulation
concentration, whose z⁻⁶ scaling for asymmetric electrolytes is the
Schulze–Hardy rule already derived above (§12 quant. treatment).

### 12.17 Worked example — Pickering emulsion desorption energy

A spherical particle of radius r trapped at an oil–water interface is
removed only by supplying the energy to move it back into one bulk
phase. For contact angle θ measured through water, the desorption
energy into water is E ≈ πr²γ(1 − cosθ)² (and πr²γ(1 + cosθ)² into
oil); the geometric-mean detachment energy is
E ≈ πr²γ(1 − |cosθ|)². For r = 100 nm, γ = 30 mN m⁻¹, θ = 90°:

    E = π(1×10⁻⁷)²(0.030)(1)² ≈ 9.4×10⁻¹⁶ J ≈ 230 kT

— three orders of magnitude above thermal energy, so adsorption is
effectively irreversible on any experimental timescale. This is why
particle-stabilized (Pickering) emulsions resist coalescence without
any surfactant: the barrier is a solid particle's surface energy
(~10⁻¹⁵ J) versus a molecular surfactant's adsorption free energy
(~10⁻¹⁹–10⁻²⁰ J per molecule — five orders of magnitude weaker).
Partially wetted particles (θ far from 90°) preferentially stabilize
the phase that does NOT preferentially wet them — the same criterion
as Bancroft's rule for molecular surfactants (§7, §12.18 below).

### 12.18 Worked example — Bancroft's rule and the HLB scale for emulsion type

Which phase becomes the continuous one is set by the emulsifier's
preferential solubility (Bancroft's rule): water-soluble emulsifiers
give oil-in-water (O/W), oil-soluble ones give water-in-oil (W/O).
The quantitative version is the hydrophile–lipophile balance number.
For nonionic polyol esters, HLB = 20(1 − S/A) where S is the
saponification number and A the acid number of the fatty-acid
fraction; for ethoxylates the simpler rule HLB ≈ (mass fraction of
ethylene oxide)/5. Canonical values: Span 80 (sorbitan monooleate,
non-ethoxylated) has HLB ≈ 4.3 → W/O emulsions; Tween 80 (its
polyoxyethylene derivative) has HLB ≈ 15 → O/W emulsions (textbook
values, flag exact values vary by supplier). The practical rule: HLB
8–18 favors O/W, HLB 3–6 favors W/O. For a formulation problem —
"50/50 oil–water with a required HLB of ~10" — one blends a low-HLB
and high-HLB emulsifier to hit the target; the same arithmetic
underlies mayonnaise-type O/W products (HLB ~15–16 for egg-yolk
lecithin mixtures, order of magnitude).

### 12.19 Worked example — creaming velocity vs Brownian resuspension

Sedimentation (creaming for lighter-than-medium particles) competes
with Brownian diffusion; the relevant comparison is between the
Stokes velocity and the diffusive displacement over the container
height. For a 400 nm-diameter oil droplet (a = 200 nm) with
Δρ = 100 kg m⁻³ in a carrier of η = 0.5 Pa s (a light mineral oil or
glycerol-like continuous phase — flag):

    v_Stokes = 2Δρga²/(9η)
             = 2(100)(9.81)(2×10⁻⁷)²/(9 × 0.5)
             ≈ 1.7×10⁻¹¹ m s⁻¹

Over one day this moves only ~1.5 µm — negligible. Even in water
(η = 10⁻³ Pa s) the same droplet creams at ~8.7×10⁻⁹ m s⁻¹ ≈ 0.75 mm
day⁻¹, which is why commercial emulsions use smaller droplets,
matched densities, or gelled continuous phases rather than relying on
Brownian motion alone once a > ~1 µm (§9 creaming/flocculation
distinction). This velocity calculation is also the design equation
for gravitational separators, settling tanks, and centrifuge
sizing — all downstream of Stokes' law.

### 12.20 Worked example — particle charge from zeta via the Grahame relation

The diffuse-layer charge density for a spherical particle in the
Debye–Hückel limit is σ_d = εκζ(1 + 1/κa)-ish; the cleaner operational
route for a >> κ⁻¹ uses the flat-plate Grahame form
σ = εκζ (for a 1:1 electrolyte in the linearized PB approximation,
σ_d = εκψ_d). Take a = 100 nm silica particle, ζ = 30 mV, in
0.01 M NaCl (κ⁻¹ ≈ 3.0 nm, κ = 3.3×10⁸ m⁻¹):

    σ_d = (7.0×10⁻¹⁰)(3.3×10⁸)(0.030) ≈ 6.9×10⁻³ C m⁻²

The total charge on the particle (surface area 4πa² = 1.26×10⁻¹³
m²): Q ≈ σ·4πa² ≈ 8.7×10⁻¹⁶ C ≈ 5400 elementary charges — a few
electrons per nm² of surface. The surface charge density translates
to an ionizable-site density of order 0.04 sites nm⁻² for silica
(deprotonated ≡Si–O⁻ groups), consistent with titration data on
silica (~0.5–1 OH/nm² total, ~5–10 % ionized at pH 7 — order of
magnitude, flag). This is why "surface chemistry controls colloid
stability more than bulk composition": a 30 mV zeta on 100 nm
particles gives a repulsive barrier of ~17 kT (§12.16) — marginal —
while the same chemistry on 1 µm particles gives a much deeper
primary minimum and faster irreversible aggregation (D058
cross-ref).

### 12.21 Worked example — depletion attraction between particles (Asakura–Oosawa)

Non-adsorbing polymer coils exclude a depletion layer of thickness
δ ≈ R_g around each particle; when two particles approach within
2δ the excluded volumes overlap and the polymer osmotic pressure
Π_poly = n_p kT pushes them together. For a 10 g L⁻¹ solution of
PEG 8000 (number density n_p = 10,000 g m⁻³/8000 g mol⁻¹ ×
N_A ≈ 7.5×10²³ m⁻³):

    Π = n_p k_BT ≈ 7.5×10²³ × 4.11×10⁻²¹ ≈ 3.1×10³ Pa

The overlap volume for two a = 50 nm spheres at contact is a thin
lens of order V_ov ~ (π/6)(2δ)²·(a/2)-scale ≈ 10⁻²³–10⁻²⁴ m³
(geometry-dependent, flag), giving an attraction depth
U_dep ~ Π·V_ov ~ 3×10³ × 3×10⁻²⁴ ≈ 1–10 kT — enough to flocculate
particles whose electrostatic barrier is only marginally stable
(§12.16). This is the mechanism of depletion flocculation in paints
(added cellulose or associative thickeners), blood plasma
fibrinogen-driven rouleaux formation (D031), and the "crystallization"
of hard-sphere colloids at high polymer concentration — depletion
attraction mimics a short-range sticky potential whose range is set
by polymer coil size, tunable by polymer molecular weight (established
framework; D037/D080 cross-refs).

### 12.22 Worked example — disjoining pressure decides the interaction at contact

Between two charged surfaces the double-layer disjoining pressure
(for a symmetric z:z electrolyte, midplane potential ψ_m) is
Π_dl = 2nkT(cosh(zeψ_m/kT) − 1); in the linearized limit and for
identical surfaces separated by h << κ⁻¹, Π_dl ≈ εκ²ψ_d² e^(−κh)-ish.
A cleaner order-of-magnitude estimate at contact-adjacent separation
h = 1 nm for 0.1 M 1:1 electrolyte (n = 6.0×10²⁵ m⁻³, κ⁻¹ = 0.96 nm):
with surface potential ψ_d = 50 mV (kT/e = 25.7 mV → zeψ_d/kT ≈ 1.95):

    Π_dl ≈ 2(6.0×10²⁵)(4.11×10⁻²¹)[cosh(1.95) − 1]
          ≈ 4.9×10⁵ × (3.53 − 1) ≈ 1.2 MPa

The van der Waals disjoining pressure at h = 1 nm for A = 10⁻²⁰ J:

    Π_vdW = −A/(6πh³) = −10⁻²⁰/(6π × 10⁻²⁷) ≈ −0.53 MPa

Net Π ≈ +0.7 MPa — strongly repulsive, stable. Reducing ψ_d to 25 mV
(ψ/kT ≈ 0.97, cosh−1 ≈ 0.51): Π_dl ≈ 0.25 MPa < |Π_vdW| → net
attraction — contact becomes adhesive. This is the same DLVO balance
as §12.16 expressed as pressures rather than energies, and it is the
quantity that enters thin-film and froth stability, emulsion
coalescence, and the disjoining-pressure isotherm measured by the
surface-force apparatus (D058 §7 cross-ref) — one calculation,
three experimental windows.

### 12.23 Worked example — barrier-limited coagulation rate and lifetime

Fast (diffusion-limited) coagulation has rate constant
k_fast = 8k_BT/(3η) ≈ 1.1×10⁻¹⁷ m³ s⁻¹ for water at 25 °C — every
collision sticks. With particle number density n₀ = 10¹⁸ m⁻³
(a moderately concentrated sol), the initial coagulation rate
k·n₀ ≈ 11 s⁻¹ and the half-life

    t_1/2 = 1/(k·n₀) ≈ 0.09 s

— essentially instantaneous. A real stable colloid has a DLVO
barrier V_max; the effective rate is suppressed by the
Arrhenius-like factor exp(−V_max/k_BT). For V_max = 20 k_BT:

    k_eff = k_fast·e^(−20) ≈ 1.1×10⁻¹⁷ × 2.1×10⁻⁹ ≈ 2.3×10⁻²⁶ m³ s⁻¹
    t_1/2 = 1/(2.3×10⁻²⁶ × 10¹⁸) ≈ 4×10⁶ s ≈ 50 days

This exponential sensitivity is the whole story of colloid shelf
life: a barrier of ~20 k_BT converts seconds into months, and
small changes in ionic strength (compressing κ⁻¹, §12.16),
specific-ion adsorption (shifting ζ), or temperature (k_BT in the
exponent) swing the lifetime by orders of magnitude. Formulators
quote stability in weeks/months precisely because the DLVO barrier
makes the coagulation time hypersensitive to every variable —
which is also why real shelf-life failures are usually traceable to
a specific perturbation: dilution of a steric stabilizer below
chain-overlap concentration, a pH shift past the isoelectric point,
or a temperature excursion that collapses a thermosensitive
stabilizer (D036 cross-ref).

### 12.24 Worked example — perikinetic vs orthokinetic coagulation

Two coagulation mechanisms compete: perikinetic (Brownian) collisions
with k_peri = 8k_BT/(3η) ≈ 1.1×10⁻¹⁷ m³ s⁻¹ — independent of particle
size — and orthokinetic (shear-driven) collisions
k_ortho = (4/3)γ̇a³ for equal spheres in simple shear γ̇. For a = 100 nm
particles in water at γ̇ = 100 s⁻¹:

    k_ortho = (4/3)(100)(1×10⁻⁷)³ ≈ 1.3×10⁻¹⁹ m³ s⁻¹

— ~100× slower than perikinetic at this size. But k_ortho scales as
a³ while k_peri does not, so the crossover radius follows from
k_ortho = k_peri:

    a³ = 2k_BT/(ηγ̇) = 2(4.11×10⁻²¹)/(10⁻³ × 100) ≈ 8.2×10⁻²⁰ m³
    → a ≈ 4×10⁻⁷ m ≈ 0.4 µm

Above ~0.4 µm at this shear rate, stirring-induced collisions
dominate; below it, Brownian motion dominates. Practical reading:
submicron colloids are stabilized against gentle stirring by their
own diffusion (perikinetic regime), while micron-scale suspensions
flocculate readily under shear — orthokinetic flocculation is the
engine of jar-test water treatment where gentle mixing is
engineered to aggregate colloidal impurities without breaking
flocs (D044/D036 cross-refs). The same a³ scaling explains why
high-shear processing (homogenization, pumping) destroys weakly
stabilized emulsions: larger drops collide faster under shear.

### 12.25 Worked example — critical coagulation concentration vs counterion valence

DLVO theory predicts the CCC scales steeply with counterion charge:
for a symmetric barrier the CCC ∝ 1/z⁶ (the Schulze–Hardy rule,
derived earlier in §12). Concretely, for a typical hydrophobic sol
with CCC ≈ 0.15 M for Na⁺ (monovalent counterion), switching to a
trivalent counterion (Al³⁺) gives

    CCC_Al ≈ CCC_Na × (1/3)⁶ = 0.15/729 ≈ 2×10⁻⁴ M ≈ 0.2 mM

— a ~700-fold reduction in the salt needed to coagulate. This is
why alum (Al₂(SO₄)₃·14H₂O) is the workhorse coagulant in water
treatment: millimolar doses of trivalent aluminum out-perform
hundreds of millimolar NaCl, and why trace multivalent ions
(Ca²⁺, Mg²⁺ in hard water, heavy metals) can destabilize colloids
that monovalent salts leave alone — the Hofmeister/valence ordering
is the same physics seen from the formulation side (§5 DLVO,
D041/D044 cross-refs). The z⁻⁶ scaling is exact only for the
linearized-PB DLVO barrier in the constant-potential limit; real
systems deviate because specific adsorption, ion hydration, and
charge regulation modify the effective valence dependence — which
is why CCC data should be measured, not predicted, for critical
applications (flag).

### 12.26 Worked example — mean interparticle spacing vs Debye length

A useful stability diagnostic compares the mean surface-to-surface
spacing to the Debye screening length. For monodisperse spheres of
radius a at number density n, the mean center-to-center spacing is
L ≈ n^(−1/3), so the surface gap is L − 2a. Take a = 100 nm
particles at n = 10¹⁸ m⁻³: L ≈ 10⁻⁶ m = 1 µm, gap ≈ 800 nm. In
0.01 M NaCl κ⁻¹ ≈ 3.0 nm — the double layers are ~270× thinner
than the gap, so particles interact only when nearly touching and
the DLVO barrier is narrow but effective (§12.16). At
I = 10⁻⁴ M, κ⁻¹ ≈ 30 nm — still only 4% of the gap, but the
repulsion range now extends far enough that a weak secondary
minimum can trap particles at h ~ 20–50 nm (flocculation without
coagulation — §12 quant. treatment). At I = 10⁻⁶ M, κ⁻¹ ≈ 300 nm —
comparable to the gap itself, and the electrostatic interaction
becomes long-range: particles "feel" each other across the whole
interparticle distance, giving ordered colloidal crystals at high
φ (the basis of photonic crystals from silica or polymer colloids,
D038 cross-ref). The criterion κa > ~1 for thin-double-layer
behavior is the same comparison: κa = a/κ⁻¹, and it is what decides
whether Smoluchowski (κa >> 1) or Henry (κa < 10) electrophoresis
applies (§12.15). The same spacing comparison sets the maximum
packing fraction before interactions become unavoidable: at φ ~ 0.5
the mean gap is already only ~0.3× the particle diameter for
monodisperse spheres, so "dilute" colloid behavior strictly holds
only below φ ≈ 0.1 — beyond that, every quantitative treatment in
this section (DLVO pair potentials, Stokes settling, Einstein
viscosity) acquires many-body corrections of order φ (§5, §12.13,
D060 cross-ref).

### 12.27 Worked example — stability ratio W and practical shelf life

DLVO rates are usually expressed through the Fuchs stability ratio

    W = k_fast/k_slow = 2a ∫₀^∞ exp(V(h)/kT)/h² dh

where k_fast = 8k_BT/(3η) is the diffusion-limited rate (Smoluchowski,
≈ 1.2×10⁻¹⁷ m³ s⁻¹ in water at 25 °C) and V(h) the total pair
potential. The half-life of a monodisperse sol is

    t₁/₂ ≈ 1/(k_slow · n) = W/(k_fast · n)

with n the particle number density. Take 100 nm silica spheres at
φ = 10⁻⁴: particle volume = (4/3)π(5×10⁻⁸)³ ≈ 5.2×10⁻²² m³, so
n ≈ 10⁻⁴/5.2×10⁻²² ≈ 1.9×10¹⁷ m⁻³. For a weakly stabilized sol with
W = 50:

    t₁/₂ = 50/(1.2×10⁻¹⁷ × 1.9×10¹⁷) = 50/2.3 ≈ 22 s

For a well-stabilized sol (W = 10³): t₁/₂ ≈ 7 min; for W = 10⁶
(electrostatic barrier ~15 kT, cf. §12.16): t₁/₂ ≈ 5 days at this
dilution. Two conclusions follow that are easy to miss: (i) even
"stable" electrostatic sols coagulate on *days* at laboratory
concentrations, not years — commercial shelf life of months requires
W ≳ 10⁸ or steric stabilization, which is why real formulations are
almost always sterically or electrosterically stabilized rather than
purely electrostatic; (ii) t₁/₂ scales inversely with n, so
concentrated dispersions (n × 100) need W × 100 for the same
lifetime — dilution is itself a stability strategy, which is why
dilution series in stability tests look deceptively robust.

### 12.28 Worked example — Rayleigh turbidity of a dilute colloid

For particles much smaller than the wavelength (a/λ ≲ 0.1), Rayleigh
scattering gives the scattering cross-section per particle

    σ_scat = (8π/3) k⁴ a⁶ |(m² − 1)/(m² + 2)|²

with k = 2π n_med/λ the wavenumber in the medium and
m = n_p/n_med the relative refractive index. Take 40 nm-diameter
polystyrene spheres (a = 20 nm, n_p = 1.59) in water (n_med = 1.33)
at λ = 500 nm in vacuum:

    k = 2π × 1.33/500×10⁻⁹ = 1.67×10⁷ m⁻¹
    m = 1.19 → |(m²−1)/(m²+2)|² ≈ 0.0156
    σ_scat = (8π/3)(1.67×10⁷)⁴(2×10⁻⁸)⁶ × 0.0156
           ≈ 6×10⁻¹⁹ m²

The geometric cross-section is πa² ≈ 1.3×10⁻¹⁵ m², so the scattering
efficiency Q_sca = σ/πa² ≈ 5×10⁻⁴ ≪ 1 — comfortably inside the
Rayleigh regime (Q ∝ a⁶λ⁻⁴ dependence verified by the numbers). The
turbidity τ = n σ_scat: at φ = 10⁻⁴, n ≈ 3×10¹⁸ m⁻³ gives
τ ≈ 1.9 m⁻¹, i.e., absorbance A = τ·l·log₁₀e ≈ 8×10⁻³ over a 1 cm
cell — small but easily measurable, which is why UV–Vis turbidity is
the workhorse for colloid concentration and (via λ-scaling) size
distribution checks. The same a⁶ law is why a trace of large
aggregates dominates the apparent turbidity: doubling particle radius
raises σ_scat by 64×, so a 1 % population of 100 nm particles in a
20 nm sol contributes comparably to the whole primary population —
the basis of using turbidity as an early-warning aggregation
detector (flag: real particles need Mie theory once a/λ ≳ 0.1;
D010 cross-ref).

### 12.29 Worked example — electroosmosis and the streaming potential

The same double-layer physics that gives electrophoresis also drives
bulk flow in a charged capillary: the electroosmotic mobility is

    u_EO/E = ε ζ / η

For water at 25 °C, ε = 78.5 ε₀ ≈ 6.9×10⁻¹⁰ F m⁻¹, η = 8.9×10⁻⁴
Pa·s, and a silica capillary with ζ = −40 mV:

    u_EO/E = 6.9×10⁻¹⁰ × 0.040/8.9×10⁻⁴ ≈ 3.1×10⁻⁵ m² V⁻¹ s⁻¹

so E = 100 V m⁻¹ drives a plug flow of ~3 mm s⁻¹ — the basis of
capillary electrophoresis and electroosmotic pumps in lab-on-chip
devices (D022/D047 cross-refs). The reciprocal effect is the
streaming potential: pressure-driven flow drags the mobile part of
the double layer, charge separation builds until conduction balances
it, giving

    E_s/∇p = ε ζ/(η κ_b)

with κ_b the bulk conductivity. For 1 mM KCl, κ_b ≈ 0.015 S m⁻¹:

    E_s/∇p = 6.9×10⁻¹⁰ × 0.040/(8.9×10⁻⁴ × 0.015)
           ≈ 2.1×10⁻⁶ V m N⁻¹

A 1 kPa pressure drop across a 10 cm fused-silica restrictor
(∇p = 10⁴ Pa m⁻¹) therefore generates ~2 mV — measurable but small,
which is why streaming-potential zeta meters work best on
low-conductivity samples where κ_b is small (the signal grows as
1/κ_b). Both effects scale linearly with ζ and are the standard
operational check that a capillary's wall charge — not the bulk
solution — sets the electrokinetic response (established;
D023 cross-ref).

### 12.30 Worked example — barometric (sedimentation-equilibrium) distribution

A colloidal particle in a gravitational field has a Boltzmann-like
concentration profile c(z) = c₀ exp(−m_eff g z/kT) with effective
(buoyancy-corrected) mass

    m_eff = (4/3)πa³ (ρ_p − ρ_s)

The gravitational scale height is h_g = kT/(m_eff g). For 100 nm
silica spheres (ρ_p = 2000 kg m⁻³) in water:

    m_eff = (4/3)π(5×10⁻⁸)³ × 1000 ≈ 5.2×10⁻¹⁹ kg
    h_g = 4.1×10⁻²¹/(5.2×10⁻¹⁹ × 9.81) ≈ 8×10⁻⁴ m ≈ 0.8 mm

— the suspension is essentially all sedimented within a few
millimetres, i.e., colloids do not exhibit a measurable barometric
distribution in a 10 cm cuvette (contrast with molecules, where h_g
is astronomical). For 5 nm polystyrene beads (ρ_p = 1050, Δρ = 50):

    V = (4/3)π(2.5×10⁻⁹)³ ≈ 6.5×10⁻²⁶ m³
    m_eff = 6.5×10⁻²⁶ × 50 ≈ 3.3×10⁻²⁴ kg
    h_g = 4.1×10⁻²¹/(3.3×10⁻²⁴ × 9.81) ≈ 1.3×10² m

so small low-density beads are effectively neutrally buoyant —
neither sedimenting nor showing a gradient — which is precisely the
size/density window where colloids behave like "large molecules"
(used for sedimentation-equilibrium molecular-weight measurement of
macromolecules in the analytical ultracentrifuge, D025 cross-ref).
Centrifugation simply rescales g: at ω = 4000 rad s⁻¹ and r = 0.1 m
the effective acceleration is ω²r ≈ 1.6×10⁶ m s⁻² (~1.6×10⁵ g),
shrinking h_g for the silica bead to ~5×10⁻⁹ m — complete pelleting,
which is why differential centrifugation fractionates colloids by
size and density (established; §11.19 for Stokes settling in the
creeping-flow regime).

### 12.31 Worked example — Richardson–Zaki hindered settling

A settling particle at volume fraction φ moves slower than its
Stokes velocity u₀ because it must displace neighbours. The
Richardson–Zaki correlation is

    u = u₀ (1 − φ)^n

with n ≈ 4.65 for particle Reynolds number Re_t < 0.2 (the usual
colloidal regime; n decreases toward ~2.4 at Re ~ 10⁵, flag).
For u₀ = 1.0 mm s⁻¹ (a 1 µm silica bead):

    φ = 0.10 → u = 1.0 × (0.90)^4.65 ≈ 0.61 mm s⁻¹
    φ = 0.20 → u = 1.0 × (0.80)^4.65 ≈ 0.35 mm s⁻¹
    φ = 0.30 → u = 1.0 × (0.70)^4.65 ≈ 0.18 mm s⁻¹
    φ = 0.40 → u = 1.0 × (0.60)^4.65 ≈ 0.09 mm s⁻¹

Settling is already halved at φ ≈ 0.14 and drops by an order of
magnitude by φ ≈ 0.4 — a much stronger φ-dependence than the naive
(1−φ) volume-availability argument would give. The exponent n encodes
how return flow through the suspension couples to settling: n ≈ 4.65
corresponds to a lubrication-dominated back-flow field for spheres
(established correlation; Buongiorno's more recent analysis derives
n from first principles and gives n ≈ 5 for hard spheres). The
practical consequence for centrifugation and thickener design: a
slurry at φ = 0.4 takes ~10× longer to clarify than the same
particles at infinite dilution, which is why thickeners are sized
for the *concentrated* underflow, not the feed (D036/D041 cross-refs).

### 12.32 Worked example — van der Waals adhesion vs particle weight

For a sphere of radius R near a flat surface at separation h, the
Derjaguin approximation gives the van der Waals force

    F_ad = A_H R/(6h²)

(with A_H the Hamaker constant). Take a 1 µm-radius silica probe
(R = 10⁻⁶ m, A_H ≈ 1×10⁻²⁰ J for silica–water–silica) at molecular
contact h₀ ≈ 0.3 nm:

    F_ad = 10⁻²⁰×10⁻⁶/(6×9×10⁻²⁰) ≈ 1.9×10⁻⁸ N ≈ 20 nN

Its weight is W = (4/3)πR³ρg = 4.19×10⁻¹⁸×2000×9.81 ≈ 8×10⁻¹⁴ N —
adhesion exceeds weight by a factor ~2×10⁵. Even a 100× smaller
particle (R = 100 nm) still adheres ~10³× more strongly than its
weight, because F_ad ∝ R while W ∝ R³. This is why colloidal
particles never "fall off" surfaces they touch — dust on glass,
deposits on AFM tips, and irreversible fouling of membranes are all
the same force balance (established; D058 Derjaguin cross-ref). The
force also decays only as 1/h², so at h = 10 nm it is still
~2×10⁻¹¹ N — versus the thermal force scale kT/h ≈ 4×10⁻¹³ N, a
factor ~40× — so adhesion still wins at nanometre separations and
surfaces must be *chemically* repulsive (surface charge, grafted
brush, hydration layer) rather than merely clean to prevent fouling.

### 12.33 Worked example — Stern-layer capacitance and the ψ₀–ψ_d drop

The compact (Stern) layer acts as a parallel-plate capacitor between
the surface and the diffuse layer:

    σ = C_Stern (ψ₀ − ψ_d),   C_Stern = ε_water/d_Stern

For a 1:1 electrolyte with hydrated counterion radius giving
d_Stern ≈ 0.3 nm and ε_r = 78.5 (ε = 6.9×10⁻¹⁰ F m⁻¹):

    C_Stern = 6.9×10⁻¹⁰/3×10⁻¹⁰ ≈ 2.3 F m⁻²

A surface charge σ = 0.05 C m⁻² (typical for silica at pH 7–9,
order 1 charge per ~3 nm²) then requires

    ψ₀ − ψ_d = σ/C = 0.05/2.3 ≈ 22 mV

dropped across the Stern layer — so if the diffuse-layer potential
ψ_d is 60 mV (the value that enters DLVO and zeta-potential
relations, §12.15/12.16), the bare surface potential ψ₀ ≈ 82 mV.
The point is conceptual as much as numerical: electrokinetic
measurements probe ψ_d, not ψ₀, and the Stern capacitance is what
translates between them; specifically adsorbed counterions (inner-
Helmholtz ions) reduce ψ_d disproportionately, which is the charge-
regulation mechanism behind specific-ion (Hofmeister) effects on
colloid stability (§12.25 cross-ref). The capacitance picture also
bounds the maximum surface charge: at ψ₀ − ψ_d ~ 0.3 V the Stern
layer approaches dielectric breakdown of the hydration shell —
relevant to electroporation and electrostatic spraying limits
(D023/D028 cross-refs).

### 12.34 Worked example — Debye length design table for double-layer interactions

The Debye length κ⁻¹ = 0.304/√I(nm) for a 1:1 electrolyte at 25 °C
sets the range of electrostatic stabilization. Tabulating the
interaction range against salinity:

    I = 10⁻⁴ M → κ⁻¹ ≈ 30 nm
    I = 10⁻³ M → κ⁻¹ ≈ 9.6 nm
    I = 10⁻² M → κ⁻¹ ≈ 3.0 nm
    I = 10⁻¹ M → κ⁻¹ ≈ 0.96 nm
    I = 1 M    → κ⁻¹ ≈ 0.30 nm

Two consequences follow quantitatively. First, the range over which
two surfaces "feel" each other electrostatically is ~κ⁻¹: at
I = 10⁻³ M double layers overlap at separations ~10 nm — comparable
to steric brush lengths (§12.12) — while at I = 0.1 M the
interaction is essentially contact-range only, so stability must
come from steric or hydration forces. Second, the same κ enters
CCC scaling (§12.25): since the barrier height depends on
ζ² e^{−κh} evaluated at h ~ κ⁻¹, modest salt additions collapse the
barrier exponentially — a tenfold increase in I shrinks κ⁻¹ by
√10 ≈ 3.2 and multiplies the required particle separation for
stability accordingly. This is why "add salt to break an emulsion"
works: 0.1 M NaCl compresses double layers below the surfactant
layer thickness and lets van der Waals attraction win. Design rule
of thumb (established): electrostatic stabilization is reliable only
for I ≲ 10⁻² M unless |ζ| > ~50 mV (D058 DDL cross-ref).

### 12.35 Worked example — hard-sphere virial pressure of a colloidal dispersion

The osmotic pressure of a colloidal dispersion has the same virial
structure as any solution (§12.13 treated the resummed
Carnahan–Starling form). Truncating at second order,

    Π/(nkT) = 1 + 4φ + 10φ² + …

for hard spheres — the coefficient 4 is the excluded-volume ratio
(two spheres of radius a exclude a sphere of radius 2a, volume ratio
8, halved by the pair counting → B₂ = 4v_particle). At φ = 0.05:

    Π/(nkT) ≈ 1 + 0.20 + 0.025 = 1.225

so a 5 % solids dispersion already has ~23 % excess osmotic pressure
over ideal — the quantity measured by membrane osmometry or
sedimentation-equilibrium methods to obtain the second virial
coefficient of proteins and nanoparticles (D056/D025 cross-refs).
The series diverges as φ → 0.64 (random close packing), and the
Carnahan–Starling resummation of §12.13 reproduces this: at φ = 0.3
it gives Z ≈ 4.0 while the truncated virial gives
1 + 1.2 + 0.9 + (higher terms neglected) — an underestimate, which
is why the CS form is used beyond φ ≈ 0.1. The practical reading:
"colloid osmotic pressure" is the mechanism behind depletion
attraction (§12.21 — adding nonadsorbing polymer raises the effective
φ of the solvent and squeezes particles together) and the reason
crowded cellular interiors behave as glasses at volume fractions far
below random close packing (D031/D032 cross-refs).

## 13. Structure–property relationships

- Particle size distribution controls optical properties: Rayleigh
  scattering (∝ a⁶) for a << λ gives strong wavelength dependence; larger
  particles give Mie scattering and turbidity. Gold sols are ruby-red
  because of plasmon absorption near ~520 nm (size-dependent, established).
- Surface chemistry (charge, grafted polymer) controls stability lifetime
  more than bulk composition — the same particles can be stable for years
  or coagulate in seconds.
- Rheology: at low φ suspensions are Newtonian; above φ ≈ 0.1–0.3 they
  shear-thin; yield stress appears for attractive networks — see D060.
- Ionic strength tunes Debye length and thus the stability window; this is
  why colloids are "salt-sensitive" (Hofmeister ordering applies, D056).

## 14. Applications

- Paints, inks, coatings, ceramic processing (slip casting).
- Food emulsions (mayonnaise, ice cream), pharma formulations, drug
  delivery nanocarriers.
- Water treatment: coagulation/flocculation with alum/ferric salts;
  D080 cross-ref.
- Enhanced oil recovery (polymer/surfactant flooding).
- Biological: blood (protein + cells), milk, aerosol transmission of
  pathogens.
- Pickering emulsions (solid-particle stabilization).

## 15. Safety

- Colloidal metal sols (e.g., Au, Ag nanoparticles) can be skin sensitizers;
  nanoparticle aerosol handling requires ventilation/respiratory protection.
- Surfactant concentrates are irritants; SDS handling per SDS. No synthesis
  procedures for hazardous materials are given here.

## 16. Frontier research

- Active colloids (Janus particles, self-propelled), colloidal molecules.
- Patchy particles and valence-limited assembly; DNA-programmable colloids.
- Non-DLVO forces measured directly by AFM (hydration, hydrophobic).
- In-situ SAXS/WAXS during shear and drying of colloidal films.
- Machine-learning interatomic potentials for colloid–solvent interfaces.

## 17. Cross-disciplinary links

- D056 solution thermodynamics (activities in the medium); D058 surface
  chemistry; D059 adsorption; D060 rheology; D029 catalysis surfaces;
  D037 polymers; D080 water treatment; D031 biochemistry.

## 18. Glossary

- Colloid: dispersion with dispersed-phase dimension ~1 nm–1 µm.
- DLVO theory: Derjaguin–Landau–Verwey–Overbeek electrostatic+vdW model.
- Debye length κ⁻¹: electrostatic screening length in electrolyte.
- Hamaker constant A_H: vdW interaction strength parameter (J).
- Zeta potential ζ: electrokinetic surface potential (V).
- Critical coagulation concentration CCC: electrolyte conc. for rapid
  coagulation.
- Ostwald ripening: growth of large particles at expense of small ones.
- Creaming: gravitational separation in emulsions.
- Steric stabilization: polymer-layer repulsion.
- Depletion flocculation: polymer-induced attraction between particles.
- Pickering emulsion: emulsion stabilized by solid particles.
- Percolation/gel point: network connectivity threshold.
- Lyophilic/lyophobic: solvent-loving/disliking colloid.
- Bancroft's rule: continuous phase = phase preferentially wetted by
  emulsifier.
- Smoluchowski coagulation: diffusion-limited aggregation kinetics.
- HLB: hydrophilic–lipophilic balance scale for surfactants.

## 19. Major equations summary

| Quantity | Equation |
|----------|----------|
| Debye length | κ² = 2N_A e²·1000·I/(ε₀ε_r k_BT) |
| Electrostatic repulsion | V_el ∝ tanh²(zeψ₀/4k_BT) e^{−κh} |
| vdW attraction | V_vdW ≈ −A_H a/(12h) |
| Stokes creaming | v = 2a²Δρg/(9η) |
| Smoluchowski coagulation | k_fast = 8k_BT/(3η) |
| Zeta (Smoluchowski) | u_E = ε_rε₀ζ/η |
| Einstein viscosity | η = η₀(1+2.5φ) |
| Hard-sphere EOS | Z = (1+φ+φ²−φ³)/(1−φ)³ |
| Flory–Rehner swelling | ln(1−φ₂)+φ₂+χφ₂²+(V₁ν_e/V_m)(φ₂^{1/3}−φ₂/2)=0 |
| Kelvin solubility | ln(c/c₀) = 2γV_m/(rRT) |
| Colloid osmotic | Π = cRT/M (ideal) |
| Asakura–Oosawa | V_dep(h) attraction for h < 2R_g |

## 20. Bibliography (canonical sources)

- Russel, W. B., Saville, D. A. & Schowalter, W. R. (1989), Colloidal
  Dispersions — standard text.
- Hunter, R. J. (2001), Zeta Potential in Colloid Science.
- Lyklema, J. (1991–2005), Fundamentals of Interface and Colloid Science,
  5 vols.
- Israelachvili, J. N. (2011), Intermolecular and Surface Forces, 3rd ed.
- Overbeek, J. Th. G. — DLVO reviews.
- Asakura, S. & Oosawa, F. (1958), J. Polym. Sci. 33, 183 — depletion.
- Faraday, M. (1857), Phil. Trans. R. Soc. — gold sols.
- Schulze, H. (1899), Z. Phys. Chem. — coagulation rule (unverified year).
