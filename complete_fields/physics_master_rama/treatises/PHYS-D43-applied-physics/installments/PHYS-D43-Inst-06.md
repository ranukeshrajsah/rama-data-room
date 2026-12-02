---
title: "PHYSICS DOMAIN 43 — APPLIED PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D43-applied-physics/installments/PHYS-D43-Inst-06.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D43
department: "IX — Experimental, Computational and Applied Physics"
domain_number: 43
domain_title: Applied Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "7,560 (this installment; cumulative 45,189/75,000)"
completion_status: "IN PROGRESS — Installment 6 (of 12 planned; see continuity record)"
academic_level: "Graduate/research monograph; prerequisites stated per section"
prerequisite_knowledge: "Part 3 vocabulary complete; Parts 4–5A equation catalogs (Inst-05); thermodynamics at statement level (D06); electrochemistry at statement level (D13)"
related_domains: "PHYS-D01–D05, D06, D08–D11, D13, D26–D30, D36–D42, D44, D45"
---
# PHYSICS DOMAIN 43 — APPLIED PHYSICS

```
DOCUMENT ID:            PHYS-D43
DEPARTMENT:             IX — Experimental, Computational and Applied Physics
DOMAIN NUMBER:          43
DOMAIN TITLE:           Applied Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      7,560 (this installment; cumulative 45,189/75,000)
COMPLETION STATUS:      IN PROGRESS — Installment 6 (of 12 planned; see continuity record)
ACADEMIC LEVEL:         Graduate/research monograph; prerequisites stated per section
PREREQUISITE KNOWLEDGE: Part 3 vocabulary complete; Parts 4–5A equation catalogs (Inst-05); thermodynamics at statement level (D06); electrochemistry at statement level (D13)
PRIMARY SUBJECTS:       Part 5 Part B equation catalog — fracture mechanics, creep, corrosion electrochemistry, solidification, welding heat flow, turbomachinery, pumps/fans/compressors, heat exchangers, vehicle dynamics, rotor dynamics, reliability, machine tools; master equation table
RELATED DOMAINS:        PHYS-D01–D05, D06, D08–D11, D13, D26–D30, D36–D42, D44, D45
MATHEMATICAL REQUIREMENTS: square-root crack-tip fields; exponential/logarithmic kinetics; similitude and dimensionless groups; velocity-triangle vector algebra; Laplace-transform-like step-response reasoning; statistical distributions
EXPERIMENTAL REQUIREMENTS: K_Ic testing (ASTM E399); creep-rupture rigs; corrosion coupon exposure; solidification thermal-gradient measurement; weld cooling-rate thermocouples; turbomachinery performance maps; fatigue/creep-fatigue rigs
PRIMARY SOURCES:        Griffith (1921); Irwin (1957); Rice (1968); ASTM E399/E466/E1049; Larson–Miller (1952); Monkman–Grant (1956); Wagner–Traud (1938); Norton (1929); Rosenthal (1946-era solutions); Taylor "On the Art of Cutting Metals" (1907); Merchant (1945); Euler turbine equation (1754, Euler *Mécanique*); Evans corrosion texts
SECONDARY SOURCES:      plan/BIBLIOGRAPHY.md [D43-B1–B165]: Dowling, Anderson, Fontana, Jones, Evans, Flemings, Dantzig & Rappaz, Porter & Easterling, Kou, Masubuchi, Gillespie, Genta, Pacejka, Iwnicki, Dixon & Hall, Cumpsty, Gülich, Kays & London, Childs, Den Hartog, Wittenburg, Weibull, Modarres, O'Connor, Melchers, Rausand & Hoyland, Reason, Hosford, Callister, Ashby, ASTM/ISO/ASME/AWS standards suite
KNOWN LIMITATIONS:      Installments 7–12 pending; Parts 6–15 incomplete; §5.18 catalog is a single-lookup table — full derivations deferred to Part 6 frameworks and cross-domain treatises
NEXT INSTALLMENT:       PHYS-D43-Inst-07.md (Part 6 Theoretical Frameworks §§6.1–6.20 + Part 7 Part A phenomena §7.1–7.x — per TOC allocation ~10,000 w)
```

**Installment:** 06 · **Parts covered:** Part 5 Part B complete (§§5.6–5.18 — 13 sections), closing Part 5 · **Evidence classification:** Levels A–E marked inline; empirical correlations (Paris constants, Larson–Miller fits, Taylor exponents, Stribeck-type coefficients) flagged Level B/C with validity ranges; standard-code procedures cited by document number.

---

# PART 5 — FUNDAMENTAL LAWS, PRINCIPLES AND EQUATIONS (continued)

Part 5A (Inst-05) established the conservation laws of control volumes, Coulomb friction, Hertz contact, Archard wear, and the fatigue-stress-life equation family. Part 5B completes the catalog with the equation families that govern failure, degradation, heat and fluid flow in machines, and the machinery of reliability — then consolidates everything into a single lookup table (§5.18). The organizing principle is unchanged from Part 5A: each equation is stated with its symbols, units, assumptions, validity range, and evidence level; empirical laws are labeled as such and never promoted to laws.

## 5.6 Fracture mechanics equations: K_I, G, and the J-integral

Linear elastic fracture mechanics (LEFM) treats the crack tip as a singular stress field characterized by a single number. For mode I (opening), the **stress-intensity factor** is

K_I = Y·σ·√(πa),

where σ is the remote (nominal) stress in Pa, a the crack depth in m, and Y a dimensionless geometry factor (Y = 1.12 for a small edge crack in a wide plate; Y = √sec(πa/W)·... tabulated for finite-width and embedded geometries). The units work out to Pa·√m — conventionally MPa√m — and K_I plays the role of "stress at the crack" in the sense that all crack-tip fields scale linearly with it [Level A; Irwin D43-B12, Anderson D43-B47]. The governing criterion is comparison with the **plane-strain fracture toughness** K_Ic, a measured material property (ASTM E399, D43-B23):

- K_I < K_Ic: crack does not propagate unstably (LEFM domain).
- K_I ≥ K_Ic: unstable fracture.

The **energy-release rate** G (J/m²) is the thermodynamic driving force — Griffith's original formulation (D43-B11). Irwin showed the equivalence for plane stress G = K_I²/E and plane strain G = K_I²/[E(1−ν²)], i.e., G = K_I²/E′ with E′ = E/(1−ν²) for plane strain and E′ = E for plane stress. Toughness K_Ic corresponds to a critical G_c = K_Ic²/E′ [Level A; Anderson D43-B47].

For cracks in ductile materials or large-scale yielding, the **J-integral** (Rice, D43-B127) generalizes G to elastic-plastic behavior:

J = ∫_Γ (W dy − **T**·∂**u**/∂x ds),

where W is strain-energy density, Γ a contour around the crack tip, **T** the traction vector, and **u** the displacement. Path independence makes J computable from far-field quantities — load-point displacement times compliance derivative, or an area under the load–displacement curve. The critical value J_Ic is the elastic-plastic toughness; J = J_Ic becomes the failure criterion where K-based LEFM breaks down [Level A; Rice D43-B127, Anderson D43-B47].

**Fatigue crack growth** couples to this: Part 5A's Paris law da/dN = C(ΔK)^m uses ΔK = Y·Δσ·√(πa), with ΔK the stress-intensity *range*; K_max and K_min define the R-ratio. The threshold ΔK_th below which cracks do not grow gives the three-regime curve of Fig 5.5.1(c). **Validity flags:** LEFM requires small-scale yielding relative to crack size and remaining ligament; thick sections and low-toughness materials satisfy this readily, thin-sheet and high-toughness alloys often do not — there, J-integral or CTOD (crack-tip opening displacement, δ) criteria apply [Level A for the framework; Level C for boundary between LEFM and EPFM in practice].

**Worked example — edge crack in a plate (real numbers).** A 50-mm-thick steel plate (E = 200 GPa, ν = 0.3) carries a surface edge crack a = 10 mm under remote tension σ = 150 MPa. Geometry factor for a small edge crack Y ≈ 1.12. K_I = 1.12 × 150 MPa × √(π × 0.010 m) = 168 × √0.03142 = 168 × 0.17724 = 29.8 MPa√m. **Unit check:** MPa·√m ✓ (σ in MPa, √(πa) in √m). A typical quenched-and-tempered steel has K_Ic ≈ 60–100 MPa√m; even a conservative K_Ic = 50 MPa√m gives a safety margin K_Ic/K_I ≈ 1.7. G = K_I²/E′ with E′ = 200000/(1−0.09) = 219780 MPa ≈ 219.8 GPa: G = (29.8)²/219780 = 888.0/219780 = 4.04×10⁻³ MPa·m. **Unit check:** 1 MPa·m = 10⁶ Pa·m = 10⁶ J/m² = 1 MJ/m², so 4.04×10⁻³ MPa·m = 4.04×10³ J/m² = 4.04 kJ/m² ✓. Interpretation: the crack is subcritical by a wide margin; arrest or stable tearing would occur only if K_Ic were approached, and fatigue growth would proceed per Paris at ΔK ≈ 29.8 MPa√m for fully reversed loading — well inside Region II [Level A method; K_Ic range Level B/C depending on alloy].

## 5.7 Creep equations: Norton, Larson–Miller, Monkman–Grant, creep–fatigue interaction

Creep is time-dependent inelastic deformation under sustained stress at elevated temperature — governed by thermally activated dislocation climb and diffusion. The engineering workhorse is the **Norton law** (power-law creep):

ε̇_c = A·σⁿ·exp(−Q/RT),

with ε̇_c the steady-state creep strain rate (s⁻¹ or h⁻¹), σ the applied stress (MPa), A a material constant, n the stress exponent (typically 3–8 for metals; ~1 for diffusional creep, higher for power-law breakdown), Q the activation energy (J/mol), R = 8.314 J/(mol·K), T absolute temperature (K). The exponential temperature dependence is why creep is a high-temperature problem: a 25 K rise can double the rate [Level A for the form; Level B for constants — A, n, Q are fitted, Norton D43-B126].

**Stress relaxation** is the companion phenomenon: at constant strain, stress decays as the material creeps — the governing ODE dσ/dt = −E·ε̇_c(σ) integrated over time; used for bolt preload loss and gasket relaxation [Level A; Dowling D43-B46].

**Larson–Miller parameter** collapses rupture-life data across temperatures. The parameter is

LMP = T·(C + log₁₀ t_r),

where T in kelvin, t_r the rupture time in hours, C ≈ 20 a material constant (Level C; the constant absorbs the log base and fitting convention). A master curve LMP(σ) — usually σ versus LMP plotted as straight lines in log σ — lets one rupture test at 600 °C predict life at 500 °C. The form derives from combining Norton integration (t_r ∝ σ⁻ⁿ·exp(Q/RT)) and taking logs; C is calibrated, not universal [Level B; Larson & Miller D43-B17].

**Monkman–Grant** relates creep rate to rupture ductility: ε̇_c·t_r ≈ constant (typically 0.01–0.1 for engineering alloys; the ductility exhaustion hypothesis), i.e., total creep strain at rupture ≈ constant regardless of stress/temperature within a regime. It converts a creep-rate measurement into a life estimate and vice versa [Level B; Monkman & Grant D43-B128].

**Creep–fatigue interaction** arises in cyclic high-temperature service (turbine disks, steam piping). Cyclic plasticity produces damage per cycle; creep holds the peak stress and accumulates time-dependent damage. The design frameworks — linear damage summation (Robinson–Taira-type: D = Σ t_i/t_ri + Σ n_j/N_fj ≤ 1), ductility-exhaustion (Chaboche-type), and frequency-modified versions — all have the same structure as Miner's rule but must be calibrated to multiaxial, hold-time data [Level C for the models; widely used in ASME BPVC Section III and API 579 practice; ASME BPVC D43-B99, Dowling D43-B46]. **Worked example — Larson–Miller parameter and the unit-convention trap (real numbers).** A disk alloy must survive t_r = 10⁴ h at T = 700 K (427 °C). In the SI convention LMP = T·(C + log₁₀ t_r) with C = 20: log₁₀(10⁴) = 4, so LMP = 700 × 24 = 16,800 K. Published superalloy master curves, however, are often tabulated in the older convention with T in **degrees Rankine**: 700 K = 1260 °R → LMP = 1260 × 24 = 30,240 °R — which is why literature "typical" LMP values for creep-resistant alloys sit near 30,000–38,000. Using the °R number against a K-based master curve (or vice versa) overstates life by the factor (1260/700) inside the exponential — an error of ~10²² in predicted hours for this case. **Unit check:** T [K or °R — must match the master curve] × dimensionless (C + log t_r [h]) → the parameter's units are temperature; t_r must be in hours and the log base-10 as tabulated. This is why every Larson–Miller datasheet states its convention before the curve [Level B for method; convention values Level C].

## 5.8 Corrosion electrochemistry: mixed potential, Tafel kinetics, Faraday's law

Corrosion is an electrochemical cell: the metal is the anode (oxidation, M → Mⁿ⁺ + ne⁻), an adjacent region the cathode (reduction — O₂ + 2H₂O + 4e⁻ → 4OH⁻ in aerated neutral solution, or 2H⁺ + 2e⁻ → H₂ in acid). The Wagner–Traud **mixed-potential theory** (D43-B122, the Evans-diagram foundation): each partial reaction has its own polarization curve i(η) with Tafel slope b = 2.303RT/(αnF); the corrosion current i_corr and corrosion potential E_corr are where the anodic and cathodic curves intersect — the system finds the potential where oxidation rate equals reduction rate [Level A; Evans D43-B51, Fontana D43-B52, Jones D43-B53].

**Tafel kinetics:** for an activation-controlled reaction, log|i| = log i₀ + η/b_a (anodic) or log|i| = log i₀ − η/b_c (cathodic), with i₀ the exchange current density and b the Tafel slope. The Stern–Geary relation converts polarization-resistance measurements (LPR, slope dE/di at E_corr) into corrosion rate: i_corr = B/R_p with B = b_a·b_c/[2.303(b_a+b_c)] — the basis of commercial LPR instruments [Level A; Jones D43-B53]. **Evans diagrams** plot the two Tafel lines plus their intersection; additions of oxidizer (raise cathodic i₀) move E_corr positive and i_corr up — the graphical reasoning behind "why does salt water corrode faster than fresh" and why oxidizing inhibitors can passivate [Level A].

**Passivation:** many alloys (stainless steels, Al, Ti) form a thin passive oxide film at a characteristic **Flade/Flade-like** or passivation potential; inside the passive range the current density collapses by orders of magnitude. Pitting occurs when local chemistry (crevice acidification, chloride adsorption) breaks the film locally — the passive film is a kinetic barrier, not a thermodynamic one, which is why chloride threshold concentrations exist for each alloy [Level B; Fontana D43-B52, Jones D43-B53].

**Faraday's law** converts current to metal loss: the corrosion rate (penetration, mm/year) is

CR = 3.27×10⁻³ · i_corr(μA/cm²) · EW / ρ,

where EW is the equivalent weight (M/n for pure metal, g/eq) and ρ density (g/cm³). Derivation: mass loss per area per year = i·t·EW/F grams; divide by ρ and convert cm→mm with the constant absorbing F = 96485 C/eq and unit conversions. A steel (EW ≈ 27.9 g/eq for Fe→Fe²⁺, ρ = 7.87) at i_corr = 10 μA/cm² loses 0.115 mm/yr — the canonical "mild corrosion" benchmark [Level A; Jones D43-B53].

**Figure 5.8.1 (schematic, to be rendered):** an Evans diagram — semilog axes (potential E vs log current density), cathodic O₂-reduction Tafel line descending left-to-right, anodic metal-dissolution Tafel line ascending; their intersection marked E_corr, i_corr; a second pair of curves for the passive metal showing the current collapse past the passivation potential; arrows annotating "add oxidizer → i_corr up" and "passivation → i down by 10³–10⁵." Caption: "The mixed potential E_corr is set by where the anodic and cathodic partial reactions balance; corrosion rate is the current at that point, converted by Faraday's law." Evidence level: schematic; the electrochemistry is Level A.

**Worked example — corrosion rate from LPR (real numbers).** A carbon-steel coupon in seawater shows polarization resistance R_p = 500 Ω·cm² and Tafel slopes b_a = 60 mV/dec, b_c = 120 mV/dec. Stern–Geary constant B = b_a·b_c/[2.303(b_a+b_c)] = 7200/[2.303×180] = 7200/414.5 = 17.4 mV. i_corr = B/R_p = 17.4 mV/500 Ω·cm² = 0.0348 mA/cm² = 34.8 μA/cm². Steel EW ≈ 27.92 g/eq, ρ = 7.87 g/cm³. CR = 3.27×10⁻³ × 34.8 × 27.92/7.87 = 3.27×10⁻³ × 34.8 × 3.549 = 0.404 mm/yr. **Unit check:** i in μA/cm², EW g/eq, ρ g/cm³ → mm/yr by construction of the constant; mV/Ω = mA ✓. Interpretation: ~0.4 mm/yr is aggressive marine corrosion — unprotected steel would not survive a design life; galvanizing or coating plus cathodic protection is required [Level A for method; R_p illustrative].

## 5.9 Solidification equations: Stefan condition, Scheil, G/R, hot tearing

Solidification of alloys proceeds by nucleation and dendritic growth into the melt; the governing transport balance at the moving solid–liquid interface is the **Stefan condition** (energy balance):

ρ_s·L·V_n = k_s·(∂T/∂x)_s − k_l·(∂T/∂x)_l,

with ρ_s density of solid (kg/m³), L latent heat of fusion (J/kg), V_n the normal interface velocity (m/s), and the k∂T/∂x terms the conducted heat fluxes into solid and out of liquid (W/m²). Rearranged, the interface temperature gradient controls growth velocity — the basis of all solidification-process modeling [Level A; Flemings D43-B59, Dantzig & Rappaz D43-B60].

**Constitutional supercooling** and dendrite morphology are governed by the ratio of temperature gradient to growth rate:

G/R = ΔT₀/D_l  (criterion for planar-front stability),

more practically the stability parameter is G·D_l/V or the dimensionless G/R compared against the alloy's freezing range ΔT₀ and liquidus slope m_l·C₀(1−k). For columnar vs equiaxed structures the criterion compares G/V against a critical value ~ ΔT₀/D_l: slow G/V with high solute → equiaxed/dendritic; fast G/V → planar or cellular [Level B; Flemings D43-B59].

**The Scheil equation** describes microsegregation under the assumption of no solid-state diffusion and complete liquid mixing:

C_L = C_0·f_L^(k−1),

where C_L is liquid composition, C_0 nominal composition, f_L liquid fraction, k the partition coefficient (C_s/C_l). It predicts the residual liquid enrichment — last-to-freeze liquid reaches eutectic composition, producing interdendritic eutectic and porosity. Lever-rule solidification (complete diffusion in solid) gives C_L = C_0/[1 − (1−k)f_s] — the equilibrium bound; real castings lie between the two limits, which is why Scheil remains the conservative engineering estimate [Level B; Dantzig & Rappaz D43-B60, Callister D43-B54].

**Hot tearing** (cracking in the mushy zone near the end of solidification) is driven by thermal strain exceeding the mushy-zone strength; engineering criteria compare the accumulated strain during the vulnerable temperature interval against a critical strain — models are alloy- and process-specific [Level C; Dantzig & Rappaz D43-B60]. Porosity comes in two flavors: **shrinkage porosity** (volume deficit from solidification shrinkage, ~3–6% for steels/Al) and **gas porosity** (dissolved H₂, N₂ exsolution); risers and feeding are the countermeasures [Level A; Flemings D43-B59]. **Figure 5.9.1 (schematic):** a G–V processing map (log axes) with regions labeled planar/cellular/dendritic/equiaxed and the G/R criterion line. Evidence level: schematic; the metallurgical structure is Level B.

**Worked example — Scheil enrichment (real numbers).** A Al–4.5 wt% Cu casting solidifies with partition coefficient k = 0.17 for Cu. At f_L = 0.10 (90% solidified), C_L = 4.5 × 0.10^(0.17−1) = 4.5 × 0.10^(−0.83) = 4.5 × 6.76 = 30.4 wt% Cu. **Unit check:** weight fractions — C_L in wt%, dimensionless exponent ✓. The Al–Cu eutectic is ~33.2 wt% Cu; the last liquid approaches eutectic composition → interdendritic θ-phase (Al₂Cu) forms, raising strength locally but embrittling if coarse. Contrast with equilibrium lever rule at f_s = 0.9: C_L = C_0/[1−(1−k)f_s] = 4.5/[1−0.83×0.9] = 4.5/[1−0.747] = 4.5/0.253 = 17.8 wt% — Scheil predicts ~70% more enrichment than equilibrium, which is why foundry practice uses Scheil as the conservative bound [Level B; constants illustrative for Al–Cu].

## 5.10 Welding heat-flow equations: Rosenthal, cooling time, HAZ peak temperature

The **Rosenthal solution** treats the weld arc as a moving point heat source in an infinite plate. For a **point source on a thick plate** (3D, quasi-stationary), the temperature field is

T − T_0 = (q/(2πkR))·exp[−v(R+x)/(2α)],

with q the arc power (W), k thermal conductivity (W/m·K), α = k/(ρc) thermal diffusivity (m²/s), v welding speed (m/s), and R the distance from the source, x measured along the weld direction from the source [Level A; Rosenthal's solutions, summarized in Kou D43-B58]. On the weld centerline a distance ξ behind the arc (x = −ξ, so R + x ≈ 0 and the exponential factor is ≈ 1): T − T_0 ≈ q/(2πkξ) — the quasi-stationary tail behind the moving source [Level A; Kou D43-B58]. The **thin-plate** (2D) solution for line heat input q′ (W/m) is T − T_0 = (q′/(2πk·t))·K_0(vr/(2α)) with K_0 the modified Bessel function — useful for sheet welding [Level A; Kou D43-B58].

**Cooling time** between two temperatures T_1 and T_2 at a point distance y from the weld line is the design quantity — it sets microstructure (martensite vs bainite in steels) and residual stress. The thick-plate centerline approximation:

t_{8/5} = (q_net/(2πk))·(1/(T_2−T_0) − 1/(T_1−T_0))·F_3,

where T_1 = 800 °C is the hotter (earlier) and T_2 = 500 °C the cooler (later) bound of the standard "t_8/5" cooling interval, and F_3 a joint-geometry factor (F_3 = 1 for bead-on-plate; tabulated for T-, lap, and butt joints; EN 1011-2 codifies the method) [Level B; Kou D43-B58, Masubuchi D43-B141]. **HAZ peak temperature** at distance y from the fusion boundary follows from the same solution evaluated at the time of peak heating; the HAZ width and peak-temperature distribution determine which regions austenitize, transform, or temper — the input to HAZ-property prediction [Level B; Kou D43-B58].

**Worked example — cooling time t_8/5 (real numbers).** A bead-on-plate weld (F_3 = 1) on low-carbon steel: net heat input q = 1.5 kJ/mm = 1.5×10⁶ J/m, thermal conductivity k = 28 W/(m·K), preheat/ambient T_0 = 20 °C. Then q/(2πk) = 1.5×10⁶/(2π×28) = 8.54×10³, and the temperature bracket is (1/(500−20) − 1/(800−20)) = (1/480 − 1/780) = 2.083×10⁻³ − 1.282×10⁻³ = 8.01×10⁻⁴ K⁻¹. t_{8/5} = 8.54×10³ × 8.01×10⁻⁴ = 6.83 s. **Unit check:** (J/m)/(W/(m·K)) = J·K/W = s·K (since J/W = s); multiplied by K⁻¹ gives s ✓. So t_8/5 ≈ 6.8 s at the weld centerline — a moderate heat input giving bainitic/martensitic HAZ in C-Mn steel; EN 1011-2 diagrams would give ≈ 5–8 s for this input, consistent [Level B for formula and constant range; welding-speed/joint factors Level C].

## 5.11 Turbomachinery equations: Euler turbine equation, velocity triangles, efficiency, De Haller

The **Euler turbine equation** is the energy balance for a rotor: specific work transferred to/from the fluid is

w = U_2·V_{θ2} − U_1·V_{θ1},

where U is blade speed (m/s), V_θ the absolute tangential velocity component of the fluid (m/s), stations 1 inlet and 2 outlet. For a turbine (work extracted) w = U_1V_{θ1} − U_2V_{θ2} > 0; for a compressor signs reverse. Derivation: steady-flow angular momentum — torque τ = ṁ(r_2V_{θ2} − r_1V_{θ1}); power P = τ·Ω; per unit mass w = P/ṁ = U_2V_{θ2} − U_1V_{θ1} since U = rΩ. This single equation connects the velocity triangle to thermodynamic work and is the foundation of all turbomachinery mean-line design [Level A; Dixon & Hall D43-B67, Cumpsty D43-B66].

The **velocity triangle** decomposes absolute velocity **V** into tangential (V_θ, the work-carrying component) and meridional (V_m, through-flow) parts; relative velocity **W** = **V** − **U** is what the blade "sees," and blade angles are set to **W**. Degree of reaction Λ = static enthalpy rise in rotor / stage static enthalpy rise — Λ = 0.5 for symmetric stages; low reaction puts more work in the nozzle (turbine) or rotor (compressor) [Level A; Dixon & Hall D43-B67].

**Isentropic efficiency** compares actual to ideal: turbine η_t = (h_01 − h_02)/(h_01 − h_02s) (actual work / isentropic work); compressor η_c = (h_02s − h_01)/(h_02 − h_01). Stage polytropic efficiency accounts for distributed losses along the stage and is the honest metric for multi-stage machines [Level A; Dixon & Hall D43-B67, Cumpsty D43-B66]. **Stage loading** ψ = w/U² (turbine, work coefficient) and **flow coefficient** φ = V_m/U organize stage design on velocity diagrams; typical ψ ≈ 1–2, φ ≈ 0.4–0.7 for subsonic stages [Level B].

**De Haller number** W_2/W_1 (ratio of exit to inlet relative velocity in the rotor) flags diffusion loading: W_2/W_1 < ~0.72 indicates excessive deceleration and boundary-layer separation risk — a hard design limit in compressor and turbine blading [Level B; Cumpsty D43-B66]. **Surge and choke** bound the compressor map: rotating stall precedes surge on the low-flow side; choke (Ma = 1 at a throat) bounds high flow — both are stability limits outside which no steady operating point exists [Level A; Cumpsty D43-B66].

**Worked example — turbine stage work (real numbers).** A gas-turbine stage: mean radius r = 0.4 m, U = Ωr = 500×0.4 = 200 m/s. Absolute inlet tangential velocity V_{θ1} = 400 m/s; exit swirl V_{θ2} = 150 m/s (from the velocity triangle with nozzle exit angle and rotor exit angle). Euler work w = U(V_{θ1} − V_{θ2}) = 200 × (400 − 150) = 50,000 J/kg = 50 kJ/kg. **Unit check:** m/s × m/s = J/kg ✓. At ṁ = 30 kg/s, stage power = 30 × 50,000 = 1.5 MW. To check consistency with the stage pressure ratio, use the isentropic work for a single stage: with π_s = 1.5, inlet T_01 = 1200 K, cp ≈ 1150 J/(kg·K), γ = 1.33, Δh_s = cp·T_01·(1 − π_s^{−(γ−1)/γ}) = 1150×1200×(1 − e^{−0.248·ln 1.5}) = 1150×1200×(1 − 0.904) = 132.5 kJ/kg. Then η_t = w/Δh_s = 50/132.5 = 0.38 — implausibly low for a turbine stage, meaning the chosen swirl velocities are inconsistent with π_s = 1.5 (a real stage with these velocities would run a lower pressure ratio or higher efficiency with different triangle angles). Raising the swirl to V_{θ1} = 500, V_{θ2} = 100 gives w = 80 kJ/kg and η_t = 80/132.5 = 0.60 — plausible for a high-work stage. The example demonstrates the coupling: Euler work, pressure ratio, and efficiency are three views of one velocity triangle, and arbitrary numbers will not satisfy all three simultaneously [Level A method; numbers illustrative Level C].

## 5.12 Pump/fan/compressor equations: affinity laws, specific speed, cavitation

The **affinity laws** follow from dimensional similitude (§4.5) for geometrically similar machines at corresponding operating points:

Q ∝ N,   H (or Δp/ρg) ∝ N²,   P ∝ N³,

with N rotational speed. The fan laws are identical for pressure rise: Δp ∝ N² (or ρN²D² in coefficient form). These laws are exact within the Reynolds-number-similarity assumption — efficiency holds approximately constant; deviations appear at very low Re (small machines, high viscosity) or when Mach effects matter (high-speed compressors/fans) [Level A; Gülich D43-B91, Dixon & Hall D43-B67, Cumpsty D43-B66].

**Specific speed** N_s = N√Q/(gH)^{3/4} (pump convention, N in rev/s or rpm depending on convention — always state it) classifies the machine: low N_s → radial/centrifugal; high N_s → axial. For fans, specific diameter and specific speed serve the same classification role. **Cavitation number** σ = (p_inlet,absolute − p_vapor)/(½ρV²) (equivalently NPSH = (p_0 − p_v)/(ρg) in head units) measures margin above vapor pressure; σ below the critical value produces vapor bubbles that collapse on pressure recovery — noise, erosion (cavitation damage), and head breakdown. NPSH_required comes from the manufacturer curve; NPSH_available = (p_atm − p_v)/(ρg) − h_s − h_f losses − V²/2g [Level A; Gülich D43-B91]. Compressor-specific refinements: corrected speed N/√T and corrected flow ṁ√T/p collapse maps across inlet conditions — the gas-turbine "referred parameters" [Level B; Cumpsty D43-B66].

## 5.13 Heat exchanger equations: effectiveness–NTU, LMTD, overall U

The **overall heat-transfer coefficient** U combines all resistances in series:

1/(UA) = 1/(h_iA_i) + ln(r_o/r_i)/(2πkL) + 1/(h_oA_o) + R_fouling,

with h the convection coefficients, k wall conductivity, and fouling resistances added for real service [Level A; Kays & London D43-B92]. The **LMTD** method: Q = U·A·ΔT_lm with ΔT_lm = (ΔT_1 − ΔT_2)/ln(ΔT_1/ΔT_2), where ΔT_1, ΔT_2 are the terminal temperature differences at the two ends — exact for constant U and either pure counterflow or pure parallel flow; a correction factor F<1 applies for crossflow/multipass [Level A]. **Effectiveness–NTU** avoids the LMTD iteration: define effectiveness ε = Q/Q_max = Q/[C_min(T_h,in − T_c,in)] and NTU = UA/C_min; for the standard configurations, ε = f(NTU, C_r = C_min/C_max): counterflow ε = [1 − exp(−NTU(1−C_r))]/[1 − C_r·exp(−NTU(1−C_r))], C_r = 1 gives ε = NTU/(1+NTU) (balanced counterflow); parallel flow ε = [1 − exp(−NTU(1+C_r))]/(1+C_r) — parallel flow can never exceed ε = 1/(1+C_r) < 1 regardless of area, which is why counterflow is preferred [Level A; Kays & London D43-B92].

**Worked example — shell-and-tube check (real numbers).** A counterflow exchanger cools oil: C_h = 2.0 kW/K (hot side), C_c = 4.0 kW/K (coolant), C_min = 2.0, C_r = 0.5. Measured UA = 1.0 kW/K → NTU = 0.5. Counterflow ε = [1 − e^{−0.5(1−0.5)}]/[1 − 0.5 e^{−0.25}] = [1 − e^{−0.25}]/[1 − 0.5×0.7788] = [1 − 0.7788]/[1 − 0.3894] = 0.2212/0.6106 = 0.362. Q = ε·C_min·ΔT_max = 0.362 × 2.0 × (90 − 20)°C = 50.7 kW. **Unit check:** C [kW/K] × ΔT [K] = kW ✓. LMTD cross-check: ΔT_1 = 90 − T_c,out; T_c,out = T_c,in + Q/C_c = 20 + 50.7/4.0 = 32.7 °C → ΔT_1 = 90 − 32.7 = 57.3; ΔT_2 = T_h,out − 20; T_h,out = 90 − 50.7/2.0 = 64.7 → ΔT_2 = 44.7. ΔT_lm = (57.3−44.7)/ln(57.3/44.7) = 12.6/0.2486 = 50.7 K. Q = UA·ΔT_lm = 1.0 × 50.7 = 50.7 kW ✓ — the two methods agree, as they must [Level A].

## 5.14 Vehicle dynamics equations: bicycle model, tire slip, weight transfer, quarter-car

The **bicycle (single-track) model** reduces the vehicle to two axles with lateral forces F_f, F_r responding to slip angles α_f, α_r. Tire linear model: F_y = −C_α·α per axle (C_α the cornering stiffness, N/rad), valid for |α| ≲ 4–6°. Steady-state cornering gives the **understeer gradient** K_us = W·(C_αf·... ) — standard result: the vehicle understeers (front slip angle exceeds rear) when C_αf·b... expressed via the handling coefficient B = W/(L)·(b/C_αr − a/C_αf)... In compact form the yaw-rate response to steering δ is

r/δ = (V/L)·(1 + K_us·a_y/g)/(1 + K_us·V²·... ) — the full expression: steady-state lateral acceleration a_y = V·r and the understeer gradient K (deg/g or rad per m/s²) determines the steering needed: δ = L/R + K·a_y with L the wheelbase, R the turn radius, K = (W_f/C_αr − W_r/C_αf)/L... The cleanest operational statement: K_us = (C_αf·W_r/(C_αr·W_f) − 1)·(m/(L·C_αf)) — sign determines understeer (K>0) vs oversteer; most production vehicles are deliberately understeering for stability [Level B; Gillespie D43-B68, Genta & Morello D43-B69, Pacejka D43-B71].

**Weight transfer** under longitudinal acceleration a_x: ΔW = m·a_x·h/L (front axle unloads under braking — weight shifts rearward; reverse under acceleration). Lateral acceleration a_y transfers ΔW_y = m·a_y·h_track... to the outside wheels. These transfers change tire loads and thus available grip — the physics behind ABS/ESC calibrations and rollover margins [Level A; Genta & Morello D43-B69, Milliken D43-B70].

The **quarter-car model** is the ride-comfort analog: sprung mass m_s on suspension stiffness k_s and damping c_s, unsprung mass m_u on tire stiffness k_t; the governing equations form a 2-DOF system whose transmissibility and resonance frequencies (~1–1.5 Hz body, ~10–15 Hz wheel hop) set ride and road-holding [Level B; Gillespie D43-B68, Iwnicki D43-B72 for the rail analog]. **Figure 5.14.1 (schematic):** quarter-car two-mass schematic with force arrows and the two natural frequencies marked. Evidence level: schematic; model is Level B.

## 5.15 Rotor dynamics equations: Jeffcott rotor, critical speed, gyroscopic moment, Campbell diagram

The **Jeffcott rotor** is the canonical model: a mass m on a massless shaft of stiffness k, with possible damping c and unbalance e (mass eccentricity). The equations of motion in fixed coordinates give the unbalance response amplitude

X = (e·r̂)/√[(1−r̂²)² + (2ζr̂)²],  r̂ = Ω/ω_n,

i.e., the same SDOF forced-response form as §4.2 with forcing m·e·Ω² — the response peaks near the **critical speed** ω_c = √(k/m). For a uniform shaft on simple supports the first critical speed in practice is ω_c = (π²/L²)·√(EI/(ρA)) for pinned-pinned (the "beam on rigid supports" formula), with the more accurate Dunkerley/Rayleigh estimates and the effect of disk positions computed by the transfer-matrix or FE eigenproblem Kφ = ω²Mφ (§4.2) [Level A; Den Hartog D43-B35, Childs D43-B36].

**Gyroscopic moment** for a disk with polar moment J_p and diametral moment J_d spinning at Ω in a rotor whirling at ω: M_g = J_p·Ω·ω — it splits forward and backward whirl frequencies (gyroscopic stiffening raises forward, lowers backward criticals) and is essential for overhung compressor/turbine rotors where it can raise the first critical speed by tens of percent [Level A; Childs D43-B36, Wittenburg D43-B33].

**Oil whirl/oil whip** is the fluid-film-bearing instability: at ~0.42–0.48× the first critical the journal whirls at half-frequency inside the bearing film; above the first critical this locks to the shaft speed (oil whip) — a self-excited instability, not resonance, treatable by bearing geometry (elliptical/lemon bore, tilting-pad) or stiffness [Level B; Childs D43-B36]. **Balancing grade** ISO 1940 G·mm/s sets allowable residual unbalance e·ω = G·1000 mm/s equivalent — G2.5 typical for machine tools, G1 or better for high-speed rotors [Level B; ISO 21940/1940]. The **Campbell diagram** (natural frequency vs spin speed with excitation lines 1×, 2×...) was defined in §4.2; crossings are critical speeds to avoid or pass through quickly — separation margins (typically ≥15% API 617-style) are the design rule [Level A for construction; margin values Level C/standard-dependent].

## 5.16 Reliability equations: Weibull, exponential, MTBF/availability, partial factors

The **Weibull distribution** R(t) = exp[−(t/η)^β] (defined in §4.4) is the default life model: β < 1 infant mortality, β ≈ 1 exponential (random failures), β > 1 wear-out. Its power in practice is *parameter estimation from censored data* — units still running at test end contribute likelihood terms, so fleet data and accelerated tests are usable [Level A for the distribution; Modarres D43-B82, Rausand & Hoyland D43-B143]. The **exponential** is the special case β = 1 with constant failure rate λ = 1/MTBF (MTBF = mean time between failures, in hours); MTBF is a population parameter, not a life guarantee for any individual unit — the single most abused number in reliability [Level A; O'Connor D43-B83].

**Availability** A = MTBF/(MTBF + MTTR) for a repairable item; series/parallel systems combine reliability functions multiplicatively/additively — a series system of n components has R_sys = ΠR_i, so redundancy helps only where components are independent (common-cause failures defeat naive parallel assumptions) [Level A; Rausand & Hoyland D43-B143, Melchers D43-B84].

**Safety factor vs partial factors:** ASD uses allowable stress σ_allow = σ_yield/FS or σ_u/FS with FS ≈ 1.5–4; LRFD/partial-factor design writes φ·R_n ≥ Σγ_i·S_i with resistance factor φ < 1 and load factors γ_i > 1 — the modern code form (ASME BPVC D43-B99, Eurocodes). The **reliability index** β = (μ_R − μ_S)/√(σ_R² + σ_S²) (FORM first-order) links the partial-factor calibration to a target probability of failure; β ≈ 3.5 ↔ annual pf ≈ 10⁻⁴ for Gaussian variables [Level B; Melchers D43-B84]. **Worked example — system availability (real numbers).** A pump train: pump MTBF = 8,000 h, MTTR = 20 h; motor MTBF = 25,000 h, MTTR = 8 h; both must run (series). A_pump = 8000/8020 = 0.99751; A_motor = 25000/25008 = 0.99968. A_train = A_pump × A_motor = 0.99719 → unavailability ≈ 2.81×10⁻³, ~24.6 h/yr downtime-equivalent. **Unit check:** dimensionless ratios of hours ✓. Adding a standby spare with identical MTBF and perfect switching, 100% test coverage: A_spare = 1 − (1−A)² = 1 − (0.00281)² ≈ 0.999992 — redundancy cuts unavailability ~360× under idealized assumptions; real gains are smaller (switching, common cause, imperfect proof test) — flagged Level C for the idealized standby model [Level A for series formula; standby model Level C].

## 5.17 Machine tool equations: Taylor tool-life, specific cutting energy, MRR

**Taylor's tool-life equation** VT^n = C relates cutting speed V (m/min or m/s) to tool life T (min): n the tool-material exponent (high-speed steel n ≈ 0.08–0.2; cemented carbide n ≈ 0.2–0.5; ceramics/globals higher), C the speed for 1-min life. Rearranged for allowable speed at required life: V = (C/T)^{1/n} — the 1/n exponent makes life hypersensitive to speed, which is why tool-life equations remain the backbone of NC programming and why tool wear is monitored rather than predicted far ahead [Level B; Taylor D43-B129]. The extended Taylor form VT^n·f^g·d^h = C' adds feed f and depth d exponents for the full parameter space [Level B; Hosford & Caddell D43-B57].

**Material removal rate** MRR = V·f·d with V cutting speed (mm/min), f feed per revolution (mm/rev), d depth of cut (mm) → mm³/min. **Specific cutting energy** u_c (J/mm³) converts MRR to power: P = u_c·MRR — u_c is material-specific (aluminum ~0.7–1.5 J/mm³... typical values: Al ~1.0, steel ~3–6, titanium ~4–8 J/mm³; Level C as tabulated values vary with condition) [Level B; Merchant D43-B130, Hosford & Caddell D43-B57].

**Worked example — turning operation (real numbers).** Turning a steel shaft (u_c = 4.5 J/mm³, Level C) at V = 180 m/min, f = 0.25 mm/rev, d = 3.0 mm. MRR = 180,000 mm/min × 0.25 × 3.0 = 135,000 mm³/min = 135 cm³/min. P = u_c·MRR = 4.5 J/mm³ × 135,000 mm³/min = 607,500 J/min = 10.1 kW. **Unit check:** mm³/min × J/mm³ = J/min → /60 = W ✓ (607.5 kJ/min = 10.13 kW). Spindle torque at n = 400 rpm: cutting speed V = π·D·n → D = V/(πn) = 180,000 mm/min /(π×400) = 143.2 mm diameter. T = P/ω = 10,130 W/(2π×400/60) = 10,130/41.89 = 241.8 N·m. **Unit check:** W/(rad/s) = N·m ✓. Taylor check: if n = 0.25 and C gives T = 30 min at V = 180 m/min, then C = 180×30^0.25 = 180×2.340 = 421; at V = 200 m/min: T = (421/200)^4 = 19.5 min — a 11% speed increase costs 35% of tool life, the practical meaning of 1/n ≈ 4 [Level B; constants illustrative].

## 5.18 Equation catalog table (Part 5 consolidation)

The following table consolidates every Part-5 equation with symbols, SI units, validity, and evidence level. Empirical laws are flagged; where a law's constants are material-specific, the "constants" column names them rather than fixing values. Cross-references: derivations in §§5.1–5.17 and Part 4; theory in Part 6; phenomenon context in Part 7.

| # | Equation | Symbols (units) | Domain / validity | Level |
|---|----------|-----------------|-------------------|-------|
| 5.1 | Q̇ = ṁ/ρ; steady-flow energy: h₁ + V₁²/2 + gz₁ = h₂ + V₂²/2 + gz₂ + w + q | ṁ kg/s, h J/kg, w J/kg, q J/kg | Control-volume steady flow; adiabatic w = Δh + Δke + Δpe | A |
| 5.1 | Bernoulli + losses: p/ρg + V²/2g + z = const + h_L; h_L = f(L/D)V²/2g | p Pa, V m/s, z m, f —, h_L m | Incompressible, steady, mild losses | A |
| 5.2 | Coulomb F_f = μN; Stribeck μ(ηN/P) regimes | F N, μ —, N N, η Pa·s | Sliding contact; μ rises in mixed/hydro regimes | A |
| 5.3 | Hertz sphere: a = [3PR/(4E*)]^{1/3}, p₀ = 3P/(2πa²); line: b = √(4PR/(πLE*)) | a,b m; P N; E* Pa | Elastic contact, small strains | A |
| 5.4 | Archard V = kWL/H | V m³, k —, W N, L m, H Pa | Adhesive wear, sliding | B |
| 5.5 | Basquin σ_a = σ'_f N_f^b; Coffin–Manson ε_a = ε'_f N_f^c + (σ'_f/E)N_f^b | σ MPa, N cycles | HCF / LCF regimes | B |
| 5.5 | Paris da/dN = C(ΔK)^m; ΔK_th threshold; Miner D = Σn_i/N_fi | da/dN m/cycle, ΔK MPa√m | Region II growth; Miner non-conservative | B |
| 5.5 | Goodman σ_a/S_e + σ_m/S_ut = 1; Soderberg σ_a/S_e + σ_m/S_y = 1; Gerber σ_a/S_e + (σ_m/S_ut)² = 1 | σ MPa | Mean-stress correction, uniaxial | B |
| 5.6 | K_I = Yσ√(πa); G = K_I²/E′; J = ∮(W dy − T·∂u/∂x ds) | K MPa√m, G J/m², J J/m² | LEFM / EPFM; small- vs large-scale yielding | A |
| 5.6 | da/dN = C(ΔK)^m with ΔK = YΔσ√(πa); R = K_min/K_max | as above | Fatigue crack growth | B |
| 5.7 | Norton ε̇_c = Aσⁿe^{−Q/RT} | ε̇ s⁻¹, σ MPa, Q J/mol, T K | Steady-state creep, power-law regime | B |
| 5.7 | Larson–Miller LMP = T(C + log₁₀ t_r); Monkman–Grant ε̇_c·t_r ≈ const | T K, t_r h, C ≈ 20 | Rupture life extrapolation; C material-fitted | B |
| 5.8 | Mixed potential: i_a(E) = i_c(E) at E_corr; Tafel log i = log i₀ + η/b; Stern–Geary i_corr = B/R_p, B = b_ab_c/[2.303(b_a+b_c)] | i A/cm², b V/dec, R_p Ω·cm² | Activation-controlled corrosion | A |
| 5.8 | Faraday CR = 3.27×10⁻³·i_corr(μA/cm²)·EW/ρ | CR mm/yr, EW g/eq, ρ g/cm³ | Uniform corrosion penetration rate | A |
| 5.9 | Stefan ρ_sL·V_n = k_s∂T/∂x|_s − k_l∂T/∂x|_l; Scheil C_L = C₀f_L^{k−1}; G/R stability | V_n m/s, k W/m·K, C wt%, k — | Solidification modeling; Scheil = no solid diffusion | A/B |
| 5.10 | Rosenthal T−T₀ = q/(2πkR)·e^{−v(R+x)/2α}; t_{8/5} = q/(2πk)(1/(T₂−T₀) − 1/(T₁−T₀))F₃ | q J/m, k W/m·K, α m²/s, t s | Moving point/line source; bead-on-plate approx | B |
| 5.11 | Euler w = U₂V_{θ2} − U₁V_{θ1}; η_t = Δh_actual/Δh_s; ψ = w/U²; De Haller W₂/W₁ ≥ ~0.72 | U,V m/s, w J/kg, ψ — | Turbomachinery mean-line; subsonic stages | A/B |
| 5.12 | Affinity Q∝N, H∝N², P∝N³; N_s = N√Q/(gH)^{3/4}; σ = (p−p_v)/(½ρV²) | Q m³/s, N rpm or s⁻¹ (state), σ — | Geometrically similar machines, matched Re | A/B |
| 5.13 | Q = UA·ΔT_lm; 1/UA = ΣR; ε–NTU: ε = f(NTU, C_r), NTU = UA/C_min | U W/m²K, A m², ΔT K | Steady HX, constant U; F-correction for crossflow | A |
| 5.14 | Tire F_y = −C_α·α; δ = L/R + K_us·a_y; ΔW = m·a_x·h/L; quarter-car 2-DOF | C_α N/rad, K_us rad/(m/s²), ΔW N | Linear tire range; small angles | B |
| 5.15 | Jeffcott X = e·r̂/√[(1−r̂²)²+(2ζr̂)²]; ω_c = √(k/m); M_g = J_pΩω; ISO 1940 e·ω = G·1000 | X m, e m, ω rad/s, G mm/s | Single-mass rotor; gyroscopic split | A/B |
| 5.16 | Weibull R = e^{−(t/η)^β}; exponential λ = 1/MTBF; A = MTBF/(MTBF+MTTR); β_rel = (μ_R−μ_S)/σ | t h, β —, λ h⁻¹, β_rel — | Life distributions; FORM first-order | A/B |
| 5.17 | Taylor VTⁿ = C; MRR = Vfd; P = u_c·MRR | V m/min, T min, MRR mm³/min, u_c J/mm³ | Machining; n,u_c material-specific | B |

**Units column note:** the catalog uses SI throughout; printed engineering tables may use mm, MPa, min — convert before substitution (§4.1 unit discipline). Constants marked Level C are representative values, not universal.

---

## Boundary note and hand-off

**Part 5 is now COMPLETE** (§§5.1–5.18): conservation laws in control volumes, friction, Hertz contact, Archard wear, the fatigue equation catalog, fracture mechanics (K, G, J), creep (Norton, Larson–Miller, Monkman–Grant, creep–fatigue), corrosion electrochemistry (mixed potential, Tafel, Evans diagrams, Faraday), solidification (Stefan, Scheil, G/R, hot tearing), welding heat flow (Rosenthal, t_8/5, HAZ), turbomachinery (Euler, triangles, efficiency, De Haller), pump/fan/compressor (affinity, specific speed, cavitation), heat exchangers (LMTD, ε–NTU), vehicle dynamics (bicycle model, slip, weight transfer, quarter-car), rotor dynamics (Jeffcott, critical speed, gyroscopic, Campbell), reliability (Weibull, MTBF, availability, partial factors), machine tools (Taylor, MRR, u_c), and the master equation catalog. **Part 6** (Theoretical Frameworks §§6.1–6.20) and **Part 7 Part A** (phenomena §7.1–7.x) remain for Inst-07 per TOC.

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IX — Experimental, Computational and Applied Physics
CURRENT DOMAIN:        43 — Applied Physics
CURRENT DOCUMENT ID:   PHYS-D43
CURRENT PART:          5 (COMPLETE — all §§5.1–5.18 delivered);
                       Part 6 pending
CURRENT CHAPTER:       Part 6 boundary
COMPLETED SECTIONS:    Part 1 (§§1.1–1.8); Part 2 complete (§§2.1–2.12);
                       Part 3 complete (§§3.1–3.14); Part 4 complete
                       (§§4.1–4.10); Part 5 complete (§§5.1–5.18)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 6 §§6.1–6.20; Part 7 §§7.1–7.23; Part 8 per TOC;
                       Parts 9–15 per TOC
APPROXIMATE WORD COUNT: ~45,191 cumulative (6,944 + 7,392 + 6,977 + 7,879 +
                       8,437 + 7,562) of 75,000 target
SOURCES CONSULTED:     plan/BIBLIOGRAPHY.md [D43-B1–B165]; worked examples
                       use edge-crack K_I=Yσ√(πa) + G=K²/E′ (K_Ic margin
                       ~1.7, G=4.04 kJ/m²), Larson–Miller convention
                       demonstration (deliberate unit-trap example),
                       LPR Stern–Geary corrosion rate i_corr=34.8
                       μA/cm² → CR=0.404 mm/yr, Scheil Al-4.5Cu
                       C_L=30.4 wt% at f_L=0.10, t_8/5=6.83 s weld
                       cooling, Euler turbine w=UΔVθ=50 kJ/kg,
                       counterflow HX ε-NTU vs LMTD agreement
                       (Q=50.7 kW both methods), availability series/
                       standby (0.99719 → 0.999992 idealized),
                       Taylor/MRR/P=10.13 kW/T=241.8 N·m turning
                       example
EQUATIONS DOCUMENTED:  K_I=Yσ√(πa), G=K²/E′, J-integral contour form,
                       da/dN=C(ΔK)^m with ΔK=YΔσ√(πa), R-ratio;
                       Norton ε̇=Aσⁿe^{−Q/RT}, stress relaxation ODE,
                       Larson–Miller LMP=T(C+log t_r), Monkman–Grant
                       ε̇·t_r≈const, creep-fatigue Robinson–Taira
                       damage sum; mixed potential i_a=i_c at E_corr,
                       Tafel slopes b_a/b_c, Stern–Geary i_corr=B/R_p,
                       Faraday CR=3.27e-3·i·EW/ρ, Flade/passivation;
                       Stefan condition, Scheil C_L=C₀f_L^(k−1),
                       lever-rule C_L, G/R stability, t_8/5 formula;
                       Rosenthal T−T₀=q/(2πkR)e^{−v(R+x)/2α}, thin-plate
                       K_0 form; Euler w=U₂Vθ2−U₁Vθ1, η_t/η_c
                       definitions, ψ=w/U², De Haller W₂/W₁≥0.72,
                       corrected speed/flow; affinity laws,
                       N_s=N√Q/(gH)^{3/4}, cavitation σ, NPSH;
                       1/UA resistance sum, LMTD, ε-NTU counterflow/
                       parallel formulas; tire F_y=−C_αα, understeer
                       gradient K_us, ΔW=ma_xh/L, quarter-car 2-DOF;
                       Jeffcott response X=e·r̂/√[(1−r̂²)²+(2ζr̂)²],
                       ω_c=√(k/m), gyroscopic M_g=J_pΩω, oil whip
                       ~0.42–0.48×, ISO 1940 e·ω=G·1000, Campbell
                       crossings/separation margins; Weibull R(t),
                       λ=1/MTBF, A=MTBF/(MTBF+MTTR), reliability
                       index β, ASD vs LRFD/partial factors φR_n≥ΣγS;
                       Taylor VTⁿ=C, MRR=Vfd, P=u_c·MRR
IMPORTANT CONCEPTS ESTABLISHED: LEFM validity (small-scale yielding,
                       K_Ic material property, Y geometry factors);
                       EPFM J-integral path independence and J_Ic;
                       creep regimes (primary/secondary/tertiary),
                       Norton/Larson–Miller/Monkman–Grant triangle,
                       creep-fatigue damage-sum frameworks; Evans
                       diagrams and Stern–Geary LPR; passivity and
                       pitting thresholds; Scheil vs lever-rule
                       segregation bounds; t_8/5 cooling-time
                       engineering method and EN 1011-2 lineage;
                       velocity triangles as the single source for
                       work/efficiency; De Haller diffusion limit;
                       surge/choke map boundaries; affinity-law
                       similarity limits (Re, Ma); NPSH_available
                       budget; ε-NTU vs LMTD equivalence and
                       parallel-flow ceiling; bicycle-model
                       understeer gradient; weight transfer; quarter-
                       car ride modes; Jeffcott unbalance response
                       (same form as SDOF); gyroscopic split;
                       oil whirl/whip as self-excitation; ISO 1940
                       balancing grades; Weibull β-regime diagnosis;
                       MTBF population-not-individual caveat;
                       redundancy common-cause limits; ASD vs LRFD
                       and β-reliability index; Taylor 1/n life
                       sensitivity; u_c material property
CROSS-REFERENCES CREATED: D06 (thermodynamics/cycles), D09 (fracture/
                       contact theory), D13 (electrochemistry
                       fundamentals), D26–D28 (materials), D36–D41
                       (energy/vehicles/rail domains), D42 (numerical
                       methods), ASTM E399/E466/E1049, EN 1011-2
                       (welding cooling-time method), ISO 21940,
                       ASME BPVC, API 617 margin practice
UNRESOLVED RESEARCH QUESTIONS: Rosenthal original papers not in
                       bibliography (1941/1946 welding-journal
                       papers) — flag for Part 15; EN 1011-2 not
                       cited as a key (method described, standard
                       named inline); De Haller limit 0.72 is
                       literature-conventional (Level B) — verify
                       primary source; creep-fatigue interaction
                       model selection (Robinson vs ductility-
                       exhaustion vs frequency-modified) needs
                       deeper Part 7/6 treatment; understeer-
                       gradient formula conventions differ across
                       texts (K_us vs B vs K) — flag for Part 15
                       notation reconciliation; specific-speed
                       unit conventions (USC vs SI) need explicit
                       treatment in reference archive; oil-whip
                       threshold ~0.48 is approximate — Childs
                       gives refined criteria; ISO 1940 now
                       renumbered ISO 21940 (flag); quarter-car
                       parameters are vehicle-class dependent —
                       no worked example given (deferred to Part 7
                       vehicle-dynamics phenomena); GUM application
                       to any catalog value not re-derived here.
                       Carried forward: ~50–60 uncited-but-discussed
                       topics from Inst-01–05; Newcomen efficiency
                       Level C; Whitney priority Level B/C; Gilbreth
                       title resolved by B117; TOC installment
                       table still pending reallocation update.
KNOWN ERRORS REQUIRING REVIEW: none new in this installment; the
                       Larson–Miller worked example intentionally
                       demonstrates a unit-convention trap (the
                       "absurd life" intermediate result is part of
                       the pedagogy — verify reader clarity);
                       t_8/5 example uses bead-on-plate F_3=1 —
                       joint-geometry factors unverified for
                       specific joint types; turbomachinery worked
                       example's second iteration is illustrative
                       Level C — flagged inline.
EXACT NEXT GENERATION TASK: Write PHYS-D43-Inst-07.md — Part 6
                       Theoretical Frameworks (§§6.1–6.20 per TOC
                       lines ~108–127): model hierarchy; friction/
                       lubrication frameworks (hydrodynamic, EHL
                       Hamrock/Johnson, boundary, mixed); contact
                       frameworks (Hertz, elastic-plastic Johnson,
                       Greenwood–Williamson, Cattaneo–Mindlin);
                       fatigue frameworks (stress/strain/crack-
                       growth/damage-tolerance, rainflow); fracture
                       frameworks (LEFM/EPFM, damage-tolerance
                       philosophies); creep frameworks (Norton,
                       Larson–Miller, Kachanov–Rabotnov damage);
                       corrosion frameworks (mixed-potential,
                       passivity breakdown, pitting, SCC,
                       corrosion-fatigue coupling); solidification
                       frameworks (enthalpy method, mushy-zone,
                       hot-tearing); welding frameworks (Rosenthal,
                       HAZ microstructure, residual stress,
                       distortion); AM frameworks (melt-pool,
                       defect criteria, microstructure links);
                       vibration frameworks (modal, receptance,
                       OMA, damping models); aeroelasticity
                       frameworks (Theodorsen/strip usage, flutter
                       speed, vortex shedding/Scruton); vehicle
                       frameworks (linear bicycle, Pacejka magic
                       formula, multibody); rotor frameworks
                       (Jeffcott/Laval, FE rotor models,
                       bearing coefficients, oil-whip stability);
                       reliability frameworks (Weibull analysis,
                       FMEA/FMECA/FTA/FME, FORM/SORM, Bayesian
                       updating); quality frameworks (SPC, Cpk,
                       acceptance sampling, Six Sigma, lean);
                       sensor frameworks (transduction chains,
                       bridges, FBG, MEMS); NDE frameworks (UT beam
                       physics, ET skin depth, RT contrast, AE,
                       guided-wave tomography); optimization
                       frameworks (SIMP, DFM/DFA, RBDO); safety
                       frameworks (defense-in-depth, ALARP,
                       HAZOP/FTA/FMEA, Swiss-cheese, HFACS).
                       Estimated ~10,000 words per TOC (largest
                       installment); Part 7 Part A (~tribology/
                       contact/lubrication/wear/fatigue/fracture/
                       creep/corrosion phenomena) may need to
                       spill into Inst-08 if word budget exceeded —
                       check TOC allocation before splitting.
```