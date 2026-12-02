---
title: "PHYSICS DOMAIN 48 — DARK MATTER AND DARK ENERGY PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D48-dark-sector/installments/PHYS-D48-Inst-04.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D48
department: "X — Advanced Frontiers and Emerging Physics"
domain_number: 48
domain_title: Dark Matter and Dark Energy Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "85,000"
actual_word_count: "7,136 (this installment; wc -w; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 4 of 10 planned"
academic_level: "Postgraduate / research monograph; prerequisites stated per section"
prerequisite_knowledge: "Newtonian mechanics and gravitation; basic cosmology (FLRW, distances) at D33 level;"
---
# PHYSICS DOMAIN 48 — DARK MATTER AND DARK ENERGY PHYSICS

```
DOCUMENT ID:            PHYS-D48
DEPARTMENT:             X — Advanced Frontiers and Emerging Physics
DOMAIN NUMBER:          48
DOMAIN TITLE:           Dark Matter and Dark Energy Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      85,000
ACTUAL WORD COUNT:      7,136 (this installment; wc -w; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 4 of 10 planned
ACADEMIC LEVEL:         Postgraduate / research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Newtonian mechanics and gravitation; basic cosmology (FLRW, distances) at D33 level;
                        particle-physics vocabulary at D22 level; classical field theory at D21 level;
                        statistical inference at D42 level
PRIMARY SUBJECTS:       Direct-detection kinematics; dark-energy field theory; LSS statistics; Bayesian
                        inference; special functions; governing-equation archive
PRIMARY SOURCES:        Lewin & Smith 1996 [D48-B93]; Ibe et al. 2018 [D48-B112]; Hu–Sawicki 2007 [D48-B76];
                        Clifton et al. 2012 [D48-B84]; Dodelson–Schmidt 2020 [D48-B66]; Planck 2018 [D48-B21];
                        DESI 2024 [D48-B26]; collaboration papers per plan/BIBLIOGRAPHY.md
SECONDARY SOURCES:      Kolb & Turner 1990 [D48-B56]; Weinberg 2008 [D48-B69]; Amendola–Tsujikawa 2010
                        [D48-B59]; Dodelson 2003 [D48-B221]; Liddle & Lyth 2000 [D48-B222];
                        Baumann 2009 [D48-B223]; Kunz 2009 [D48-B185]; Huterer & Shafer 2018 [D48-B172]
KNOWN LIMITATIONS:      Installments 05–10 pending; Parts 4 (complete as of this installment) and 5 (complete);
                        Parts 6–15 incomplete
NEXT INSTALLMENT:       PHYS-D48-Inst-05.md (Part 6 Theoretical Frameworks & Models Ch. 6.1–6.10)
```

**Installment:** 04 · **Parts covered:** Part 4 Mathematical Foundations (Ch. 4.3–4.7 — Part 4 now
complete) plus Part 5 Fundamental Laws, Principles & Equations (Ch. 5.1–5.3 — Part 5 now complete) ·
**Evidence classification:** Level A–E tags inline per STANDARDS_ADDENDUM S2; citations use `[D48-Bnn]`
keys resolving to `plan/BIBLIOGRAPHY.md`. LSND/MiniBooNE anomalies and the primary MACHO/EROS/OGLE survey
papers remain without dedicated bibliography keys (carried forward from Inst-03) — covered textually where
relevant and flagged for Part-15 additions.

**Contents of this installment (inline TOC):**

- Part 4 (concluded): §4.3 Direct-detection kinematics · §4.4 Dark-energy mathematics · §4.5
  Large-scale-structure statistics · §4.6 Statistical inference · §4.7 Special functions
- Part 5 (complete): §5.1 Governing equations archive (5.1.1–5.1.7) · §5.2 Equation catalog table ·
  §5.3 Exact-law vs effective-model classification table
- SESSION CONTINUITY RECORD

---

# PART 4 — MATHEMATICAL FOUNDATIONS *(concluded in this installment)*

## 4.3 Direct-detection kinematics

### 4.3.1 Two-body elastic scattering and the recoil spectrum

The direct-detection observable is the differential recoil rate per unit detector mass and recoil
energy. For a WIMP of mass m_χ scattering elastically off a nucleus of mass m_N with local density
ρ_χ, the standard result [Level A for the kinematics; Level B for the rate normalization, which
depends on halo-model assumptions; src: Lewin & Smith 1996 [D48-B93], Drukier & Freese 1984
[D48-B91], Goodman & Witten 1985 [D48-B92]] is

  dR/dE_R = (ρ_χ / m_χ) · (σ_0 / (2 μ_A²)) · F²(E_R) · η(v_min, t),

where μ_A = m_χ m_N/(m_χ + m_N) is the WIMP–nucleus reduced mass, σ_0 is the zero-momentum-transfer
cross section, F(E_R) the nuclear form factor, and η(v_min, t) the mean inverse speed

  η(v_min, t) = ∫_{|v| > v_min} f_E(v, t) d³v / v,

with f_E the Earth-frame WIMP velocity distribution and the minimum speed required to deposit recoil
energy E_R given by two-body kinematics,

  v_min(E_R) = sqrt(m_N E_R / (2 μ_A²)).

The maximum recoil energy for a WIMP at speed v is E_R^max = 2 μ_A² v²/m_N, reached at head-on
scattering; for isotropic scattering in the center-of-mass frame, E_R is uniformly distributed
between 0 and E_R^max at fixed v, and the convolution over the speed distribution produces the
characteristic exponentially falling spectrum. The velocity integral η(v_min) is what makes the rate
time-dependent: Earth's orbital motion shifts f_E annually (§4.3.4) [Level A for the formalism].

### 4.3.2 Form factors

**Spin-independent (SI):** the nucleus scatters coherently, and the Helm form factor parameterizes the
loss of coherence as the momentum transfer q = sqrt(2 m_N E_R) resolves the nuclear charge radius:

  F_SI²(q) = [ 3 j_1(q r_n) / (q r_n) ]² exp(−(q s)²),

with r_n the effective nuclear radius (~1.2 A^{1/3} fm) and s ≈ 0.9 fm the nuclear skin thickness
[Level B; src: Lewin & Smith [D48-B93]]. At low q the form factor → 1 (full A² coherence); at high q it
suppresses the rate by orders of magnitude, which is why heavy targets lose sensitivity to high-mass
WIMPs and why low-threshold detectors matter.

**Spin-dependent (SD):** only the unpaired nucleon(s) contribute; the rate is proportional to nuclear
spin structure functions S_{00}(q), S_{11}(q), S_{01}(q) computed from shell-model wavefunctions
(isovector/isosinglet combinations for proton vs neutron couplings) [Level B; src: [D48-B93, D48-B105]].
For light momentum transfers the SD form factor is roughly constant, so SD spectra are flatter than SI
spectra at low E_R — a spectral-shape discriminator between SI and SD interpretations of any excess.

### 4.3.3 Velocity distribution and η(v_min)

The standard halo model takes f(v) as a truncated Maxwell–Boltzmann distribution boosted into the
Earth frame: f_MB(v) ∝ exp(−v²/v_0²) − exp(−v_esc²/v_0²), with v_0 = 220 km/s (local circular
speed), v_esc ≈ 544–600 km/s (local escape speed; value convention-dependent [D48-B196–B198]), and
Earth's orbital speed v_E ≈ 30 km/s added vectorially. For this distribution η(v_min) has a closed
analytic form (the standard "halo integral" of Lewin & Smith [D48-B93]), and its time dependence
enters only through v_E(t) [Level B for the model; Level C for departures from it — the true halo
may have debris flows, streams, and a non-Maxwellian tail, which is a leading systematic in annual-
modulation analyses].

### 4.3.4 Annual modulation and directionality

Because v_E(t) = v_⊙ + v_orb cos ω(t − t_0) with ω = 2π/yr and t_0 ≈ June 2, η(v_min, t) is periodic
and can be Fourier-decomposed:

  η(v_min, t) = η_0(v_min) + Σ_k η_k(v_min) cos[k ω (t − t_0)].

For a smooth Maxwellian halo only the k = 1 term is significant; higher harmonics appear for
non-Maxwellian distributions or inelastic DM. The modulation amplitude is typically a few percent of
the total rate and is largest at low v_min (low E_R), which is why modulation analyses concentrate at
the lowest energies. The Fourier coefficients η_k(v_min) are themselves functions of v_min, so the
*energy dependence* of the modulation is as diagnostic as its phase: a genuine WIMP wind produces a
specific predicted ε_1(E_R)/ε_2(E_R) pattern that instrumental effects (temperature, radon, electronics
noise) do not naturally reproduce. DAMA/LIBRA claims a ~1% modulation in NaI(Tl) with the June-2 phase
[D48-B94, D48-B95]; COSINE-100, using the same target material, found no compatible signal
[D48-B96] — the discrepancy is a matter of spectral shape and energy dependence, not merely amplitude
[Level C for the anomaly's status]. Directional detection goes further: the recoil direction should
point toward the Cygnus constellation (the apex of solar motion through the halo), giving a nearly
background-free signature; DRIFT, MIMAC, and NEWAGE pursue this with low-pressure gas TPCs and
nuclear emulsions [Level B for technology; Level C–D for near-term sensitivity; D48-B107, B109].

### 4.3.5 The Migdal effect

A nuclear recoil suddenly displaces the nucleus inside its atomic electron cloud; the electrons,
initially in eigenstates of the old potential, find themselves in a superposition and de-excite,
emitting additional ionization/excitation quanta (the Migdal effect). For sub-GeV WIMPs whose
nuclear recoils fall below threshold, the Migdal electron signal can lift events into the observable
window, effectively lowering the threshold from ~keV nuclear recoils to ~eV-scale electronic signals
[Ibe, Nakano, Shoji & Suzuki 2018 [D48-B112]; first exploited by XENON [D48-B111]]. The formalism
treats the sudden approximation: the differential probability for emitting a Migdal quantum of energy
E_M is computed from atomic form factors summed over initial/final electron states; for inner shells
the probability is exponentially sensitive to E_M, giving a characteristic rising-then-falling
Migdal spectrum that peaks at E_M ~ tens of eV for xenon [Level B for the physics; Level C for
experimental systematics — atomic many-body uncertainties are a real limit]. This is a *detection-
channel* modification, not a new DM candidate (§3.7).

### 4.3.6 Electron scattering

For m_χ ≲ 1 GeV the nuclear-recoil kinematics is inefficient (E_R^max ∝ μ_A²/m_N is tiny), so the
dominant channel becomes scattering off bound atomic electrons. The rate is governed by
σ_{χe} and the atomic excitation/ionization spectrum; for semiconductor targets (Si, Ge) the band
structure replaces atomic orbitals, and for noble liquids the atomic response functions of the
detector medium apply [Level B; src: Essig et al. 2016 [D48-B110], Essig et al. dark-photon electron
recoils [D48-B208], XENONnT electronic-recoil search [D48-B100]]. The XENON1T 2020 low-energy
excess and XENONnT 2022 electronic-recoil results are the observational instances whose interpretations
remain contested (§3.8 item; flagged Level C–D pending dedicated bibliography entries for tritium
background modeling).

**Worked example — recoil kinematics with unit check (Level A kinematics; illustrative parameters).**
Take m_χ = 50 GeV/c² WIMP on a xenon target (mean nuclear mass m_N ≈ 122 GeV/c² for Xe ≈ A = 131),
local velocity v_0 = 220 km/s.

- Reduced mass: μ_A = m_χ m_N/(m_χ + m_N) = (50 × 122)/(50 + 122) GeV/c² = 6100/172 ≈ 35.5 GeV/c².
- Velocity in units of c: v_0/c = 220 km s⁻¹ / (2.998 × 10⁵ km s⁻¹) ≈ 7.34 × 10⁻⁴; v_0²/c² ≈ 5.38 × 10⁻⁷.
- Characteristic recoil scale (v = v_0): E_0 = 2 μ_A² v_0²/m_N.
  μ_A²/m_N = (35.5 GeV/c²)²/(122 GeV/c²) = 1260/122 ≈ 10.3 GeV/c².
  E_0 = 2 × 10.3 GeV/c² × 5.38 × 10⁻⁷ = 1.11 × 10⁻⁵ GeV = **11.1 keV**.
- Unit check: (mass)² × (velocity/c)² / (mass) = mass-energy; converting GeV → keV (×10⁶) gives
  1.11 × 10⁻⁵ GeV = 11.1 keV ✓. The spectrum is roughly exponential with this scale, extending to
  E_R^max ≈ E_0 × (v_max/v_0)² ≈ 11.1 keV × (600/220)² ≈ **82 keV** at the escape-speed tail.
- Interpretation: a 50 GeV WIMP on xenon deposits most events below ~20–30 keV — consistent with the
  few-keV thresholds of XENON/LZ/PandaX being the right design point, and explaining why sub-GeV WIMPs
  (μ_A → m_χ, so E_0 ∝ m_χ²/m_N) require electron/Migdal channels instead [Level A for kinematics;
  Level C for the specific detector implications].

**Figure description (Fig. D48-4.1).** *Differential recoil spectrum and velocity-integral mapping.*
Left panel: dR/dE_R vs E_R for the worked-example WIMP (m_χ = 50 GeV on Xe), showing the exponential
fall with scale E_0 ≈ 11 keV, the Helm form-factor suppression above ~30 keV, and a second curve for a
10 GeV WIMP (scale ≈ 0.4 keV) illustrating the sub-GeV problem. Right panel: η(v_min) vs v_min for the
truncated Maxwellian, annotated with the v_min values corresponding to E_R = 5, 20, 50 keV and the
annual-modulation band ±v_orb. The figure's point: the recoil spectrum is a *convolution* of particle
physics (σ_0, m_χ, F) and astrophysics (f(v), ρ_χ) — every feature in the left panel maps through
v_min to a feature of the halo integral, which is why annual modulation probes the velocity
distribution rather than the cross section directly. (Textual description; figure to be rendered in
Part 13 archive.)

## 4.4 Dark-energy mathematics

### 4.4.1 FLRW distances and the expansion history

All dark-energy observables are functionals of H(z). The comoving line-of-sight distance is
χ(z) = ∫_0^z dz′/H(z′); the angular-diameter and luminosity distances are D_A = χ/(1+z) and
D_L = (1+z)χ in flat space (with curvature corrections otherwise). SNe Ia measure D_L; BAO measure
the angular scale θ_BAO = r_d/[(1+z)D_A] and the radial scale Δz = r_d H(z)/c; weak lensing measures
integrals of D_A ratios along the line of sight [Level A; formalism owned by D33, cited via
[D48-B66, D48-B69]]. The Hubble parameter itself follows from the Friedmann equation with the dark-
energy density evolving as ρ_DE(z) = ρ_DE,0 exp[3∫_0^z (1+w(z′)) dz′/(1+z′)].

### 4.4.2 CPL parametrization

The Chevallier–Polarski–Linder form w(a) = w_0 + w_a(1 − a) [D48-B180, D48-B181] gives
ρ_DE(a) ∝ a^{−3(1+w_0+w_a)} exp[−3 w_a (1 − a)], an analytic form that makes Fisher forecasts
tractable. Its limitation is structural: any w(z) that turns over or oscillates is invisible to a
two-parameter fit — a point that motivates the model-independent binned-w(z) analyses of DESI and
Euclid [Level B for the parametrization; Level C–D for interpreting deviations].

### 4.4.3 Scalar-field (quintessence) dynamics

A canonical scalar φ with Lagrangian L = ½∂_μφ∂^μφ − V(φ) obeys, in FRW,

  φ̈ + 3H φ̇ + dV/dφ = 0,

with ρ_φ = ½φ̇² + V and p_φ = ½φ̇² − V, so w_φ = (½φ̇² − V)/(½φ̇² + V) ∈ [−1, 1] identically —
canonical quintessence can never cross the phantom divide w = −1 [Level A; src: Ratra & Peebles
1988 [D48-B178], Zlatev et al. 1999 [D48-B179], Copeland et al. 2006 [D48-B58]]. Slow-roll
conditions ε_V = (M_pl²/2)(V′/V)² ≪ 1 and |η_V| = M_pl²|V″/V| ≪ 1 make w ≈ −1; the cosmic-
coincidence and fine-tuning problems are the unsolved parts (§3.8 items 17, and Part 12).

### 4.4.4 K-essence and general Lagrangians

K-essence generalizes to p = P(X, φ) with X = −½∂_μφ∂^μφ. The perturbation sound speed is

  c_s² = P_,X / (P_,X + 2X P_,XX),

and stability/causality require 0 < c_s² ≤ 1; models with P_,XX < 0 give imaginary sound speeds
(gradient instabilities) — a standard quick check on any proposed k-essence Lagrangian [Level B;
src: Armendariz-Picon et al. lineage reviewed in [D48-B58, D48-B185]]. The same structure underlies
DBI-type and generalized Galileon Lagrangians; in every case c_s² controls the dark-energy
clustering scale, which is why c_s² → 1 (canonical) vs c_s² ≪ 1 (k-essence) produce different
large-scale-structure signatures — a direct observational handle.

### 4.4.5 EFT of dark energy and Horndeski

The effective field theory of dark energy organizes all single-scalar, second-order modifications of
gravity into the Horndeski Lagrangian — the most general scalar-tensor theory with equations of
motion of at most second order (no Ostrogradsky ghosts):

  L_H = Σ_{i=2}^{5} L_i[G_i(φ, X)],

with four free functions G_i [D48-B79 Kobayashi–Yamaguchi–Yokoyama; review Langlois & Noumi
[D48-B80]; beyond-Horndeski extensions of Gleyzes et al. [D48-B87]]. The four G_i map onto the
observable μ(a, k) and Σ(a, k) modifications plus an effective dark-energy sound speed; degeneracies
mean that CMB+BAO+WL+RSD must be combined to break the G_i ↔ w(z) ↔ μ/Σ degeneracy [Level B for
the framework; Level C for current constraints].

### 4.4.6 f(R) gravity as a scalar-tensor map

Any f(R) theory is equivalent to a scalar-tensor theory with a scalaron field f_R = df/dR whose
potential is V(f_R) = R(f_R) f_R − f(R(f_R)). The designer approach fixes the expansion history
(exact ΛCDM or CPL) and integrates for the f(R) that produces it — Hu & Sawicki's form
f(R) = R − m² c₁(R/m²)^n/(c₂(R/m²)^n + 1) is the canonical example that mimics ΛCDM at high
curvature while deviating at late times [Level B; src: Hu & Sawicki 2007 [D48-B76]; DGP and
massive-gravity families reviewed in [D48-B77, B78, B81–B83]]. The chameleon screening mechanism
then operates through the f_R-dependent effective mass of the scalaron in high-density regions
[§4.4.7; Lombriser constraints [D48-B89], Sakstein dwarf-star tests [D48-B90]].

### 4.4.7 Screening potentials

Each screening mechanism is a statement about the effective potential felt by the scalar in a
background of density ρ:

- **Chameleon:** V_eff(φ) = V(φ) + ρ e^{βφ/M_pl}; the field's mass m_eff² = V″ + ρ-dependent term
grows in dense environments, so the Compton wavelength λ_C = ℏ/(m_eff c) shrinks below the
inter-object separation and the fifth force is exponentially Yukawa-suppressed outside dense bodies
[Lombriser [D48-B89]; Sakstein [D48-B90]].
- **Vainshtein:** nonlinear derivative self-interactions (from the beyond-Horndeski G_i or Galileon
terms) make the scalar's kinetic term grow near massive sources; inside the Vainshtein radius
r_V ~ (GM/Λ³)^{1/3}-type scale (for DGP, r_V ~ (r_g r_c²)^{1/3}) the scalar decouples and GR is
restored [D48-B77–B80].
- **Symmetron:** a Z₂-symmetric potential whose symmetry is restored in high density, so the
scalar's vacuum expectation value — and hence its coupling — vanishes in dense regions.
- **K-mouflage / disformal:** screening through the kinetic Lagrangian structure and through the
non-universal metric coupling respectively [reviews [D48-B84, D48-B85, D48-B88]].

The unifying mathematical point: screening is always a statement that the *linearized* modification
μ(a, k) reduces to 1 below a scale-dependent radius or density — which is why Solar-System (PPN),
dwarf-galaxy, cluster, and cosmological tests probe different screening regimes of the same theory.

### 4.4.8 Early dark energy as an EFT case study

Early dark energy (EDE) is a useful worked example of how the §4.4 machinery is deployed. An EDE
model introduces a scalar field that contributes a non-negligible fraction f_EDE ~ 5–15% of the total
density near matter–radiation equality (z ~ 3400) and then redshifts away before recombination. The
mechanism: a larger H(z) before recombination shrinks the sound horizon r_s ≈ ∫ c_s dz/H, which in
turn raises the *inferred* H_0 from CMB-calibrated ΛCDM fits — directly attacking the H_0 tension
[D48-B35, D48-B36 Poulin et al. 2019]. In the EFT language, EDE is a specific corner of the Horndeski
G_i space with a rapidly evolving w(z) that asymptotes to w ≈ −1 today; the same μ/Σ formalism that
parametrizes late-time MG applies, but the observable signatures are in the *early* expansion
history rather than the perturbation sector. Current constraints: EDE can relieve the H_0 tension at
the cost of worsening the S_8 tension slightly and requiring fine-tuned initial conditions
[Level C–D for viability; src: [D48-B35, B36, B211, B214]]. The lesson for the framework comparison
of Part 6 is that "early" and "late" modifications of H(z) are not interchangeable: EDE changes
r_s (affecting the *absolute* CMB calibration) while late-time DE changes the *distance* to
recombination — two geometrically distinct knobs that Stage-IV surveys will disentangle.

## 4.5 Large-scale-structure statistics

### 4.5.1 The matter power spectrum

The linear-theory matter power spectrum factors as P(k, z) = P_prim(k) T²(k, z) D²(z), where
P_prim(k) ∝ k^{n_s} is the primordial spectrum (n_s ≈ 0.965 [D48-B21]), T(k) the transfer function
encoding baryon loading, radiation driving, and the matter–radiation equality scale (shape
parameterized by Γ ≈ Ω_m h), and D(z) the linear growth factor normalized to unity today
[Level A for the framework; D33 owns the derivation; reviews [D48-B66, D48-B149, D48-B220]]. The
baryon acoustic oscillation feature appears as a series of wiggles in P(k) with comoving scale set
by the sound horizon at drag epoch, r_d ≈ 147 Mpc — the standard ruler.

### 4.5.2 BAO as a standard ruler

BAO surveys measure two projections of the ruler: the angle-averaged distance
D_V(z)/r_d with D_V = [z (1+z)² D_A² c/H]^{1/3}, and the anisotropic pair D_M(z)/r_d and
D_H(z)/r_d = c/(H(z) r_d). Because r_d is calibrated to ~0.2% by Planck [D48-B21] but can also be
measured internally by full-shape fits, BAO provides a nearly calibration-free expansion-history
probe — the basis of DESI's w(z) constraints [D48-B22–B26, D48-B24, D48-B26].

### 4.5.3 Weak-lensing tomography kernels

The convergence in tomographic bin i is κ_i(θ) = ∫ dχ W_i(χ) δ(χθ, χ), with weight
W_i(χ) ∝ q_i(χ) χ (χ* − χ)/χ* for sources distributed as q_i behind the bin — a kernel peaking at
roughly half the bin's mean distance. The cross-spectrum C_ij^{κκ}(ℓ) = ∫ dχ W_i W_j P(k = ℓ/χ, z)/χ²
is the observable that separates geometric (distance-ratio) information from growth information;
cosmic shear, galaxy–galaxy lensing, and galaxy clustering (the "3×2pt" combination) jointly
constrain {Ω_m, σ_8, w, Σ/μ} [Level A for formalism; KiDS [D48-B37–B40], DES Y3 [D48-B27, B41],
Euclid forecasts [D48-B164]].

### 4.5.4 Fisher-matrix forecasting

Forecasts for Stage-IV surveys are computed with the Fisher matrix
F_{αβ} = Σ_bins (∂D_i/∂θ_α) C_{ij}^{−1} (∂D_j/∂θ_β), where C is the data covariance (including
shape noise, shot noise, and super-sample covariance). The inverse Fisher gives the projected
parameter covariance — the basis of the Euclid/LSST/DESI forecast tables [Level B for methodology;
src: [D48-B164, D48-B29, D48-B28]]. Fisher forecasts assume Gaussian posteriors and known systematics;
the gap between Fisher projections and real posteriors (non-Gaussianity, prior volume, unmodeled
systematics) is itself a documented failure mode (§4.6.5).

### 4.5.5 Beyond linear theory: baryonic feedback and emulators

The linear P(k) machinery fails on small scales (k ≳ 0.1 h Mpc⁻¹) where (i) nonlinear gravitational
collapse boosts power (fitted by halofit/CAMB-class prescriptions [Level B]), and (ii) baryonic
feedback — AGN-driven gas expulsion, star formation — *suppresses* power by 5–30% at k ~ 1–10 h Mpc⁻¹
[Level B; the baryonic-feedback uncertainty is a leading systematic in Stage-IV weak lensing, and
is why the "S₈ tension" cannot be cleanly attributed to new physics without it; src: [D48-B27, B41,
B137, B141–B144]]. Fast emulators (BACCO, EuclidEmulator, and the simulation-calibrated fitting
functions) interpolate N-body/hydro outputs for likelihood evaluation — cross-ref D42 for the
methodology [Level B; src: [D48-B141–B144]].

**Figure description (Fig. D48-5.1).** *The dark-sector equation-of-state plane.* A schematic w(z)
diagram: horizontal axis redshift z from 0 to ~1100 (log scale), vertical axis w. Three curves are
drawn: (i) Λ (horizontal line at w = −1); (ii) CPL quintessence with w_0 = −0.9, w_a = −0.5, showing
evolution from w ≈ −0.4 at z ~ 2 to w ≈ −0.9 today; (iii) an EDE curve showing w spiking near
z ~ 3500 then relaxing to −1. Below the plot, three shaded bands annotate the observational windows:
SNe Ia (z < 2.3, D_L), BAO (z < 2.5, D_V/r_d), CMB (z ~ 1100, r_s calibration). The figure's point:
different observables constrain different epochs of w(z), and no single dataset covers the full
range — the complementarity that makes Stage-IV combinations powerful is geometric, not just
statistical. (Textual description; figure to be rendered in Part 13 archive.)

## 4.6 Statistical inference

### 4.6.1 Likelihood construction

Direct-detection analyses use binned Poisson likelihoods in (E_R, position/time) space;
collider searches use profile-likelihood ratios over background-only vs signal+background
hypotheses; cosmological analyses use Gaussian or pseudo-C_ℓ likelihoods for power spectra and
Poisson likelihoods for cluster counts. The common structure: L(θ) = Π_bins P(n_i | μ_i(θ)) with
μ_i the predicted counts — the forward model is always simulation- or theory-based, which is why
background modeling is the dominant systematic (§3.8; Part 8 owns the methodology details
[D48-B93, D48-B107]).

### 4.6.2 Bayesian evidence and model comparison

Comparing candidate frameworks (e.g., ΛCDM vs CPL quintessence vs EDE) requires the Bayesian
evidence Z = ∫ L(θ) π(θ) dθ, not merely the best-fit likelihood — Z automatically penalizes
parameter volume (the Occam factor). Nested-sampling algorithms (MultiNest, PolyChord, dynesty)
estimate Z directly; MCMC samples the posterior but does not give Z without extra work
[Level B for methodology; cross-ref D42]. The evidence-ratio scale (Jeffreys: Δln Z ≳ 5 is "strong")
is the field's standard for claims like "DESI prefers evolving w" — a 2–3σ frequentist preference
corresponds to much weaker evidence, which is why the DESI hint remains Level C–D
[D48-B26, D48-B212].

### 4.6.3 Prior sensitivity and the look-elsewhere effect

Two subtleties deserve explicit statement because they drive real controversies. First, the
evidence Z depends on the prior π(θ): for a parameter with a wide allowed range (e.g., the axion
photon coupling spanning ten orders of magnitude), the Occam penalty is enormous, and "the data
prefer this model" can reverse under a different but equally defensible prior. Second, scanning
large parameter spaces (the WIMP σ_SI–m_χ plane, the axion mass range) inflates the look-elsewhere
effect: a 3σ fluctuation somewhere in a 10⁴-bin search is expected, which is why the field demands
>5σ *and* a physical mechanism for any discovery claim — the DAMA modulation and the XENON1T excess
are both cautionary instances where the statistical preference was real but the interpretation
remains contested [Level B for the methodology; the specific claims Level C–D; src: [D48-B94–B96,
D48-B100]].

### 4.6.4 MCMC vs nested sampling vs profile likelihood

MCMC (Metropolis–Hastings, Hamiltonian Monte Carlo) explores the posterior efficiently in high
dimensions; nested sampling targets Z and handles multimodal posteriors better; profile likelihood
maximizes over nuisances and is the collider/community standard for upper limits (CLs). The choice
matters because dark-sector posteriors are often multimodal (e.g., DAMA vs null results live in
disjoint regions of coupling space) and prior-sensitive (the evidence depends on π(θ), which is why
"Bayes factor" claims must state priors) [Level B; methodology cross-ref D42].

### 4.6.5 Blind protocols and nuisance parameters

Blind analysis — freezing data selection and cuts before unblinding — is the field's defense against
the "claimed detection" pathology of §2.14. Nuisance parameters (halo model, background rates,
shear calibration, photo-z errors, J-factor uncertainties) are marginalized or profiled; the choice
between marginalization (Bayesian, prior-dependent) and profiling (frequentist, prior-free) is a
documented source of discrepancy between collaborations' headline limits [Level B; the DAMA/COSINE
comparison [D48-B96] is the canonical case where analysis choices, not data, drive the disagreement].

## 4.7 Special functions used

The dark-sector mathematics draws on a compact set of special functions, each appearing in a specific
role:

- **Spherical Bessel functions J_l(x):** the multipole expansion of plane waves e^{ik·x} =
  Σ_l (2l+1) i^l j_l(kx) P_l(cos θ) underlies CMB anisotropies, weak-lensing power spectra, and
  directional-detection angular distributions; j_l(x) → sin x/x at l = 0 and the asymptotic forms
  j_l(x) ~ (1/x) sin(x − lπ/2) for x ≫ l set the small-scale behavior of all harmonic-space
  observables [Level A; src: Dodelson 2003 [D48-B221], Hu & Dodelson 2002 [D48-B220]].
- **Legendre polynomials P_l(cos θ):** the angular basis for multipole moments C_ℓ; addition
theorem Σ_m Y_lm(Ω̂)Y*lm(Ω̂′) = (2l+1)/(4π) P_l(cos γ) connects harmonic-space spectra to real-space
correlation functions.
- **Error functions erf(x), erfc(x):** Gaussian integrals over velocity components — the halo
integral η(v_min) for a Maxwellian distribution reduces to combinations of erf and exp; also the
cumulative probability for Gaussian measurement errors in all calibration chains [Level A].
- **Gamma functions Γ(z):** thermal averages in the early universe (Bose/Fermi integrals), the
freeze-out integral's asymptotic form, and the phase-space factors in decay widths; modified
Bessel functions K_ν appear in the exact thermal average ⟨σv⟩ for non-relativistic baths
(Kolb & Turner [D48-B56]; Jungman et al. [D48-B62]).
- **Exponential integrals E_1, E_i:** the time-integrated energy-loss rates for dark-matter
capture in stars (which set the strongest astrophological constraints on DM–baryon scattering) and
radiative-transfer problems in halo modeling.
- **Confluent hypergeometric functions ₁F₁, ₂F₁:** solutions of the radial Jeans equation for
power-law and NFW-like density profiles, and the Fourier transforms of cusped profiles used in
subhalo lensing calculations.
- **Airy functions Ai(x), Bi(x):** the WKB solutions of the perturbation equations in the
radiation era and the turning-point behavior of the matter transfer function near matter–radiation
equality; they encode why P(k) has a smooth turnover rather than a sharp break.
- **Logarithmic/exponential integral families in halo models:** the NFW profile's projected surface
density and its Fourier transform involve ln and arctan terms; the J-factor integrals for cusped
profiles (∫ρ²dl through a cusp) diverge logarithmically at the center unless a core or cutoff is
imposed — a concrete example of how "special functions" and "systematics" meet (§3.8 item on J-factor
uncertainties).

**Part 4 synthesis.** The mathematical toolkit is now complete: kinematics (§4.1, §4.3), statistical
mechanics and field theory (§4.2), expansion-history and perturbation theory (§4.4, §4.5), inference
(§4.6), and the special-function vocabulary (§4.7) cover every calculation the treatise performs.
What remains is to consolidate these tools into the governing equations themselves — which is
exactly what Part 5 does.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES & EQUATIONS

*(Part 5 archives the equations that govern the dark sector, each with its domain of validity,
assumptions, and status. The classification discipline — exact law vs constitutive relation vs
phenomenological model vs effective field theory — is applied explicitly; §5.3 collects the full
table. Derivations deferred to earlier parts are cross-referenced rather than repeated.)*

## 5.1 Governing equations archive

### 5.1.1 Friedmann equations, continuity, and w

The background expansion (owned by D33; stated here as the substrate of all dark-energy physics):

  H² = (8πG/3) Σ_i ρ_i − k/a² + Λ/3,     ä/a = −(4πG/3) Σ_i (ρ_i + 3p_i),

with the continuity equation ρ̇_i + 3H(ρ_i + p_i) = 0 for each non-interacting component, and the
equation of state w_i = p_i/ρ_i. For a constant-w component, ρ ∝ a^{−3(1+w)}; the acceleration
condition for a smooth dominant component is w < −1/3 [Level A within GR+FLRW; src: [D48-B66,
D48-B69]]. These are *exact consequences* of GR under the FLRW symmetry assumption — their status as
"laws" is conditional on GR and on homogeneity/isotropy, both of which are tested (not assumed) by
the data [Level A for the mathematics; Level B for the empirical support].

**Worked example — ΛCDM distance check with unit verification (Level A).**
For Planck 2018 cosmology [D48-B21]: Ω_m = 0.315, Ω_Λ = 0.685, H_0 = 67.4 km s⁻¹ Mpc⁻¹.
At z = 1, E(z) = sqrt(Ω_m(1+z)³ + Ω_Λ) = sqrt(0.315 × 8 + 0.685) = sqrt(3.205) ≈ 1.790, so
H(z=1) ≈ 120.6 km s⁻¹ Mpc⁻¹ — expansion was ~1.8× faster then than now.

The comoving distance χ = (c/H_0) ∫_0^1 dz/E(z). Numerically, ∫_0^1 dz/E(z) ≈ 0.765 (the integrand
falls from 1 at z = 0 to 0.559 at z = 1). With c/H_0 = 299792/67.4 ≈ 4448 Mpc:
χ(1) ≈ 4448 × 0.765 ≈ 3400 Mpc.

Unit check: c/H_0 has units (km s⁻¹)/(km s⁻¹ Mpc⁻¹) = Mpc ✓; times dimensionless integral = Mpc ✓.

Then D_L = (1+z)χ = 2 × 3400 ≈ 6800 Mpc ≈ 6.8 Gpc, and the distance modulus
μ = 5 log₁₀(D_L/10 pc) = 5 log₁₀(6.8 × 10⁹/10) = 5 log₁₀(6.8 × 10⁸) ≈ 5 × 8.83 ≈ 44.2.

Interpretation: a Type Ia supernova at z = 1 in this cosmology has μ ≈ 44.2 — the quantity SNe Ia
measure. A universe with Ω_Λ = 0 (matter only) would give χ ≈ 4448 × ∫_0^1 dz/(1+z)^{3/2} =
4448 × (2 − √2) ≈ 2600 Mpc, D_L ≈ 5200 Mpc, μ ≈ 43.6 — a 0.6-mag difference that is exactly the
acceleration signal [Level A for the arithmetic; the 0.765 integral is numerical, flagged as
approximate; the comparison illustrates *why* the SN Ia result was decisive].

### 5.1.2 Boltzmann equation and the Lee–Weinberg scaling

The relic-abundance equation (derived in §4.2.1):

  sH dY/dx = −(s/x) ⟨σv⟩ (Y² − Y_eq²),    x ≡ m_χ/T,

with the s-wave freeze-out approximation giving the Lee–Weinberg scaling

  Ω_χ h² ≈ (3 × 10⁻²⁷ cm³ s⁻¹) / ⟨σv⟩.

Domain of validity: thermal equilibrium maintained until freeze-out (x_f ~ 20–30), velocity-
independent annihilation, radiation-dominated expansion at freeze-out; corrections for p-wave,
resonances, coannihilation, and entropy injection are documented in [D48-B42, B56, B62, B66].
Status: Level A for the equation's derivation from kinetic theory; Level B for the numerical
prefactor (depends on g_* and the precise freeze-out criterion).

### 5.1.3 Axion misalignment scaling

For the QCD axion (or any ULA) produced by vacuum misalignment (§4.2.3):

  Ω_a h² ∝ θ_i² f_a^{7/6} m_a^{−1/2},

where θ_i = a_0/f_a is the initial misalignment angle, f_a the axion decay constant, and the 7/6
exponent arises because m_a(T) ∝ T^{−3.7} near the QCD transition (the anharmonic correction for
θ_i → π modifies the exponent and adds a logarithmic factor). The DFSZ/KSVZ classes fix the
axion–photon coupling g_{aγγ} ∝ 1/f_a with model-dependent coefficients [Level B for the scaling;
src: [D48-B43–B46]; the full temperature-dependent derivation belongs to Part 5 continuation or
Part 6 Ch. 6.3].

### 5.1.4 Indirect-detection fluxes: J and D factors

The γ-ray/neutrino flux from annihilating or decaying DM along a line of sight:

  Annihilation:  dΦ/dE = (⟨σv⟩ / 8π m_χ²) × (dN_γ/dE) × J,    J = ∫ ρ² dl  [GeV² cm⁻⁵ sr⁻¹],
  Decay:         dΦ/dE = (1/4π m_χ τ) × (dN_γ/dE) × D,        D = ∫ ρ dl    [GeV cm⁻² sr⁻¹],

with the 1/8π = (1/2)(1/4π) accounting for identical-particle annihilation, dN_γ/dE the photon
spectrum per annihilation/decay, and the integrals over the DM density squared (annihilation) or
linear density (decay) along the line of sight, optionally integrated over solid angle for extended
sources [Level A for the formal structure; Level B for J/D values, which carry the largest
astrophysical systematic — dwarf-spheroidal mass profiles [D48-B193, D48-B199]]. For a cusped NFW
profile ρ ∝ 1/(r(r_s+r)²), J for a dwarf spheroidal is dominated by the inner ~r_s region and is
finite only because ρ² ∝ r⁻² integrates as ∫dr/r² × r² = finite — but the result is sensitive to the
inner slope and the velocity-dispersion-based mass normalization, giving J-factor uncertainties of
a factor ~2–3 [Level B; src: [D48-B193, B199]]. The flux formulas are exact given ρ(r); all
uncertainty enters through the halo profile and the particle-physics inputs (⟨σv⟩, τ, m_χ, dN/dE).

### 5.1.5 Direct-detection rate equation

The working equation for all direct-detection forecasts (full kinematics in §4.3):

  dR/dE_R = (ρ_χ/m_χ) (σ_0 / 2 μ_A²) F²(E_R) η(v_min, t)   [counts kg⁻¹ day⁻¹ keV⁻¹],

with η the velocity integral and v_min = sqrt(m_N E_R/2μ_A²). SI vs SD enter through σ_0's operator
structure and F²; electron scattering replaces the nuclear form factor with atomic response
functions and μ_A with the electron-reduced mass [Level B; src: Lewin & Smith [D48-B93], Essig et
al. [D48-B110]]. The nonrelativistic effective-operator expansion (O_1…O_15) generalizes σ_0 to a
sum over momentum-dependent operators — O_1 is the canonical SI scalar, O_4 the canonical SD
axial-vector, and the remaining operators encode momentum dependence (q², q⁴), velocity dependence
(v⊥, v∥), and isospin-violating combinations — each with its own form factor and recoil spectrum;
the formalism is cataloged for Part 10 Ch. 10.1 [Level B; src: [D48-B91–B93]]. The practical
consequence: a limit quoted "on σ_SI" applies only to O_1-like couplings; momentum-dependent or
isospin-violating DM can have a large true cross section while evading the canonical limit — a
subtlety that makes the "WIMP exclusion" claim conditional on the operator assumed [Level B for the
formalism; Level C for the phenomenological gap].

### 5.1.6 Modified-gravity effective equations

The model-independent parametrization of linear departures from GR on cosmological scales:

  k² Ψ = −4πG μ(a,k) a² ρ Δ,      k² (Φ + Ψ) = −8πG Σ(a,k) a² ρ Δ,

where Ψ is the Newtonian (dynamical) potential, Φ + Ψ the lensing potential, and μ, Σ the
effective modifications [Level B for the framework; src: Baker–Ferreira–Skordis PPF [D48-B88],
Clifton et al. [D48-B84]]. GR corresponds to μ = Σ = 1; particle DM also gives μ = Σ = 1 because
the dark matter clusters in both potentials identically — the Σ/μ ≠ 1 split is the cleanest MG
diagnostic. The CPL form w(a) = w_0 + w_a(1−a) [D48-B180, B181] and the MOND interpolation
μ_MOND(x) = x/(1+x), x = a/a_0, a_0 ≈ 1.2 × 10⁻¹⁰ m s⁻² [D48-B14, B72, B73] are the two
phenomenological anchors; f(R) designer models relate μ, Σ, and the background expansion through
the scalaron [D48-B76].

### 5.1.7 GW propagation and dispersion constraints

Gravitational waves test the tensor sector directly. The two relevant constraints:

- **Speed:** GW170817/GRB 170817A gives |c_T/c − 1| ≲ 10⁻¹⁵, excluding most scalar-tensor and
  braneworld models that modify the tensor propagation speed [Level A for the bound; src:
  LIGO/Virgo 2017 [D48-B153]].
- **Dispersion:** modified dispersion ω² = k² c² [1 + Σ_n α_n (k/M)ⁿ] would make high-frequency
  components arrive first; current bounds on α_1, α_2 from LIGO/Virgo binary mergers are at the
  Planck-suppressed level for n = 1 and weaker for n ≥ 2 [Level B; src: [D48-B153, B154]].
- **Luminosity distance:** GWs measure d_L^GW directly (standard sirens [D48-B160]); comparing
  d_L^GW with the EM-inferred distance tests whether GWs and photons propagate identically — the
  distance-duality and modified-gravity probe. A discrepancy between d_L^GW and d_L^EM would signal
  either modified propagation (e.g., gravitational-wave friction in scalar-tensor theories, which
  also affects c_T) or new physics in the source's EM emission; the current agreement across
  GW170817's counterpart is a Level B constraint on both.

## 5.2 Equation catalog table

*(Symbol | expression | units | domain of validity | derivation pointer | evidence level)*

| Equation | Symbol | Expression | Units | Validity | Pointer | Level |
|---|---|---|---|---|---|---|
| Friedmann | H² | (8πG/3)Σρ − k/a² + Λ/3 | s⁻² | GR + FLRW | §5.1.1, D33 | A |
| Continuity | ρ̇ | −3H(ρ+p) | J m⁻³ s⁻¹ | barotropic components | §5.1.1 | A |
| EOS | w | p/ρ | — | per component | §5.1.1 | A |
| Boltzmann | dY/dx | −(s/x)⟨σv⟩(Y²−Y_eq²)/sH | — | thermal relics | §4.2.1, 5.1.2 | B |
| Lee–Weinberg | Ωh² | 3×10⁻²⁷ cm³s⁻¹/⟨σv⟩ | dimensionless | s-wave freeze-out | §5.1.2 | B |
| Misalignment | Ω_a h² | ∝ θ_i² f_a^{7/6} m_a^{−1/2} | dimensionless | bosonic DM | §4.2.3, 5.1.3 | B |
| Annihilation flux | dΦ/dE | (⟨σv⟩/8πm²)(dN/dE)J | cm⁻²s⁻¹ | annihilating DM | §5.1.4 | A/B |
| Decay flux | dΦ/dE | (1/4πmτ)(dN/dE)D | cm⁻²s⁻¹ | decaying DM | §5.1.4 | A/B |
| DD rate | dR/dE_R | (ρ/m)(σ_0/2μ²)F²η | kg⁻¹day⁻¹keV⁻¹ | elastic scattering | §4.3, 5.1.5 | B |
| v_min | v_min | √(m_N E_R/2μ²) | km/s | elastic kinematics | §4.3.1 | A |
| Helm FF | F_SI² | [3j_1(qr_n)/qr_n]²e^{−(qs)²} | — | SI coherent | §4.3.2 | B |
| CPL | w(a) | w_0 + w_a(1−a) | — | late-time DE | §4.4.2 | B |
| KG in FRW | φ̈ | −3Hφ̇ − V′ | s⁻² | canonical quintessence | §4.4.3 | A |
| k-essence c_s² | c_s² | P_,X/(P_,X + 2XP_,XX) | — | P(X,φ) models | §4.4.4 | B |
| μ–Σ | k²Ψ, k²(Φ+Ψ) | −4πGμa²ρΔ, −8πGΣa²ρΔ | s⁻² | linear MG | §5.1.6 | B |
| MOND μ | μ(x) | x/(1+x), x = a/a_0 | — | galaxy scales | §5.1.6 | C |
| c_T bound | c_T/c | = 1 ± 10⁻¹⁵ | — | GW propagation | §5.1.7 | A |
| BAO ruler | D_V/r_d | [z(1+z)²D_A²c/H]^{1/3}/r_d | — | z ~ 0.3–2.3 | §4.5.2 | A |
| S₈ | S₈ | σ_8(Ω_m/0.3)^{1/2} | — | LSS+WL combo | §3.4 | A |

## 5.3 Exact laws vs constitutive vs phenomenological vs EFT

The classification that prevents category errors throughout the treatise:

| Class | Definition | Domain examples | Epistemic note |
|---|---|---|---|
| **Exact laws** | Mathematical consequences of stated postulates, no free parameters beyond constants | Friedmann equations (given GR+FLRW); continuity equation; two-body recoil kinematics; J/D-factor flux integrals; GW dispersion relation | Level A as mathematics; their *applicability* to cosmology is Level B (tested) |
| **Constitutive relations** | Material/medium-specific closures inside an exact framework | Helm form factor; nuclear spin structure functions; atomic Migdal response; transfer function T(k) for a given cosmology | Level B–C; model-dependent but calculable |
| **Phenomenological parametrizations** | Flexible fits with no microscopic commitment | CPL w(a); μ(a,k)/Σ(a,k); binned w(z); MOND μ(x) interpolation; PPF framework | Level B as fits; Level C–D as physics |
| **Effective field theories** | Systematic low-energy expansions of unknown UV physics | Horndeski G_i functions; nonrelativistic DM operators O_1–O_15; chameleon/symmetron potentials | Level B for the EFT framework; Level D for any specific UV completion |
| **Speculative proposals** | Unverified microphysical interpretations | WIMPzilla production; Verlinde emergent gravity; backreaction solutions to H₀ | Level D–E; never presented as established |

**Part 5 synthesis.** The governing-equation archive is complete: every equation the treatise uses is
now cataloged with its derivation pointer, units, domain of validity, and epistemic class. The key
discipline this part enforces is that "the equation is exact" and "the model is correct" are
separate claims — Friedmann is exact *given* FLRW, but whether FLRW + ΛCDM + a specific DM candidate
is the right universe is an empirical question Parts 6–12 address. Part 6 now turns these equations
into the competing theoretical frameworks.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    X — Advanced Frontiers and Emerging Physics
CURRENT DOMAIN:        48 — Dark Matter and Dark Energy Physics
CURRENT DOCUMENT ID:   PHYS-D48
CURRENT PART:          Parts 1–5 complete; Part 6 next
CURRENT CHAPTER:       Part 4 complete (Ch. 4.1–4.7); Part 5 complete (Ch. 5.1–5.3)
COMPLETED SECTIONS:    Part 4 remainder (Inst-04): §4.3 (DD kinematics: dR/dE_R, Helm SI & SD
                       spin form factors, truncated-Maxwellian velocity distribution & analytic η,
                       annual-modulation Fourier decomposition, directionality, Migdal sudden-
                       approximation formalism, electron scattering; worked example: 50 GeV WIMP on Xe
                       → E_0 ≈ 11.1 keV, E_R^max ≈ 82 keV at v_esc, unit-checked; Fig. D48-4.1
                       described); §4.4 (DE math: FLRW distances, CPL ρ_DE evolution, KG-in-FRW,
                       k-essence c_s² stability, Horndeski G_i EFT, f(R) scalaron map, chameleon/
                       Vainshtein/symmetron/K-mouflage/disformal screening potentials); §4.5 (LSS:
                       P(k) factorization, BAO standard ruler D_V/r_d, lensing tomography kernels,
                       Fisher forecasting); §4.6 (inference: Poisson/Gaussian likelihoods, Bayesian
                       evidence & Occam factor, MCMC vs nested sampling vs profile likelihood, blind
                       protocols, nuisance marginalization vs profiling); §4.7 (special functions:
                       j_l/P_l harmonics, erf/ec, Γ & K_ν thermal integrals, E_i capture integrals).
                       Part 5 complete: §5.1.1–5.1.7 (Friedmann/continuity/w; Boltzmann + Lee–Weinberg;
                       axion misalignment scaling; J/D-factor fluxes; DD rate equation; μ–Σ MG
                       parametrization + MOND interpolation; GW c_T bound & dispersion & standard
                       sirens); §5.2 equation catalog (19 rows); §5.3 five-class epistemic
                       classification table (exact/constitutive/phenomenological/EFT/speculative)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 6 Theoretical Frameworks & Models (~7,500 w per TOC): Ch. 6.1 ΛCDM;
                       6.2 thermal-WIMP; 6.3 axion/ALP; 6.4 sterile neutrino; 6.5 PBH; 6.6 non-thermal
                       & exotic; 6.7 SIDM/WDM/FDM; 6.8 DE frameworks (Λ/quintessence/phantom/
                       k-essence/coupled/Chaplygin/holographic-Verlinde); 6.9 MG frameworks (MOND/TeVeS/
                       f(R)/DGP/Galileon-Horndeski/massive gravity/nonlocal); 6.10 comparison matrix.
                       Then Parts 7–15 (~39,500 w remaining after Part 6; cumulative 28,762 of
                       85,000 target ≈ 34%)
APPROXIMATE WORD COUNT: 7,136 (wc -w of this installment; cumulative 28,762 of 85,000 target, ~34%)
SOURCES CONSULTED:     plan/RECONNAISSANCE.md; plan/TOC_AND_ALLOCATION.md; plan/BIBLIOGRAPHY.md;
                       MASTER_DIRECTIVE.md; BLUEPRINT.md; standards/STANDARDS_ADDENDUM.md;
                       installments/PHYS-D48-Inst-01/02/03.md
EQUATIONS DOCUMENTED:  dR/dE_R = (ρ/m)(σ_0/2μ²)F²η(v_min,t); v_min = √(m_N E_R/2μ²);
                       E_R^max = 2μ²v²/m_N (worked: 50 GeV Xe → 11.1 keV scale, 82 keV tail);
                       Helm F_SI² = [3j_1(qr_n)/qr_n]²e^{−(qs)²}; η Fourier series; Migdal sudden
                       approximation; KG φ̈+3Hφ̇+V′=0; k-essence c_s² = P_,X/(P_,X+2XP_,XX);
                       Horndeski L = ΣG_i L_i; f(R) scalaron V(f_R); chameleon V_eff; Vainshtein r_V;
                       P(k) = P_prim T² D²; C_ij^κκ = ∫W_iW_jP/χ² dχ; Fisher F_αβ; evidence
                       Z = ∫Lπ dθ; Friedmann H² & ä/a; ρ̇+3H(ρ+p)=0; sH dY/dx Boltzmann;
                       Ωh² ≈ 3e-27/⟨σv⟩; Ω_a h² ∝ θ_i²f_a^{7/6}m_a^{−1/2}; annihilation/decay fluxes
                       (J/D factors); μ–Σ Poisson equations; MOND μ(x)=x/(1+x); c_T bound;
                       D_V/r_d BAO; S_8 definition; CPL w(a)
IMPORTANT CONCEPTS ESTABLISHED: recoil spectrum = convolution of particle physics (σ_0, m_χ, F) and
                       astrophysics (f(v), ρ_χ); Helm coherence loss vs SD spin structure; velocity
                       integral η(v_min) as the modulation carrier; Migdal = detection-channel
                       modification not new candidate; k-essence c_s² stability criterion;
                       Horndeski = most general ghost-free scalar-tensor; screening = density/scale-
                       dependent restoration of GR; Fisher forecasts assume Gaussianity; evidence Z
                       penalizes prior volume (Occam); five-class epistemic table separating exact
                       laws from phenomenological fits — "equation is exact" ≠ "model is correct"
CROSS-REFERENCES CREATED: D33 (FLRW/distances/P(k) derivations), D17 (GR/PPN), D21/D22 (QFT operators,
                       neutrino physics), D07 (Boltzmann ensembles), D31 (cluster/halo profiles),
                       D42 (inference methodology), D34 (PBH), D35 (GW sirens), D46/D47 (string
                       axiverse — deferred to Part 10)
UNRESOLVED RESEARCH QUESTIONS: LSND/MiniBooNE anomalies and primary MACHO/EROS/OGLE survey papers
                       (Alcock et al. 2000; Afonso et al. 2003; Wyrzykowski et al. 2011) still lack
                       dedicated bibliography keys — carried forward; add at Part 15. Tremaine–Gunn
                       bound cited via Dodelson & Schmidt [D48-B66]. XENON1T/XENONnT low-energy excess
                       background-modeling references need Part-15 primary entries.
KNOWN ERRORS REQUIRING REVIEW: none identified
EXACT NEXT GENERATION TASK: Write PHYS-D48-Inst-05.md — Part 6 Theoretical Frameworks & Models
                       complete (Ch. 6.1 ΛCDM through Ch. 6.10 framework comparison matrix, ~7,500 w);
                       if budget allows begin Part 7 DM-evidence phenomena (Ch. 7.1 rotation curves,
                       Ch. 7.2 clusters). Scope note: TOC_AND_ALLOCATION planned Part 6 across Inst-04/05;
                       actual completion shifted to Inst-05 due to Part 4 remainder absorbing Inst-04.
                       Target ~8,000 w. Part 6 must apply the §5.3 epistemic classes to every framework
                       (ΛCDM Level A geometry / C–D microphysics; WIMP/axion/sterile/PBH/SIDM/FDM at
                       their actual evidence levels; DE models; MG models with screening status).
```
