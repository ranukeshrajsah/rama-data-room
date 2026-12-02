---
title: "Formula Archive — QRA/Consequence Modeling, LCA/TEA/Sustainability Metrics, Hydrogen Storage, and Power-System/Battery Equations"
corpus_id: chemistry
corpus_path: complete_fields/chemistry_master_corpus/UNIVERSAL_CHEMISTRY_KNOWLEDGE_CORPUS/06_FORMULA_AND_EQUATION_ARCHIVE/formulas_advanced_c.md
document_type: document
last_reviewed: 2026-11-24
---
# Formula Archive — QRA/Consequence Modeling, LCA/TEA/Sustainability Metrics, Hydrogen Storage, and Power-System/Battery Equations
- Archive: 06_FORMULA_AND_EQUATION_ARCHIVE
- File: formulas_advanced_c.md
- Agent: F3 (universal corpus expansion)
- Version: 0.1
- Created: 2026-11-24
- Status: draft
- ID range: FORM-000190 – FORM-000239
- Cross-references: D004, D031, D056, D085, D086
- Coverage note: continues FORM-000140–FORM-000189. This file realizes the
  FORM-000190+ reservation documented in formulas_advanced_a.md and
  formulas_advanced_b.md, covering (i) quantitative risk analysis, consequence
  modeling, and EPA human-health risk equations; (ii) LCA methodology,
  life-cycle metrics, green-chemistry metrics, and techno-economic analysis;
  (iii) hydrogen storage thermodynamics and hydrogen energy metrics; and (iv)
  power-system dispatch/reliability/frequency equations plus battery storage
  and process-integration formulas. Additional power-system, carbon-accounting,
  and regulation topics are deferred to FORM-000240+ in a future file.

Tags: **[exact]** / **[approximate]** / **[empirical]** as in prior files.
Constants: $R = 8.314462618$ J mol⁻¹ K⁻¹, $k_B = 1.380649\times10^{-23}$ J K⁻¹,
$N_A = 6.02214076\times10^{23}$ mol⁻¹, $F = 96485.33212$ C mol⁻¹,
$g = 9.80665$ m s⁻² (all exact, SI 2019).

---







## FORM-000190 — Individual risk (location-specific fatality risk)
- **Expression:** $R_i = \sum_{j} f_j \sum_{k} \phi_{i,j,k}\,\overline{PFD}_{j,k}$ **[approximate — standard QRA convolution of initiating-event frequency, safeguard failure probability, and conditional fatality probability]**
- **Symbols/units:** $R_i$ individual risk at receptor location $i$ (fatalities yr⁻¹ or yr⁻¹ per person); $f_j$ frequency of release scenario $j$ (yr⁻¹); $\phi_{i,j,k}$ conditional probability of fatality to person at $i$ given scenario $j$ and safeguard state $k$ (dimensionless); $\overline{PFD}_{j,k}$ average probability of failure on demand of safeguard $k$ (dimensionless).
- **Assumptions:** scenarios are mutually exclusive or summed independently; conditional fatality probabilities evaluated from consequence models (probit/dose-response, FORM-000196/FORM-000208); receptor fixed or mobility-weighted.
- **Derivation sketch:** risk = frequency × conditional probability of death, summed over all scenario/safeguard combinations; safeguards credited only when independent (LOPA logic).
- **Domain of validity:** facility siting studies, pipeline/risk contours (e.g., $10^{-6}$–$10^{-4}$ yr⁻¹ iso-risk contours), regulatory risk assessments (EPA RMP, OSHA PSM, Seveso/TIPCQP).
- **Limiting cases:** $\phi \to 1$ (certain lethality inside footprint) → $R_i$ = scenario frequency; single scenario, perfect safeguards → $R_i = f_j\,\phi$.
- **Common errors:** summing frequencies without PFD weighting (overestimates); treating conditional probability as independent of safeguard state; using population density where individual risk is required.
- **Worked example:** 0.1 m³/s chlorine release, $f = 5\times10^{-5}$ yr⁻¹, probit gives $\phi = 0.8$ at fence line with detection+isolation PFD = 0.05 → $R_i = 5\times10^{-5}\times0.8\times0.05 = 2\times10^{-6}$ yr⁻¹.
- **Related:** FORM-000191 (societal risk), FORM-000196 (probit), FORM-000208 (CPf).
- **References:** CCPS, *Guidelines for Chemical Process Quantitative Risk Analysis* (2nd ed., 2000); TNO Purple Book.

## FORM-000191 — Societal risk (F–N curve)
- **Expression:** $N(a) = \sum_{e} f_e\;\mathbb{1}\!\left[F_e \ge a\right]$; $F$–$N$ curve plots $\log N(a)$ vs $a$ (cumulative frequency of accidents causing ≥ $a$ fatalities) **[approximate — exact given a complete scenario/event list; curve shape depends on event set, not a closed-form law]**
- **Symbols/units:** $N(a)$ cumulative event frequency with ≥ $a$ fatalities (yr⁻¹); $f_e$ frequency of event $e$; $F_e$ number of fatalities in event $e$ (dimensionless count).
- **Assumptions:** event frequencies from LOPA/event-tree analysis; fatality counts from consequence modeling convolved with population distribution.
- **Derivation sketch:** each accident scenario contributes one step at its fatality count with height equal to its frequency; the curve is the cumulative histogram of the (frequency, severity) joint distribution.
- **Domain of validity:** societal risk criteria (e.g., UK HSE R2P2/FN criteria, Dutch "tenths" criteria), comparative risk of LNG terminals, pipelines, nuclear facilities.
- **Limiting cases:** single scenario → single point; many small events → steep curve; dominant worst-case scenario → long flat tail at high $a$.
- **Common errors:** plotting frequency density instead of cumulative frequency; ignoring mitigation IPLs in $f_e$; comparing curves without normalizing by exposed population.
- **Worked example:** two scenarios: $f_1=10^{-4}$ yr⁻¹, $F_1=2$; $f_2=10^{-5}$ yr⁻¹, $F_2=20$ → $N(0)=1.1\times10^{-4}$, $N(10)=10^{-5}$ yr⁻¹.
- **Related:** FORM-000190, FORM-000196; risk criteria in 15_SAFETY_AND_TOXICOLOGY.
- **References:** HSE, *Reducing Risks, Protecting People* (R2P2, 2001); CCPS QRA Guidelines.

## FORM-000192 — Average probability of failure on demand (PFDavg)
- **Expression:** $\overline{PFD} = \lambda_{DU}\left(\dfrac{TI}{2}+MRT\right)$ for a periodically tested 1oo1 channel; $\overline{PFD}_{sys}=1-\prod_i(1-\overline{PFD}_i)$ for redundant channels; without testing ($TI\to\infty$) use $\overline{PFD}\approx\lambda_{DU}\cdot MDT$ with mean downtime $MDT$ **[approximate — assumes constant dangerous-undetected failure rate and complete proof tests]**
- **Symbols/units:** $\overline{PFD}$ dimensionless; $\lambda_{DU}$ dangerous-undetected failure rate (yr⁻¹ or hr⁻¹); $TI$ proof-test interval (yr/hr); $MRT$ mean repair time after detection (yr/hr); $MDT$ mean downtime for continuously monitored devices.
- **Assumptions:** failures occur at constant rate $\lambda_{DU}$; proof test restores "as-good-as-new"; repair restores function; demand occurs randomly (average unavailability).
- **Derivation sketch:** unavailability grows linearly between tests → time-average of triangular sawtooth $\approx\lambda_{DU}TI/2$; add repair contribution $\lambda_{DU}MRT$.
- **Domain of validity:** SIS/LOPA layer-of-protection analysis, IEC 61508/61511 SIL verification, HIPPS design; extends to MooN voting with binomial failure combinations.
- **Limiting cases:** $TI\to0$ (continuous proof) → $\overline{PFD}\to\lambda_{DU}MRT$; $\lambda_{DU}\to0$ → perfect IPL.
- **Common errors:** using total failure rate $\lambda$ instead of dangerous-undetected $\lambda_{DU}$; forgetting MTTR contribution; double-counting common-cause failures (needs $\beta$-factor or PDS method).
- **Worked example:** sensor $\lambda_{DU}=2\times10^{-6}$/hr, TI=8760 hr (1 yr), MRT=8 hr → $\overline{PFD}=2\times10^{-6}(4380+8)\approx8.8\times10^{-3}$ → meets SIL2 (1e-3–1e-2 band edge).
- **Related:** FORM-000193 (RRF/SIL), FORM-000194 (IPL product), FORM-000195 (MTTR).
- **References:** IEC 61508/61511; CCPS *Layer of Protection Analysis* (2001); ISA TR84.

## FORM-000193 — Risk reduction factor and SIL assignment
- **Expression:** $RRF_{req} = \dfrac{R_{unmitigated}}{R_{tolerable}}$; $SIL$ band mapping: SIL1 $\overline{PFD}\in[10^{-2},10^{-1})$, SIL2 $[10^{-3},10^{-2})$, SIL3 $[10^{-4},10^{-3})$, SIL4 $[10^{-5},10^{-4})$; $RRF = 1/\overline{PFD}$ **[approximate — SIL bands per IEC 61508/61511 low-demand mode; high/continuous mode uses PFH instead]**
- **Symbols/units:** $RRF$ dimensionless ratio of risk frequencies (yr⁻¹/yr⁻¹); $\overline{PFD}$ as FORM-000192; $PFH$ for high/continuous demand (hr⁻¹).
- **Assumptions:** low-demand mode (demand rate < once/yr); target risk criterion given (e.g., $10^{-5}$–$10^{-6}$ yr⁻¹ individual, or corporate tolerable frequency).
- **Derivation sketch:** required risk reduction = unmitigated scenario frequency / tolerable frequency; select SIL whose PFD band delivers at least that RRF; remaining gap covered by BPCS/alarms counted as IPLs.
- **Domain of validity:** SIL allocation in LOPA, SRS/SIS specification, IEC 61511 lifecycle.
- **Limiting cases:** $RRF_{req}<10$ → no SIF needed (operator response/BPCS IPL may suffice); $RRF_{req}>10^{4}$ → multiple SIFs required.
- **Common errors:** claiming SIL from architecture alone without verification calc; using high-demand PFH values against low-demand bands; allocating SIL without considering test coverage and proof-test interval.
- **Worked example:** scenario $f=2\times10^{-3}$ yr⁻¹, tolerable $10^{-5}$ → $RRF_{req}=200$ → need SIL2 ($\overline{PFD}\le10^{-2}$) minimum; SIL3 gives margin.
- **Related:** FORM-000192, FORM-000194; IEC 61511, ISA-84.
- **References:** IEC 61508-4 / 61511-1; exida SERH / SIL verification tools.

## FORM-000194 — LOPA independent protection layer (IPL) credit
- **Expression:** $\overline{PFD}_{scenario} = \overline{PFD}_{BPCS}\cdot\prod_{i\in IPLs}\overline{PFD}_i$; mitigated frequency $f_{mit} = f_{init}\cdot\overline{PFD}_{scenario}$; total unavailability of parallel IPLs $1-\prod_i(1-\overline{PFD}_i)$ **[approximate — valid when IPLs are independent; common-cause and proof-test synchronization invalidate simple product]**
- **Symbols/units:** all $\overline{PFD}$ dimensionless; $f_{init}$ initiating event frequency (yr⁻¹); BPCS typically credited $\overline{PFD}\ge10^{-1}$ max (often 0.1); typical IPL credits: alarm+operator 0.1, SIS 0.01–1e-4, relief device 0.01–0.1, dike 0.01–0.1.
- **Assumptions:** IPLs independently effective, adequately maintained, and each reduces the specific consequence; independence verified (separate sensors, logic solvers, utilities).
- **Derivation sketch:** each successful IPL multiplies conditional probability of the top event; mitigated event frequency = initiating frequency × product of failure probabilities of all protective layers.
- **Domain of validity:** LOPA worksheets per CCPS/CCPS-QRA; IPL screening rules (independence, effectiveness, auditability).
- **Limiting cases:** no IPLs → $f_{mit}=f_{init}$; IPL with $\overline{PFD}=1$ → no credit.
- **Common errors:** crediting the same BPCS loop twice (initiator + IPL); ignoring that operator response requires ≥10 min and independent display/alarm; crediting IPLs that do not prevent the specific consequence.
- **Worked example:** $f_{init}=10^{-2}$ yr⁻¹; BPCS 0.1 × alarm 0.1 × relief 0.01 → $f_{mit}=10^{-6}$ yr⁻¹.
- **Related:** FORM-000192, FORM-000193; CCPS LOPA book.
- **References:** CCPS, *Layer of Protection Analysis* (2001); IEC 61511 IPL guidance.

## FORM-000195 — Mean time to repair and steady-state availability
- **Expression:** $A = \dfrac{MTBF}{MTBF+MTTR} = \dfrac{\mu}{\lambda+\mu}$ (two-state model); $MTBF = MTTF + MTTR$; steady-state unavailability $U = 1-A$ **[exact for exponential two-state alternating up/down process; approximation otherwise]**
- **Symbols/units:** $A$ availability (dimensionless, often ppm or "nines"); $MTBF$ mean time between failures (hr); $MTTF$ mean time to failure (hr); $MTTR$ mean time to repair (hr); $\lambda$ failure rate, $\mu$ repair rate (hr⁻¹).
- **Assumptions:** failure and repair times exponential (or using means as approximation); single repair crew; no partial degradation.
- **Derivation sketch:** birth–death process on {up, down}: stationary probability of down = $\lambda/(\lambda+\mu) = MTTR/(MTTF+MTTR)$.
- **Domain of validity:** equipment reliability, spare-parts planning, production-loss estimation, SIL proof-test scheduling; extends to $k$-out-of-$n$ via Markov/availability block diagrams.
- **Limiting cases:** $MTTR\ll MTBF$ → $U\approx\lambda\cdot MTTR$; perfect repair ($MTTR\to0$) → $A\to1$; $MTTR\gg MTBF$ → availability limited by repair capacity.
- **Common errors:** confusing MTBF with MTTF when MTTR non-negligible; using MTTR as repair+proof-test combined without justification; assuming availability equals reliability over a mission.
- **Worked example:** pump $MTBF=4000$ hr, $MTTR=24$ hr → $A=4000/4024=0.99404$ ≈ 99.4 %; annual downtime ≈ 52 hr.
- **Related:** FORM-000192, FORM-000194; reliability in 06 formulas and D085.
- **References:** O'Connor & Kleyner, *Practical Reliability Engineering*; IEC 61709.

## FORM-000196 — Probit (dose–response) model for lethality
- **Expression:** $P_{fatal} = \Phi\!\left(\beta_0 + \beta_1\ln x\right)$, $x$ = dose metric (overpressure kPa, thermal dose kW m⁻²·s, or toxic dose mg·min m⁻³); probit value $Pr = \Phi^{-1}(P_{fatal})+5$ (Finney convention, range ≈1–8) **[empirical — probit/log-probit models fitted to animal/human lethality data; parameters endpoint- and species-specific]**
- **Symbols/units:** $\Phi$ standard normal CDF; $\beta_0,\beta_1$ fitted coefficients (dimensionless); $x$ dose metric in stated units; $Pr$ probit value (dimensionless).
- **Assumptions:** dose–response follows a log-normal tolerance distribution; single dominant mechanism; dose metric correctly captures the injury mode (peak overpressure for blast, $tI^{4/3}$ for thermal).
- **Derivation sketch:** tolerance distribution assumed log-normal in dose → CDF of Φ on log-dose gives probit relation; parameters fitted by probit regression to experimental lethality fractions.
- **Domain of validity:** blast overpressure lethality (e.g., $LC_{50}$ ≈ 70–100 kPa for glass breakage–fatality band), thermal radiation dose, toxic gas concentration–time lethality (AEGL/ERPG derivations).
- **Limiting cases:** $x\to0$ → $P\to0$ (for $\beta_1>0$); steep $\beta_1$ → step-function threshold; $Pr=5$ ↔ $P=0.5$ (median lethal dose).
- **Common errors:** using arithmetic dose instead of log dose; applying animal probits to humans without extrapolation factor; confusing probit value with percentage.
- **Worked example:** blast probit $Pr = -4.6 + 1.0\ln\Delta P_{kPa}$ (illustrative coefficients — always cite source dataset): at $\Delta P=200$ kPa, $\ln=5.3$, $Pr=0.7$ → $P\approx0.24$; at 500 kPa $Pr=2.6$ → $P\approx0.995$.
- **Related:** FORM-000197–FORM-000200 (consequence models feeding $x$), FORM-000208 (CPf).
- **References:** Finney, *Probit Analysis* (1971); TNO Yellow Book (AEGL methodology); Baker et al., *Explosion Hazards and Evaluation*.

## FORM-000197 — TNT equivalence and blast energy scaling
- **Expression:** $E_{blast} = \eta_{exp}\,m_{fuel}\,\Delta H_c$; $m_{TNT,eq} = \dfrac{E_{blast}}{\Delta H_{det,TNT}}$ with $\Delta H_{det,TNT}\approx4.2$ MJ kg⁻¹ (detonation energy, ≈1000 cal g⁻¹) **[empirical — vapor-cloud explosion yield fraction $\eta_{exp}\approx0.1$–$0.4$ for unconfined/partially confined clouds; TNT detonation energy exact-ish standard]**
- **Symbols/units:** $E_{blast}$ equivalent blast energy (J); $m_{fuel}$ mass of fuel in cloud (kg); $\Delta H_c$ heat of combustion (J kg⁻¹); $\eta_{exp}$ fraction of combustion energy appearing as blast (dimensionless); $m_{TNT,eq}$ equivalent TNT mass (kg).
- **Assumptions:** energy release mode approximated as TNT detonation for far-field overpressure; yield fraction reflects flame-speed/confinement regime.
- **Derivation sketch:** equate mechanical blast energy of fuel-air cloud to TNT charge via Kingery–Bulmash scaled-distance curves; $\eta_{exp}$ calibrated against experimental VCE data (typically 10–40 %; up to ~100 % for condensed-phase explosives).
- **Domain of validity:** vapor cloud explosion (VCE) consequence estimates, BLEVE fireball sizing, safety-case consequence modeling (TNT-equivalence method).
- **Limiting cases:** $\eta_{exp}\to0$ → deflagration only (flash fire, no overpressure); condensed phase ($\eta\approx1$) → direct TNT comparison.
- **Common errors:** using 100 % yield for vapor clouds (overpredicts overpressure by factor ~(1/η)^{1/3}); mixing LHV vs HHV in $\Delta H_c$; ignoring confinement effects on $\eta_{exp}$.
- **Worked example:** 2000 kg propane cloud ($\Delta H_c\approx46.3$ MJ kg⁻¹), $\eta_{exp}=0.2$ → $E=1.85\times10^{10}$ J → $m_{TNT,eq}\approx4.4$ t TNT.
- **Related:** FORM-000198 (cube-root scaling), FORM-000199 (Friedlander), FORM-000209 (BLEVE fireball).
- **References:** CCPS VCE guidelines; Kingery & Bulmash, *Airblast Parameters from TNT Spherical Air Burst and Surface Burst* (1984).

## FORM-000198 — Cube-root (Hopkinson–Cranz) overpressure scaling
- **Expression:** $Z = \dfrac{R}{W^{1/3}}$ (m kg⁻¹ᐟ³); peak side-on overpressure $\Delta P = f(Z)$ from Kingery–Bulmash/Rankine–Hugoniot blast curves; self-similar far-field decay $\Delta P\propto W^{1/3}/R$ **[empirical/approximate — cube-root scaling holds for geometrically similar charges at fixed scaled distance; surface bursts and non-TNT energetics need corrections]**
- **Symbols/units:** $Z$ scaled distance (m kg⁻¹ᐟ³); $R$ standoff distance (m); $W$ charge mass (kg); $\Delta P$ peak side-on overpressure (kPa or bar); $f(Z)$ tabulated/curve-fitted function.
- **Assumptions:** charge geometry fixed (spherical); ideal blast scaling; ground reflection accounted in surface-burst curve set.
- **Derivation sketch:** dimensional analysis of blast wave: with only $W$, $R$, and air properties as scales, overpressure depends on $R/W^{1/3}$; empirical curves fit experimental data.
- **Domain of validity:** far-field blast overpressure from condensed-phase charges and TNT-equivalent VCE estimates; structural damage thresholds (e.g., glazing ~1–7 kPa, structural ~35–100 kPa).
- **Limiting cases:** $Z\to$ large → acoustic decay $\Delta P\propto Z^{-1}$; $Z\to0$ → strong-shock regime $\Delta P\propto W^{2/3}$ near field.
- **Common errors:** using charge mass vs TNT-equivalent mass inconsistently; ignoring side-on vs reflected overpressure (~2× factor); extrapolating curves outside tabulated $Z$ range.
- **Worked example:** $W=1000$ kg TNT at $R=100$ m → $Z=100/10=10$ m kg⁻¹ᐟ³ → from Kingery–Bulmash surface-burst curve $\Delta P_s\approx50$–$70$ kPa (approx.; verify against curve tables).
- **Related:** FORM-000196 (probit of $\Delta P$), FORM-000197, FORM-000198b Friedlander.
- **References:** Kingery & Bulmash (1984); UFC 3-340-02; TM5-1300.

## FORM-000199 — Friedlander blast waveform
- **Expression:** $P(t) = P_0\,e^{-\alpha t}\left(1-\dfrac{t}{T}\right)e^{-bt/T},\quad 0<t<T$; peak overpressure $P_0$ at $t=0$; positive phase duration $T$; $b$ waveform-shape parameter (~1–2 for condensed phase) **[empirical — Friedlander fit to measured blast waveforms; parameters depend on charge, distance, and burst type]**
- **Symbols/units:** $P(t)$ overpressure (kPa); $P_0$ peak side-on overpressure (kPa); $t$ time after detonation (s); $T$ positive-phase duration (s); $\alpha$ exponential decay constant (s⁻¹); $b$ dimensionless shape parameter.
- **Assumptions:** idealized blast wave with exponential decay and linear-to-zero tail at $T$; negative phase follows but is neglected for most structural/dose calculations.
- **Derivation sketch:** empirical fit combining exponential decay $e^{-\alpha t}$ with polynomial factor $(1-t/T)e^{-bt/T}$ ensuring $P(T)=0$; parameters fit to experiment or blast-code output.
- **Domain of validity:** structural response (ductility demand, glazing), blast dose metrics, numerical simulation boundary conditions; Kingery–Bulmash provides $P_0$ and $T$ vs scaled distance.
- **Limiting cases:** $b=0$ → pure exponential times linear cutoff; large $b$ → sharper peak; far field → $P_0$ and $T$ both decay $\propto W^{1/3}/R$.
- **Common errors:** using peak overpressure alone for damage (impulse matters: $i_+ = \int_0^T P(t)dt$); forgetting negative phase in glazing response; applying to deflagration VCEs where waveform is slower-rise (different model needed).
- **Worked example:** $P_0=100$ kPa, $T=0.05$ s, $\alpha=20$ s⁻¹, $b=1.5$ → positive impulse $i_+\approx\int_0^{0.05}P(t)dt\approx1.6$ kPa·s (numerical integration — approximate).
- **Related:** FORM-000198, FORM-000196; blast loading in structural codes.
- **References:** Kingery & Bulmash (1984); TM5-1300 blast design criteria; Biggs, *Introduction to Structural Dynamics*.

## FORM-000200 — Gaussian plume dispersion with Pasquill–Gifford sigmas
- **Expression:** $C(x,y,z)=\dfrac{Q}{2\pi\sigma_y\sigma_z\,u}\exp\!\left(-\dfrac{y^2}{2\sigma_y^2}\right)\left[\exp\!\left(-\dfrac{(z-H)^2}{2\sigma_z^2}\right)+\exp\!\left(-\dfrac{(z+H)^2}{2\sigma_z^2}\right)\right]$ **[approximate — Briggs plume solution for continuous point source; valid for steady, homogeneous turbulence; sigmas from PG/Briggs empirical curves]**
- **Symbols/units:** $C$ ground-level or elevated concentration (kg m⁻³ or mg m⁻³); $Q$ emission rate (kg s⁻¹); $u$ mean wind speed (m s⁻¹); $H$ effective stack height (m); $\sigma_y,\sigma_z$ horizontal/vertical dispersion coefficients (m); $x,y,z$ downwind/crosswind/vertical coordinates (m).
- **Assumptions:** steady continuous release, flat terrain, uniform wind, Gaussian crosswind distribution, total reflection at ground (image source term); release elevated or ground-level ($H$→0 limits).
- **Derivation sketch:** solution of steady advection–diffusion equation $u\,\partial C/\partial x = \sigma_y^2\partial^2C/\partial y^2 + \sigma_z^2\partial^2C/\partial z^2$ with Gaussian kernel; ground reflection via method of images.
- **Domain of validity:** toxic/flammable vapor dispersion consequence modeling, regulatory screening (EPA AERMOD SCREEN, RMP offsite consequence); neutral or slightly buoyant plumes in stability classes A–F.
- **Limiting cases:** $H=0$, receptor at ground ($z=0$) → factor 2 from image; $\sigma_z$ small (stable class F) → high ground concentrations; large $x$ → Gaussian spread $\propto\sqrt{x}$.
- **Common errors:** using rural vs urban sigma curves inconsistently; omitting the image-source term for elevated releases; applying to instantaneous puffs (need Gaussian puff model) or heavy gases (Richardson-number regime breaks down).
- **Worked example:** $Q=1$ kg s⁻¹, $u=2$ m s⁻¹, class D at $x=500$ m: $\sigma_y\approx80$ m, $\sigma_z\approx50$ m (Briggs curves, approx.), $H=10$ m → $C_{max}\approx\frac{1}{2\pi\cdot80\cdot50\cdot2}\times2\times e^{-0.02}\approx4\times10^{-5}$ kg m⁻³ = 40 mg m⁻³.
- **Related:** FORM-000201 (solid-flame radiation), FORM-000204 (thermal dose), EPA RMP consequence methodology.
- **References:** Pasquill (1961); Gifford, NOAA Tech. Memo. ERL ARL-111 (1976); Briggs, *GAUSSIAN PLUME RISE* formulations; EPA SCREEN3.

## FORM-000201 — Pool/jet fire solid-flame radiation and Heskestad flame height
- **Expression:** $\dot Q = \dot m''\,A_p\,\Delta H_c$; $L = 0.235\,\dot Q^{2/5} - 1.02\,D$ (Heskestad, m with $\dot Q$ in kW); point-source radiant flux at distance $r$: $q(r)=\dfrac{\chi_r\,\dot Q}{4\pi r^2}$; surface emissive power $E = \chi_r\,\Delta H_c/(4\pi r_{flame}^2... )$ → view-factor form $q(r)=E\cdot F_{view}$ **[approximate — Heskestad correlation for pool fires; point-source assumes flame radiates isotropically with fraction $\chi_r$]**
- **Symbols/units:** $\dot Q$ heat release rate (kW); $\dot m''$ mass burning flux (kg m⁻² s⁻¹); $A_p$ pool area (m²); $D$ pool diameter (m); $L$ flame height (m); $\chi_r$ radiant fraction (~0.2–0.4 hydrocarbon pool/jet fires, empirical); $q$ incident radiant flux (kW m⁻²); $E$ flame emissive power (kW m⁻²); $F_{view}$ view factor (dimensionless).
- **Assumptions:** turbulent diffusion flame, optically thick flame zone; $\chi_r$ depends on fuel type, soot loading, and wind; point-source valid when $r\gg L$.
- **Derivation sketch:** convective heat feedback sustains burning; flame height scales with $(\dot Q/D)$ via Froude-number similarity giving $L\propto\dot Q^{2/5}$; radiation via solid-flame model treating flame as radiating cylinder/point.
- **Domain of validity:** pool fire and jet fire thermal radiation consequence modeling, separation-distance design (API 521/520, NFPA 30), thermal dose to personnel/property.
- **Limiting cases:** $\dot Q\to$ small → $L$ may go negative → use minimum flame height $L_{min}\approx0.2$–$0.5$ m or burner correlation; wind tilts flame → use effective flame length/tilt models.
- **Common errors:** using HHV vs LHV inconsistently in $\dot Q$; ignoring wind tilt (underpredicts downwind flux); using point-source at distances comparable to flame length.
- **Worked example:** gasoline pool $D=20$ m, $\dot m''\approx0.055$ kg m⁻² s⁻¹, $\Delta H_c=44$ MJ kg⁻¹ → $\dot Q\approx0.055\cdot\pi\cdot100\cdot44000\approx760$ MW → $L=0.235\cdot760000^{0.4}-1.02\cdot20\approx0.235\cdot144-20\approx14$ m; at $r=100$ m with $\chi_r=0.3$: $q=0.3\cdot760000/(4\pi\cdot10^4)\approx1.8$ kW m⁻².
- **Related:** FORM-000202 (pool fire burn rate/duration), FORM-000200 (plume for vapor leg), FORM-000204 (thermal dose).
- **References:** Heskestad, SFPE Handbook ch. on fire plumes; Kent, *Practical Risk Assessment for Physical Security*; API RP 521.

## FORM-000202 — Pool fire burning rate and duration
- **Expression:** $\dot m = \dot m''(t_{pool},D)\,A_p$; burn duration $t_b = \dfrac{m_{pool}}{\dot m''\,A_p}$; convective/regressive burning rate depends on pool diameter via $\dot m''\propto D^{-n}$ empirical scaling (n≈0.1–0.3 for large pools) **[empirical — $\dot m''$ tabulated per fuel (e.g., gasoline ≈0.055, crude ≈0.02–0.04 kg m⁻² s⁻¹) at reference diameter; diameter correction approximate]**
- **Symbols/units:** $\dot m$ total burning rate (kg s⁻¹); $\dot m''$ mass flux burning rate (kg m⁻² s⁻¹); $A_p$ pool area (m²); $m_{pool}$ inventory (kg); $t_b$ burn duration (s); $D$ pool diameter (m).
- **Assumptions:** pool remains circular with depth >~0.01 m; no rain/wind suppression; burning rate limited by heat feedback, not vapor generation for large pools.
- **Derivation sketch:** steady burning: heat released $\dot Q=\dot m''A_p\Delta H_c$; fraction returned to pool drives vaporization → $\dot m''$ set by heat-transfer correlation; inventory depletion gives linear-to-shrinking pool lifetime.
- **Domain of validity:** pool fire consequence duration, emergency response planning, total heat-release-time calculations; bund/dike capacity sizing.
- **Limiting cases:** small pools ($D<1$ m) → $\dot m''$ higher (conductive losses less); very large pools → burning-rate plateau at convective limit; $t_b$ upper bound for radiation hazard duration.
- **Common errors:** assuming constant pool area while inventory depletes; ignoring boiloff/evaporation losses for cryogens or wide-boiling mixtures; using gasoline $\dot m''$ for heavy fuels.
- **Worked example:** 500 m³ gasoline spill, $\rho=740$ kg m⁻³, $A_p=1000$ m² → depth ~0.68 m; $\dot m''=0.055$ → $\dot m=55$ kg s⁻¹, $t_b=370000/(0.055\cdot1000)\approx6700$ s ≈ 1.9 hr.
- **Related:** FORM-000201 (radiation), FORM-000204 (thermal dose), FORM-000197 (energy).
- **References:** SFPE Handbook; TNO Yellow Book; CCPS *Guidelines for Vapor Cloud Explosion*.

## FORM-000203 — Thermal radiation dose probit (burn injury)
- **Expression:** $D_{th} = \int_0^{t_{exp}} q(t)^{4/3}\,dt$ (thermal dose, kW m⁻²·s units convention $(kW/m^2)^{4/3}\cdot s$); probit $Pr = a + b\ln D_{th}$ with $a\approx-14.6$, $b\approx2.56$ (TNO/Purple Book thermal dose model — verify fitted constants per edition) **[empirical — thermal dose model for 2nd/3rd degree burns and lethality; constants from experimental burn data]**
- **Symbols/units:** $D_{th}$ thermal dose; $q(t)$ incident radiant heat flux (kW m⁻²); $t_{exp}$ exposure duration (s); $a,b$ probit coefficients (dimensionless); $Pr$ probit value.
- **Assumptions:** radiation-dominated exposure; clothing attenuation ignored or applied as transmissivity factor; steady or slowly varying flux.
- **Derivation sketch:** burn severity correlates with $\int q^{4/3}dt$ rather than $q\cdot t$ alone (Stefan–Boltzmann skin-heating basis); probit regression on animal/human data gives log-linear relation.
- **Domain of validity:** personnel escape-time analysis, thermal radiation thresholds (e.g., 1.6 kW m⁻² pain threshold approx.; 6.3 kW m⁻² for ~30 s to 2nd degree — typical screening values), pool/jet fire consequence mapping.
- **Limiting cases:** constant $q$ → $D_{th}=q^{4/3}t_{exp}$; $q\to0$ → no injury; high flux short duration can equal low flux long duration at same dose.
- **Common errors:** using $q\cdot t$ (simple dose) instead of $q^{4/3}t$; ignoring attenuation through clothing/water spray; not checking both flux threshold and dose criterion.
- **Worked example:** $q=5$ kW m⁻² for 60 s → $D_{th}=5^{4/3}\times60\approx15.9\times60\approx954$; $Pr=-14.6+2.56\ln(954)=-14.6+2.56\times6.86\approx3.0$ → $P_{fatal}\approx\Phi(-2)\approx0.023$ (approx.).
- **Related:** FORM-000196 (probit), FORM-000201/FORM-000202 (flux sources), FORM-000204.
- **References:** TNO Yellow Book (methods for determining and processing probabilities); SCCM/CCPS thermal dose literature; Eisenberg et al. (1988) probit constants.

## FORM-000204 — EPA human-health risk equations (HQ, CR, ED, MOE)
- **Expression:** $ED = \dfrac{C\cdot IR\cdot EF\cdot ED_{yrs}\cdot 365\ \text{d yr}^{-1}}{BW\cdot AT}$; noncancer $HQ = ED/RfD$ (or $ED/MRL$); cancer $CR = 1-\exp(-IUR\cdot ED)$ ≈ $IUR\cdot ED$ (low-dose linear); $HI = \sum_j HQ_j$; $MOE = RfD/ED$ **[exact as defined by EPA/ATSDR exposure equations; risk characterization linearity for carcinogens is EPA default policy]**
- **Symbols/units:** $ED$ exposure dose (mg kg⁻¹ day⁻¹); $C$ contaminant concentration (mg L⁻¹ or mg m⁻³ with matching $IR$); $IR$ intake rate (L day⁻¹ water, m³ day⁻¹ air, kg day⁻¹ soil/dust); $EF$ exposure frequency (day yr⁻¹); $ED_{yrs}$ exposure duration (yr); $BW$ body weight (kg); $AT$ averaging time (day; =ED·365 for noncancer, =25,550 d (70 yr) for cancer); $RfD$ reference dose (mg kg⁻¹ day⁻¹); $IUR$ inhalation unit risk (per µg m⁻³ per lifetime, or per mg m⁻³ day — state units); $CR$ lifetime cancer risk (dimensionless).
- **Assumptions:** steady exposure; linear low-dose extrapolation for carcinogens; RfD includes uncertainty factors; route-to-route extrapolation flagged when used.
- **Derivation sketch:** lifetime average daily dose via standard exposure factors (EFH/SHEDS/EPA Exposure Factors Handbook); dose-response: noncancer threshold → hazard quotient; cancer → unit-risk linear/exponential (EPA BMD/IRIS practice).
- **Domain of validity:** Superfund/RCRA/EPA IRIS risk assessments, ATSDR public-health assessments, state regulatory screening levels, indoor-air/Soil Vapor Intrusion analyses.
- **Limiting cases:** $ED\ll RfD$ → $HQ\ll1$; $ED\gg RfD$ → unacceptable noncancer risk; $IUR\cdot ED<0.01$ → exponential ≈ linear.
- **Common errors:** using wrong $AT$ (lifetime vs exposure duration); mixing mg/L water concentration with m³ air intake; summing HQs across routes without route-specific RfDs; reporting CR as percent vs fraction.
- **Worked example:** tap water benzene $C=5$ µg L⁻¹, $IR=2$ L d⁻¹, $EF=350$, $ED=26$ yr, $BW=80$ kg, $AT=25{,}550$ d → $ED=\frac{0.005\cdot2\cdot350\cdot26\cdot365}{80\cdot25550}\approx2.0\times10^{-5}$ mg kg⁻¹ d⁻¹; $IUR$-based $CR\approx$ order $10^{-6}$ (use IRIS unit risk for the route — verify current value).
- **Related:** FORM-000190–FORM-000203 (hazard side), FORM-000205 (LCIA shares "characterization factor" concept), 14_ENVIRONMENTAL_CHEMISTRY, 15_SAFETY_AND_TOXICOLOGY.
- **References:** EPA Risk Assessment Guidance for Superfund (RAGS); ATSDR Toxicological Profiles; EPA Exposure Factors Handbook (2011); IRIS database.

## FORM-000205 — Life-cycle functional unit and reference flow
- **Expression:** $FU = \{\dot m_{ref},\ \text{unit},\ \text{system boundary},\ \text{geography},\ \text{reference period}\}$; inventory scaling: $m_{input,j} = \dfrac{m_{j,unit\ process}}{FU_{unit\ process}}\times FU_{ref}$ **[exact as a definition — no physics; all LCA results are relative to the declared functional unit]**
- **Symbols/units:** $FU$ functional unit statement; $\dot m_{ref}$ reference flow (e.g., kg active ingredient, kWh delivered, person-km, m³ treated water); $m_{j}$ mass/energy of input $j$ attributable per FU (kg or MJ per FU unit); $m_{j,unit process}$ inventory per unit of background process.
- **Assumptions:** functional unit represents the service delivered, not the product mass; co-product systems handled by allocation or system expansion before scaling.
- **Derivation sketch:** divide-and-conquer: every unit process inventory is expressed per its own reference flow; multiply by the amount needed to deliver 1 FU; sum contributions along the product system.
- **Domain of validity:** all comparative LCA (ISO 14040/14044); mandatory for fair comparisons (e.g., per kWh electricity, per kg cement, per vehicle-km).
- **Limiting cases:** FU choice changes absolute numbers but relative rankings usually robust; wrong FU (e.g., per kg battery vs per kWh storage service) reverses conclusions.
- **Common errors:** comparing "per kg product" when services differ in lifetime/efficiency; omitting use-phase service quantity from FU; mixing cradle-to-gate and cradle-to-grave boundaries.
- **Worked example:** compare Li-ion vs LFP batteries for 1 MWh delivered over 15 yr, 80 % DoD: FU = "1 MWh discharged over lifetime"; scale inventories by lifetime throughput, not cell mass.
- **Related:** FORM-000206–FORM-000215 (LCIA/TEA metrics); ISO 14040/44; ecoinvent cut-off vs consequential.
- **References:** ISO 14040/14044; Guinée et al., *Life Cycle Assessment* (2001); ILCD Handbook.

## FORM-000206 — LCI mass balance and characterization-factor aggregation
- **Expression:** inventory vector $\mathbf{m} = \sum_p \mathbf{m}^{(p)}$ over unit processes $p$; impact category result $C_c = \sum_j m_j\,CF_{j,c}$ (midpoint); endpoint damage $D_d = \sum_c C_c\,DF_{c,d}$ where $DF_{c,d}$ = characterization-to-damage factor **[exact within the LCIA method's linear characterization model — nonlinearities (e.g., ozone depletion thresholds) approximated]**
- **Symbols/units:** $m_j$ inventory flow of substance/flow $j$ (kg, MJ, m²·yr …); $CF_{j,c}$ characterization factor for impact category $c$ (e.g., kg CO₂-eq per kg for GWP); $C_c$ category indicator (kg CO₂-eq, kg SO₂-eq, PDF·yr …); $D_d$ endpoint damage (e.g., DALY, species·yr, USD) for damage category $d$.
- **Assumptions:** linear dose–response for midpoint categories; linear chain midpoint→endpoint; spatial/temporal averaging embedded in CFs.
- **Derivation sketch:** inventory analysis sums inputs/outputs per FU; LCIA multiplies each flow by its CF and sums per category; endpoint methods (ReCiPe, IMPACT) add damage factors.
- **Domain of validity:** GWP, AP, EP, POCP, ADP, water-use, land-use categories; endpoint methods ReCiPe 2016, IMPACT World+, EF 3.x.
- **Limiting cases:** single-substance inventory → $C_c = m_j CF_{j,c}$; pure biogenic carbon → depends on LCIA carbon-accounting convention (fossil vs biogenic split).
- **Common errors:** double counting upstream+downstream of same process; using CFs from different LCIA methods in one study; ignoring biogenic carbon uptake/emission symmetry.
- **Worked example:** 1 kg PP production emits 2.0 kg CO₂ + 0.01 kg CH₄ (GWP100 CH₄=28–30) → GWP = 2.0 + 0.01×29 ≈ 2.29 kg CO₂-eq (CH₄ GWP100 ≈ 27–30 depending on method — verify current AR6/EF value).
- **Related:** FORM-000207 (GWP detail), FORM-000215 (LCIA boundary methods).
- **References:** ISO 14044; Hauschild & Huijbregts, *Life Cycle Impact Assessment*; ecoinvent 3.x; EF 3.1.

## FORM-000207 — Global warming potential GWP100 vs GWP20
- **Expression:** $GWP_i(H) = \dfrac{AGWP_i(H)}{AGWP_{CO_2}(H)}$, $AGWP_i(H)=\displaystyle\int_0^H RF_i\,\Delta C_i(t)\,dt$; for pulse emission decaying as $C_i(t)=a_i e^{-t/\tau_i}$: $AGWP_i(H)\propto \dfrac{RF_i\,a_i\tau_i(1-e^{-H/\tau_i})}{AGWP_{CO_2}(H)}$; $GWP_i(H)\approx RF_i\cdot\tau_i(1-e^{-H/\tau_i})/(\tau_{CO_2}\text{-equivalent})$ **[approximate — standard IPCC definition; exact form depends on climate–carbon response model; IPCC AR6 values tabulated]**
- **Symbols/units:** $GWP_i(H)$ dimensionless for horizon $H$ (yr); $AGWP$ absolute global warming potential (W m⁻² yr per kg); $RF_i$ radiative efficiency (W m⁻² per kg m⁻³); $a_i$ initial concentration pulse; $\tau_i$ perturbation lifetime (yr); $H$=20 or 100 yr.
- **Assumptions:** pulse emission; linear radiative forcing vs concentration; decay approximated exponential; AGWP_CO2 includes carbon-cycle response (~multi-timescale, effective τ ≈ 300–1000 yr for the tail).
- **Derivation sketch:** integrate forcing over horizon; divide by same integral for CO₂ pulse; short-lived climate forcers (CH₄ τ≈12 yr) get much larger GWP20 than GWP100, while long-lived gases (N₂O τ≈109 yr, HFCs) get similar values.
- **Domain of validity:** GHG Protocol scope reporting (GWP100 default), national inventories (UNFCCC), SBTi/CBAM carbon accounting; GWP20 used for near-term climate metrics.
- **Limiting cases:** $H\ll\tau$ → GWP ∝ RF·H·(pulse fraction); $H\to\infty$ → GWP → RF_i·τ_i-normalized (finite only for decaying species); CO₂ AGWP grows ~linearly at long H (slow decay).
- **Common errors:** mixing AR4/AR5/AR6 GWP values; using GWP100 for SLCP policy claims; forgetting unit conversion (per kg vs per tonne — ratio is dimensionless, same).
- **Worked example:** CH₄ AR6 GWP100 ≈ 27–30 (fossil ≈30 with climate-carbon feedbacks), GWP20 ≈ 80–82; N₂O GWP100 ≈ 273; SF₆ GWP100 ≈ 23,500–25,200 (verify current IPCC values).
- **Related:** FORM-000206, FORM-000214 (carbon metrics); IPCC AR6 WGI Chapter 7.
- **References:** IPCC AR6 WG1 (2021) Tables 7.SM; Myhre et al.; UNFCCC reporting guidelines.

## FORM-000208 — Conditional probability of fatality (CPf) and vapor-cloud fire modeling
- **Expression:** $\phi_{i,j} = \Phi\!\left(\dfrac{\ln x_{i,j}-\ln x_{50}}{\sigma_{ln}}\right)$ — log-normal approximation of lethal zone fraction; for thermal dose use FORM-000203 probit; for blast use FORM-000196 with $x=\Delta P$ **[empirical — CPf models (e.g., TNO/Hasemi methods) combine probit lethality with ignition probability for flash/VCE scenarios]**
- **Symbols/units:** $\phi_{i,j}$ conditional probability of fatality for scenario $j$ at receptor $i$ (dimensionless); $x$ dose metric; $x_{50}$ median lethal dose; $\sigma_{ln}$ log-dose spread.
- **Assumptions:** lethality zone well-characterized by consequence model; ignition probability $p_{ign}$ separate factor for delayed ignition VCEs; person present in footprint for duration.
- **Derivation sketch:** dose–response probit/logit converts physical dose field (overpressure, flux×time, toxic concentration) into probability; convolve with population occupancy and ignition probability.
- **Domain of validity:** QRA consequence input for individual/societal risk (FORM-000190/191); emergency planning zones; EF exclusion distances.
- **Limiting cases:** dose ≫ lethal → $\phi\to1$; dose ≪ → $\phi\to0$; $p_{ign}=0$ → flash-fire only (no VCE overpressure).
- **Common errors:** using peak concentration instead of time-integrated dose for toxics; ignoring ignition delay effects on cloud size at ignition; double counting PFD of safeguards already in frequency.
- **Worked example:** flash fire footprint 50 m radius, ignition prob 0.3, probit lethality ~1 inside flame zone → $\phi_{avg}$ at fence line ≈ 0.3 × (fraction of receptor population inside zone) × lethality.
- **Related:** FORM-000190, FORM-000196, FORM-000203; TNO Purple/Yellow Book methods.
- **References:** TNO Yellow Book; CCPS QRA Guidelines; Hasemi et al. consequence modeling.

## FORM-000209 — BLEVE fireball energy and thermal dose
- **Expression:** $E_{BLEVE} = \eta_{BLEVE}\,m_{contents}\,\Delta H_c$ (or vessel stored energy for non-flammable); fireball diameter $D_{fb}\approx5.8\,W_{TNT}^{1/3}$ (m, $W_{TNT}$ in kg — Baker rule-of-thumb); fireball duration $t_{fb}\approx0.45\,W_{TNT}^{1/3}$ (s); $\eta_{BLEVE}\approx0.25$–$0.4$ of combustion energy radiated/participating (empirical range) **[empirical — fireball correlations from BLEVE test data; coefficients vary by source — verify]**
- **Symbols/units:** $E_{BLEVE}$ energy in fireball (J); $m_{contents}$ mass of flammable liquid (kg); $\Delta H_c$ heat of combustion (J kg⁻¹); $W_{TNT}$ TNT-equivalent mass (kg); $D_{fb}$, $t_{fb}$ fireball diameter (m) and duration (s); $\eta_{BLEVE}$ participating fraction (dimensionless).
- **Assumptions:** instantaneous release of superheated liquid; fireball radiates as near-blackbody for duration $t_{fb}$; thermal dose at distance via FORM-000203.
- **Derivation sketch:** TNT-equivalence of BLEVE energy (FORM-000197) sizes the fireball; geometric similarity gives $D\propto W^{1/3}$ and $t\propto W^{1/3}$; surface emissive power $E=\sigma T_{fb}^4$ with $T_{fb}\approx$ 1500–2000 K typical (empirical).
- **Domain of validity:** BLEVE consequence modeling for pressurized flammable liquids (LPG, chlorine? — flammables only; toxics need toxic-dose model), separation distances, domino-effect analysis.
- **Limiting cases:** non-flammable contents → BLEVE is mechanical burst only (blast overpressure from stored energy $E=PV/(\gamma-1)$, not combustion); small vessels → fireball correlation breaks down.
- **Common errors:** applying combustion energy to non-flammable BLEVEs; ignoring that only a fraction of contents participates (typically ~10–30 % entrained); using fireball diameter as damage radius without dose integration.
- **Worked example:** 10 t LPG BLEVE, TNT-eq $W_{TNT}\approx3$ t → $D_{fb}\approx5.8\times14.4\approx84$ m, $t_{fb}\approx6.5$ s; dose at 200 m ≈ low but nonzero — verify with probit integration.
- **Related:** FORM-000197, FORM-000199, FORM-000203, FORM-000208; API 520/521 BLEVE guidance.
- **References:** Baker et al., *Explosion Hazards and Evaluation* (1983); TNO Yellow Book BLEVE section; CCPS *Guidelines for Vapor Cloud Explosion, Pressure Vessel Burst, BLEVE and Flash Fire Hazards* (2010).

## FORM-000210 — Dense-gas/vapor-cloud dispersion: Richardson number regime check
- **Expression:** $Ri = \dfrac{g\,(\rho_a-\rho_g)\,H}{\rho_a\,u^2}$ (bulk Richardson number; $g'=g(\rho_a-\rho_g)/\rho_a$ → $Ri = g'H/u^2$); heavy-gas regime when $Ri\gg1$ → box-model/slumping applies instead of Gaussian plume **[approximate — regime classifier; exact heavy-gas dispersion needs box or shallow-layer models]**
- **Symbols/units:** $Ri$ dimensionless Richardson number; $g'=g(\rho_a-\rho_g)/\rho_a$ reduced gravity (m s⁻²); $H$ cloud height (m); $u$ wind speed (m s⁻¹); $\rho_g,\rho_a$ gas and air densities (kg m⁻³).
- **Assumptions:** release initially denser than air (cold/heavy vapor); validity check before choosing dispersion model.
- **Derivation sketch:** ratio of buoyancy-driven spreading to wind advection; high Ri → gravity current/slumping dominates (Gaussian plume invalid); low Ri → passive Gaussian plume adequate.
- **Domain of validity:** model selection for chlorine/ammonia/LNG vapor clouds; safety-case dispersion model justification.
- **Limiting cases:** $Ri\ll1$ → Gaussian plume (FORM-000200); $Ri\gg1$ → box model $dV/dt$ mass balance with entrainment; neutral gas → Ri→0.
- **Common errors:** running Gaussian plume on chlorine clouds without checking Ri; ignoring that cloud warms and becomes buoyant over time.
- **Worked example:** chlorine vapor at 0 °C, $\rho_g/\rho_a\approx1.6$, $H=2$ m, $u=2$ m s⁻¹ → $g'\approx0.6\times9.81\approx5.9$ m s⁻², $Ri=5.9\times2/4\approx2.9$ → heavy-gas regime flagged.
- **Related:** FORM-000200 (plume), FORM-000204; dense-gas models in CCPS *Guidelines for Vapor Cloud Explosion…* / TNO.
- **References:** Britter & Simpson, *Guidelines for the Use of the SLAB Heavy Gas Dispersion Model* (1981); CCPS dense-gas modeling.

## FORM-000211 — ALARP cost-effectiveness criterion
- **Expression:** risk reduction worth implementing if $\dfrac{C}{\Delta R} < VSL$ (gross disproportion) or, per HSE ALARP guidance, $\dfrac{C}{\Delta R} \le k\cdot VSL$ with $k\approx0.66$–$1$ judgment factor; $C$ = cost of risk-reduction measure (currency); $\Delta R$ = risk reduction (fatalities yr⁻¹ or potential-loss equivalents); $VSL$ = value of a statistical life (e.g., ~$10$–$13$ M USD EPA/US guidance — jurisdiction-specific) **[approximate — policy criterion, not physics; VSL varies by jurisdiction and updates annually]**
- **Symbols/units:** $C$ measure cost (USD or local currency); $\Delta R$ risk reduction (yr⁻¹); $VSL$ value of statistical life (USD per fatality avoided); ratio $C/\Delta R$ = cost per life saved.
- **Assumptions:** risk reduction quantified via QRA (FORM-000190/191); costs include CAPEX+OPEX over measure life discounted; ALARP region between "broadly acceptable" and "intolerable".
- **Derivation sketch:** welfare economics: implement measure while marginal cost of safety < marginal benefit (VSL × risk reduced); HSE uses disproportion factor to avoid endless expenditure.
- **Domain of validity:** ALARP demonstrations in safety cases (offshore, COMAH/Seveso, pipeline), cost–benefit screening before detailed design.
- **Limiting cases:** $C/\Delta R\gg VSL$ → disproportionate, not required; $\Delta R\to0$ → infinite cost-effectiveness ratio.
- **Common errors:** comparing undiscounted costs to annual risk reductions; double counting benefits already achieved by other measures; using VSL for involuntary vs voluntary risk without adjustment.
- **Worked example:** gas detection + isolation costs $5\times10^5$ USD, reduces individual risk by $5\times10^{-6}$ yr⁻¹ over exposed population of 200 → $\Delta R_{pop}=10^{-3}$ fatalities yr⁻¹ → $C/\Delta R = 5\times10^8$ USD/life — order-of-magnitude check vs VSL (illustrative; real ALARP needs population-weighted risk).
- **Related:** FORM-000190/191 (risk quantification); HSE ALARP guidance; UK PES guidelines.
- **References:** HSE, *Reducing Risks, Protecting People*; UK HSE ALARP cost-benefit guidance; EPA VSL guidance.

## FORM-000212 — Life-cycle assessment inventory: input–output mass balance
- **Expression:** $\sum_{in} m_i = \sum_{out} m_j + m_{accum}$ per unit process (steady state: $\sum m_{in}=\sum m_{out}$); energy balance $\sum \dot Q_{in} = \sum \dot Q_{out} + \dot W$ (first law closure check) **[exact — conservation laws used as LCA quality-control checks]**
- **Symbols/units:** $m_i$ input/output mass flows (kg per FU or per batch); $m_{accum}$ accumulation (kg); $\dot Q$ heat flows (MJ); $\dot W$ work (MJ).
- **Assumptions:** steady-state operation; all relevant flows inventoried including energy carriers, water, and emissions.
- **Derivation sketch:** LCA inventory must satisfy conservation; imbalance flags missing flows, wrong allocation, or inconsistent units — used as data-quality screening.
- **Domain of validity:** LCI compilation QC, hot-spot analysis, elementary-flow completeness checks.
- **Limiting cases:** batch process → use per-batch basis; open systems → boundary flows must be declared.
- **Common errors:** reporting only "important" flows and ignoring mass imbalance; mixing mass and volume units without density; forgetting co-product outputs.
- **Worked example:** electrolysis cell: inputs 1 mol H₂O (18 g) + electricity; outputs 2 g H₂ + 16 g O₂ + heat → mass closes at 18 g; energy balance gives electrolyzer efficiency cross-check.
- **Related:** FORM-000205 (FU), FORM-000206 (aggregation); ISO 14044 data-quality requirements.
- **References:** ISO 14044; ecointech quality guidance; Milà i Canals et al. on inventory completeness.

## FORM-000213 — Net present value and discounted payback (TEA)
- **Expression:** $NPV = -I_0 + \sum_{t=1}^{N}\dfrac{CF_t}{(1+r)^t}$; $CF_t = R_t - C_t$ (revenue − operating cost, incl. feedstock, energy, labor, maintenance); discounted payback: smallest $n$ with $\sum_{t=1}^{n}CF_t/(1+r)^t \ge I_0$ **[exact financial definition; assumes constant discount rate and known cash flows]**
- **Symbols/units:** $NPV$ net present value (currency); $I_0$ initial capital (currency); $CF_t$ net cash flow in year $t$ (currency yr⁻¹); $r$ discount rate (yr⁻¹, e.g., WACC); $N$ project lifetime (yr).
- **Assumptions:** cash flows at year-end; constant $r$; no terminal/salvage value unless added; working-capital changes included in $CF_t$.
- **Derivation sketch:** time value of money: future cash flows discounted to present; NPV>0 → value-creating project; payback ignores time value unless discounted variant used.
- **Domain of validity:** process TEA, chemical plant investment appraisal, DOE/NREL cost analyses, MSP calculations (FORM-000214).
- **Limiting cases:** $CF_t$ constant → annuity formula $NPV=-I_0+CF\cdot a(N,r)$, $a(N,r)=\frac{1-(1+r)^{-N}}{r}$; $r\to0$ → simple payback $I_0/CF$.
- **Common errors:** omitting working capital and tax depreciation; mixing nominal vs real (inflation-adjusted) cash flows; ignoring plant life vs equipment life mismatch.
- **Worked example:** $I_0=100$ M USD, $CF=15$ M USD yr⁻¹, $r=10$ %, $N=15$ → $NPV=-100+15\times7.6069\approx14.1$ M USD; simple payback ≈6.7 yr, discounted ≈9.3 yr (approx.).
- **Related:** FORM-000214 (IRR), FORM-000215 (levelized cost), FORM-000216 (MSP).
- **References:** Peters, Timmerhaus & West, *Plant Design and Economics*; NREL financial analysis standards.

## FORM-000214 — Internal rate of return (IRR)
- **Expression:** $IRR$ solves $\displaystyle\sum_{t=0}^{N}\dfrac{CF_t}{(1+IRR)^t}=0$ (with $CF_0=-I_0$); accept if $IRR > WACC$ (hurdle rate) **[exact definition; numerical root-finding required for non-conventional cash flows]**
- **Symbols/units:** $IRR$ internal rate of return (yr⁻¹ or %); $CF_t$ cash flows (currency); $WACC$ weighted average cost of capital (yr⁻¹).
- **Assumptions:** cash-flow stream has one sign change (conventional investment); reinvestment at IRR implicit (vs MIRR which uses finance rate).
- **Derivation sketch:** NPV as function of discount rate is monotonic for conventional cash flows → unique IRR; compare with WACC for accept/reject.
- **Domain of validity:** project screening, comparing mutually exclusive projects with similar scale/life (NPV preferred when they differ).
- **Limiting cases:** $CF_t$ constant perpetuity → $IRR=CF/I_0$; IRR undefined or multiple roots for non-conventional flows (e.g., pilot→scale sequences) → use NPV profile instead.
- **Common errors:** comparing IRR across different project sizes (IRR% can favor small projects); ignoring reinvestment-rate assumption; using IRR for mutually exclusive projects of different lifetimes.
- **Worked example:** $I_0=50$ M USD, $CF=9$ M USD yr⁻¹ for 10 yr → IRR ≈ 11.8 % (numerical; approx.) — acceptable at WACC 8 %.
- **Related:** FORM-000213 (NPV), FORM-000215; MIRR = $(FV_{positive}/PV_{negative})^{1/N}-1$.
- **References:** Brealey, Myers & Allen, *Principles of Corporate Finance*; Peters et al.

## FORM-000215 — Levelized cost of energy/hydrogen/availability (LCOE/LCOH/LCOA)
- **Expression:** $LCOE = \dfrac{CAPEX\cdot CRF(r,n) + \displaystyle\sum_t \dfrac{OPEX_t}{(1+r)^t}}{\displaystyle\sum_t \dfrac{E_t}{(1+r)^t}}$; $CRF = \dfrac{r(1+r)^n}{(1+r)^n-1}$; LCOH same with H₂ mass output (USD kg⁻¹); LCOA per MW·yr of firm capacity **[exact within the discounted-cash-flow definition; capacity factor enters via $E_t$]**
- **Symbols/units:** $LCOE$ USD MWh⁻¹ (or $/kWh); $CAPEX$ overnight capital (USD); $OPEX_t$ annual operating cost (USD yr⁻¹); $E_t$ annual energy output (MWh yr⁻¹); $r$ discount rate; $n$ economic life (yr); $CF$ capacity factor (fraction, FORM-000217).
- **Assumptions:** constant real prices; no salvage value or included in CAPEX net; energy output profile known (CF-dependent); taxes/ITC applied to CAPEX or as negative OPEX if modeled.
- **Derivation sketch:** price per unit output making NPV=0: $LCOE\cdot PV(E) = PV(CAPEX+OPEX)$ → solve for unit price; annuity CRF spreads CAPEX over life.
- **Domain of validity:** power generation, H₂ production (LCOH ~$2–7 kg⁻¹ range depending on path — verify current literature), storage (LCOS per MWh discharged), capacity markets (LCOA).
- **Limiting cases:** flat output → $LCOE\approx\frac{CAPEX\cdot CRF+FOM}{CF\cdot8760}$; $CF\to1$ minimizes levelized cost for capital-intensive tech.
- **Common errors:** using nameplate instead of capacity-factor-adjusted output; omitting degradation-driven output decline; comparing LCOE across technologies with different lifetimes without NPV check.
- **Worked example:** solar PV: CAPEX $800/kW, n=25 yr, r=6 %, CF=0.22, FOM=1.5 %/yr → $LCOE\approx\frac{800\times0.0710+12}{0.22\times8760}\approx\$0.046$/kWh ≈ $46/MWh (approx., illustrative).
- **Related:** FORM-000213–FORM-000214 (NPV/IRR), FORM-000216 (MSP), FORM-000217 (capacity factor).
- **References:** NREL ATB financial assumptions; Lazard LCOE/LCOH reports (verify editions); IRENA cost databases.

## FORM-000216 — Minimum selling price (MSP) and break-even price
- **Expression:** $MSP = -\dfrac{NPV\big|_{price=0}}{PV(Q)} = \dfrac{PV(CAPEX+OPEX)-PV(\text{other revenues})}{\displaystyle\sum_t \dfrac{Q_t}{(1+r)^t}}$ where $Q_t$ = salable output (kg H₂, MWh, kg product) **[exact definition — price making discounted NPV zero; "break-even" may mean zero-profit without discounting]**
- **Symbols/units:** $MSP$ minimum price (USD kg⁻¹, $/MWh, $/kg); $Q_t$ annual salable output; $PV$ discounted present value at rate $r$.
- **Assumptions:** single revenue stream from product sales; all costs in NPV; by-product credits subtracted.
- **Derivation sketch:** set $NPV=0$ with revenue = MSP·PV(Q); solve linear equation for MSP — the "breakeven" price covering full lifecycle cost.
- **Domain of validity:** green H₂ cost benchmarks (DOE Hydrogen Shot target $1/kg by 2031 — policy target, verify), commodity chemicals (e.g., green methanol, SAF), bioproduct TEA.
- **Limiting cases:** constant output → $MSP\approx\frac{CAPEX\cdot CRF+FOM}{Q_{ann}}$; $Q\to0$ → MSP→∞.
- **Common errors:** comparing MSP to spot price without capacity factor or tax credit normalization; omitting offtake/hydrogen transportation cost; using LHV vs HHV energy basis inconsistently for H₂ pricing ($/kg is unambiguous; $/MWh needs HHV or LHV declared).
- **Worked example:** electrolysis plant: CAPEX $1400/kW, 100 MW, CF=0.95, r=8 %, n=20 yr, OPEX $25/kW-yr, electricity $30/MWh → rough MSP ≈ $4–5/kg H₂ before credits (order-of-magnitude — requires full model).
- **Related:** FORM-000215 (LCOH special case), FORM-000213; DOE Hydrogen Shot, IRENA green hydrogen cost reports.
- **References:** DOE Hydrogen Program records; IRENA *Green hydrogen cost reduction* (2020, 2024 update); NREL H2A/ATB models.

## FORM-000217 — Capacity factor
- **Expression:** $CF = \dfrac{E_{actual}}{P_{rated}\times 8760\ \text{h}}\times 100\%$ (yr basis); hourly variant $CF = \dfrac{1}{8760}\sum_t P_t/P_{rated}$ **[exact definition; 8760 vs 8784 leap-year hours minor]**
- **Symbols/units:** $CF$ capacity factor (% or fraction); $E_{actual}$ actual energy output (MWh); $P_{rated}$ nameplate capacity (MW); $P_t$ power in interval $t$ (MW).
- **Assumptions:** rated capacity constant; curtailment, outages, and part-load all reduce CF — CF conflates availability and utilization.
- **Derivation sketch:** ratio of actual to maximum possible generation; renewables CF set by resource (solar ~15–30 %, onshore wind ~25–45 %, offshore ~40–60 % — regional/typical ranges, verify project data).
- **Domain of validity:** generation statistics, LCOE denominators (FORM-000215), resource assessments, interconnection queues.
- **Limiting cases:** baseload thermal → CF 85–95 %; solar tracking in high-irradiance → up to ~30 %; battery → depends on dispatch strategy not chemistry.
- **Common errors:** comparing CF across technologies without noting energy vs capacity basis; using annual-average CF for adequacy (need ELCC, FORM-000227); confusing CF with availability.
- **Worked example:** 100 MW wind farm produces 219,000 MWh/yr → $CF = 219000/(100\times8760) = 25\%$.
- **Related:** FORM-000215 (LCOE), FORM-000217b EROEI/EPBT, FORM-000227 (ELCC).
- **References:** IEA/WEO generation statistics; NREL SAM documentation.

## FORM-000218 — EROEI and energy payback time (EPBT)
- **Expression:** $EROEI = \dfrac{E_{useful,\ out}}{E_{input}}$ (dimensionless, lifetime basis or annual); $EPBT = \dfrac{E_{embodied}}{E_{annual,\ out}}$ (yr); equivalently $EPBT = \dfrac{1}{EROEI_{annual}}$ when inputs are one-time embodied energy **[approximate — boundary choices (should energy inputs include feedstock energy? does output count electricity or fuel displaced?) move EROEI by factors of 2–10; always state convention]**
- **Symbols/units:** $EROEI$ energy return on energy invested (dimensionless); $E_{useful,out}$ useful energy delivered over lifetime (MJ); $E_{input}$ all energy inputs incl. embodied (MJ); $E_{embodied}$ upfront energy to manufacture/deploy (MJ); $E_{annual,out}$ annual useful output (MJ yr⁻¹).
- **Assumptions:** thermodynamic consistency — all flows on same energy basis (LHV vs HHV declared); waste heat excluded from "useful"; co-products handled by allocation or energy allocation.
- **Derivation sketch:** net energy analysis: cumulative energy output minus input divided by input; EPBT is time for cumulative output to repay embodied energy.
- **Domain of validity:** biofuels (ethanol/sugarcane/soybean EROEI literature), PV/wind/battery LCAs, "energy cannibalism" of renewables debates.
- **Limiting cases:** $EROEI\le1$ → net energy sink; EPBT > plant life → never repays; fossil fuels typically EROEI 10–80 vs corn ethanol ~1–3 (literature range — verify per study).
- **Common errors:** counting feedstock energy as both input and output (double counting); comparing studies with different system boundaries; ignoring energy quality (exergy vs enthalpy).
- **Worked example:** PV module embodied energy ~2000 MJ/kW, annual output 1600 kWh/kW ≈ 5760 MJ LHV-equivalent? — use electricity MJ: 1600 kWh×3.6 MJ/kWh=5760 MJ → EPBT≈2000/5760≈0.35 yr (approx., module-only; full-system EPBT typically 1–3 yr).
- **Related:** FORM-000206–FORM-000212 (LCA machinery), FORM-000217 (CF feeds $E_{annual,out}$).
- **References:** Hall et al., *Scientific American* EROEI analyses; Prieto & Hall on wind/solar EROEI; ISO 14040 boundary guidance.

## FORM-000219 — Green chemistry metrics: atom economy, E-factor, PMI, RME, carbon efficiency
- **Expression:** $AE = \dfrac{M_{desired}}{\sum_i M_{reactants}}\times100\%$; $E\text{-factor} = \dfrac{\sum m_{in}-m_{product}}{m_{product}}$ (kg waste per kg product); $PMI = \dfrac{\sum m_{in}}{m_{product}}$; $RME = \dfrac{m_{product,theoretical}}{\sum m_{in}}\times100\% = \dfrac{AE\times yield}{100}\times100\%$; $CE = \dfrac{m_{C,product}}{m_{C,feedstock}}\times100\%$ **[exact definitions (Sheldon/Curzons metrics); E-factor=0 ideal, PMI=1 ideal]**
- **Symbols/units:** $M$ molar masses (g mol⁻¹); $m$ masses (kg or g); $AE$ atom economy (%); E-factor (kg kg⁻¹); PMI (kg kg⁻¹); $RME$ reaction mass efficiency (%); $CE$ carbon efficiency (%).
- **Assumptions:** stoichiometric masses from balanced equation; E-factor counts all input masses incl. solvents/water; PMI same boundary as E-factor; RME = AE × isolated yield.
- **Derivation sketch:** mass-based metrics from reaction stoichiometry + actual inputs; AE is theoretical ceiling, RME incorporates real yield, E-factor/PMI penalize auxiliaries.
- **Domain of validity:** pharmaceutical/fine-chemical process comparison (GSK PMI solvent charts), bulk chemical green metrics, ACS GCI Pharmaceutical Roundtable benchmarks.
- **Limiting cases:** $AE=100\%$ only for addition reactions (all atoms in product); E-factor large for dilute processes (solvent dominates); PMI=1 impossible in practice for multi-input processes.
- **Common errors:** reporting PMI per kg product but including only organic inputs (omit water/solvents → falsely low); confusing E-factor with PMI ($E=PMI-1$ only when product mass counted in inputs — check convention); using theoretical vs isolated yield inconsistently in RME.
- **Worked example:** ibuprofen synthesis (Boots process, classic example): AE ≈ 40 % (6-step, byproduct-heavy); modern BHC routes raise AE to ~80 % (literature values — verify); E-factor for pharma typically 25–100 kg/kg vs bulk chemicals <5.
- **Related:** FORM-000205 (FU concept), FORM-000220 (LCIA endpoint), green chemistry principles in D-treatises.
- **References:** Sheldon, *Chem. Soc. Rev.* 36, 1784 (2007); Andraos, *E-factors*; GSK "Solvent Selection Guide"; ACS GCI PR.

## FORM-000220 — LCA allocation methods and system expansion
- **Expression:** allocation by mass: $m_{alloc} = m_{total}\cdot\dfrac{m_{co}}{\sum_k m_k}$; by energy: $\times\dfrac{LHV_{co}}{\sum_k LHV_k}$; by economic value: $\times\dfrac{p_{co}}{\sum_k p_k}$; system expansion: co-product avoided production credited via substitution $I_{net}=I_{product}-I_{avoided}$ **[approximate — allocation rules are conventions, not physics; results vary with method → sensitivity analysis required]**
- **Symbols/units:** $m_{alloc}$ allocated inventory burden (kg CO₂-eq etc.); $m_{total}$ total process burden; $m_{co},m_k$ masses (kg) or $LHV$ lower heating values (MJ kg⁻¹) or $p$ prices (USD kg⁻¹) of co-product vs all outputs.
- **Assumptions:** burdens split proportional to chosen property; system expansion requires modeling the displaced product system.
- **Derivation sketch:** partitioning rule applied at multi-output processes (e.g., steam+power cogeneration, refinery fractions, biofuel co-products like DDGS).
- **Domain of validity:** refinery LCA, cogeneration, biorefineries, waste-to-energy with heat/power co-products, consequential LCA.
- **Limiting cases:** single product → no allocation needed; allocation by mass can under-credit energy-dense co-products vs energy allocation; system expansion can go negative (net credit).
- **Common errors:** mixing allocation methods within one study; ignoring allocation upstream of the split point; comparing attributional (cut-off) and consequential results as if equivalent.
- **Worked example:** biomass gasification → syngas + biochar: allocate burdens by energy content (syngas LHV vs biochar carbon credit) vs by mass gives different GHG footprints — must declare method.
- **Related:** FORM-000205–FORM-000212; ISO 14044 §4.3.4 allocation hierarchy.
- **References:** ISO 14044 allocation guidance; Ecoinvent cut-off vs consequential docs; Suh et al. on hybrid LCA.

## FORM-000221 — Hybrid / EEIO LCA: Leontief inverse
- **Expression:** $\mathbf{e} = (\mathbf{I}-\mathbf{A})^{-1}\mathbf{f}$ — environmentally extended input–output: $\hat{\mathbf{e}}^T\mathbf{x}$ gives total environmental load per final demand $\mathbf{f}$; direct requirements $\mathbf{A}_{ij}$ = input of sector $j$'s output per unit output of sector $i$; extension matrix $\mathbf{S}$ (emissions per unit output) → impacts $\mathbf{i}=\mathbf{S}\,(\mathbf{I}-\mathbf{A})^{-1}\mathbf{f}$ **[approximate — linear economy-wide model; sector-average technology, no process detail; temporal resolution annual]**
- **Symbols/units:** $\mathbf{A}$ technical coefficients matrix (dimensionless); $\mathbf{I}$ identity; $\mathbf{f}$ final demand vector (USD or physical units); $\mathbf{x}=(\mathbf{I}-\mathbf{A})^{-1}\mathbf{f}$ total output; $\mathbf{S}$ satellite/emission matrix; $\mathbf{i}$ impact vector.
- **Assumptions:** linear production functions, fixed coefficients; homogeneous sectors; no substitution within a period.
- **Derivation sketch:** output = direct requirements + intermediate requirements → $(\mathbf{I}-\mathbf{A})\mathbf{x}=\mathbf{f}$; Leontief inverse expands to infinite supply-chain rounds; EEIO multiplies satellite data for impacts.
- **Domain of validity:** economy-wide carbon footprints (EXIOBASE, Eora, WIOD, GTAP databases), scope-3 screening, MRIO-based consumption-based accounts, hybrid LCA coupling process LCI with IO.
- **Limiting cases:** $\mathbf{A}\to0$ → no supply chain (direct only); spectral radius of $\mathbf{A}<1$ required for convergence; single-region → closed economy.
- **Common errors:** using producer-price vs purchaser-price tables inconsistently; ignoring imports/exports in single-region IO (need MRIO); treating EEIO results as process-accurate.
- **Worked example:** spend $1000 on electronics → footprint = row-sum of Leontief inverse × EEIO factors ≈ 0.5–1.5 t CO₂-eq (order-of-magnitude — actual depends on sector mix; verify with EXIOBASE).
- **Related:** FORM-000206 (LCIA math), FORM-000222 (TIMES-style models); EXIOBASE v3, Eora26, WIOD, OECD ICIO.
- **References:** Leontief (1941); Wiedmann & Barrett on EEIO; EXIOBASE documentation (Stadler et al., Sci. Data 2018); Tukker & Mayer on WIOD.

## FORM-000222 — Energy-system optimization models (TIMES/MESSAGE/MARKAL/REMix/OSeMOSYS) formulation
- **Expression:** $\min \sum_{t,y}\left[C^{inv}_{y}\,x_y + C^{var}_{t,y}\,x_{t,y}\right]$ s.t. $\sum_{tech} x_{tech,t} \ge D_t + R_t$ (demand+reserve), $x_{tech,t}\le CAP_{tech}\cdot u_{tech,t}$, $\sum_{tech\in zone} x \le$ transmission limits, storage dynamics $SOC_{t+1}=SOC_t(1-\delta)+(E_{ch,t}\eta_{ch}-E_{dis,t}/\eta_{dis})$ **[exact LP/MILP formulation family — models differ in technology detail, learning curves, and stochastic extensions]**
- **Symbols/units:** $x_{tech,t}$ activity/energy flow (PJ, MWh); $C^{inv}$ capital recovery factor annualized cost ($/PJ or $/kW-yr); $C^{var}$ variable cost ($/unit$); $D_t$ demand; $R_t$ reserve margin requirement; $u_{tech,t}$ capacity factor bound; $SOC$ state of charge.
- **Assumptions:** perfect foresight within horizon (deterministic); convex or MILP structure; technology cost/performance trajectories exogenous (learning curves optional).
- **Derivation sketch:** bottom-up energy-system LP: minimize total system cost subject to energy balances, capacity adequacy, and resource constraints per vintage/region.
- **Domain of validity:** national/regional decarbonization pathways (IPCC AR6 scenarios, IEA WEO, national energy plans), hydrogen strategy modeling, sector-coupling studies.
- **Limiting cases:** single technology, single period → trivial LP; add integer unit commitment → MILP (harder); add uncertainty → stochastic/robust variants.
- **Common errors:** confusing TIMES (perfect foresight LP/MILP) with MARKAL (similar), MESSAGE (optimized with flexible demand), OSeMOSYS (open-source LP); ignoring discount-rate sensitivity of long-lived assets.
- **Worked example:** power-sector model: minimize Σ CAPEX·CRF + fuel costs s.t. hourly or representative-period demand balance, VRE capacity factor profiles, storage SOC linkage → yields least-cost capacity mix and shadow price = system marginal cost.
- **Related:** FORM-000223 (power flow), FORM-000230 (unit commitment); IPCC AR6 WG3 scenario literature; IEA/IRENA modeling protocols.
- **References:** Loulou et al., *Documentation of the TIMES Model*; Raventós et al. OSeMOSYS; IEA-ETSAP documentation; IPCC AR6 WG3 Annex on models.

## FORM-000223 — DC power flow and PTDF
- **Expression:** $P_{ij} = \dfrac{\theta_i-\theta_j}{x_{ij}}$ (DC line flow, MW with $x$ in per-unit on common base); nodal balance $\displaystyle\sum_{j} B_{ij}\,\theta_j = P_i^{inj}$ with $B_{ij}=-1/x_{ij}$ ($i\ne j$), $B_{ii}=\sum_{j\ne i}1/x_{ij}$; $P_i^{inj} = P_{gen,i}-P_{load,i}$ **[approximate — DC power flow neglects resistance, reactive power, voltage magnitudes; accurate for transmission-level studies; errors ~few % vs AC]**
- **Symbols/units:** $P_{ij}$ active power flow on line $i$–$j$ (MW); $\theta_i$ voltage angle (rad); $x_{ij}$ series reactance (p.u. or Ω normalized); $B$ susceptance matrix (p.u.); $P_i^{inj}$ net injection (MW).
- **Assumptions:** lossless lines ($r\ll x$), flat voltage profile (|V|≈1 p.u.), small angle differences, reactive power unconstrained.
- **Derivation sketch:** from AC power flow, linearize $P_{ij}=|V_i||V_j|\sin(\theta_i-\theta_j)/x_{ij}\approx(\theta_i-\theta_j)/x_{ij}$; solve linear system for angles given injections; flows linear in injections → PTDF = ∂flow/∂injection.
- **Domain of validity:** economic dispatch, LMP decomposition (FORM-000224), contingency screening, market clearing (SCUC/SCOPF approximations), transmission planning.
- **Limiting cases:** $x_{ij}\to0$ → infinite flow (short); meshed network → B-matrix must be invertible after slack angle reference; DC OPF = LP.
- **Common errors:** applying DC flow to distribution networks (high R/X); ignoring angle reference (singular B); using DC results for voltage-stability questions (needs AC).
- **Worked example:** two-bus line $x=0.1$ p.u., $\theta_1-\theta_2=0.05$ rad → $P_{12}=0.5$ p.u. ≈ 50 MW on 100 MVA base.
- **Related:** FORM-000224 (LMP), FORM-000229 (SCUC); Wood & Wollenberg, *Power Generation, Operation, and Control*.
- **References:** Stott, Alsac & Alric, IEEE Trans. PAS 104, 951 (1985) fast-decoupled; MATPOWER documentation.

## FORM-000224 — Locational marginal price (LMP) decomposition
- **Expression:** $LMP_n = \lambda_{energy} + LMP_n^{loss} + LMP_n^{cong}$; congestion component $LMP_n^{cong} = \sum_{l} (\mu_l^{+}-\mu_l^{-})\,PTDF_{l,n}$; $PTDF_{l,n} = \dfrac{\partial P_l}{\partial P_n^{inj}}$ (shift factor); $\lambda$ = system energy price (shadow price of energy balance) **[exact within DC-OPF/KKT framework; loss component small (~1–3 %) and often neglected in practice]**
- **Symbols/units:** $LMP_n$ nodal price ($/MWh); $\lambda$ energy component; $\mu_l^{\pm}$ shadow prices of line-flow constraints (upper/lower); $PTDF_{l,n}$ power transfer distribution factor (dimensionless); $P_l$ line flow.
- **Assumptions:** DC power flow, convex costs; LMP = marginal cost of serving incremental load at node $n$.
- **Derivation sketch:** KKT conditions of DC-OPF: nodal price = λ + Σ congestion shadow prices weighted by shift factors + loss factor terms; PTDF maps injection at $n$ to flow on constrained line $l$.
- **Domain of validity:** nodal electricity markets (PJM, CAISO, NYISO, MISO), FTR/CRR valuation, congestion analysis, virtual bidding settlement.
- **Limiting cases:** uncongested → all LMPs = λ; single binding constraint → LMP splits into two zones; PTDF=0 at slack/reference node.
- **Common errors:** reporting LMP without declaring energy/congestion/loss split; using AC-OPF LMPs to infer DC shift factors; confusing LMP with SMP (system marginal price = λ in some markets).
- **Worked example:** line $l$ congested at 100 MW limit; node $n$ with $PTDF_{l,n}=0.3$; shadow price $\mu_l=50$ $/MWh → $LMP_n^{cong}=15$ $/MWh$ above/below reference.
- **Related:** FORM-000223 (DC flow), FORM-000228 (economic dispatch); Hogan, *Contract Networks for Electric Power Transmission* (1992).
- **References:** Hogan, Harvard Electricity Policy Group working papers; PJM/CAISO LMP manuals; Conejo & Baringo, *DC Power Flow*.

## FORM-000225 — Synchronous machine swing equation and RoCoF
- **Expression:** $2H\,\dfrac{d\Delta\omega}{dt} = \Delta P_m - \Delta P_e - D\,\Delta\omega$ (per-unit on machine base); $RoCoF = \dfrac{df}{dt} = \dfrac{f_0\,\Delta P_{imb}}{2H\,S_{base}}$ **[approximate — classical swing equation, single-machine-infinite-bus; multi-machine needs full differential-algebraic model]**
- **Symbols/units:** $H$ inertia constant (s); $\Delta\omega$ speed deviation (p.u. or rad s⁻¹); $\Delta P_m,\Delta P_e$ mechanical/electrical power deviations (p.u.); $D$ damping coefficient (p.u.); $f_0$ nominal frequency (60/50 Hz); $S_{base}$ machine rating (MVA); $RoCoF$ rate of change of frequency (Hz s⁻¹ or mHz s⁻¹).
- **Assumptions:** constant mechanical input during transient; constant voltage behind transient reactance; small-signal or large-signal electromechanical model.
- **Derivation sketch:** rotor kinetic energy $E_{kin}=\frac{1}{2}J\omega^2$; accelerating torque ∝ power imbalance; dividing by rated torque gives $2H\,d\omega/dt = \Delta P$ with $H=E_{kin}/S_{base}$.
- **Domain of validity:** frequency stability, RoCoF limits (e.g., ENTSO-E ~1–2 Hz/s limits), inertia studies, UFLS design, virtual-inertia sizing.
- **Limiting cases:** $\Delta P_{imb}=0$ → oscillation at natural frequency $\omega_n=\sqrt{\omega_0/(2HT)}$; $H\to\infty$ → no RoCoF; loss of synchronous generation → effective H drops (IBR contribution often near zero unless virtual inertia).
- **Common errors:** using MW vs MVA bases inconsistently; forgetting that converter-interfaced generation doesn't contribute physical inertia; applying single-machine formula to meshed multi-machine systems.
- **Worked example:** system $H_{sys}=4$ s, loss of 1000 MW generator on 50,000 MW system ($\Delta P=0.02$ p.u.) at 60 Hz → $RoCoF=60\times0.02/(2\times4)\approx0.15$ Hz s⁻¹ = 150 mHz/s.
- **Related:** FORM-000226 (droop), FORM-000227 (LOLE/ELCC), FORM-000229 (UC); Kundur, *Power System Stability and Control*.
- **References:** Kundur (1994); ENTSO-E RoCoF/frequency stability network codes; NERC BAL standards.

## FORM-000226 — Primary frequency response droop
- **Expression:** $\dfrac{\Delta f}{f_0} = -\dfrac{1}{D_{pu}}\,\dfrac{\Delta P}{P_{rated}}$; droop $R = \dfrac{\Delta f/f_0}{\Delta P/P_{rated}}$ (% or p.u.); governor response $\Delta P_i = -\dfrac{\Delta f}{R_i f_0}\,P_{rated,i}$ **[exact within linear droop governor model]**
- **Symbols/units:** $\Delta f$ frequency deviation (Hz); $f_0$ nominal (Hz); $D_{pu}=1/R_{pu}$ damping/droop coefficient; $R$ droop (dimensionless, e.g., 0.05 = 5 %); $\Delta P$ power change (MW); $P_{rated}$ unit rating (MW).
- **Assumptions:** linear governor characteristic; primary response within seconds (deadband ~36–50 mHz typical); no integral action (that's secondary AGC).
- **Derivation sketch:** governor opens steam/water valves proportional to frequency error; steady-state frequency deviation after disturbance = droop × power imbalance / total droop of responding units.
- **Domain of validity:** frequency containment reserves (FCR), governor tuning, N-1 frequency nadir studies, droop-controlled inverters.
- **Limiting cases:** $R\to0$ → infinite gain (islanding instability); $R=0.05$ → 5 % frequency drop for 100 % power change; deadband delays small deviations.
- **Common errors:** ignoring deadband and rate limits; assuming all units respond (must-offer/AGC exclusions); confusing primary (droop, seconds) with secondary (AGC, minutes) response.
- **Worked example:** 2000 MW unit, $R=5\%$, $\Delta f=-0.5$ Hz at 60 Hz → $\Delta P = -(−0.5)/(0.05\times60)\times2000 = 333$ MW upward response.
- **Related:** FORM-000225 (swing/RoCoF), FORM-000226b secondary AGC; ENTSO-E FCR/aFRR product definitions.
- **References:** IEEE 1547-2018 inverter requirements; ENTSO-E network codes on frequency; Kundur ch. on governor control.

## FORM-000227 — Resource adequacy: LOLE, LOLP, EUE, ELCC
- **Expression:** $LOLE = \sum_{t=1}^{8760}\Pr\!\left[C_t < D_t + R_t\right]$ (expected loss-of-load hours per year); $LOLP = \max_t \Pr[\text{shortage at }t]$; $EUE = \sum_t E\!\left[\max(0,\ D_t-C_t)\right]$ (MWh yr⁻¹); $ELCC_X$: capacity $C_X$ such that $LOLE(C_X\text{-resource}) = LOLE(\text{reference})$ **[approximate — probabilistic adequacy via convolution of generator outage distributions and load; ELCC found by root-finding]**
- **Symbols/units:** $LOLE$ loss-of-load expectation (h yr⁻¹ or days yr⁻¹); $LOLP$ loss-of-load probability (dimensionless); $EUE$ expected unserved energy (MWh yr⁻¹); $C_t$ available capacity (MW); $D_t$ load (MW); $R_t$ operating reserve requirement (MW); $ELCC$ effective load-carrying capability (MW).
- **Assumptions:** generator forced-outage rates (FOR) independent; load forecast with uncertainty; capacity accreditation via ELCC or equivalent firm capacity.
- **Derivation sketch:** convolution of outage probability distributions (capacity outage probability table, COPT) with load duration curve → probability of insufficient capacity per period → sum over year; ELCC = equivalent perfect capacity matching reliability.
- **Domain of validity:** resource adequacy assessments (NERC LTRA, ENTSO-E ERAA), capacity market accreditation, renewable capacity credit studies.
- **Limiting cases:** all units perfect → LOLE=0; single large unit → LOLP≈FOR; variable renewables → ELCC typically 10–60 % of nameplate depending on correlation with peak (empirical range).
- **Common errors:** using capacity factor as capacity credit (overstates VRE); ignoring common-mode outages (weather-correlated wind/solar, transmission constraints); computing LOLE in days vs hours inconsistently.
- **Worked example:** peak load 50 GW, reserve 7 %, FOR-weighted capacity margin → LOLE target 0.1 days/yr (1 day in 10 yr, NERC-ish criterion); adding 5 GW wind with ELCC 30 % → equivalent 1.5 GW firm → reduces LOLE to target.
- **Related:** FORM-000217 (CF), FORM-000215 (LCOA), FORM-000225 (inertia adequacy); NERC TPL/PRC standards, EUE definitions in ENTSO-E.
- **References:** Billinton & Allan, *Reliability Evaluation of Power Systems*; NERC LTRA; EUE/LOLE in capacity market rules (e.g., PJM RPM).

## FORM-000228 — Security-constrained unit commitment (SCUC) MILP formulation
- **Expression:** $\min \sum_{i,t}\left[c_i^{prod}(P_{i,t})u_{i,t} + c_i^{su}v_{i,t} + c_i^{sd}w_{i,t}\right]$ s.t. $\sum_i P_{i,t} \ge D_t+R_t$; $P_i^{min}u_{i,t}\le P_{i,t}\le P_i^{max}u_{i,t}$; $|P_{i,t}-P_{i,t-1}|\le R_i\Delta t$; $v_{i,t}\ge u_{i,t}-u_{i,t-1}$, $w_{i,t}\ge u_{i,t-1}-u_{i,t}$; min up/down time constraints **[exact MILP formulation — solved by commercial MIP solvers; nonconvex only through integer variables]**
- **Symbols/units:** $u,v,w$ binary commitment/start-up/shut-down variables; $P_{i,t}$ dispatch (MW); $c^{prod}$ production cost ($/MWh, often quadratic $aP^2+bP+c$); $c^{su},c^{sd}$ start/shut costs ($); $R_i$ ramp rate (MW/h); $D_t$ demand, $R_t$ reserve (MW).
- **Assumptions:** time horizon hours–days ahead; commitment decisions binary; ramp/start constraints enforce physical limits; security constraints may add transmission limits (SCUC) or reserve products.
- **Derivation sketch:** mixed-integer program: linear/quadratic objective, binary on/off decisions, linear constraints; solved via branch-and-bound/C&CG; Lagrangian relaxation for large instances.
- **Domain of validity:** day-ahead and real-time markets (PJM/MISO/CAISO SCUC), reserve co-optimization, look-ahead commitment for VRE.
- **Limiting cases:** all units must-run → reduces to economic dispatch LP; no ramp/min-time → separable per-hour dispatch; perfect foresight deterministic vs stochastic variants.
- **Common errors:** ignoring start-up costs in commitment (keeps uneconomic units online); insufficient reserve product modeling (spinning vs non-spinning); treating UC as pure LP (needs binaries).
- **Worked example:** 10-unit system, 24-h horizon: solver returns commitment schedule + dispatch satisfying demand+10 % spinning reserve with min cost; shadow prices ≈ LMPs.
- **Related:** FORM-000223 (DC flow), FORM-000224 (LMP), FORM-000229 (economic dispatch); Wood & Wollenberg ch. 7; CAISO/MISO market manuals.
- **References:** Wood & Wollenberg (2014); Knueven et al., *Computational Mixed Integer Programming*; market manuals of RTOs.

## FORM-000229 — Economic dispatch and merit-order stacking
- **Expression:** $\min \sum_i C_i(P_i)$ s.t. $\sum_i P_i = D$, $P_i^{min}\le P_i\le P_i^{max}$; KKT: $\dfrac{dC_i}{dP_i}=\lambda$ for all dispatched units → merit order by marginal cost; quadratic $C_i=a_iP_i^2+b_iP_i+c_i$ → $mc_i=2a_iP_i+b_i$; optimal $P_i=\dfrac{\lambda-b_i}{2a_i}$ **[exact for convex separable costs; LP dispatch (linear costs) degenerates to bang-bang/merit-order ties]**
- **Symbols/units:** $C_i(P_i)$ cost curve ($/h); $mc_i=dC_i/dP_i$ marginal cost ($/MWh); $\lambda$ system lambda/shadow price; $P_i$ output (MW); $a_i,b_i,c_i$ cost coefficients.
- **Assumptions:** lossless or loss-adjusted network (add penalty factors); convex costs; no unit commitment constraints (that's UC).
- **Derivation sketch:** equalize marginal costs across units (lambda iteration); sort units by mc at zero output → economic merit order; marginal unit sets λ.
- **Domain of validity:** real-time dispatch, market clearing, generator bid evaluation, nodal dispatch extensions (FORM-000224 LMP).
- **Limiting cases:** linear costs → dispatch cheapest-first until demand met, marginal unit partially loaded; identical units → equal sharing; $D\le\sum P^{min}$ → minimum-generation problem (demand > must-run) → price may go negative.
- **Common errors:** ignoring minimum stable generation (must-run); using average cost instead of marginal cost for stacking; forgetting losses or transmission constraints (then it's OPF, not ED).
- **Worked example:** units: A $mc=20+0.01P$, B $mc=30$ flat, C $mc=45$ flat; demand 500 MW; A max 300 → A at 300 (mc=23), B supplies 200 (λ=30); if demand 350 → A 300 (23) + B 50 (λ=30).
- **Related:** FORM-000228 (UC adds binaries), FORM-000224 (LMP at nodes), FORM-000230 (ramp/must-offer).
- **References:** Wood & Wollenberg; Conejo et al., *Decomposition Techniques in Economic Dispatch*.

## FORM-000230 — Ramp-rate, must-run, and reserve constraints in dispatch
- **Expression:** $-R_i\Delta t \le P_{i,t}-P_{i,t-1} \le R_i\Delta t$ (ramp limit, MW); must-run: $P_i^{min}u_i \le P_i \le P_i^{max}u_i$ with $u_i=1$ forced; spinning reserve: $\sum_i (P_i^{max}-P_i)u_i \ge R^{spin}_t$; non-spinning/10-min reserve similar with start capability **[exact linear constraints in dispatch/UC formulations]**
- **Symbols/units:** $R_i$ ramp rate (MW/h or MW/min); $\Delta t$ dispatch interval (h); $P_i^{min/max}$ unit limits (MW); $R^{spin}$ spinning reserve requirement (MW); $u_i$ commitment status.
- **Assumptions:** ramp capability constant over range (conservative); must-run units (nuclear baseload, CHP must-take) cannot be dispatched below minimum.
- **Derivation sketch:** physical slew-rate limits of turbines → linear inequality; reserve products ensure adequacy within response times (primary seconds, secondary minutes, tertiary 10–30 min).
- **Domain of validity:** real-time/SCUC market constraints, ramping product markets (MISO LRZ, CAISO ramping), must-offer requirements.
- **Limiting cases:** $R_i\to\infty$ → no ramp constraint; minimum-generation surplus → negative prices or must-offer relaxation; large VRE ramps → reserve requirements spike (duck curve).
- **Common errors:** ignoring ramp in day-ahead schedules → real-time scarcity; conflating capacity (MW available) with energy (MWh); must-run units set price floor at their marginal cost (often near zero/negative for nuclear/renewables).
- **Worked example:** gas unit ramp 10 MW/min → over 5-min dispatch interval can change ≤50 MW; solar forecast drop 2000 MW in 1 h → system needs ≥2000 MW of fast-ramping reserve online.
- **Related:** FORM-000228 (UC), FORM-000229 (dispatch), FORM-000226 (frequency response reserves); ENTSO-E reserve dimensioning.
- **References:** CAISO/MISO ramping and reserve manuals; ENTSO-E network codes on reserves; NERC BAL-002.

## FORM-000231 — Peukert's law (battery discharge-rate capacity)
- **Expression:** $t = t_r\left(\dfrac{I}{I_r}\right)^{-k}$, equivalently $I^k\,t = I_r^k\,t_r$ (empirical); deliverable capacity at rate $I$: $Q_I = I\cdot t = Q_r\left(\dfrac{I}{I_r}\right)^{1-k}$ **[empirical — power-law fit to discharge curves; k>1 means capacity falls with rate (k≈1.1–1.3 lead-acid; Li-ion typically modeled by internal-resistance/RC models instead, Peukert approximate)]**
- **Symbols/units:** $t$ discharge time to cutoff (h); $I$ discharge current (A); $I_r$ rated/reference current (A); $t_r$ time at rated current (h); $k$ Peukert exponent (dimensionless); $Q_I,Q_r$ capacities (Ah).
- **Assumptions:** constant-current discharge; cutoff voltage fixed; single power-law regime valid between rated and high-rate limits.
- **Derivation sketch:** empirical fit: log t vs log I linear with slope −k; reflects concentration/polarization losses growing with current.
- **Domain of validity:** lead-acid/AGM sizing, rough Li-ion rate derating, UPS/runtime estimates; NOT a substitute for ECM (equivalent-circuit model) or DFN modeling for Li-ion.
- **Limiting cases:** $k=1$ → ideal battery (capacity rate-independent); $I\to I_r$ → rated capacity; very high $I$ → voltage collapse before time formula matters (cutoff reached early).
- **Common errors:** applying k-fit outside measured current range; ignoring temperature dependence (k and capacity both shift); confusing Peukert capacity with usable energy (needs voltage integration).
- **Worked example:** lead-acid $k=1.3$, 100 Ah at $C/20$ ($I_r=5$ A, $t_r=20$ h); at 50 A → $t=20\times(50/5)^{-1.3}=20\times10^{-1.3}\approx1.0$ h → $Q_{50A}\approx50$ Ah vs 100 Ah rated (approx.).
- **Related:** FORM-000232 (SOC/efficiencies), FORM-000233 (OCV–SOC), FORM-000234 (aging); battery datasheets, ECM literature.
- **References:** Peukert (1897); Battery University; Plett, *Battery Management Systems*.

## FORM-000232 — Battery state of charge dynamics and efficiency definitions
- **Expression:** $\dfrac{dSOC}{dt} = \dfrac{\eta_c P_{ch}}{E_{nom}} - \dfrac{P_{dis}}{\eta_d E_{nom}}$; $CE = \dfrac{Q_{out}}{Q_{in}}$ (coulombic); $VE = \dfrac{E_{out}}{E_{in}}$ (voltage/energy); $EE = CE\times\dfrac{\bar V_{dis}}{\bar V_{ch}} = VE$ (round-trip, since $E=QV$) **[exact definitions; $\eta_c,\eta_d$ here are power-path efficiencies (incl. converter); CE≈VE/energy-voltage ratio — state definitions used]**
- **Symbols/units:** $SOC$ state of charge (fraction 0–1); $P_{ch},P_{dis}$ charge/discharge power (kW); $E_{nom}$ nominal energy (kWh); $CE,VE,EE$ coulombic/voltage/energy (round-trip) efficiencies (dimensionless, e.g., Li-ion CE ~99.9 %, EE ~90–95 %; lead-acid EE ~70–85 %).
- **Assumptions:** SOC measured by coulomb counting (capacity-integrated current) unless OCV-lookup used; efficiencies rate/temperature/state dependent.
- **Derivation sketch:** SOC = integrated charge / nominal capacity; energy efficiency = energy out/energy in; since $E=\int V\,dQ$, EE = CE × average-voltage ratio.
- **Domain of validity:** BMS algorithms, storage dispatch models, hybrid-LCA storage service accounting (FORM-000218), arbitrage revenue estimates.
- **Limiting cases:** $\eta=1$ → ideal; deep DoD + high rate → efficiency drops; calendar aging reduces effective capacity → $E_{nom}$ should be SOH-adjusted for lifetime models.
- **Common errors:** reporting CE as "efficiency" when energy basis intended; ignoring converter losses in system-level EE; SOC drift without periodic OCV recalibration (coulomb counting error accumulation).
- **Worked example:** 100 kWh battery, charge 110 kWh in (incl. losses), discharge 100 kWh out → EE = 100/110 = 91 %; at SOC 50→90 % voltage ~3.6 V avg discharge vs 3.55 V avg charge adds small VE adjustment.
- **Related:** FORM-000231 (Peukert), FORM-000233 (OCV–SOC), FORM-000234 (aging), FORM-000237 (degradation/thermal).
- **References:** Plett, *Battery Management Systems* Vol. 1; Dubarry et al. on efficiency definitions; IEEE 1547 storage requirements.

## FORM-000233 — Open-circuit voltage vs SOC (OCV–SOC) relations
- **Expression:** linearized $OCV(SOC) = a + b\cdot SOC$ (V) for narrow SOC windows; chemistry-specific fits: NMC/NCA ~4.2 V (full) → ~3.4–3.5 V (empty) monotonic-ish decline; LFP plateau ~3.2–3.3 V flat middle, steep drops near 0 %/100 % SOC; higher-order polynomial/lookup tables standard **[approximate — OCV is temperature- and history-dependent; fitted per cell chemistry and vendor]**
- **Symbols/units:** $OCV$ open-circuit voltage (V per cell); $SOC$ state of charge (fraction); $a,b$ fit coefficients (V); $V_{cell}\times N_{cells}$ for pack voltage.
- **Assumptions:** rested cell (low current) for true OCV; hysteresis small or averaged; temperature ~25 °C reference.
- **Derivation sketch:** electrode potential vs lithium stoichiometry (Nernst-type) gives OCV curve; measured by low-rate charge/discharge (C/20–C/50) then fit.
- **Domain of validity:** SOC estimation (OCV–SOC lookup in BMS), capacity calibration, degradation tracking (capacity fade shifts curve), pack balancing.
- **Limiting cases:** LFP flat plateau → poor SOC observability from OCV alone (needs coulomb counting); NMC steep curve → better OCV observability but more voltage sag under load.
- **Common errors:** using charge-curve OCV under load (IR drop corrupts SOC estimate); ignoring temperature coefficient (~−0.5 to −1 mV K⁻¹ per cell typical); comparing OCV across vendors without normalization.
- **Worked example:** NMC cell: OCV(50 %) ≈ 3.75 V, OCV(20 %) ≈ 3.55 V, OCV(80 %) ≈ 4.0 V (typical published curves — verify per chemistry datasheet); 96s pack ×3.75 ≈ 360 V nominal.
- **Related:** FORM-000232 (SOC dynamics), FORM-000231 (rate capacity), FORM-000234 (aging shifts OCV); battery modeling texts.
- **References:** Plett (2015); Birkl et al., *J. Power Sources* degradation reviews; manufacturer OCV–SOC tables.

## FORM-000234 — Battery aging: Arrhenius calendar aging and throughput cycle aging
- **Expression:** calendar fade rate $k_{cal} = A_{cal}\,e^{-E_{a,cal}/RT}$ (capacity loss per time, often fitted as $Q_{loss}=B\sqrt{t}$ for SEI-growth-dominated); cycle fade $Q_{loss,cyc}=B_{cyc}\,(Ah_{throughput})^z$ with $z\approx1$–$2$; combined semi-empirical: $\dfrac{dQ}{dt} = -k_{cal}(T,SOC) - k_{cyc}(DoD,C-rate)\cdot|I|$ **[empirical — fitted degradation models (e.g., NREL battery life model, semi-empirical ECMs); parameters cell-specific]**
- **Symbols/units:** $Q_{loss}$ capacity fade (Ah or %); $E_a$ activation energy (J mol⁻¹, typical 30–80 kJ mol⁻¹ calendar — verify per study); $t$ time (s/yr); $Ah_{throughput}$ cumulative ampere-hours; $DoD$ depth of discharge (%); $k$ rate constants.
- **Assumptions:** SEI growth parabolic in √t at moderate SOC/T; cycle aging driven by mechanical strain at electrodes ∝ throughput and DoD; Arrhenius temperature dependence.
- **Derivation sketch:** degradation = sum of calendar (time×T×SOC stress) and cycling (Ah throughput×DoD×C-rate stress) contributions; each term fitted to aging test data (e.g., NREL/VW cell datasets).
- **Domain of validity:** battery warranty modeling, storage LCOE lifetime adjustment, second-life screening, BMS SOH algorithms.
- **Limiting cases:** $T\to$ low → calendar aging frozen; $DoD\to100\%$ deep cycles → accelerated fade; $Ah_{throughput}\to0$ → only calendar term.
- **Common errors:** fitting calendar and cycle terms independently then double counting; ignoring that high SOC storage accelerates calendar aging (store at ~50 % SOC); using cycle-count alone without DoD weighting.
- **Worked example:** Li-ion calendar: at 45 °C/100 % SOC fade ≈ 2–4× faster than 25 °C/50 % SOC (typical ratios — verify); cycle life NMC ~1000–3000 cycles to 80 % SOH at 80 % DoD/1C (datasheet range).
- **Related:** FORM-000232–FORM-000233 (SOC/OCV), FORM-000237 (thermal runaway link), FORM-000218 (lifetime LCA).
- **References:** Birkl et al., *J. Power Sources* 341, 373 (2017); NREL battery degradation model docs; Wang et al. empirical aging models.

## FORM-000235 — Thermal runaway onset and self-heating kinetics
- **Expression:** exothermic decomposition rate $\dfrac{d\alpha}{dt} = A\,e^{-E_a/RT}\,f(\alpha)$; self-heating when $\dot Q_{gen} = m\,(-\Delta H_{rxn})\,\dot\alpha > \dot Q_{loss} = hA(T-T_{amb})$; onset temperature $T_{onset}$ where net $\dot Q$ turns positive (NMC/NCA ~150–210 °C, LFP ~180–270 °C typical literature ranges — verify per cell) **[approximate — onset temps and Ea are cell/format-specific; ARC (accelerating rate calorimetry) data required]**
- **Symbols/units:** $\alpha$ conversion fraction; $A$ pre-exponential (s⁻¹); $E_a$ activation energy (kJ mol⁻¹, decomposition typically ~100–250); $f(\alpha)$ reaction model (e.g., $(1-\alpha)^n$); $\dot Q_{gen}$ heat generation (W); $hA$ heat-loss coefficient (W K⁻¹).
- **Assumptions:** single dominant exothermic reaction (SEI decomposition → cathode/electrolyte reaction → thermal runaway chain); adiabatic or Newtonian cooling.
- **Derivation sketch:** Arrhenius rate of decomposition supplies heat; if generation exceeds dissipation at some T, temperature rises → faster rate → thermal explosion; induction time from integrating rate law.
- **Domain of validity:** battery safety case, thermal management design, transport/regulatory testing (UN 38.3, IEC 62660), second-life screening.
- **Limiting cases:** $hA\to\infty$ → isothermal, no runaway; $T<T_{onset}$ → stable; multiple exotherm stages → sequential self-heating (onset of stage n feeds stage n+1).
- **Common errors:** quoting onset T without SOC/SoH dependence (aged/high-SOC cells run away easier); treating TR as single event rather than staged exotherms; ignoring gas generation (venting) pressure coupling.
- **Worked example:** cell at 80 % SOC, 60 °C ambient: stage-1 exotherm onset ~130 °C; if heat removal fails, induction time minutes → stage-2 ~200 °C → TR within minutes-to-hours (order-of-magnitude scenario).
- **Related:** FORM-000234 (aging→TR coupling), FORM-000232 (SOC), 15_SAFETY_AND_TOXICOLOGY battery records.
- **References:** Feng et al., *Joule* thermal runaway reviews; ARC test standards (ASTM E698); IEC 62660/UN 38.3.

## FORM-000236 — First-law vs second-law (exergy) efficiency
- **Expression:** $\eta_I = \dfrac{W_{net}}{Q_{in}}$ or $\dfrac{\dot W}{\dot Q_H}$; Carnot limit $\eta_C = 1-\dfrac{T_C}{T_H}$; second-law/exergy efficiency $\eta_{II} = \dfrac{\eta_I}{\eta_C}$ (for heat engines) or $\eta_{ex} = \dfrac{W_{out}}{\dot m_f\,e_f}$ with fuel exergy $e_f\approx LHV\times\psi$ ($\psi\approx1.04$–$1.06$ hydrocarbons); flow exergy $\dot E = \dot m\left[(h-h_0)-T_0(s-s_0)\right]$ **[exact thermodynamic definitions; $\eta_{II}$ depends on chosen dead state $T_0,p_0$]**
- **Symbols/units:** $\eta_I$ first-law efficiency (dimensionless); $\eta_C$ Carnot efficiency; $T_H,T_C$ reservoir temps (K); $\eta_{II}$ second-law efficiency; $W$ work (J); $Q$ heat (J); $e_f$ specific exergy of fuel (J kg⁻¹); $\psi$ exergy factor; $h,s$ enthalpy/entropy; $T_0$ dead-state temperature (~298 K).
- **Assumptions:** steady flow; dead state defined; exergy destruction $\dot E_d = T_0\dot S_{gen}$ quantifies irreversibility.
- **Derivation sketch:** exergy = max useful work as system equilibrates to dead state; second-law efficiency compares actual work to exergy input; exergoeconomics assigns cost to exergy destruction (FORM-000238 related).
- **Domain of validity:** power cycles, fuel cells, electrolyzers (voltage vs thermoneutral/ne reversible potential), chemical processes, pinch/exergy integration.
- **Limiting cases:** reversible → $\eta_{II}=1$; $T_H=T_0$ → no work possible; fuel cell: $\eta_{II}$ vs $\eta_I$ reveals voltage losses (activation/concentration/ohmic).
- **Common errors:** using LHV vs HHV basis without declaration; applying Carnot to non-heat-engine devices (fuel cells aren't heat engines — use exergy directly); forgetting $T_0$ choice affects absolute exergy but not differences much.
- **Worked example:** PEM electrolyzer at 1.8 V/cell vs reversible 1.23 V (HHV basis ~1.48 V) → voltage efficiency ~82 %; system exergy efficiency lower after balance-of-plant losses.
- **Related:** FORM-000237 (pinch), FORM-000238 (exergoeconomic), FORM-000218 (EROEI uses energy not exergy); Kotas, *Exergy Analysis*.
- **References:** Kotas (1985); Bejan, *Advanced Engineering Thermodynamics*; fuel-cell exergy analyses (Lefebvre, Bossel).

## FORM-000237 — Pinch analysis: composite curves, MER targeting, GCC
- **Expression:** composite curves: $T_{hot}^*(t)$, $T_{cold}^*(t)$ shifted by $\Delta T_{min}$; minimum hot utility $Q_{H,min}=\sum \max(0,\text{deficit segments})$; minimum cold utility $Q_{C,min}$; pinch point where curves touch; grand composite curve (GCC): net heat cascade $\dot Q_k = \sum_{i\le k}\dot Q_i - \sum_{j\le k}\dot Q_j$ cascaded with $\Delta T_{min}/2$ temperature shifts **[exact LP-based targeting within pinch method; assumes constant $\Delta T_{min}$ and no stream splitting constraints]**
- **Symbols/units:** $\dot Q$ heat flow rates (kW); $T^*$ shifted temperatures (K or °C); $\Delta T_{min}$ minimum approach temperature (K); $Q_{H,min},Q_{C,min}$ utility targets (kW); GCC enthalpy–temperature cascade.
- **Assumptions:** steady-state, no heat losses to ambient, constant $\Delta T_{min}$ for all matches (or per-match), stream heat-capacity rates constant or segmented.
- **Derivation sketch:** sort streams by shifted temperature; construct composite curves of cumulative enthalpy vs T; maximum overlap region = heat recovery; residual top/bottom gaps = utility requirements; GCC shows where utilities pinch.
- **Domain of validity:** heat-exchanger network targeting (MER = maximum energy recovery), utility system optimization, batch pinch, water/wastewater pinch variants.
- **Limiting cases:** $\Delta T_{min}\to0$ → infinite recovery (impractical); more streams → more pinch points (threshold problem); utility pinch shifts with $\Delta T_{min}$ choice.
- **Common errors:** choosing $\Delta T_{min}$ too small → exchanger infeasible (fouling, control); ignoring stream pressure-drop temperature changes; applying pinch to batch without time-slicing.
- **Worked example:** crude preheat train: streams data → composite curves give $Q_{H,min}=12$ MW, $Q_{C,min}=3$ MW at $\Delta T_{min}=10$ °C; current design uses 18 MW hot utility → saving potential 6 MW.
- **Related:** FORM-000238 (HEN/MUMNE), FORM-000236 (exergy), FORM-000212 (energy balance check).
- **References:** Linnhoff & Hindmarsh, *Chem. Eng. Sci.* 38, 745 (1983); Kemp, *Pinch Analysis and Process Integration*; Smith, *Chemical Process Design and Integration*.

## FORM-000238 — Heat exchanger network synthesis and minimum utility targeting
- **Expression:** MER target: $Q_{H,min}+Q_{C,min}$ minimized by maximizing internal recovery $Q_{rec}=\sum_{matches}q_{match}$; matching feasibility: $\Delta T_{match}\ge\Delta T_{min}$ at both ends; minimum number of units (MUMNE): $N_{min}=N_{streams}+N_{utilities}-1$ (for $N_{streams}\ge$ pinch-respecting problem decomposition) **[approximate — targeting exact for MER under pinch assumptions; MUMNE is lower bound (Euler network theorem), not always achievable]**
- **Symbols/units:** $Q_{rec}$ recovered heat (kW); $q_{match}$ heat per exchanger (kW); $\Delta T_{match}$ temperature approach in a match (K); $N_{min}$ minimum exchanger count (dimensionless); utilities: hot/cold steam, cooling water, refrigerant.
- **Assumptions:** pinch decomposition: separate above-pinch (needs hot utility only) and below-pinch (cold utility only) problems; each solved independently.
- **Derivation sketch:** tick-off heuristic: match streams with largest enthalpy intervals first on GCC; place utilities at pinch pockets; Euler's formula for connected networks gives unit-count lower bound.
- **Domain of validity:** grassroots and retrofit HEN design, utility integration (steam levels vs electrical drives), batch/process integration.
- **Limiting cases:** single pinch → two independent problems; threshold problems → multiple utilities at same level; $\Delta T_{min}$ drives both energy and capital trade-off (optimal $\Delta T_{min}$ via total annualized cost).
- **Common errors:** placing hot utility below pinch (energy penalty); violating $\Delta T_{min}$ in matches; counting exchangers without considering stream splitting needs.
- **Worked example:** above-pinch problem: 3 hot, 2 cold streams → MER target met with 4 exchangers + 1 heater; below-pinch separate → total network ~7 units vs current 12.
- **Related:** FORM-000237 (pinch/GCC), FORM-000236 (exergy targeting); Smith (2005); pinch software (SUPERTARGET, Aspen Energy Analyzer).
- **References:** Linnhoff March; Smith, *Chemical Process Design and Integration* (2005); Kemp (2007).

## FORM-000239 — Demand-response price elasticity and net-metering/self-consumption accounting
- **Expression:** arc elasticity $\varepsilon = \dfrac{(Q_2-Q_1)/(Q_1+Q_2)}{(P_2-P_1)/(P_1+P_2)}$; constant-elasticity demand $Q = A\,P^{\varepsilon}$; self-consumption ratio $SCR = \dfrac{E_{self}}{E_{PV}}$; self-sufficiency $SSR = \dfrac{E_{self}}{E_{load}}$; net metering: $E_{bill} = E_{cons} - E_{export}\times c_{credit}$ **[exact accounting identities; elasticity values empirical (residential -0.1 to -0.4 typical short-run — verify literature)]**
- **Symbols/units:** $\varepsilon$ price elasticity of demand (dimensionless, negative); $Q$ quantity demanded (kWh); $P$ price ($/kWh); $A$ scale constant; $E_{self}$ self-consumed PV energy (kWh); $E_{PV}$ total PV generation (kWh); $E_{load}$ site load (kWh); $E_{export}$ exported energy; $c_{credit}$ export credit ($/kWh).
- **Assumptions:** linear/constant-elasticity approximation over small price ranges; net metering credits exports at retail or avoided-cost rate depending on tariff design.
- **Derivation sketch:** elasticity = %ΔQ/%ΔP; TOU/CPP/RTP shift demand intertemporally; storage arbitrage exploits same spread (FORM-000232 SOC coupling).
- **Domain of validity:** demand-side management evaluation, DER self-consumption studies, tariff design (TOU/CPP/RTP), VPP aggregation economics.
- **Limiting cases:** $\varepsilon\to0$ → perfectly inelastic (critical loads); $\varepsilon=-1$ → unit elastic; $E_{export}=0$ → 100 % self-consumption; net metering at retail credit can subsidize exports (duck-curve cost shift).
- **Common errors:** using long-run elasticity for short-run dispatch; ignoring rebound effects; net-metering credit above avoided cost creates cross-subsidy (policy issue, not physics).
- **Worked example:** TOU peak $0.30 vs off-peak $0.10 $/kWh; shift 1000 kWh/day with $\varepsilon=-0.2$ → demand response ≈ $0.2\times(0.3-0.1)/0.2\times1000$... using arc formula: $(\Delta Q/Q)/(\Delta P/P)$ with midpoints → ΔQ ≈ −ε·Q·(ΔP/P_mid) ≈ 0.2×1000×(0.2/0.2)=200 kWh shifted (approx., illustrative).
- **Related:** FORM-000217 (CF), FORM-000232 (storage dispatch), FORM-000222 (system models); NREL/Demand-Response literature, FERC Order 2222 context.
- **References:** Barbose et al., *LBNL Demand Response in the US*; IEA DSM TCP; FERC Order 2222 (DER aggregation).
