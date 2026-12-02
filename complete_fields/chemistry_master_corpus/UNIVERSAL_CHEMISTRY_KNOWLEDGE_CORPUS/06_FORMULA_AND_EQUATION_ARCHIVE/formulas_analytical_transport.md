---
title: "Formula Archive — Analytical Chemistry, Transport, and Spectroscopy"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/06_FORMULA_AND_EQUATION_ARCHIVE/formulas_analytical_transport.md
document_type: document
last_reviewed: 2026-11-24
---
# Formula Archive — Analytical Chemistry, Transport, and Spectroscopy
- Archive: 06_FORMULA_AND_EQUATION_ARCHIVE
- File: formulas_analytical_transport.md
- Agent: X (formula/equation specialist)
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- ID range: FORM-000060 – FORM-000079
- Cross-references: D021–D025, D087, D088, D056, D057

Tags as in formulas_gas_thermo.md: **[exact]**, **[approximate]**, **[empirical]**.
Constants: $h = 6.62607015\times10^{-34}$ J s, $\hbar = 1.054571817\times10^{-34}$ J s, $\gamma_n$ gyromagnetic ratios species-specific, $k_B = 1.380649\times10^{-23}$ J K⁻¹, $\mu_0 = 4\pi\times10^{-7}$ N A⁻² (pre-2019 exact; post-2019 measured ≈ same), $R = 8.314462618$ J mol⁻¹ K⁻¹.

---

## FORM-000060 — Beer–Lambert–Bouguer law
- **Expression:** $A = \varepsilon\,b\,c = \log_{10}\left(\dfrac{I_0}{I}\right)$ **[approximate — valid for non-interacting, randomly oriented absorbers in dilute solution; exact only in the linear-response limit]**
- **Symbols/units:** $A$ absorbance (dimensionless, AU); $\varepsilon$ molar absorptivity (L mol⁻¹ cm⁻¹ or m² mol⁻¹ — state units!); $b$ path length (cm or m — must match $\varepsilon$ units); $c$ concentration (mol L⁻¹ or mol m⁻³).
- **Assumptions:** monochromatic light; no stray light; no scattering; species do not interact; $A < \sim 1.5$–2 for best accuracy.
- **Derivation sketch:** each infinitesimal layer absorbs fraction $\propto$ concentration; integrate exponential attenuation → $I = I_0 10^{-\varepsilon bc}$.
- **Domain of validity:** dilute solutions ($c \lesssim 10^{-3}$–$10^{-2}$ M for strong absorbers); gases via partial pressures $A = \varepsilon' b p$.
- **Limiting cases:** $\varepsilon \to 0$ transparent; high $c$ or stray light → apparent absorbance saturates below true value (negative deviation).
- **Common errors:** mixing cm and m path lengths with mismatched $\varepsilon$ units; using $\ln$ instead of $\log_{10}$ without renaming $\varepsilon$; forgetting solvent absorbance/background.
- **Worked example:** caffeine $\varepsilon_{273}$ ≈ 1000 L mol⁻¹ cm⁻¹ (approximate, illustrative); $c = 1\times10^{-4}$ M, $b = 1$ cm → $A = 0.1$; transmittance $T = 10^{-0.1} = 0.794$.
- **Related:** FORM-000061, FORM-000062; spectroscopy archive.
- **References:** Skoog; IUPAC spectroscopy compendium.

## FORM-000061 — Molar absorptivity and oscillator strength
- **Expression:** $f = 4.32\times10^{-9}\displaystyle\int \varepsilon(\tilde\nu)\,d\tilde\nu$ (integrated band intensity; $\varepsilon$ in L mol⁻¹ cm⁻¹, $\tilde\nu$ in cm⁻¹) **[semi-empirical constant converts experimental $\varepsilon$ to dimensionless oscillator strength]**
- **Symbols/units:** $f$ dimensionless; $\varepsilon$ L mol⁻¹ cm⁻¹; $\tilde\nu$ wavenumber (cm⁻¹).
- **Assumptions:** fully integrated electronic band; isolated transition.
- **Derivation sketch:** quantum-mechanical relation between integrated absorption coefficient and $|\langle f|\hat\mu|i\rangle|^2$; constant derives from fundamental constants and unit conversions.
- **Domain of validity:** UV-Vis band analysis; $f$ ranges 0 (forbidden) to ~1 (fully allowed).
- **Limiting cases:** symmetry-forbidden transitions → $f \approx 0$ (weak but nonzero via vibronic coupling); overlapping bands require deconvolution.
- **Common errors:** integrating over wavenumber vs wavelength inconsistently; forgetting the constant's unit assumptions.
- **Worked example:** typical allowed $\pi\to\pi^*$ band $\varepsilon_{max} \sim 10^4$–$10^5$ L mol⁻¹ cm⁻¹, width ~$3000$ cm⁻¹ → $f \sim 0.1$–$1$.
- **Related:** FORM-000060, FORM-000055 (golden rule connection).
- **References:** Atkins spectroscopy; Bernath *Spectra of Atoms and Molecules*.

## FORM-000062 — Fluorescence quantum yield and lifetime
- **Expression:** $\Phi_F = \dfrac{k_r}{k_r + k_{nr}} = \dfrac{\tau_F}{\tau_0}$; $\tau_F = 1/(k_r + k_{nr})$ **[exact kinetic definition within two-channel model]**
- **Symbols/units:** $\Phi_F$ dimensionless (0–1); $k_r$ radiative rate (s⁻¹); $k_{nr}$ nonradiative (s⁻¹); $\tau_F$ fluorescence lifetime (s); $\tau_0 = 1/k_r$ natural lifetime.
- **Assumptions:** single emissive state; no excited-state reactions complicating kinetics.
- **Derivation sketch:** excited-state decay as parallel first-order channels; quantum yield = fraction taking radiative path.
- **Domain of validity:** fluorescence spectroscopy, bioassays, OLED emitters.
- **Limiting cases:** $k_{nr} \to 0$ → $\Phi \to 1$; heavy-atom or H-bonding quenching raises $k_{nr}$ → $\Phi$ drops, lifetime shortens.
- **Common errors:** assuming intensity ∝ concentration without inner-filter correction; confusing $\Phi$ with absorbance.
- **Worked example:** fluorescein $\Phi \approx 0.9$, $\tau \approx 4$ ns in water (approximate literature values); radiative rate $k_r = \Phi/\tau = 2.3\times10^8$ s⁻¹.
- **Related:** FORM-000060, FORM-000026.
- **References:** Lakowicz, *Principles of Fluorescence Spectroscopy*.

## FORM-000063 — Chromatographic resolution
- **Expression:** $R_s = \dfrac{2(t_{R,2}-t_{R,1})}{w_{b,1}+w_{b,2}} = \dfrac{\sqrt{N}}{4}\left(\dfrac{\alpha-1}{\alpha}\right)\left(\dfrac{k'_2}{1+k'_2}\right)$ **[exact as definition; second form approximate (symmetric peaks, $k'_1 \approx k'_2$)]**
- **Symbols/units:** $R_s$ dimensionless; $t_R$ retention times (min or s); $w_b$ baseline peak widths (same time units); $N$ plate number; $\alpha = k'_2/k'_1$ selectivity; $k'$ retention factor.
- **Assumptions:** Gaussian peaks; isocratic or comparable conditions for the two peaks; plate model adequate.
- **Derivation sketch:** baseline resolution ($R_s = 1.5$) requires valley ≤ ~0.3 % of peak height; derive from Gaussian overlap statistics.
- **Domain of validity:** all chromatography modes (GC, LC, CE analog); $R_s \ge 1.5$ standard "baseline resolved" criterion.
- **Limiting cases:** $\alpha \to 1$ → impossible regardless of $N$; increasing $N$ helps only as $\sqrt{N}$ (column length costly).
- **Common errors:** using peak width at half-height inconsistently (convert: $w_b = 1.699\,w_{1/2}$); forgetting $k'$ depends on phase ratio $\beta$.
- **Worked example:** two peaks $t_R = 5.00$ and 5.50 min, $w_b = 0.50$ min each → $R_s = 2(0.50)/(1.00) = 1.0$ — not baseline resolved; need ~2.25× plates.
- **Related:** FORM-000064, FORM-000065, FORM-000066.
- **References:** Snyder & Kirkland, *Introduction to Modern Liquid Chromatography*; Poole.

## FORM-000064 — Retention factor and selectivity
- **Expression:** $k' = \dfrac{t_R - t_0}{t_0} = \dfrac{t_R' }{t_0}$; $\alpha = \dfrac{k'_2}{k'_1} = \dfrac{K_2}{K_1}$ (for same phase ratio) **[exact definitions]**
- **Symbols/units:** $k'$ dimensionless; $t_R$ analyte retention time; $t_0$ dead time (unretained marker); $K = c_{stat}/c_{mob}$ distribution constant; $\alpha$ dimensionless.
- **Assumptions:** equilibrium distribution between stationary and mobile phases; $t_0$ measurable (e.g., solvent front in TLC/LC, air peak in GC).
- **Derivation sketch:** analyte spends fraction $k'/(1+k')$ of time in stationary phase → $t_R = t_0(1+k')$.
- **Domain of validity:** all chromatography; $k' \approx 1$–10 optimal for resolution/analysis time trade-off.
- **Limiting cases:** $k' \to 0$ → co-elutes with dead time (no retention); $k' \gg 10$ → long analysis, band broadening.
- **Common errors:** confusing $k'$ with distribution constant $K$ (differ by phase ratio $\beta = V_s/V_m$); using $t_0$ of a retained species.
- **Worked example:** $t_0 = 1.0$ min, analyte $t_R = 4.0$ min → $k' = 3$; second analyte $t_R = 6.0$ → $k'_2 = 5$, $\alpha = 5/3 = 1.67$.
- **Related:** FORM-000063, FORM-000067.
- **References:** standard chromatography texts.

## FORM-000065 — Plate number and height equivalent to a theoretical plate
- **Expression:** $N = \left(\dfrac{t_R}{\sigma_t}\right)^2 = 5.54\left(\dfrac{t_R}{w_{1/2}}\right)^2$; $H = \dfrac{L}{N}$; $\sigma_t^2 = \sigma_{inj}^2 + \sigma_{det}^2 + \sigma_{col}^2 + \cdots$ **[exact definitions; Gaussian-peak assumption]**
- **Symbols/units:** $N$ dimensionless plate count; $t_R$ (min/s); $\sigma_t$ temporal standard deviation; $w_{1/2}$ FWHM; $H$ plate height (mm or µm); $L$ column length.
- **Assumptions:** Gaussian peaks; extra-column variance additive and ideally small.
- **Derivation sketch:** plate model = $N$ theoretical equilibrium stages; relate variance of elution profile to stage count.
- **Domain of validity:** column quality metric; compare columns only at same conditions and for similar analytes.
- **Limiting cases:** extra-column band broadening inflates $\sigma$ → underestimates true $N$ (especially short columns, small particles).
- **Common errors:** quoting $N$ without conditions (flow rate, analyte, temperature); confusing $N$ with resolution (need FORM-000063 too).
- **Worked example:** peak $t_R = 10.0$ min, $w_{1/2} = 0.30$ min → $N = 5.54(10/0.3)^2 = 6155$ plates; for $L = 150$ mm column, $H = 24$ µm.
- **Related:** FORM-000063, FORM-000066.
- **References:** standard texts.

## FORM-000066 — van Deemter equation
- **Expression:** $H = A + \dfrac{B}{u} + Cu$ **[empirical — excellent fit for packed columns; $A,B,C$ mechanism-based but fitted]**
- **Symbols/units:** $H$ plate height (m or mm); $u$ linear mobile-phase velocity (m s⁻¹ or cm s⁻¹ — state units); $A$ eddy-dispersion/flow-maldistribution term (m); $B$ longitudinal-diffusion term (m² s⁻¹); $C$ mass-transfer resistance term (s).
- **Assumptions:** packed column; contributions independent and additive; velocity range where all three terms matter.
- **Derivation sketch:** $A$ from multiple flow paths around particles; $B \propto D_m$ axial spreading $\propto 1/u$; $C \propto d_p^2/D$ stagnant-film mass transfer $\propto u$.
- **Domain of validity:** GC and LC packed columns; optimum velocity $u_{opt} = \sqrt{B/C}$ minimizes $H$.
- **Limiting cases:** capillary (open-tubular) columns → $A \approx 0$ (Golay equation $H = B/u + C_s u + C_m u$); very low $u$ → $B/u$ dominates; high $u$ → $Cu$ dominates.
- **Common errors:** using volumetric flow instead of linear velocity (must divide by cross-sectional area × porosity/ε); ignoring that $B,C$ depend on analyte diffusivity.
- **Worked example:** $A = 1$ µm, $B = 2$ mm² s⁻¹? Use consistent: $A = 1\times10^{-6}$ m, $B = 2\times10^{-6}$ m² s⁻¹? For gas GC typical $B \sim 10^{-3}$ cm² s⁻¹… give illustrative: $A = 1.0$ µm, $B = 0.50$ mm² s⁻¹, $C = 0.010$ s? Check units: $B/u$ must give m: $B$ in m² s⁻¹, $u$ m s⁻¹ → m ✓; $Cu$: $C$ in s → s·m s⁻¹ = m ✓. Take $B = 5\times10^{-7}$ m² s⁻¹? For illustration: $u_{opt} = \sqrt{B/C} = \sqrt{5\times10^{-7}/0.01} = 7.1\times10^{-3}$ m s⁻¹ = 0.71 cm s⁻¹ — typical GC optimum scale. (illustrative values)
- **Related:** FORM-000065, FORM-000067.
- **References:** van Deemter, Zuiderweg & Klinken 1956; Knox equation for LC.

## FORM-000067 — Distribution constant and retention thermodynamics
- **Expression:** $K = \dfrac{c_{stat}}{c_{mob}} = \exp\left(-\dfrac{\Delta G^\circ_{transfer}}{RT}\right)$; $\ln K = -\dfrac{\Delta H}{RT} + \dfrac{\Delta S}{R}$ (van't Hoff plot of retention) **[exact thermodynamic form; $\Delta H,\Delta S$ of transfer approximate/empirical per system]**
- **Symbols/units:** $K$ dimensionless (concentration ratio); $\Delta G^\circ_{transfer}$ (J mol⁻¹); $\Delta H, \Delta S$ transfer enthalpy/entropy.
- **Assumptions:** dilute analyte; equilibrium distribution; temperature dependence captured by van't Hoff.
- **Derivation sketch:** chemical potential equality between phases → Boltzmann-like exponential of transfer free energy.
- **Domain of validity:** GC, LC, TLC retention prediction; explains why retention usually decreases with $T$ for exothermic transfer.
- **Limiting cases:** $\Delta H < 0$ (exothermic sorption) → $K$ decreases as $T$ rises → shorter retention at higher $T$.
- **Common errors:** confusing $K$ with $k'$ (phase-ratio factor); fitting van't Hoff over narrow $T$ ranges → unreliable $\Delta S$.
- **Worked example:** GC retention of alkane on nonpolar phase: $\ln k'$ vs $1/T$ slope gives $\Delta H_{transfer} \approx -20$ to $-40$ kJ mol⁻¹ per CH₂ increment scale (approximate range).
- **Related:** FORM-000064, FORM-000021.
- **References:** standard chromatography texts.

## FORM-000068 — Fick's first law
- **Expression:** $J = -D\dfrac{\partial c}{\partial x}$ **[exact — definition of diffusion coefficient in continuum limit]**
- **Symbols/units:** $J$ flux (mol m⁻² s⁻¹ or kg m⁻² s⁻¹); $D$ diffusion coefficient (m² s⁻¹); $c$ concentration (mol m⁻³ or kg m⁻³); gradient (mol m⁻⁴).
- **Assumptions:** continuum, isotropic medium; dilute or constant $D$; no bulk flow.
- **Derivation sketch:** flux proportional to concentration gradient (Fourier-type law); $D$ measured or from kinetic theory.
- **Domain of validity:** molecular diffusion in gases, liquids, solids (with geometry factors); fails for Knudsen regime (use FORM-000010 regime analysis).
- **Limiting cases:** steady state → linear profile; $D \to 0$ → no transport.
- **Common errors:** sign convention (flux down gradient is positive with the minus sign); confusing $J$ (per area) with total rate (multiply by area).
- **Worked example:** O₂ in water $D \approx 2.1\times10^{-9}$ m² s⁻¹ at 25 °C (approximate literature value); across 1 mm unstirred layer with $\Delta c = 0.25$ mol m⁻³: $J = 2.1\times10^{-9} \times 0.25/10^{-3} = 5.3\times10^{-7}$ mol m⁻² s⁻¹.
- **Related:** FORM-000069, FORM-000070.
- **References:** Crank, *The Mathematics of Diffusion*; standard texts.

## FORM-000069 — Fick's second law
- **Expression:** $\dfrac{\partial c}{\partial t} = D\,\dfrac{\partial^2 c}{\partial x^2}$ (1D); spherical/cylindrical analogs with geometric terms **[exact diffusion equation for constant $D$]**
- **Symbols/units:** $c$ (mol m⁻³); $t$ (s); $D$ (m² s⁻¹); coordinates (m).
- **Assumptions:** constant $D$; isotropic; no reaction (add $-kc$ term for first-order decay, $+r$ for generation).
- **Derivation sketch:** continuity equation $\partial c/\partial t = -\nabla\cdot J$ + Fick's first law.
- **Domain of validity:** diffusion with time dependence; solutions for step, plane-sheet, sphere geometries tabulated (Crank).
- **Limiting cases:** steady state → reduces to FORM-000068; semi-infinite medium step → error-function solution.
- **Common errors:** boundary conditions (fixed surface concentration vs fixed flux give different solutions); forgetting geometry factor for spheres/cylinders.
- **Worked example:** diffusion length scale $\delta \sim \sqrt{Dt}$: for $D = 10^{-9}$ m² s⁻¹, $t = 1$ s → $\delta \approx 3.2\times10^{-5}$ m = 32 µm — explains slow mixing in gels.
- **Related:** FORM-000068, FORM-000070, FORM-000046.
- **References:** Crank; standard texts.

## FORM-000070 — Stokes–Einstein and Einstein–Smoluchowski relations
- **Expression:** $D = \dfrac{k_BT}{6\pi\eta r}$ (Stokes–Einstein, spherical particle radius $r$ in solvent viscosity $\eta$); $D = \mu k_BT$ (mobility $\mu = 1/(6\pi\eta r)$ — Einstein relation) **[approximate — continuum hydrodynamics fails below ~1 nm]**
- **Symbols/units:** $D$ (m² s⁻¹); $k_BT$ (J); $\eta$ viscosity (Pa s); $r$ hydrodynamic radius (m); $\mu$ electrical mobility (m² V⁻¹ s⁻¹).
- **Assumptions:** stick boundary conditions; particle ≫ solvent molecules; dilute suspension.
- **Derivation sketch:** balance Stokes drag $6\pi\eta r v$ against thermal force $k_BT$ scale; Einstein's fluctuation–dissipation gives mobility–diffusion link.
- **Domain of validity:** colloids, proteins, nanoparticles in viscous media; fails for molecular solutes (use microscopic models).
- **Limiting cases:** $T \uparrow$ or $\eta \downarrow$ → $D \uparrow$; slip vs stick boundary changes factor (4 vs 6).
- **Common errors:** using crystallographic radius instead of hydrodynamic radius (hydration shell inflates it); applying to small molecules where continuum breaks down.
- **Worked example:** protein radius 3 nm in water ($\eta = 10^{-3}$ Pa s, 298 K): $D = 1.38\times10^{-23}\times298/(6\pi\times10^{-3}\times3\times10^{-9}) = 7.3\times10^{-11}$ m² s⁻¹ — consistent with globular-protein D ~10⁻¹⁰ m² s⁻¹ scale.
- **Related:** FORM-000068, FORM-000069; electrophoresis below.
- **References:** standard colloid texts; Einstein 1905/1906.

## FORM-000071 — Electrophoretic mobility and Nernst–Planck flux
- **Expression:** $\mu_e = \dfrac{v}{E} = \dfrac{\varepsilon_r\varepsilon_0\zeta}{\eta}$ (Smoluchowski, thin double layer); general Nernst–Planck flux $J_i = -D_i\nabla c_i - \dfrac{z_i F D_i}{RT}c_i\nabla\phi + c_i v$ **[Smoluchowski approximate; Nernst–Planck exact drift-diffusion form]**
- **Symbols/units:** $\mu_e$ mobility (m² V⁻¹ s⁻¹); $v$ velocity (m s⁻¹); $E$ field (V m⁻¹); $\varepsilon_r$ relative permittivity; $\zeta$ zeta potential (V); $\eta$ viscosity (Pa s); $z_i$ charge number; $\phi$ electric potential (V); $v$ bulk flow velocity.
- **Assumptions:** Smoluchowski: particle radius ≫ Debye length (thin double layer); Nernst–Planck: dilute ions, constant $D$.
- **Derivation sketch:** electrostatic force on particle balanced by viscous drag; for ions, drift velocity $v_{drift} = z_iF D_i E/(RT)$ added to diffusion.
- **Domain of validity:** capillary electrophoresis, gel electrophoresis, ion transport; Debye–Hückel corrections for concentrated electrolytes.
- **Limiting cases:** $\kappa r \ll 1$ (small particle/thick double layer) → Henry function correction; high salt screens charge → mobility drops.
- **Common errors:** confusing electrophoretic mobility with diffusion coefficient; ignoring electroosmotic flow in capillaries (dominant in bare fused silica at high pH).
- **Worked example:** DNA fragment in agarose: mobility ~size-dependent via sieving (not free-solution Smoluchowski); free-solution small ion $\mu \sim 5$–$8\times10^{-8}$ m² V⁻¹ s⁻¹ scale (e.g., Cl⁻ ≈ 7.9×10⁻⁸ (approximate literature)).
- **Related:** FORM-000070, FORM-000072.
- **References:** standard separation-science texts; Debye–Hückel theory.

## FORM-000072 — Debye–Hückel limiting law and Debye length
- **Expression:** $\log_{10}\gamma_i = -A z_i^2\sqrt{I}$ with $A \approx 0.509$ at 25 °C in water (units: $I$ in mol L⁻¹); ionic strength $I = \frac{1}{2}\sum c_i z_i^2$; Debye length $\kappa^{-1} = \sqrt{\dfrac{\varepsilon_r\varepsilon_0 RT}{2F^2 I}}$ **[approximate — valid only at $I \lesssim 10^{-3}$ M; extended forms (Davies, Pitzer) for higher]**
- **Symbols/units:** $\gamma_i$ activity coefficient; $z_i$ charge number; $I$ ionic strength (mol L⁻¹); $A$ temperature-dependent constant (kg$^{1/2}$ mol$^{-1/2}$); $\kappa^{-1}$ screening length (m if SI consistent — state concentration units!).
- **Assumptions:** point ions in continuum dielectric; dilute enough that ion–ion correlations are pairwise; no specific ion pairing.
- **Derivation sketch:** linearized Poisson–Boltzmann around a central ion → screened potential → activity coefficient via charging integral.
- **Domain of validity:** very dilute electrolytes; qualitative guidance elsewhere. Davies equation extends to ~$I \approx 0.5$ M approximately.
- **Limiting cases:** $I \to 0$ → $\gamma \to 1$; $z_i^2$ dependence → multivalent ions strongly nonideal.
- **Common errors:** applying at physiological ionic strength ($I \approx 0.15$ M — use extended Debye–Hückel or Pitzer); unit confusion between mol L⁻¹ and mol m⁻³ in $\kappa^{-1}$ formula.
- **Worked example:** $I = 0.01$ M, $z = 1$: $\log\gamma = -0.509\sqrt{0.01} = -0.0509$ → $\gamma = 0.89$; Debye length in water ≈ 3.04/\sqrt{I(M)} nm → at 0.01 M ≈ 3.0 nm? Actually $\kappa^{-1} \approx 0.304/\sqrt{I}$ nm → 3.04 nm. (approximate)
- **Related:** FORM-000035, FORM-000071.
- **References:** Atkins; Pitzer reviews.

## FORM-000073 — NMR Larmor frequency and chemical shift
- **Expression:** $\omega_0 = -\gamma_n B_0$ (angular frequency) or $\nu_0 = \gamma_n B_0/(2\pi)$; chemical shift $\delta = \dfrac{\nu_{sample} - \nu_{ref}}{\nu_{ref}}\times10^6$ ppm **[exact definitions; $\gamma_n$ nucleus-specific constant]**
- **Symbols/units:** $\omega_0$ rad s⁻¹; $\nu_0$ Hz; $\gamma_n$ gyromagnetic ratio (rad s⁻¹ T⁻¹ or MHz T⁻¹ — state convention!); $B_0$ static field (T); $\delta$ ppm (dimensionless).
- **Assumptions:** weak coupling to environment; resonance condition for nuclear spin transitions ($\Delta m_I = \pm1$).
- **Derivation sketch:** nuclear magnetic moment $\boldsymbol{\mu} = \gamma_n\hbar\mathbf{I}$ in field $B_0$ → Zeeman splitting $\Delta E = \gamma_n\hbar B_0$ → resonance at $\omega = \Delta E/\hbar$.
- **Domain of validity:** all NMR; chemical shift reflects electronic shielding $\sigma$: $\nu = \gamma_n B_0(1-\sigma)/(2\pi)$.
- **Limiting cases:** $B_0 \to 0$ no signal; $\gamma_n < 0$ (e.g., ¹⁵N) → frequency sign convention matters.
- **Common errors:** confusing $\gamma$ in rad vs Hz/T units (factor $2\pi$); reporting shifts vs TMS without solvent/temperature specification.
- **Worked example:** ¹H at 9.4 T (400 MHz): $\nu_0 = 400$ MHz by definition; ¹³C at same field: $\gamma(^{13}C)/\gamma(^1H) = 0.2514$ → ~100.6 MHz. A 5 ppm ¹H shift = 2000 Hz at 400 MHz.
- **Related:** FORM-000074, FORM-000075; spectroscopy archive (D087).
- **References:** Levitt, *Spin Dynamics*; Claridge *High-Resolution NMR*.

## FORM-000074 — J-coupling and multiplet analysis
- **Expression:** resonance splitting $\Delta\nu = J$ (Hz) for two coupled spins; line intensities follow Pascal's triangle for $n$ equivalent couplings; second-order shifts when $\Delta\nu/J \lesssim 10$ **[exact for weak-coupling (first-order) spectra; strong coupling needs full spin Hamiltonian diagonalization]**
- **Symbols/units:** $J$ scalar coupling constant (Hz); $\Delta\nu$ chemical-shift difference in Hz.
- **Assumptions:** first-order perturbation (weak coupling); spin–spin coupling transmitted through bonds (Fermi contact).
- **Derivation sketch:** spin Hamiltonian $\hat H = \sum_i \nu_i\hat I_{zi} + \sum_{i<j} J_{ij}\hat{\mathbf{I}}_i\cdot\hat{\mathbf{I}}_j$; first-order splitting = $J$.
- **Domain of validity:** structure elucidation; $J$ values diagnostic (³J_HH ~7 Hz vicinal, ~0 cis/trans differences).
- **Limiting cases:** $J \to 0$ singlets; strong coupling (Δν/J small) → second-order mixing, extra lines.
- **Common errors:** reading Hz vs ppm (J is field-independent in Hz — compare at fixed field); assuming all couplings resolved (long-range W-couplings, 4-bond).
- **Worked example:** ethanol CH₃ triplet–CH₂ quartet: ³J ≈ 7 Hz; at 400 MHz the quartet spans ~21 Hz ≈ 0.05 ppm — small but resolved.
- **Related:** FORM-000073.
- **References:** Claridge; Levitt.

## FORM-000075 — NOE and relaxation (steady-state NOE)
- **Expression:** $\eta_{ij} = \dfrac{I_i^{NOE} - I_i^0}{I_i^0} = \dfrac{\sigma_{ij}}{R_{1i}}$ (approximate two-spin form); cross-relaxation $\sigma_{ij} \propto r_{ij}^{-6}$ for dipolar mechanism **[approximate — multi-spin systems need full relaxation matrix]**
- **Symbols/units:** $\eta$ dimensionless; $\sigma_{ij}$ cross-relaxation rate (s⁻¹); $R_{1i}$ longitudinal relaxation rate (s⁻¹); $r_{ij}$ interproton distance (m or Å — state units).
- **Assumptions:** dipole–dipole relaxation dominates; steady-state or transient NOE regimes; motional regime affects sign (positive NOE for small molecules in solution, negative for large/slow-tumbling). **Note: sign conventions differ between steady-state and transient NOE experiments.**
- **Derivation sketch:** Solomon equations relate cross-relaxation to dipolar coupling geometry and spectral densities.
- **Domain of validity:** stereochemical assignment (which protons are close in space, not through bonds); protein structure determination.
- **Limiting cases:** $r_{ij} \uparrow$ → $\sigma \uparrow$ strongly ($r^{-6}$); fast internal motion averages NOE toward zero.
- **Common errors:** interpreting NOE as through-bond coupling (it's through-space); wrong sign expectation in macromolecules.
- **Worked example:** two protons 2.5 Å apart vs 4 Å: NOE ratio ∝ (4/2.5)⁶ ≈ 17 — distance discrimination is strong but calibration is empirical.
- **Related:** FORM-000073, FORM-000074.
- **References:** Claridge; Cavanagh et al. protein NMR.

## FORM-000076 — Mass spectrometry: resolution and m/z
- **Expression:** $R = \dfrac{m}{\Delta m}$; mass accuracy $\Delta m/m$ in ppm $= 10^6 \times (m_{obs} - m_{calc})/m_{calc}$; for TOF $t = L\sqrt{m/(2z e V)}$ **[exact definitions; instrument-specific]**
- **Symbols/units:** $R$ resolving power (dimensionless); $m$ mass (Da or kg); $\Delta m$ peak width at definition (10 % valley or FWHM — state convention!); $z$ charge state; $V$ accelerating voltage (V); $L$ flight tube length (m); $e$ elementary charge.
- **Assumptions:** resolution definition must be specified (10 % valley vs FWHM differ ~factor conventions).
- **Derivation sketch:** TOF: kinetic energy $zeV = \tfrac{1}{2}mv^2$ + flight time $t = L/v$ → $t \propto \sqrt{m/z}$.
- **Domain of validity:** all MS; ppm mass accuracy needed for elemental composition assignment (needs $R > 10^4$–$10^5$).
- **Limiting cases:** unit resolution ($R \approx 1000$) cannot distinguish nominal-mass isobars; isotope patterns encode composition.
- **Common errors:** comparing resolution quoted under different definitions; forgetting charge-state ambiguity in multiply charged ions (ESI).
- **Worked example:** Orbitrap/FTICR resolve $^{13}$C vs $^{12}$C$^{1}$H differences (~1.003355 Da) requiring $R > m/\Delta m \approx 50000/0.003 \sim 2\times10^4$ for small molecules — FTMS easily exceeds this.
- **Related:** spectroscopy archive (D086); formula archive note: mass defects connect to exact masses $m = Z m_p + N m_n + Z m_e - B/c^2$.
- **References:** de Hoffmann & Stroobant, *Mass Spectrometry*.

## FORM-000077 — Beer–Lambert in gas phase / astrophysical column density
- **Expression:** $N = \dfrac{8\pi\nu^2}{c^2 A_{ul}}\dfrac{g_u}{g_l}\dfrac{\int\tau_\nu d\nu}{1 - e^{-h\nu/k_BT}}$ (optically thin limit $N \approx \frac{8\pi\nu^2}{c^2 A_{ul}}\frac{g_u}{g_l}\int\tau_\nu d\nu$ when $h\nu \gg k_BT$) **[exact radiative-transfer relation in LTE thin limit; populations need statistical equilibrium in general]**
- **Symbols/units:** $N$ column density (m⁻²); $\nu$ frequency (Hz); $A_{ul}$ Einstein A coefficient (s⁻¹); $g_u,g_l$ level degeneracies; $\tau_\nu$ optical depth; $c$ speed of light.
- **Assumptions:** local thermodynamic equilibrium for level populations (or provide $T_{ex}$); optically thin or corrected for optical depth.
- **Derivation sketch:** integrate absorption coefficient over line profile; relate integrated optical depth to upper-state column via Einstein relations.
- **Domain of validity:** molecular astrophysics, atmospheric remote sensing, plasma diagnostics.
- **Limiting cases:** $h\nu \ll k_BT$ (radio) → stimulated emission correction factor matters; optically thick lines saturate.
- **Common errors:** using $T_{ex}$ vs kinetic temperature interchangeably; beam-filling corrections for extended sources.
- **Worked example:** CO $J=1\to0$ at 115 GHz: $A_{10} = 7.2\times10^{-8}$ s⁻¹ (approximate literature value); column densities derived routinely in ISM studies.
- **Related:** FORM-000060, FORM-000076.
- **References:** Rohlfs & Wilson, *Tools of Radio Astronomy*.

## FORM-000078 — Diffusion-limited reaction rate (Smoluchowski)
- **Expression:** $k_D = 4\pi N_A(D_A + D_B)(r_A + r_B)$ (per mole basis: $k_D = 4\pi N_A(D_A+D_B)R_{AB}$) **[approximate — continuum diffusion to absorbing sphere; exact within Smoluchowski model]**
- **Symbols/units:** $k_D$ rate constant (m³ mol⁻¹ s⁻¹); $D$ diffusion coefficients (m² s⁻¹); $r$ radii (m); $R_{AB} = r_A + r_B$ reaction distance; $N_A$ Avogadro.
- **Assumptions:** every encounter within $R_{AB}$ reacts; steady-state diffusion field around each particle; dilute.
- **Derivation sketch:** solve steady-state diffusion equation outside absorbing sphere → flux at surface → rate.
- **Domain of validity:** diffusion-controlled reactions (radical recombination, some ion–molecule, protein–ligand when binding is fast); sets upper bound on observed $k$.
- **Limiting cases:** observed $k \ll k_D$ → activation/chemical control; observed $k \approx k_D$ → every collision productive.
- **Common errors:** units — result in m³ mol⁻¹ s⁻¹ vs L mol⁻¹ s⁻¹ (×1000); forgetting $N_A$ conversion; using for systems with long-range potentials (needs Debye–Smoluchowski correction).
- **Worked example:** small molecules $D \sim 10^{-9}$ m² s⁻¹ each, $R_{AB} = 0.5$ nm: $k_D = 4\pi \times 6.022\times10^{23} \times 2\times10^{-9} \times 5\times10^{-10} = 7.6\times10^6$ m³ mol⁻¹ s⁻¹ = $7.6\times10^9$ L mol⁻¹ s⁻¹ — near diffusion limit for small molecules in water (typical observed max ~10¹⁰ L mol⁻¹ s⁻¹ scale).
- **Related:** FORM-000068, FORM-000026, FORM-000025.
- **References:** Smoluchowski 1917; standard kinetics texts.

## FORM-000079 — Electrophoresis: mobility–size relations (free solution vs sieving)
- **Expression:** free solution (Ogston-like): $\mu = \dfrac{q}{f}$ with friction $f = 6\pi\eta r_h$ → $\mu \propto q/r_h$; sieving gel: $\mu = \mu_0 \exp(-K_r C)$ or Ogston $\mu = \mu_0 \exp(-Y\bar r \phi/(1-\phi))$-type forms **[approximate — model-dependent; CE/gel-specific]**
- **Symbols/units:** $\mu$ mobility (m² V⁻¹ s⁻¹); $q$ net charge (C); $f$ friction coefficient (kg s⁻¹); $r_h$ hydrodynamic radius (m); $C$ gel concentration (% w/v); $\phi$ polymer volume fraction; $K_r$ retardation coefficient.
- **Assumptions:** free-solution: no matrix interactions; sieving: polymer network obstacles, reptation for large DNA.
- **Derivation sketch:** force balance $qE = f v$ → $\mu = q/f$; gel adds obstruction probability factors.
- **Domain of validity:** capillary zone electrophoresis (free solution), SDS-PAGE/agarose (sieving), pulsed-field for large DNA.
- **Limiting cases:** SDS-PAGE equalizes charge-to-mass → separation by size via sieving; free-solution CE separates by charge/mass ratio.
- **Common errors:** applying free-solution mobility to gel (matrix dominates); Joule heating distorts bands at high field.
- **Worked example:** SDS-PAGE: proteins ~uniform charge density → migration ∝ log M (empirical Ferguson-type plots); a 50 kDa vs 100 kDa pair resolves when $R_f$ difference exceeds band width.
- **Related:** FORM-000071, FORM-000070.
- **References:** standard separation texts; Landers *Handbook of Capillary Electrophoresis*.

## Cross-file notes
- Chromatography formulas assume Gaussian peaks; real tailing requires exponentially-modified-Gaussian treatment.
- Transport equations use SI throughout; concentration-unit conventions flagged per record.
- NMR equations are field/frequency consistent only when $\gamma$ units are stated.
