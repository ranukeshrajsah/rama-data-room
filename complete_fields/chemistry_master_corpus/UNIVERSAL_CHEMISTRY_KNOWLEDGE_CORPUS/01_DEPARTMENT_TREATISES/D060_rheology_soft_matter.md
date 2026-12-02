---
title: "D060 — Rheology and Soft Matter"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/01_DEPARTMENT_TREATISES/D060_rheology_soft_matter.md
document_type: document
last_reviewed: 2026-11-24
---
# D060 — Rheology and Soft Matter
- Domain ID: D060
- Department: XII — Solutions, Interfaces and Colloidal Systems
- Version: 0.4
- Created: 2026-11-24
- Updated: 2026-11-24 (v0.4 expansion: Rayleigh–Plateau jet breakup,
  Oh/We droplet-impact regimes, yield-stress capillary rise,
  Dahlquist tack criterion, granular μ(I) rheology)
- Authoring agent: L
- Status: draft
- Cross-references: D037, D038, D052, D056, D057, D058, D059, D071, D097

## 1. Definition and scope

Rheology is the study of deformation and flow of matter. Soft matter sits at
the boundary between simple fluids and crystalline solids: colloids,
polymers, surfactant mesophases, liquid crystals, gels, foams, biological
tissues, and granular materials. The field unifies continuum mechanics,
statistical mechanics, and materials science to predict flow behavior,
processability, and structure formation.

## 2. Historical development

- Newton (1687) defined viscosity for simple fluids; Poiseuille (1840s)
  studied capillary flow; Couette developed concentric-cylinder shear
  (1888–1890).
- Bingham (1922) identified yield-stress plastics; Ostwald and de Waele
  described power-law shear thinning (1925–1926).
- Maxwell (1867) introduced viscoelasticity; Kelvin/Voigt models followed.
- Debye proposed light scattering for polymer size (1944); Zimm formalized
  Zimm plots (1948).
- de Gennes developed polymer physics theory (scaling, reptation) in the
  1970s; Doi–Edwards theory of polymer dynamics (1986).
- Soft matter as a field was crystallized by de Gennes' Nobel lecture
  (1991) and the term popularized in the 1990s.
- Modern: microfluidic rheometry, particle-tracking microrheology,
  fast confocal/optical tweezers, X-ray photon correlation spectroscopy.

## 3. Fundamental concepts

### 3.1 Stress and strain
- Shear stress τ (Pa = N m⁻²) and shear rate γ̇ (s⁻¹): for simple shear
  flow τ = η γ̇ for Newtonian fluids.
- Viscosity η (Pa·s); kinematic viscosity ν = η/ρ (m² s⁻¹).
- Normal stress differences N₁ = σ₁₁ − σ₂₂, N₂ = σ₂₂ − σ₃₃ arise in
  viscoelastic fluids under shear; N₁ > 0 for most polymer melts.
- Extensional viscosity η_E = σ_E/ε̇ relevant in fiber spinning and
  filament stretching (Trouton ratio η_E/η ≈ 3 for Newtonian).

### 3.2 Flow regimes
- Laminar vs turbulent flow: Reynolds number Re = ρ v L / η;
  Re < ~2000–4000 laminar (geometry-dependent); transition in pipes
  ~2300 (classical result).
- Weissenberg number Wi = λ γ̇ (λ = relaxation time): Wi ~ 1 marks onset
  of elastic effects; Wi >> 1 elastic-dominated.
- Deborah number De = λ/t_obs: De >> 1 solid-like, De << 1 fluid-like.
- Peclet number Pe = γ̇ a²/D relates shear to diffusion — relevant for
  colloids (Pe >> 1 shear dominates Brownian).

### 3.3 Newtonian fluids
- τ = η γ̇ with η constant; examples: water (η ≈ 1.0 mPa·s at 20 °C),
  simple organic solvents, dilute gases; gases obey η ∝ T^{~0.7}.
- Einstein relation for dilute suspensions of hard spheres:
  η = η₀(1 + 2.5 φ) (Einstein 1906/1911; φ = volume fraction).
- Higher-order Batchelor correction: η/η₀ ≈ 1 + 2.5φ + 6.2φ² for hard
  spheres at low φ (unverified coefficient; ~6.2 commonly cited).

## 4. Non-Newtonian flow models

### 4.1 Shear-thinning (pseudoplastic)
- Power law (Ostwald–de Waele): τ = K γ̇^n with n < 1;
  apparent viscosity η_app = K γ̇^{n−1}. K = consistency index (Pa·s^n),
  n = flow index (dimensionless).
- Carreau model (better high/low shear limits):

    η(γ̇) = η_∞ + (η₀ − η_∞) / [1 + (λ γ̇)²]^{(1−n)/2}

- Cross model: η = η_∞ + (η₀ − η_∞)/(1 + (λ γ̇)^m).

### 4.2 Shear-thickening (dilatant)
- τ = K γ̇^n with n > 1; η_app increases with γ̇.
- Mechanism: shear-induced formation of hydroclusters/jamming in dense
  suspensions (e.g., concentrated cornstarch-water ~45–50 wt%, "oobleck");
  discontinuous shear thickening (DST) is a jamming transition — current
  research frontier.
- Wyart–Cates model: viscosity divergence at jamming fraction φ_J that
  increases with stress.

### 4.3 Bingham plastic / Herschel–Bulkley
- Bingham: τ = τ_y + η_p γ̇ for τ > τ_y; no flow below yield stress τ_y.
- Herschel–Bulkley: τ = τ_y + K γ̇^n — most general practical model.
- Yield stress is rate-independent but may be thixotropic (time-dependent);
  true yield stress vs apparent yield stress distinction is debated
  (see §11).

### 4.4 Viscoelastic models
- Maxwell model (series spring–dashpot): relaxation modulus
  G(t) = G₀ exp(−t/λ); steady shear viscosity η = G₀ λ; predicts stress
  relaxation but no yield stress.
- Kelvin–Voigt model (parallel): creep compliance J(t) = (1/G)(1 − exp(−t/λ));
  no stress relaxation.
- Standard linear solid (Zener): spring + Maxwell arm in parallel —
  captures both relaxation and equilibrium elasticity.
- Generalized Maxwell model: sum of Maxwell elements — fits G*(ω) spectra:

    G*(ω) = G_e + Σ_i G_i (iωλ_i)/(1 + iωλ_i)

  with storage modulus G′ = G_e + Σ G_i (ωλ_i)²/(1+(ωλ_i)²) and
  loss modulus G″ = Σ G_i ωλ_i/(1+(ωλ_i)²).

### 4.5 Dimensionless groups in flow
- Deborah/Weissenberg as above; Brinkman number Br = η γ̇² L²/k
  (viscous heating vs conduction); Taylor number for rotating flows.

## 5. Colloid and suspension rheology (D057 bridge)

- Einstein–Batchelor as above; concentrated suspensions require
  Krieger–Dougherty equation:

    η = η₀ (1 − φ/φ_m)^{−[η] φ_m}

  where [η] ≈ 2.5 intrinsic viscosity, φ_m ≈ 0.58–0.64 maximum packing.
- Yield stress in attractive colloidal gels: percolated network; yield
  stress scales with bond strength × bond density (e.g., τ_y ∝ φ²·U_bond
  for short-range attractions — approximate scaling).
- Thixotropy: time-dependent viscosity decrease under shear (structural
  breakdown), recovery at rest; modeled by structural parameter λ:
  dλ/dt = −(λ − λ_eq)/t_shear + recovery term (Houska/ Moore models).
- Shear banding: inhomogeneous flow at high stress; relevant in wormlike
  micelles, emulsions, and yield-stress fluids.
- Microrheology: probe-particle tracking (diffusing-wave spectroscopy,
  particle-tracking microrheology PTM) extracts G*(ω) at microscale.

## 6. Polymer rheology (D037 bridge)

- Rouse model: unentangled polymer melt, relaxation spectrum
  τ_p ∝ N² p² (p mode index); predicts η ∝ M².
- Reptation (Doi–Edwards): entangled melt, tube model; η ∝ M^3.4
  (empirical, close to reptation prediction M³); longest relaxation
  τ_d ∝ M³.4.
- Shear thinning in polymer melts: η ~ γ̇^{−2/3} at high shear
  (approximate scaling); normal stress differences N₁ ∝ γ̇² at low shear.
- Cox–Merz rule: steady-shear viscosity vs complex viscosity η*(ω)
  superpose: η(γ̇) ≈ |η*(ω)| at γ̇ = ω — empirical but useful for
  entangled melts (fails for yield-stress fluids and some colloids).
- Tube model gives plateau modulus G_N⁰ ∝ ρRT/M_e where M_e is
  entanglement molecular weight; rubber elasticity G ≈ ρRT/M_c for
  crosslinked networks (phantom model; front factor debated).

## 7. Soft matter phases

- Liquid crystals: nematic (director n, order parameter S = ⟨P₂(cosθ)⟩),
  smectic (layered), cholesteric (helical); Leslie–Ericksen continuum
  theory for flow-aligned nematics; Ericksen number Er = η U L/(K) ratio
  of viscous to elastic torques.
- Block copolymers: microphase separation into lamellar, cylindrical,
  spherical domains; order–disorder transition (χN ≈ 10.5 for symmetric
  diblock — mean-field result); applications in lithography (D038).
- Surfactant phases: micelles → hexagonal → cubic → lamellar as
  concentration/salt increases; phase diagrams depend on packing
  parameter P = v/(a₀ l_c) (see D057).
- Gels: percolation networks; Flory–Rehner swelling theory (D057);
  gelation kinetics by Flory–Stockmayer statistics.
- Granular materials: jammed, yield-stress-like; not covered by
  continuum rheology without care — discrete element methods needed.

## 8. Experimental methods

- Rotational rheometers: cone-and-plate, parallel-plate, Couette;
  controlled stress or controlled rate; temperature control.
- Capillary rheometers (Rabinowitsch–Mooney correction for non-Newtonian
  capillary flow: true wall shear rate γ̇_w = (3n+1)/(4n) · 8V/D apparent).
- Extensional rheometry: capillary breakup extensional rheometry (CaBER),
  filament stretching devices (FiSER, ROJER).
- Microrheology: optical tweezers, magnetic tweezers, DWS, PTM, AFM-based
  nanoindentation.
- Rheo-optics: flow birefringence, small-angle scattering under shear
  (SAXS rheology, rheo-SANS) for structure–flow coupling.
- Interfacial rheology: pendant drop, double-wall ring, magnetic needle
  for surfactant-laden interfaces.

## 9. Quantitative treatment

- Hagen–Poiseuille (Newtonian pipe flow): Q = πR⁴ΔP/(8ηL);
  wall shear rate γ̇_w = 4Q/(πR³); pressure drop ΔP = 8ηLQ/(πR⁴).
- Rabinowitsch–Mooney: true wall shear rate for power-law fluid:
  γ̇_w,true = (3n+1)/(4n) · γ̇_w,apparent with n = d ln τ_w/d ln γ̇_w,apparent.
- Bingham pipe flow: plug radius r_p = τ_y R/τ_w; Q = πR³τ_w/(4η_p)·
  [1 − (4/3)(τ_y/τ_w) + (1/3)(τ_y/τ_w)⁴] (exact solution).
- Carreau number Cu = λ γ̇ and Weissenberg Wi = λ γ̇ control
  shear-thinning onset.
- Trouton ratio: η_E/η = 3 Newtonian; η_E/η >> 3 indicates elasticity
  (extensional strain hardening in polymer melts).
- Cox–Merz: η(γ̇) = |η*(γ̇)| approximation.
- Cox number for Brownian vs hydrodynamic: Pe = 6πη a³ γ̇/(k_BT).

### 9.1 Worked example — Hagen–Poiseuille flow with Rabinowitsch–Mooney correction

Water (η = 1.00×10⁻³ Pa·s) through a capillary of radius R = 0.50 mm and
length L = 0.10 m under ΔP = 2.0 kPa:

    Q = πR⁴ΔP/(8ηL) = π(6.25×10⁻¹⁴)(2000)/(8×10⁻³×0.10)
      ≈ 4.9×10⁻⁷ m³ s⁻¹ ≈ 0.49 mL s⁻¹

    γ̇_w,app = 4Q/(πR³) = 5000 s⁻¹
    τ_w = ΔP·R/(2L) = 2000 × 5×10⁻⁴/0.20 = 5.0 Pa
    check: η = τ_w/γ̇_w = 5.0/5000 = 1.0×10⁻³ Pa·s ✓

For a power-law fluid with n = 0.5 in the same tube, the Rabinowitsch–
Mooney correction gives the true wall shear rate:

    γ̇_w,true = [(3n + 1)/(4n)]·γ̇_w,app = (2.5/2.0)·5000 = 6250 s⁻¹

The correction is essential: using the apparent rate underestimates
shear rate by 20% for n = 0.5, and by more for strongly shear-thinning
fluids (n → 0.3 gives factor (1.9/1.2) ≈ 1.58).

### 9.2 Worked example — evaluating a Carreau fluid

Polymer melt parameters: η₀ = 100 Pa·s, η∞ = 1 Pa·s, λ = 0.10 s,
n = 0.5. Then η(γ̇) = 1 + 99/[1 + (0.1 γ̇)²]^{0.25}.

    γ̇ = 10 s⁻¹:  (λγ̇)² = 1 → η = 1 + 99/2^{0.25} = 1 + 99/1.189
                 ≈ 84.3 Pa·s
    γ̇ = 1000 s⁻¹: (λγ̇)² = 10⁴ → (1+10⁴)^{0.25} ≈ 10 →
                 η ≈ 1 + 9.9 ≈ 10.9 Pa·s

The zero-shear plateau η₀ holds for λγ̇ << 1 (γ̇ << 10 s⁻¹); the high-
shear power-law regime η ≈ η∞ + (η₀−η∞)(λγ̇)^{n−1} = η∞ + 99(λγ̇)^{−0.5}
gives η ∝ γ̇^{−0.5} at intermediate rates — matching n = 0.5. Carreau
number Cu = λγ̇ = 1 at γ̇ = 10 s⁻¹ marks the onset of thinning.

### 9.3 Worked example — Maxwell model derivation and stress relaxation

Derivation. Let spring (modulus G) and dashpot (viscosity η) be in
series sharing stress τ. Spring strain γ_s = τ/G; dashpot strain rate
γ̇_d = τ/η; total shear rate γ̇ = d(γ_s + γ_d)/dt = γ̇_s + γ̇_d.
Substituting and differentiating τ = G(γ − γ_d):

    dτ/dt = G(γ̇ − τ/η) = Gγ̇ − τ/λ,   λ = η/G

    →  dτ/dt + τ/λ = Gγ̇      (Maxwell constitutive equation)

For a step strain γ₀ applied at t = 0 and held (γ̇ = 0):

    τ(t) = Gγ₀ exp(−t/λ)

Numbers: a polymer melt with η = 10 Pa·s and λ = 0.5 s gives
G = η/λ = 20 Pa. Apply γ₀ = 0.10:

    τ(0) = 2.0 Pa;  τ(1 s = 2λ) = 2.0·e^{−2} = 0.27 Pa (13.5% left);
    τ(2 s = 4λ) = 0.037 Pa

This single-exponential decay is why real melts need the generalized
Maxwell model (§4.4): a spectrum of λ_i spanning molecular to
entanglement timescales fits G*(ω) across decades of frequency.

### 9.4 Worked example — Krieger–Dougherty vs Einstein at φ = 0.5

Monodisperse hard spheres at φ = 0.50, maximum packing φ_m = 0.63,
intrinsic viscosity [η] = 2.5:

    η/η₀ = (1 − φ/φ_m)^{−[η]φ_m} = (1 − 0.794)^{−1.575}
         = (0.206)^{−1.575}

ln(0.206) = −1.580 → exponent = (−1.575)(−1.580) = 2.49 → η/η₀ ≈ 12.0.

Einstein's dilute result gives only 1 + 2.5(0.5) = 2.25 — off by a
factor of ~5. The divergence as φ → φ_m is the signature of
hydrodynamic crowding; at φ = 0.55 the same formula gives
(1 − 0.873)^{−1.575} = (0.127)^{−1.575} ≈ 28 η₀. Practical caution:
φ_m is empirical (0.58–0.64 for spheres, lower for rods where
[η] and φ_m both change), and attractive particles gel far below φ_m
(§5).

### 9.5 Worked example — WLF shift factor

Polystyrene, T_g ≈ 100 °C = 373 K; universal constants C₁ = 17.44,
C₂ = 51.6 K (polymer-specific values differ — treat as approximate).

At T = 150 °C (T − T_g = 50 K):

    log a_T = −17.44(50)/(51.6 + 50) = −872/101.6 = −8.58
    a_T ≈ 2.6×10⁻⁹

Viscosity nine orders of magnitude below its Tg value — which is why
polystyrene must be processed ~50–100 °C above T_g and why it is a
rigid glass at room temperature. At T = T_g + 25 K:
log a_T = −17.44(25)/76.6 = −5.69 → a_T ≈ 2×10⁻⁶. The WLF form
replaces Arrhenius η = Ae^{E_a/RT} near T_g because the apparent
activation energy diverges as T → T_g (unlike Arrhenius, which would
predict a finite slope).

### 9.6 Worked example — Herschel–Bulkley drilling mud

A yield-stress fluid: τ_y = 5 Pa, K = 0.5 Pa·s^n, n = 0.6. At
γ̇ = 10 s⁻¹:

    τ = 5 + 0.5(10)^{0.6} = 5 + 0.5(3.98) = 6.99 Pa
    η_app = τ/γ̇ = 0.70 Pa·s

Below τ_y = 5 Pa the material does not flow — this is what keeps cuttings
suspended in a drilling mud at rest yet allows pumping at high shear.
In a pipe of radius R, flow begins only where wall stress exceeds τ_y;
the plug radius r_p = τ_y R/τ_w (§9 Bingham result) means the central
core moves as a solid plug — measurable by ultrasound Doppler or
particle tracking in model fluids.

### 9.7 Derivation sketch — reptation scaling for entangled melts

In the Doi–Edwards tube model, an entangled chain of N monomers
confined to a tube of diameter a (set by the entanglement mesh)
undergoes one-dimensional diffusion along its own contour. The chain
must diffuse a distance ~L = Na·(a/N_e-ish scaling) to escape the
original tube; since Rouse diffusion along the tube gives
D_c ∝ 1/N² and the escape distance is ∝ N, the reptation time and
diffusion coefficient scale as

    τ_d ∝ N³,   D_rep ∝ 1/N,   η ∝ τ_d × (elastic modulus ∝ ρ/N_e)
              →  η ∝ N^{3.4} (experimentally 3.4; pure reptation gives 3.0)

The exponent 3.4 rather than 3.0 is attributed to contour-length
fluctuations and constraint release — established corrections, not
controversy. The tube model also gives the plateau modulus
G_N⁰ ≈ ρRT/M_e, which for a typical polycarbonate (M_e ≈ 1500 g mol⁻¹,
ρ ≈ 1200 kg m⁻³) gives G_N⁰ ≈ 1200×8.314×298/1.5 ≈ 2.0×10⁶ Pa ≈
2 MPa — the right order for engineering estimates of melt elasticity
(unverified for the specific polymer; illustrative).

### 9.8 Worked example — rubber elasticity modulus from crosslink density

Phantom-network rubber elasticity: G ≈ ν_e k_B T per unit volume, with
ν_e the number density of elastically effective strands. For a PDMS
gel with ν_e = 80 mol m⁻³ of strands at 298 K:

    G = ν_e R T = 80 × 8.314 × 298 ≈ 198 kPa ≈ 0.20 MPa

A shear modulus of ~0.2 MPa is typical of soft silicone gels — the
estimate is within a factor of ~2 of measured values because the
phantom model omits the front factor (≈ (1 − 2/f) corrections) and
trapped entanglements (D037 cross-ref). Swelling equilibrium is then
set by Flory–Rehner (D057 §8): the elastic retractive term balances
mixing; a good solvent (low χ) swells the gel until φ₂ rises enough
that the elastic penalty counters the mixing gain. This is why gel
modulus is set at synthesis (ν_e fixed by crosslinker ratio) while
swollen stiffness also depends on solvent quality.

### 9.9 Worked example — Carothers gel point for a real formulation

Consider a step-growth network from 3 mol of glycerol (f = 3) and
2 mol of a difunctional acid (f = 2), stoichiometrically balanced in
functional groups: glycerol groups = 9, acid groups = 4 — imbalanced,
so use f_avg weighted by functional groups only if r = 1; with
imbalance the effective p_c rises. For the balanced case, take instead
3 mol glycerol (9 OH) + 4.5 mol diacid (9 COOH):

    f_avg = (3×3 + 4.5×2)/7.5 = 18/7.5 = 2.4
    p_c = 2/f_avg = 0.833

→ gel at ~83% conversion of functional groups. In practice, stoichiometric
imbalance r ≠ 1 modifies this to p_c ≈ 1/√r-type corrections (Carothers'
full formula p_c = 2/(f_avg) only for r = 1; for r < 1 the gel point
shifts to p = 1/√(r f(f−1))-type expressions — see Flory's treatment;
flag as needing the full formula for imbalanced recipes). This is why
formulators add slight excess of one monomer to delay gelation for
processing, or use off-stoichiometry to tune final crosslink density.

### 9.10 Worked example — drop breakup and the capillary number

A Newtonian oil drop (radius R = 100 µm) in a shear flow of a
continuous phase (η_c = 0.10 Pa·s) with interfacial tension
γ = 30 mN m⁻¹ breaks up when the capillary number exceeds a critical
value Ca_crit ≈ 0.3–0.5 for clean Newtonian interfaces (order of
magnitude; depends on viscosity ratio λ = η_d/η_c):

    Ca = η_c γ̇ R/γ  →  γ̇_crit = Ca_crit·γ/(η_c R)
                   = 0.5 × 0.030/(0.10 × 1.0×10⁻⁴) = 1500 s⁻¹

Above ~1500 s⁻¹ the drop deforms and bursts into smaller drops —
the basis of high-pressure homogenization, where γ̇ ~ 10⁵–10⁶ s⁻¹
produces sub-micron emulsions. Surfactants lower γ and raise the
Marangoni stress that resists deformation, increasing the effective
Ca_crit — which is why emulsifier choice controls droplet size
distribution, not just stability (D058/D057 cross-refs).

### 9.11 Worked example — Trouton ratio flags extensional strain hardening

For a polymer melt measured at γ̇ = 1 s⁻¹ with shear viscosity
η = 1000 Pa·s, filament-stretching extensional rheometry gives an
extensional viscosity η_E = 6×10⁶ Pa·s. The Trouton ratio:

    Tr = η_E/η = 6×10⁶/1×10³ = 6000  >>  3 (Newtonian)

— dramatic strain hardening from stretch-induced crystallization or
chain alignment (typical of high-M_w polyolefins and PET melts;
qualitative). For a Newtonian fluid Tr = 3 exactly; for unentangled
polymer solutions Tr ≈ 3–10. This is why CaBER (capillary breakup
extensional rheometry) — measuring the thinning rate of a liquid
bridge, where the elastic stress from stretched chains resists
capillary pinch-off — is the method of choice for detecting elasticity
in dilute polymer solutions where shear rheology shows almost nothing.

### 9.12 Worked example — Peclet number: shear vs Brownian for colloids

A 200 nm-radius particle (a = 2×10⁻⁷ m) in water (η = 10⁻³ Pa·s) under
shear γ̇ = 100 s⁻¹:

    Pe = 6πηa³γ̇/(k_BT)
       = 6π(10⁻³)(8×10⁻²¹)(100)/(4.11×10⁻²¹)
       ≈ 1.5×10⁻¹⁹/4.11×10⁻²¹ ≈ 37

Pe >> 1 → hydrodynamic forces dominate Brownian motion: the particle
follows streamlines and shear-induced structure (lanes, strings)
forms — the origin of shear thinning/thickening in dense suspensions
(§5). For the same particle at γ̇ = 0.01 s⁻¹, Pe ≈ 4 → Brownian
equilibrium is only weakly perturbed. Pe ~ 1 defines the crossover
shear rate γ̇* = k_BT/(6πηa³) ≈ 0.011 s⁻¹ for this particle — a useful
rule for estimating when colloidal suspensions become shear-sensitive.

### 9.13 Worked example — single-mode Maxwell under oscillatory shear

For a Maxwell fluid with G = 20 Pa and λ = 0.5 s under small-amplitude
oscillatory shear γ(t) = γ₀ sin ωt, the complex modulus is

    G*(ω) = iωη/(1 + iωλ) = G(iωλ)/(1 + iωλ)

so G′(ω) = G(ωλ)²/[1 + (ωλ)²] and G″(ω) = G(ωλ)/[1 + (ωλ)²].

At ωλ = 1 (ω = 2 rad s⁻¹): G′ = G″ = 20/2 = 10 Pa — the crossover
where elastic and viscous contributions are equal (tan δ = 1), the
operational definition of the relaxation time λ = 1/ω_c.

    ωλ = 0.1 (ω = 0.2):  G′ ≈ 20·0.01/1.01 ≈ 0.2 Pa,  G″ ≈ 2.0 Pa
                        → liquid-like (G″ >> G′)
    ωλ = 10  (ω = 20):   G′ ≈ 20·100/101 ≈ 19.8 Pa, G″ ≈ 2.0 Pa
                        → solid-like (G′ ≈ G plateau)

Real soft materials show this crossover spread over decades of
frequency, which is why the generalized Maxwell model (sum over
λ_i, §4.4) is fitted to G′(ω), G″(ω) spectra rather than a single
λ — a nearly flat G′ plateau plus a G″ minimum is the signature of
an entangled polymer melt, while a low-frequency G′ upturn signals a
yield stress or gel.

### 9.14 Worked example — power-law fluid numbers

A shear-thinning fluid τ = K γ̇ⁿ with K = 10 Pa·s^n, n = 0.5:

    γ̇ = 1 s⁻¹:   τ = 10 Pa,  η_app = τ/γ̇ = 10 Pa·s
    γ̇ = 100 s⁻¹: τ = 10·10 = 100 Pa, η_app = 1 Pa·s

Viscosity drops tenfold for a hundredfold shear increase — typical
of weakly structured fluids (dilute polymer solutions, some
surfactant phases). Note units: K carries Pa·s^n so that τ comes out
in Pa for any γ̇; this is why power-law fits must report n together
with K, never K alone. For n = 1 the model reduces to Newtonian with
η = K; for n < 1 apparent viscosity η_app = K γ̇^{n−1} diverges as
γ̇ → 0 — the unphysical low-shear divergence that the Carreau model
(§4.1) cures by introducing η₀.

### 9.15 Worked example — Bingham pipe flow with plug

Bingham plastic drilling mud: τ_y = 10 Pa, η_p = 0.05 Pa·s, in a pipe
R = 0.05 m, L = 10 m. At applied pressure gradient giving wall stress
τ_w = 40 Pa (i.e., ΔP = 2τ_w L/R = 16 kPa):

    plug radius r_p = τ_y R/τ_w = (10/40)(0.05) = 0.0125 m

The inner 12.5 mm of the 50 mm pipe moves as an unsheared plug; only
the annulus 12.5–50 mm shears. Flow rate from the exact Bingham
solution:

    Q = πR³τ_w/(4η_p) [1 − (4/3)(τ_y/τ_w) + (1/3)(τ_y/τ_w)⁴]
      = π(1.25×10⁻⁴)(40)/(0.20) [1 − 0.333 + 0.0021]
      ≈ 0.0785 × 0.669 ≈ 0.053 m³ s⁻¹

— a check that plug flow still transports large volumes because the
sheared annulus is thick. If τ_w < τ_y (ΔP < 4 kPa here), Q = 0: the
mud holds cuttings stationary — the entire basis of yield-stress
completion fluids in well construction (D072 cross-ref).

### 9.16 Worked example — Weissenberg number in polymer processing

A polyethylene melt has a characteristic relaxation time λ ≈ 0.5 s at
processing temperature. In an extrusion die the shear rate at the wall
is γ̇ ≈ 200 s⁻¹:

    Wi = λγ̇ = 0.5 × 200 = 100 >> 1

— deeply elastic regime: normal stresses are large, the melt exhibits
strong die swell (extrudate diameter > die diameter, up to ~50–100%
swell ratios for LDPE — order of magnitude), and melt fracture can
occur at high Wi ("sharkskin"/melt-tear defects). Reducing λ (higher
temperature, lower M_w, broader MWD) or γ̇ (larger die gap, slower
line speed) brings Wi toward ~1, the practical processing window.
Conversely, a Newtonian oil with λ ~ 10⁻⁶ s has Wi ~ 10⁻⁴ — purely
viscous, no die swell. This is why Wi, not Re, is the dimensionless
group that controls polymer melt behavior: Re measures inertia vs
viscosity, but elasticity is governed by the ratio of elastic to
flow timescales.

### 9.17 Worked example — Maxwell model: relaxation modulus and creep

The Maxwell model (spring G₀ in series with dashpot η) gives the
stress-relaxation modulus

    G(t) = G₀ exp(−t/λ),   λ = η/G₀

Take a dilute polymer solution with G₀ = 10 Pa and η = 1.0 Pa s →
λ = 0.1 s. After t = 1 s of relaxation:

    G(1 s) = 10·e^(−10) ≈ 4.5×10⁻⁴ Pa

— the elastic stress is essentially gone; the fluid has forgotten it
was ever deformed. The creep compliance of the same model is
J(t) = 1/G₀ + t/η: instantaneous elastic strain 1/G₀ = 0.1 Pa⁻¹,
then unbounded viscous flow. Real soft matter interpolates between
this and a solid: crosslinked gels show G(t) → G_e (equilibrium
modulus) rather than → 0, and polydisperse systems show a spectrum
of λ rather than one — the relaxation modulus of a polymer melt is
approximately a power law G(t) ~ t^(−n) over the entanglement
plateau, which is why single-mode Maxwell fits to SAOS data are only
ever a first approximation (flag).

For a chemically crosslinked gel (e.g., a 2 wt % polyacrylamide
gel, illustrative): G_e ≈ ν_e k_BT per strand; with ν_e ≈
10 mol m⁻³ strands, G_e ≈ 10 × 8.314 × 298 ≈ 25 kPa — measurable by
a simple parallel-plate rheometer and by the classical "gel falls
under gravity but does not flow" qualitative test. Creep of such a
gel under constant stress σ₀ shows J(t) rising to J_e = 1/G_e and
stopping — the defining experimental signature of a solid-like
soft material versus a viscoelastic liquid (established framework).

### 9.18 Worked example — Carreau model: shear-thinning viscosity

The Carreau equation interpolates between zero-shear viscosity η₀
and infinite-shear η∞:

    η(γ̇) = η∞ + (η₀ − η∞)(1 + (λγ̇)²)^{(n−1)/2}

Take a polymer solution with η₀ = 10 Pa s, η∞ = 0.01 Pa s,
λ = 0.5 s, n = 0.5 (illustrative but realistic for a semidilute
solution). At γ̇ = 10 s⁻¹: λγ̇ = 5, (1 + 25)^{−0.25} = 26^{−0.25}
≈ 0.44 → η ≈ 0.01 + 9.99 × 0.44 ≈ 4.4 Pa s. At γ̇ = 100 s⁻¹:
λγ̇ = 50, (2501)^{−0.25} ≈ 0.14 → η ≈ 1.4 Pa s. The ratio
η(10)/η(100) ≈ 3.1 ≈ 10^{1−n} = 10^{0.5} ≈ 3.2 — the power-law
regime η ∝ γ̇^{n−1} = γ̇^{−0.5} is already reached once λγ̇ >> 1.
This is why paints, blood, and polymer melts all "thin out" under
shear and why the zero-shear viscosity measured in a low-stress
rheometer can be 10–100× the value in a high-shear process — a
critical distinction when scaling lab measurements to plant
conditions (D097/D036 cross-refs).

### 9.19 Worked example — Stokes settling of a colloidal bead

A 10 µm-diameter polystyrene bead (a = 5 µm) in water
(Δρ = 1050 − 1000 = 50 kg m⁻³, η = 10⁻³ Pa s) settles at

    v = 2Δρga²/(9η) = 2(50)(9.81)(5×10⁻⁶)²/(9×10⁻³)
      ≈ 2.7×10⁻⁶ m s⁻¹

— about 1 cm per hour. The Reynolds number confirms Stokes' law is
valid: Re = ρvd/η = 1000 × 2.7×10⁻⁶ × 1×10⁻⁵/10⁻³ ≈ 2.7×10⁻⁵ << 1.
For a 100 µm bead the velocity scales as a² → ~0.27 mm s⁻¹ and Re
≈ 2.7×10⁻³, still Stokesian but approaching the regime where
inertial corrections matter (Re ~ 0.1–1). This calculation is the
basis of gravitational sedimentation in water treatment,
centrifuge design (where replacing g by ω²r boosts v by orders of
magnitude), and the Stokes–Einstein relation D = k_BT/(6πηa) that
connects settling to Brownian motion (D057 cross-ref): the same
particle that sediments in an hour diffuses ~√(2Dt) ~ tens of µm in
the same hour — sedimentation wins only above a few µm, below which
Brownian motion dominates and colloids remain suspended indefinitely
(established).

### 9.20 Worked example — Bingham plastic in a pipe (yield-stress flow)

For a Bingham fluid (τ = τ_y + ηγ̇ above yield) in a pipe of radius
R under pressure gradient G = ΔP/L, the wall shear stress is
τ_w = GR/2 and the plug radius is r_p = R·τ_y/τ_w. Take a drilling
fluid with τ_y = 10 Pa, η = 0.10 Pa s, in a pipe R = 0.05 m under
G = 2000 Pa m⁻¹:

    τ_w = 2000 × 0.05/2 = 50 Pa  (> τ_y → flow occurs)
    r_p = 0.05 × 10/50 = 0.01 m   (plug occupies r < 1 cm)

The Buckingham–Reiner flow rate:

    Q = πR⁴G/(8η) [1 − (4/3)(τ_y/τ_w) + (1/3)(τ_y/τ_w)⁴]
      = π(6.25×10⁻⁶)(2000)/(0.8) × [1 − 0.267 + 5×10⁻⁴]
      ≈ 0.049 × 0.734 ≈ 0.036 m³ s⁻¹

— the plug correction reduces flow by ~27 % versus a Newtonian fluid
of the same η. The critical pressure gradient for any flow is
G_c = 2τ_y/R = 400 Pa m⁻¹; below it the fluid is a solid plug and
cuttings stay suspended — the entire engineering basis of yield-
stress completion fluids and of why yield stress is measured by vane
or fall-off tests rather than assumed (established; §4 derivation).

### 9.21 Worked example — Deborah number and processing window

The Deborah number De = λ/t_obs compares the material's relaxation
time to the process timescale. For a polymer melt with λ = 0.5 s
(§9.16) extruded through a die where the residence time in the
converging section is t_obs ≈ 0.05 s: De = 10 — deeply elastic,
die swell and melt fracture expected. The same melt in a slow
calendering operation (t_obs ≈ 5 s) has De = 0.1 — viscous,
Newtonian-like flow. For a food product like yogurt (λ ~ 1–10 s
from its weak gel network) poured or pumped at t_obs ~ 0.1–1 s, De
~ 1–100 explains why it behaves as a solid at rest (holds its
shape) but flows under sustained shear (spreads on a spoon) — the
definition of viscoelasticity in everyday terms. This single
number, more than any single viscosity measurement, predicts whether
a material will "remember" the process history (De >> 1), forget it
(De << 1), or show the interesting intermediate regime where
thixotropy and shear banding appear (D036/D077 cross-refs).

### 9.22 Worked example — first normal stress difference in shear

In steady shear, polymeric fluids develop a first normal stress
difference N₁ = τ_11 − τ_22 = Ψ₁γ̇² (with Ψ₁ the first normal stress
coefficient, positive for most polymer melts — rod-climbing,
Weissenberg effect). For a polydimethylsiloxane melt with
Ψ₁ ≈ 0.05 Pa s² (illustrative) at γ̇ = 20 s⁻¹:

    N₁ = 0.05 × 400 = 20 Pa
    τ_shear = ηγ̇ ≈ 1.0 × 20 = 20 Pa (if η ≈ 1 Pa s)

N₁ ≈ τ — normal stresses are as large as shear stresses at
moderate Wi = λγ̇ ~ 1, which is why elastic effects (die swell,
rod climbing, extrudate distortion) are unavoidable in polymer
processing once Wi exceeds ~0.1. Measurement requires cone-and-plate
or parallel-plate rheometry with normal-force transducers —
capillary or rotational viscometers that only measure torque miss
N₁ entirely, which is why "the viscosity looked fine but the product
fractured" is a recurring industrial puzzle (established; §3, §4).

### 9.23 Worked example — SAOS crossover for a single-mode Maxwell fluid

For a Maxwell fluid under small-amplitude oscillatory shear,

    G′(ω) = G₀(ωλ)²/(1 + (ωλ)²),   G″(ω) = G₀ωλ/(1 + (ωλ)²)

Take G₀ = 100 Pa, λ = 0.5 s. At ω = 1 rad s⁻¹ (ωλ = 0.5):

    G′ = 100 × 0.25/1.25 = 20 Pa;   G″ = 100 × 0.5/1.25 = 40 Pa

— viscous-dominated (G″ > G′). At ω = 2 rad s⁻¹ (ωλ = 1):

    G′ = G″ = 50 Pa — the crossover at ω = 1/λ

Below ωλ ~ 1 the material flows like a liquid (terminal relaxation);
above it responds elastically (G′ ~ G₀). For a crosslinked gel the
low-frequency G′ plateaus at G_e rather than falling as ω² — the
experimental signature distinguishing a gel from a viscoelastic
liquid, and the reason frequency sweeps, not single-point
measurements, are the standard characterization protocol (D037/D057
cross-refs; §7 soft-matter phases).

### 9.24 Worked example — Einstein vs Batchelor vs Krieger–Dougherty for suspensions

The relative viscosity of a dilute hard-sphere suspension is
η/η₀ = 1 + [η]φ with Einstein coefficient [η] = 2.5. Batchelor's
second-order coefficient (~6.2, established for hard spheres with
Brownian + hydrodynamic interactions) gives
η/η₀ ≈ 1 + 2.5φ + 6.2φ². At φ = 0.10:

    η/η₀ ≈ 1 + 0.25 + 0.062 ≈ 1.31

At φ = 0.30 the truncated series gives ~2.3 but is no longer
reliable. The Krieger–Dougherty form
η/η₀ = (1 − φ/φ_m)^(−[η]φ_m) with φ_m ≈ 0.64, [η] = 2.5 gives at
φ = 0.30: (1 − 0.469)^(−1.6) = (0.531)^(−1.6) ≈ 2.8 — larger than
the truncated Batchelor series (expected: the φ² expansion
underestimates as φ → φ_m), and diverging as
φ → φ_m, which is the jamming transition (§5, §12.13). The
practical message: below φ ≈ 0.1 suspensions are nearly Newtonian;
between 0.1 and 0.3 they shear-thin; above ~0.3–0.4 yield stress and
shear thickening appear — the same φ thresholds that organize
colloid phase behavior (§7) organize flow behavior, because both
are controlled by the same interparticle distance relative to
particle size.

### 9.25 Worked example — Trouton ratio for extensional flow

The Trouton ratio Tr = η_E/η compares extensional to shear
viscosity; for a Newtonian fluid Tr = 3 exactly (η_E = 3η).
Polymeric and colloidal fluids show Tr >> 3 because extensional
flow stretches chains/particles that shear flow merely rotates.
For a dilute polymer solution with η = 0.10 Pa s measured in
shear but η_E = 4.0 Pa s in a capillary-thinning or CaBER
extensional measurement (illustrative):

    Tr = 4.0/0.10 = 40 >> 3

— a factor ~13 above Newtonian, indicating strong elastic response
in extension even though the shear viscosity looks modest. This is
why extensional rheology is the more sensitive probe of polymer
quality for processes dominated by stretching (fiber spinning,
electrospinning, spray atomization, 3D-printing inks — D097/D036
cross-refs), and why CaBER-style measurements have become standard
QC: a sample can pass shear-viscosity spec yet fail extensional
spec, causing die swell, dripping, or strand breakup in the real
process (established; §8 methods, §11 open problems).

### 9.26 Worked example — WLF temperature dependence of viscosity near T_g

For amorphous polymers and glass-forming liquids, the
Williams–Landel–Ferry equation gives the viscosity shift factor
relative to T_g:

    log a_T = −C₁(T − T_g)/(C₂ + T − T_g),   C₁ ≈ 17.44, C₂ ≈ 51.6 K

Take a polymer melt 50 K above T_g: log a_T = −17.44 × 50/101.6
≈ −8.6 — i.e., a_T ≈ 10^(−8.6), so the melt viscosity is ~4×10⁸
times
lower than the ~10¹² Pa s glassy value conventionally assigned at
T_g (where η ≈ 10¹² Pa s by definition of the WLF reference). Now compare two processing temperatures:
T₁ = T_g + 20 K gives log a_T = −17.44 × 20/71.6 ≈ −4.87;
T₂ = T_g + 50 K gives −8.58. The viscosity ratio is
10^(−4.87+8.58) = 10^3.71 ≈ 5000 — lowering the melt temperature
by just 30 K raises viscosity ~5000-fold. This extreme sensitivity
is why polymer processing windows are narrow, why T_g is the single
most important thermal parameter for amorphous materials, and why
small temperature nonuniformities in an extruder cause massive
viscosity gradients and flow instabilities. The same equation
explains why raising T_g by adding a rigid comonomer or antiplasticizer
can stiffen a product at use temperature without changing its
chemistry at processing temperature (D037 cross-ref; the constants
are "universal" only approximately — C₁, C₂ vary for H-bonded and
rigid polymers, flag).

### 9.27 Worked example — intrinsic viscosity and coil size (Fox–Flory)

The Fox–Flory relation connects intrinsic viscosity [η] to the
unperturbed coil dimensions:

    [η] = Φ·⟨r²⟩^{3/2}/M

with Flory constant Φ ≈ 2.5×10²³ mol⁻¹ (in SI-consistent units,
flag conventions). For a random-coil polymer of M = 1×10⁵ g mol⁻¹
with R_g ≈ 10 nm (typical for flexible vinyl polymers in a θ
solvent, order of magnitude), the rms end-to-end length is
⟨r²⟩^{1/2} ≈ √6·R_g ≈ 24 nm, so

    [η] = Φ⟨r²⟩^{3/2}/M ≈ 2.5×10²³ × (2.4×10⁻⁸)³ / 1×10⁵
        ≈ 3.7×10⁻⁵ m³ g⁻¹ ≈ 0.37 dL g⁻¹

— right in the typical experimental range for polymers of this
size ([η] ~ 0.1–1 dL g⁻¹, order of magnitude). The operationally
important content is the scaling: [η] ∝ M^0.5 in a θ solvent and
[η] ∝ M^0.8 in a good solvent (excluded-volume swelling of the
coil), and that η_sp/c → [η] as c → 0:

    η_red = (η − η₀)/(η₀·c) → [η]  as  c → 0

For a dilute solution at c = 1 g dL⁻¹ with measured η/η₀ = 1.4:
η_red = 0.4/(1 g dL⁻¹) → [η] ≈ 0.4 dL g⁻¹ — a plausible intrinsic
viscosity for a mid-M_w flexible polymer (typical [η] ~ 0.1–1 dL g⁻¹,
order of magnitude). This is the dilute-solution bridge between
molecular weight and rheology: [η] measurements (Ubbelohde viscometry)
are the standard QC route to M_w for polymers — cheaper and more
robust than absolute osmometry for high-M_w samples (D037 cross-ref;
§3 concentration regimes). The same [η] → M_w calibration curves
([η] = KM^a, Mark–Houwink) are solvent- and temperature-specific —
a [η] measured in one solvent cannot be converted to M_w using
constants measured in another, which is the most common source of
error in reporting polymer molecular weights from viscosity data
(flag; D037/D025 cross-refs). A related practical point: [η] is
measured by extrapolating η_red = (η − η₀)/(η₀c) to c → 0, so any
measurement at finite concentration overestimates [η] by the
Huggins correction factor (1 + k_H[η]c) — for typical k_H ≈ 0.3 and
[η]c ~ 0.2 the correction is ~6 %, small but not negligible for
precise M_w work (established; §9 quantitative treatment). These
examples close the quantitative loop: every soft-matter measurement
— [η], G′/G″, N₁, yield stress, Trouton ratio — is a window onto the
same underlying microstructure (chains, particles, networks), and
the art of rheology is choosing the measurement whose timescale and
geometry match the question being asked (§8, §10).

### 9.28 Worked example — Rayleigh–Plateau jet breakup timescale

A cylindrical liquid thread is unstable to axisymmetric perturbations
with wavelengths exceeding its circumference (Plateau's criterion,
λ > 2πR). Rayleigh's dispersion relation for an inviscid thread gives
the fastest-growing mode at x = kR ≈ 0.70, i.e.,

    λ_max ≈ 9.0 R,    ω_max ≈ 0.34 √(γ/(ρ R³))

so the growth (and pinch-off) timescale is τ ~ 1/ω_max ~
3 √(ρR³/γ). For a water jet of radius R = 0.5 mm (γ = 0.072,
ρ = 1000):

    τ ≈ 3 × √(1000 × (5×10⁻⁴)³/0.072)
      = 3 × √(1.74×10⁻⁶) ≈ 4.0 ms

— drops pinch off on the millisecond scale, which is why
inkjet printing operates at ~10⁴ drops s⁻¹ per nozzle and why
dripping faucets are audible metronomes. The scaling τ ∝ R^{3/2}
is the useful part: halving the jet radius cuts the breakup time by
2.8×, and polymer viscosity enters through Oh = η/√(ργR) — for
Oh ≳ 0.1 elastic/viscous stresses suppress the instability entirely
(additives that raise η or γ are filament stabilizers; §9.9–9.11
cross-refs). Surfactants act oppositely on the two factors: lower γ
shortens τ (∝ γ^{-1/2}) but Marangoni stresses from surfactant
gradients can arrest pinch-off — the same tension behind the
"beads-on-a-string" morphology in extensional flows (D058
cross-ref).

### 9.29 Worked example — droplet impact regimes via Oh and We

Drop impact is governed by two dimensionless groups: the Ohnesorge
number Oh = η/√(ργL) (viscous vs capillary–inertial) and Weber
number We = ρv²L/γ (inertia vs surface tension). For a 1 mm water
droplet (L = D = 10⁻³ m, η = 10⁻³, ρ = 1000, γ = 0.072) at
v = 2 m s⁻¹:

    Oh = 10⁻³/√(1000×0.072×10⁻³) = 10⁻³/0.268 ≈ 3.7×10⁻³
    We = 1000×4×10⁻³/0.072 ≈ 56

Equivalently the capillary time τ_cap = √(ρL³/γ) ≈ 3.7 ms and the
viscous time τ_vis = ρL²/η ≈ 1 s differ by ~270× — capillary forces
reassert within milliseconds after impact, viscous dissipation is
negligible during spreading. With We ~ 56 the impact is in the
splashing/lamella-ejection regime for a dry hydrophobic surface
(threshold We of order 10–100 depending on wettability and air
cushioning; flag) — kinetic energy ½mv² ≈ 1×10⁻⁶ J (drop mass
≈ 5×10⁻⁷ kg) is partitioned between surface creation, viscous
dissipation (~Oh² fraction), and droplet ejection. Adding surfactant
lowers γ: We rises (more splash) but Marangoni stresses retard
spreading and promote rebound — a counterintuitive pair of effects
that makes impact printing of surfactant inks a live design problem
(D058/D071 cross-refs). For Oh ≳ 1 (glycerol, polymer melts) the
droplet never splashes — it sticks and spreads viscously — which is
why Oh is the first number computed in spray-coating and inkjet
process windows.

### 9.30 Worked example — capillary rise of a yield-stress fluid

A Bingham fluid in a capillary of radius r rises only if the
capillary driving pressure exceeds the yield-stress resistance.
Force balance per unit length gives the modified Jurin height

    h = (2γ_LV cos θ − 2τ_y r)/(ρ g r)
    — no rise at all when γ_LV cos θ ≤ τ_y r

For water-like γ_LV cos θ = 0.050 N m⁻¹ (θ ≈ 46° on the wall),
r = 0.5 mm, ρg ≈ 9810 N m⁻³, and τ_y = 15 Pa:

    numerator = 2(0.050 − 15×5×10⁻⁴) = 2(0.050 − 0.0075) = 0.085 N m⁻¹
    h = 0.085/(9810 × 5×10⁻⁴) ≈ 17 mm

versus the Newtonian value h₀ = 2γcosθ/(ρgr) ≈ 20 mm — the yield
stress trims ~15 % of the rise. The critical yield stress for any
rise is τ_y,max = γ_LV cos θ/r = 0.050/(5×10⁻⁴) ≈ 100 Pa: a paint or
sealant with τ_y above ~100 Pa will not wick into 1 mm-diameter
pores at all, while the same fluid climbs freely in 10 µm pores
(τ_y,max ∝ 1/r → 10 kPa) — a factor-of-ten pore-size asymmetry that
explains why yield-stress products are simultaneously good gap-fillers
in large channels and poor wetting agents in fine pores
(D036/D075 corrosion-product plugging cross-refs). The result is the
rheological analogue of the Washburn penetration law (§11.34 of
D058): imbibition and drainage are the two sides of interfacial
transport in porous media.

### 9.31 Worked example — Dahlquist criterion for pressure-sensitive tack

The Dahlquist criterion states that a material exhibits tack
(instantaneous adhesion on light contact) only if its elastic
modulus is low enough that the contact area can grow to engulf
surface asperities during the ~1 s contact time:

    G' ≲ 3×10⁵ Pa  (order-of-magnitude bound, flag)

often supplemented by the loss-tangent requirement tan δ ≳ 1 at
the bonding frequency (~1 Hz) — the material must be more viscous
than elastic at that timescale so it flows into the substrate.
Apply it to two model PSA formulations: a soft, lightly crosslinked
acrylate rubber with G' = 2×10⁴ Pa and tan δ = 1.5 passes easily
(tacky), while the same backbone at higher crosslink density with
G' = 5×10⁵ Pa fails the modulus bound by ~2× and is non-tacky despite
similar chemistry — crosslink density, not formulation chemistry,
is the controlling variable (established rule of thumb in PSA
literature; flag the approximate constant). Frequency matters
because entangled polymers are viscoelastic: G' grows roughly as
ω² at low ω and plateaus at high ω, so a formulation near the
boundary is tacky at low bonding frequency and non-tacky at high —
the origin of "quick-stick vs repositionable" grades. The same
modulus bound explains why gel-like (G' plateau) materials are
poor adhesives but excellent vibration dampers: the modulus that
kills tack is exactly what dissipates energy (D037/D075
cross-refs).

### 9.32 Worked example — granular μ(I) rheology

Dense granular flows are described by the inertial-number rheology
(Jop et al.): the effective friction coefficient

    μ(I) = μ_s + (μ₂ − μ_s)·I/(I₀ + I),    I = γ̇ d/√(p/ρ)

where d is grain diameter, ρ grain density, p confining pressure,
and typical constants μ_s ≈ 0.3, μ₂ ≈ 0.6, I₀ ≈ 0.3 for sand
(literature values, flag). For 0.5 mm sand (ρ = 2650 kg m⁻³) at
p = 2000 Pa, γ̇ = 5 s⁻¹:

    √(p/ρ) = √(2000/2650) ≈ 0.87 m s⁻¹
    I = 5×5×10⁻⁴/0.87 ≈ 2.9×10⁻³
    μ = 0.3 + 0.3×(2.9×10⁻³)/(0.3+2.9×10⁻³) ≈ 0.303

At γ̇ = 500 s⁻¹ (same pressure): I ≈ 0.29 → μ ≈ 0.3 + 0.3×0.49 ≈
0.45, approaching μ₂ = 0.6 at I ≫ I₀. Granular materials therefore
*shear-thicken* — the opposite of polymer melts — because faster
shear dilates the packing, lowering p and raising I, which raises
the friction. Below I ~ 10⁻² the flow is quasi-static and μ ≈ μ_s is
rate-independent (the "yield" regime); above it, stresses scale with
I — which is why chute and hopper design uses the μ(I) closure
rather than a constant friction angle (established; scope note: this
is dense *granular* flow, the regime §"structure" notes sits outside
continuum soft-matter models — included here as the boundary case of
yield-stress rheology).

### 9.33 Worked example — interfacial dilatational modulus of a surfactant film

Oscillatory area compression of a monolayer measures the complex
dilatational modulus

    E* = E′ + iE″ = dγ/d ln A  (complex, frequency-dependent)

with surface dilatational viscosity κ_s defined by E″ = ωκ_s. For a
protein or fatty-accohol film compressed sinusoidally at ω = 10
rad s⁻¹ with measured stress amplitude |dγ/d ln A| ≈ 20 mN m⁻¹ and
phase lag δ = 20°:

    E′ = 20·cos20° ≈ 18.8 mN m⁻¹,   E″ = 20·sin20° ≈ 6.8 mN m⁻¹
    κ_s = E″/ω = 6.8×10⁻³/10 ≈ 7×10⁻⁴ N s m⁻¹

— a surface dilatational viscosity three orders of magnitude below
typical bulk surfactant-solution viscosities in absolute terms, yet
large enough that the Marangoni restoring stress (~E′ per unit
strain, §11.31 of D058) dominates film drainage on the timescales of
foam collapse (seconds). Pure water gives E* ≈ 0 (γ independent of
A); insoluble condensed films give E′ ~ 10²–10³ mN m⁻¹ and are
elastically solid-like — the spectrum from E* ≈ 0 (pure liquid) to
E′ ~ 10³ mN m⁻¹ (solid-like monolayer) is the quantitative map of
"how solid is this interface", used in Langmuir-film rheology and in
predicting which surfactants stabilize vs rupture foams and
emulsions (established; D058 §11.22/11.31 cross-refs).

### 9.34 Worked example — Fox equation for a miscible polymer blend

For miscible polymer blends the zero-shear viscosity is often
correlated by the logarithmic Fox equation

    log η = w₁ log η₁ + w₂ log η₂

i.e., the blend viscosity is the *geometric* mean weighted by mass
fractions — a much stronger penalty than linear mixing. Take two
miscible polyolefin-like components with η₁ = 10⁵ Pa·s and
η₂ = 10² Pa·s at the processing temperature; a 50/50 blend gives

    log η = 0.5×5 + 0.5×2 = 3.5 → η ≈ 3.2×10³ Pa·s

— nearly two decades below the arithmetic mean (5×10⁴) because the
low-viscosity component lubricates the entangled network
(disruption of entanglement constraints, not simple volume
additivity). Adding just 10 % of the low-η component:
log η = 0.9×5 + 0.1×2 = 4.7 → η ≈ 5×10⁴ Pa·s — a tenfold viscosity
reduction for a small formulation change, which is why processing
windows are set by minor-component levels. The equation fails
sharply once the blend phase-separates (then the high-η phase
becomes a rigid filler in a low-η matrix — the opposite trend, cf.
§9.24 Einstein/Krieger–Dougherty), so log-linearity of measured
viscosity vs composition is itself a miscibility diagnostic
(established empirical rule; D037/D038 cross-refs).

### 9.35 Worked example — Winter–Chambon gel-point criterion

At the sol–gel transition of a crosslinking system, percolation
theory predicts both moduli follow power laws

    G′ ~ G″ ~ ω^n,   tan δ = G″/G′ = tan(nπ/2) = const (frequency-independent)

A frequency-independent tan δ is therefore the experimental
signature of the gel point. Suppose small-amplitude oscillatory data
on a crosslinking silicone give tan δ = 1.00 at ω = 0.1, 1, and
10 rad s⁻¹ (within experimental scatter): then

    n = (2/π) arctan(1.00) = 0.50

and the relaxation exponent n = 0.5 — characteristic of percolation
at the gel threshold (mean-field value n = 0.5; real systems range
0.5–0.7, flag). The same n governs the post-gel relaxation
G(t) ~ t^(−n) and the divergence of steady-state viscosity below the
gel point (η₀ ~ ε^(−s), s ≈ 0.7–1.4 depending on stoichiometry —
critical-exponent scaling, D052 cross-ref). The criterion is more
robust than the crossover of G′ and G″ (which depends on measurement
frequency) precisely because tan δ's frequency *independence*, not
its value, is the invariant — a practical recipe: scan frequencies at
each cure time, plot tan δ(ω), and the cure state where the curves
coincide is the gel point. This is the standard method for mapping
pot-life vs cure in thermosets, UV-cured inks, and food hydrocolloid
gels (established; D037/D038 cross-refs).

### 9.36 Worked example — cone-and-plate rheometer: position-independent shear rate

The cone-and-plate geometry was designed so that the shear rate is
*uniform* across the sample. For cone angle α (small), gap at radius
r is h(r) ≈ r tan α ≈ rα, and the plate speed is v = Ωr, so

    γ̇(r) = dv/dz = Ωr/(r tan α) ≈ Ω/α

independent of r — the r cancels exactly, which is the entire point
of the geometry. For α = 2° = 0.0349 rad and Ω = 1.0 rad s⁻¹:

    γ̇ = 1.0/0.0349 ≈ 29 s⁻¹  (uniform to ~0.1 % over the plate)

By contrast, concentric-cylinder (Couette) flow has γ̇(r) ∝ 1/r² —
for R_o = 20 mm, R_i = 18 mm, Ω = 1 rad s⁻¹ the shear rate ranges
from ~10.5 s⁻¹ at the inner wall to ~8.5 s⁻¹ at the outer wall
(±10 % spread), handled by the narrow-gap approximation
γ̇ ≈ ΩR̄/(R_o−R_i) ≈ 9.5 s⁻¹ with an end-effect correction. And parallel-plate gives γ̇ = Ωr/h — varying
linearly with r, hence usable only for Newtonian fluids or with
edge corrections. The practical consequence: cone-and-plate is the
instrument of choice for *non-Newtonian* characterization (the
uniform γ̇ makes η(γ̇) meaningful point-by-point), while Couette
handles high-viscosity melts where cone loading is impractical, and
parallel plates suit compressional/normal-stress studies. Instrument
selection is therefore part of the measurement model, not just
hardware (established; D025/D021 cross-refs).

## 10. Structure–property relationships

- Molecular weight → viscosity: η ∝ M^3.4 (entangled melts); M² (Rouse);
  linear for unentangled solutions (Fox–Flory [η] = K M^a).
- Crosslink density → modulus: G ≈ ν_e k_BT per network strand
  (rubber elasticity); swelling ratio inversely related (Flory–Rehner).
- Particle size/shape → viscosity: Einstein 2.5φ for spheres;
  higher [η] for rods/disks ([η] ∝ aspect ratio for slender rods).
- Temperature → viscosity: Arrhenius η = A exp(E_a/RT) for simple liquids;
  WLF (Williams–Landel–Ferry) equation for polymers near T_g:
  log a_T = −C₁(T−T_g)/(C₂+T−T_g) with universal constants C₁≈17.44,
  C₂≈51.6 K (approximate universality).
- Interfacial tension → emulsion stability and drop breakup
  (Ca = η_c γ̇ R/γ critical capillary number for breakup ~0.5 for
  Newtonian drops — order of magnitude).

## 11. Open problems and debates

- Nature of yield stress: true static yield stress vs rate-dependent
  apparent yield stress; jamming vs glass transition in yield-stress
  fluids; nonlocal fluidity models (Soft Glassy Rheology by Fielding).
- Discontinuous shear thickening: frictional contact vs hydrodynamic
  clustering mechanisms; role of particle surface chemistry.
- Cox–Merz rule validity domain; thixotropy modeling with memory.
- Extensional rheology of complex fluids remains hard to measure
  reliably (CaBER artifacts, finite extensibility).
- Biological tissues: active matter rheology (cellular monolayers exhibit
  odd viscosity, activity-driven flows) — rapidly developing frontier.

## 12. Applications

- Processing: extrusion, injection molding, blow molding (polymer melts);
  coating and printing flows; food processing rheology (D077).
- Petroleum: drilling muds (yield stress), cementing, hydraulic fracturing
  (D072 cross-ref).
- Consumer products: cosmetics, paints, inks, personal care (D036).
- Biomedical: blood rheology (shear-thinning, yield stress), synovial
  fluid, tissue engineering scaffolds (D031/D032).
- Soft robotics and flexible electronics: elastomer rheology.
- 3D printing: shear-thinning inks, yield-stress support materials.

## 13. Safety

- High-shear rheometers impose extreme mechanical stresses; rotating
  parts and high-pressure capillary systems require guarding.
- Polymer melts at processing temperatures can degrade releasing fumes —
  ventilation required.
- Nanoparticle suspensions for microrheology require standard nanomaterial
  handling protocols.

## 14. Frontier research

- Active matter: bacterial suspensions, cytoskeletal extracts — odd
  viscosity, spontaneous flows, flocking.
- Metamaterials with programmable rheology (auxetic, magnetorheological,
  electrorheological fluids — viscosity changes under field, applications
  in dampers/clutches).
- Soft glassy rheology and aging; physical gels and transient networks
  (telechelic polymers, vitrimers — associative networks with exchangeable
  bonds).
- Extensional rheology of biopolymers (DNA, actin, mucus) using microfluidic
  devices.
- Machine-learning constitutive models trained on rheological data.
- Interfacial rheology of lung surfactant, tear film, coatings.

## 15. Cross-disciplinary links

- D037 polymers; D038 materials; D052 statistical mechanics; D056/D057
  solution/colloid thermodynamics; D058 interfaces; D071/D097 process
  engineering; D031/D032 biochemistry (biological rheology).

## 16. Glossary

- Rheology: study of flow/deformation of matter.
- Viscosity η: resistance to shear flow (Pa·s).
- Newtonian fluid: constant viscosity independent of shear rate.
- Shear-thinning/thickening: viscosity decreases/increases with shear rate.
- Yield stress τ_y: minimum stress to initiate flow.
- Bingham plastic: yield-stress + Newtonian post-yield model.
- Herschel–Bulkley: yield-stress + power-law post-yield model.
- Viscoelasticity: combined viscous and elastic response.
- Maxwell model: spring–dashpot series (relaxation).
- Kelvin–Voigt model: parallel spring–dashpot (creep).
- Storage/loss modulus G′/G″: elastic/loss components of complex modulus.
- Thixotropy: time-dependent viscosity decrease under shear.
- Rheopexy: time-dependent viscosity increase under shear.
- Weissenberg/Deborah number: elastic vs flow timescale ratio.
- Reynolds number: inertia vs viscosity ratio.
- Peclet number: shear vs diffusion ratio.
- Trouton ratio: extensional/shear viscosity ratio (=3 Newtonian).
- Cox–Merz rule: steady shear ≈ complex viscosity superposition.
- Krieger–Dougherty: concentrated suspension viscosity equation.
- WLF equation: temperature dependence of polymer viscosity near T_g.
- Microrheology: microscale probe methods for viscoelasticity.
- Jamming: transition to solid-like state at high packing fraction.
- Soft matter: intermediate between simple fluid and crystal.
- Liquid crystal: orientationally ordered fluid phase.
- Block copolymer: microphase-separated polymer architecture.
- Shear banding: spatially heterogeneous shear flow.
- Extensional viscosity: resistance to stretching flow.

## 17. Major equations summary

| Quantity | Equation |
|----------|----------|
| Newtonian shear | τ = η γ̇ |
| Einstein viscosity | η = η₀(1 + 2.5φ) |
| Krieger–Dougherty | η = η₀(1 − φ/φ_m)^{−[η]φ_m} |
| Power law | τ = K γ̇^n |
| Carreau | η(γ̇) = η_∞ + (η₀−η_∞)/[1+(λγ̇)²]^{(1−n)/2} |
| Bingham | τ = τ_y + η_p γ̇ |
| Herschel–Bulkley | τ = τ_y + K γ̇^n |
| Hagen–Poiseuille | Q = πR⁴ΔP/(8ηL) |
| Rabinowitsch–Mooney | γ̇_w = (3n+1)/(4n)·8V/D |
| Complex modulus | G*(ω) = G′ + iG″ |
| Maxwell relaxation | G(t) = G₀ e^{−t/λ} |
| Cox–Merz | η(γ̇) ≈ |η*(ω)| |
| Reynolds | Re = ρvL/η |
| Weissenberg | Wi = λγ̇ |
| Deborah | De = λ/t_obs |
| Peclet | Pe = γ̇a²/D or 6πηa³γ̇/(k_BT) |
| Trouton | η_E/η = 3 (Newtonian) |
| WLF | log a_T = −C₁(T−T_g)/(C₂+T−T_g) |
| Arrhenius viscosity | η = A exp(E_a/RT) |
| Rubber elasticity | G ≈ ν_e k_BT |
| Flory–Rehner | swelling equilibrium (see D057) |
| LCP order parameter | S = ⟨P₂(cos θ)⟩ |

## 18. Bibliography (canonical sources)

- Macosko, C. W. (1994), Rheology: Principles, Measurements, and
  Applications — standard text.
- Larson, R. G. (1999), The Structure and Rheology of Complex Fluids.
- Bird, R. B., Armstrong, R. C. & Hassager, O. (1987), Dynamics of
  Polymeric Liquids, 2 vols — definitive polymer rheology.
- Doi, M. & Edwards, S. F. (1986), The Theory of Polymer Dynamics.
- de Gennes, P.-G. (1979), Scaling Concepts in Polymer Physics;
  Nobel lecture 1991.
- Larson, R. G. (1999), The Structure and Rheology of Complex Fluids.
- Coussot, P. (2005), Rheometry of Pastes, Suspensions and Granular
  Materials — yield-stress systems.
- Bonn, D. et al. (2017), Rev. Mod. Phys. 89, 035005 — yield stress review.
- Fielding, S. M. — soft glassy rheology papers (see reviews).
- Israelachvili (2011) — colloidal force background.
