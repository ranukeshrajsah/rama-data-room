---
domain_id: AA-38-001
title: Nucleosynthesis — The Origin of the Elements and Isotopes
version: 0.1
status: DRAFT COMPLETE
created: 2026-11-24
last_updated: 2026-11-24
author_agent: devin-subagent-elements38
keywords: [nucleosynthesis, BBN, stellar burning, s-process, r-process, p-process, rp-process, cosmic-ray spallation, kilonova, supernova, chemical evolution, isotopic abundances, dust, radioactive nuclei]
evidence_labels: [DIRECTLY OBSERVED, EXPERIMENTALLY ESTABLISHED, THEORETICALLY DERIVED, MULTI-OBSERVATION SUPPORTED, STRONGLY SUPPORTED INCOMPLETE, CONTESTED, PRELIMINARY, UNKNOWN]
corpus_id: astronomy_astrophysics
corpus_path: complete_fields/astronomy_astrophysics_main/38_ELEMENTAL_AND_ISOTOPIC_ORIGINS/nucleosynthesis.md
document_type: document
last_reviewed: 2026-11-24
---

# Nucleosynthesis — The Origin of the Elements and Isotopes









## Abstract

Nucleosynthesis is the suite of physical processes that produce atomic nuclei — the synthesis of elements and isotopes — and distribute them through the universe. Roughly three-quarters of the baryonic matter in the cosmos remains hydrogen and about one-quarter helium, produced within the first three minutes after the Big Bang in Big Bang nucleosynthesis (BBN). All elements heavier than helium — collectively "metals" in astronomical notation — and most of the helium beyond the primordial background were forged in stars: quiescent hydrogen and helium burning in main-sequence and giant stars, explosive burning in supernovae, and neutron- and proton-capture processes that built the heavy elements. This treatise surveys every major nucleosynthetic channel: primordial nucleosynthesis, hydrostatic stellar burning (pp-chain, CNO cycle, triple-alpha, and C/Ne/O/Si burning), slow (s), rapid (r), proton (p/rp), and intermediate (i) neutron/proton-capture processes, explosive nucleosynthesis in supernovae and kilonovae and novae, cosmic-ray spallation of light nuclei, galactic chemical evolution, dust formation and destruction, isotopic abundances and extinct radionuclides, and the prebiotic relevance of nucleosynthetic yields. Evidence labels are applied throughout; where sites or yields remain contested (notably the r-process site and the classical p-process) the competing hypotheses are presented fairly.

## 1. Definition and Scope

Nucleosynthesis refers to any process that changes the number of protons or neutrons bound in atomic nuclei: fusion, capture of neutrons or protons, photo-disintegration and subsequent re-capture, radioactive decay between capture episodes, and the r-process/p-process pathways that climb the nuclear chart away from stability. The scope of this treatise is cosmic nucleosynthesis — every channel operating in stars, supernovae, compact-object mergers, the early universe, and the interstellar medium — plus the observational and theoretical tools used to attribute abundance patterns to specific channels. Nuclear physics per se (reaction rates, nuclear structure) is treated only as needed; the companion domains 05_PHYSICAL_FOUNDATIONS and 23_PARTICLE_ASTROPHYSICS hold the deeper nuclear theory.

A key classification that runs through everything below:

- **Primary nucleosynthesis** — synthesis from the bulk isotopes of hydrogen and helium alone (H, 4He, trace D, 3He, 7Li). Primary products therefore have nearly constant abundance ratios to hydrogen at low metallicity (e.g., [α/Fe] ≈ const for metal-poor stars).
- **Secondary nucleosynthesis** — synthesis that requires pre-existing metals as seeds or catalysts (e.g., the CNO cycle needs carbon; s-process needs iron-peak seeds; spallation needs CNO targets). Secondary products scale approximately quadratically with metallicity, so their ratios to primary metals decline at low [Fe/H].
- **Primary vs. secondary is empirical, not absolute**: a process can be primary in one regime and effectively secondary in another (e.g., nitrogen at high metallicity is secondary; at very low metallicity, hot-bottom burning in AGB stars makes 14N primarily from H via CNO cycling of freshly made 12C).

## 2. Historical Origins

The idea that the elements were forged rather than eternal has deep roots, but the quantitative theory is a 20th-century achievement:

- **1920s–1930s — early stellar fusion.** Eddington (1920) and later Bethe & Critchfield proposed that stars are powered by nuclear fusion. Hans Bethe (1939) identified the pp-chain and CNO cycle as the solar energy source; Margaret Burbidge, Geoffrey Burbidge, William Fowler, and Fred Hoyle (B²FH, 1957, Reviews of Modern Physics 29, 547) organized all known nucleosynthesis into four processes — hydrogen burning (x), helium burning (α), s-process, and r-process — and demonstrated quantitatively that stars could produce essentially every element. Hoyle's 1953 prediction of a resonant 7.65 MeV state in 12C (the "Hoyle state") necessary for triple-alpha burning, confirmed experimentally in 1957, remains a canonical example of theory predicting nuclear structure.
- **1957 — stellar nucleosynthesis verified.** Cameron's independent synthesis (1957) and the discovery of technetium (Tc, Z=43, no stable isotopes) in red giant spectra — Merrill, 1952 — proved that elements heavier than iron were actively being made in stars *now*, since all Tc isotopes decay on timescales far shorter than stellar lifetimes.
- **1960s–70s — explosive nucleosynthesis.** Hoyle & Fowler and collaborators developed explosive Si/O burning; the decay chain 56Ni → 56Co → 56Fe was shown to power supernova light curves. Arnett's (1969) work formalized the relation between radioactive heating and SN luminosity; the SN 1987A light curve remains the definitive demonstration.
- **1982 — the s-process site.** Ulrich and collaborators identified thermally pulsing AGB stars (13C(α,n)16O neutron source) as the main s-process site; isotopic branchings (85Kr, 134Cs, 147Pm, 151Sm, 163Dy, 179Ta, 185W) now constrain neutron density and temperature in AGB interiors.
- **1990s–2010s — the r-process site debate.** Core-collapse supernovae with neutrino-driven winds were the leading candidate for decades; the neutron-star-merger paradigm gained strength through Galactic chemical evolution arguments (Th/Eu in metal-poor stars) and, decisively, through **GW170817** (2017), the first neutron-star merger detected in gravitational waves and electromagnetic radiation (AT2017gfo). Kilonova spectroscopy showed lanthanide-rich ejecta consistent with heavy r-process production [DIRECTLY OBSERVED; the quantitative r-process yield and whether all r-process events produce the full abundance pattern remain STRONGLY SUPPORTED INCOMPLETE / CONTESTED].
- **Modern synthesis.** Cosmological BBN codes, multi-zone galactic chemical evolution models, presolar-grain isotopic archaeology, and multi-messenger kilonova modeling now constrain yields channel by channel.

## 3. Fundamental Physical Principles

All nucleosynthesis reduces to a competition among a handful of physical ingredients:

1. **Nuclear binding energy and the valley of stability.** Fusion releases energy for nuclei lighter than 56Fe (per-nucleon binding peaks at 56Fe); beyond iron, energy is *absorbed*, so heavy elements require neutron or proton capture on existing seeds rather than fusion of light nuclei.
2. **Coulomb barriers.** Charged-particle reactions require high temperatures; heavier projectiles need progressively higher T. This is why hydrostatic burning proceeds in stages ordered by Coulomb barrier: pp (~10 MK), CNO (~15 MK), triple-alpha (~10^8 K), then C, Ne, O, Si burning at ~10^9 K.
3. **Neutron abundance and capture timescales.** Where neutrons are free, capture competes with β-decay. If capture is slower than β-decay (s-process), the path tracks the valley of stability and produces isotopes shielded from the r-process path. If capture is faster than β-decay (r-process), the path runs far neutron-rich of stability and, after freeze-out and β-decay back to stability, fills the neutron-rich isotopes of every element.
4. **Photodisintegration equilibrium.** At T ≳ 3–5 GK, γ-rays photodissociate nuclei; the composition approaches nuclear statistical equilibrium (NSE), and the products are set by binding energies and neutron/proton ratio — producing the iron-peak pattern in explosive burning.
5. **Weak interactions.** β-decays, electron captures, and neutrino interactions set the neutron/proton ratio (Ye, electron fraction) that determines which side of stability products land on.
6. **Timescales.** The outcome depends on the ratio of reaction timescale to expansion/cooling timescale: hydrostatic burning (days–millions of years), explosive burning (seconds), freeze-out (seconds–hours).
7. **Seed abundances.** s-, r-, p-processes all require pre-existing metals as seeds; their yields scale with metallicity, which is why heavy-element abundances track [Fe/H] in chemical-evolution models.

## 4. Mathematical Foundations

### 4.1 Reaction network equation

For isotope species i with abundance (mole fraction or number per baryon) Y_i, the evolution under a set of two-body reactions is

    dY_i/dt = Σ_{j,k} N_jk ρ N_A <σv>_{jk→i} Y_j Y_k
           − Σ_l N_il ρ N_A <σv>_{il} Y_i Y_l
           + β-decay terms

where ρ is mass density [g cm⁻³], N_A = 6.02214076×10²³ mol⁻¹, <σv> is the thermally averaged cross section [cm³ s⁻¹ mol⁻¹ conventionally], and N_jk accounts for identical-particle factors. [THEORETICALLY DERIVED; dimensionally consistent: ρ N_A <σv> Y_j Y_k has units s⁻¹ × Y_i.] Full networks for explosive burning contain 10³–10⁴ isotopes; hydrostatic burning is dominated by a few tens of reactions.

### 4.2 Neutron-capture steady flow (s-process)

In the classical s-process approximation, abundance flows along the stability valley such that, for a chain of isotopes,

    σ_A N_A ≈ const  (along an isotopic chain at s-process equilibrium)

where σ_A is the Maxwellian-averaged neutron-capture cross section and N_A the abundance. The local approximation σN = const predicts that small cross sections (magic neutron numbers N = 50, 82, 126) produce abundance peaks — directly explaining the solar s-process peaks at 88Sr/89Y/90Zr (N=50), 138Ba/139La (N=82), and 208Pb (N=126) [MULTI-OBSERVATION SUPPORTED]. The total neutron exposure is

    τ = ∫ v_T n_n dt   [units: mb⁻¹ or n cm⁻²]

with typical main-s-process exposures τ ≈ 0.15–0.3 mb⁻¹ at kT ≈ 8–30 keV in AGB 13C pockets; the weak s-process in massive stars uses τ ~ 0.1–0.3 mb⁻¹ at higher T. [THEORETICALLY DERIVED + OBSERVATIONALLY INFERRED from branchings.]

### 4.3 r-process conditions

A successful r-process requires neutron densities n_n ≳ 10²⁰–10²⁴ cm⁻³ so that neutron captures outpace β-decays (t_β / t_n < 1) along most of the path. The path runs ~15–30 neutrons beyond stability, terminating near the neutron drip line or fission cycling. After freeze-out, β-decays return nuclei to stability, feeding the observed pattern of heavy elements. The key environmental parameter is the **electron fraction** Ye ≈ (1 + n_n/n_p)⁻¹: Ye ≈ 0.1–0.4 gives heavy r-process; Ye ≳ 0.4 suppresses the heaviest nuclei. [THEORETICALLY DERIVED.]

### 4.4 Triple-alpha rate

The triple-alpha process proceeds through the Hoyle state (0₂⁺ of 12C at 7.654 MeV, Γ ≈ 8.5 eV). The effective rate (Fynbo et al. 2005, Nucl. Phys. A 758, 38) can be approximated:

    ε_3α ∝ ρ² Y_α³ T^{−2/3} exp(−Q/kT) × |M|²

with Q = 379.5 keV (the 8.78 MeV 12C level just above 3α threshold) and temperature sensitivity T^{30–40} around T ~ 1–2×10⁸ K — an extremely steep function, so helium ignition in degenerate cores is explosive (helium flash). [EXPERIMENTALLY ESTABLISHED rate; label EXPERIMENTALLY ESTABLISHED for the rate, THEORETICALLY DERIVED for stellar consequences.]

### 4.5 pp-chain and CNO energy generation

The pp-chain converts 4 ¹H → ⁴He + 2e⁺ + 2ν_e + 26.73 MeV (including annihilation), releasing ~6.7 MeV per proton pair equivalent; energy generation ε_pp ∝ ρ X² T⁴ (non-resonant weak reactions; weak T dependence, hence pp dominates below ~16–18 MK). The CNO cycle has a bottleneck at 14N(p,γ)15O with ε_CNO ∝ ρ X X_CNO T^{15–20}, dominating above ~18 MK; the total energy per 4 protons is 25.0 MeV. In the Sun (~15.7 MK), pp supplies ~99% and CNO ~1%; in hotter stars CNO dominates and its steep T dependence makes it a thermostat in massive stars. [EXPERIMENTALLY ESTABLISHED nuclear physics; solar neutrino fluxes DIRECTLY OBSERVED by SNO/Borexino.] Worked example: solar luminosity L☉ = 3.828×10³³ erg s⁻¹ requires ~4 protons per 26.7 MeV → ~9.4×10³⁷ protons s⁻¹ ≈ 1.6×10¹⁴ kg s⁻¹ of H burned; over 10 Gyr ≈ 1.5×10²⁴ kg ≈ 8% of the convective-zone H budget — consistent with the Sun's age [worked check].

### 4.6 GCE closure relations

Simple closed-box chemical evolution: for gas fraction f_g = M_gas/M_total, the metal mass fraction obeys

    Z = y ln(1/f_g)

with yield y (mass of metals returned per mass of stars formed, IMF-averaged). This predicts Z → ∞ as f_g → 0, which is why real models need outflows (galactic winds carrying metals out) or inflows of pristine gas: the "missing metals" problem [MULTI-OBSERVATION SUPPORTED]. Observed abundance ratios constrain time-integrated yields:

    <[X/Fe]>_stars = log10( ∫ IMF(m) y_X(m) SFR(t−τ_X) dt / ∫ IMF(m) y_Fe(m) SFR(t−τ_Fe) dt ) + offset

where τ_X, τ_Fe are delay times (stellar lifetime + explosion delay) and y are IMF-weighted yields. The [α/Fe] "knee" at [Fe/H] ≈ −1 marks the onset of Type Ia Fe on Gyr delay times [MULTI-OBSERVATION SUPPORTED; details CONTESTED at the ~0.1–0.2 dex level].

**Ingredients that matter in practice.** (i) *The IMF*: the Salpeter (1955), Kroupa (2001), and Chabrier (2003) initial mass functions differ mainly below ~1 M☉ and around the high-mass slope; because CCSN yields scale with the number of massive stars while AGB yields scale with intermediate-mass stars, IMF choice shifts predicted abundance ratios by ~0.1–0.2 dex — a leading systematic in GCE [MULTI-OBSERVATION SUPPORTED with model spread]. (ii) *Delay-time distributions*: SNe Ia explode on ~0.1–10 Gyr delays, NSM r-process events on merger timescales peaked at ~Gyr but with a prompt tail; these delays versus CCSN/AGB timescales produce the characteristic time-ordered enrichment sequence low-α (CCSN) → high-α plateau → declining [α/Fe] knee → s-process rise → r-process/rise of actinides [OBSERVATIONALLY INFERRED + THEORETICALLY DERIVED]. (iii) *Metallicity-dependent yields*: massive-star winds and rotation strongly enhance CNO-cycle products (14N), 13C, 17O, 18O and the weak s-process at low Z; AGB yields are strongly mass- and Z-dependent (hot-bottom burning efficiency, third-dredge-up depth). Modern yield libraries (FRUITY, Monash, KEPLER/KEPLER-based sets, NuGrid) therefore tabulate yields as functions of (M, Z, rotation) [STRONGLY SUPPORTED INCOMPLETE — yield tables remain a dominant uncertainty]. (iv) *Flows*: gas inflow of pristine material dilutes metals and can mimic secondary-like scaling; outflows preferentially remove metal-enriched gas (mass-loading factors η ~ 1–10 in dwarf galaxies) and flatten abundance gradients; radial migration in disks mixes populations and blurs abundance trends [MULTI-OBSERVATION SUPPORTED]. (v) *Stochasticity*: in low-mass systems a single SN or AGB star can dominate local enrichment — the "enrichment stochasticity" seen in ultra-faint dwarfs and the earliest halo stars [DIRECTLY OBSERVED in abundance scatter].

### 5. Physical Mechanisms — Channel by Channel

### 5.1 Big Bang nucleosynthesis (BBN)

BBN occurs between t ≈ 0.01 s and ~20 min after the Big Bang, as the universe cools through T ~ 1 MeV → ~30 keV. The neutron-to-proton ratio freezes out near T ~ 0.7–0.8 MeV at n/p ≈ 1/6–1/7 (later decaying to ~1/7 at nucleosynthesis onset) [EXPONENTIALLY well determined; DIRECTLY OBSERVED via primordial D and 4He]. The bottleneck is the absence of stable nuclei at A = 5 and A = 8: 4He + n → 5He (unbound, τ ~ 10⁻²¹ s), so essentially all neutrons end up in 4He, yielding a primordial mass fraction

    Y_p ≡ 4 n_He / n_b ≈ 0.247 ± 0.001  (Planck 2018: 0.2453 ± 0.0026 with BBN theory)

Predicted mass fractions (Planck + BBN theory, Coc et al. 2015/2020): 4He ~24.7%, D/H ~ (2.5–2.6)×10⁻⁵, 3He/H ~ (1.0)×10⁻⁵, 7Li/H ~ (5.5±0.4)×10⁻¹⁰, plus trace 6Li (10⁻¹⁴ level). **The lithium problem**: metal-poor halo stars (Spite plateau) show 7Li/H ≈ (1.6–2.0)×10⁻¹⁰ — a factor ~2–3 below BBN prediction [DIRECTLY OBSERVED discrepancy; resolution CONTESTED — candidates include stellar depletion, BBN physics extensions, or early-universe physics].

BBN produces **only** H, He, Li, Be-traces — no elements with A ≥ 12 in any significant amount. Everything heavier requires stars. Deuterium is particularly valuable: D is destroyed (never produced) in stars, so D/H measures the fraction of baryons that ever cycled through stars [OBSERVATIONALLY INFERRED].

**Reaction sequence and bottlenecks.** The chronology of BBN is set by the competition between the expansion rate H(t) and weak-interaction rates. Neutrons and protons interconvert via n ↔ p + e⁻ + ν̄ and p ↔ n + e⁺ + ν until T ~ 0.7–0.8 MeV (t ~ 1 s), freezing n/p ≈ 1/6 (before neutron decay lowers it to ~1/7 by nucleosynthesis onset at T ~ 0.1 MeV, t ~ 100 s). Deuterium cannot accumulate until T ~ 0.07–0.1 MeV (the "deuterium bottleneck") because photodissociation of the loosely bound D nucleus (B = 2.2 MeV) is efficient at higher T — the Universe must expand and cool until γ-photons on the Wien tail become too rare to break D apart. Once D forms, the network proceeds through D(p,γ)3He, D(d,n)3He, D(d,p)T, 3He(d,p)4He, T(d,n)4He, and 3He(α,γ)7Be → (electron capture) 7Li or (proton capture) 7Be(p,γ)8B → 8Be → 2α. 7Li is made almost entirely via electron capture on 7Be after nucleosynthesis proper ends — a subtlety that matters for the lithium problem because 7Be→7Li depends on late-time atomic physics. The final abundances are controlled almost entirely by the baryon-to-photon ratio η ≈ 6.1×10⁻¹⁰ (equivalently Ω_b h² ≈ 0.0224) and, at the percent level, by N_eff and nuclear reaction-rate uncertainties [THEORETICALLY DERIVED; EXPERIMENTALLY ESTABLISHED for the underlying cross sections].

### 5.2 Hydrostatic stellar burning

**pp-chain (M < ~1.3 M☉, T ≲ 18 MK).** p+p → d+e⁺+ν (pp-I, ~85% in Sun), 7Be electron capture (pp-II), or 7Be(p,γ)8B β-decay (pp-III, rare). Terminates in 4He. Primary products: 4He; trace D and 3He intermediate.

**CNO cycle (M ≳ 1.3 M☉, T ≳ 18 MK).** 12C(p,γ)13N(β⁺)13C(p,γ)14N(p,γ)15O(β⁺)15N(p,α)12C (CN cycle) plus the ON sub-cycle and hot-CNO variants. Net: 4p → 4He + 2e⁺ + 2ν + 25.0 MeV. 14N accumulates because its proton-capture cross section is slow — this is why CNO produces mostly nitrogen as the "ash". Secondary process (needs C/N/O seeds); at low metallicity 14N becomes quasi-primary when AGB hot-bottom burning or rotating massive stars produce fresh 12C and process it to 14N.

**Triple-alpha (helium burning, T ≳ 10⁸ K).** 4He + 4He ↔ 8Be (τ ~ 10⁻¹⁶ s); a third α captures on 8Be → 12C* → 12C + γ (Hoyle state). Followed by 12C(α,γ)16O. Products: 12C, 16O, and trace 22Ne via 14N(α,γ)18F(β⁺)18O(α,γ)22Ne. Primary — makes the bulk of cosmic carbon and a large fraction of oxygen. The 12C/16O ratio is set by the relative 12C(α,γ)16O rate, still uncertain at the ~10–15% level in some regimes [STRONGLY SUPPORTED INCOMPLETE].

**Carbon burning (T ≳ 8×10⁸ K, M ≳ 4–8 M☉ cores).** 12C+12C → 20Ne+α, 23Na+p, 24Mg; also 23Na(p,γ)24Mg channels. Produces Ne, Na, Mg.

**Neon burning (T ≳ 1.2×10⁹ K).** Photodisintegration 20Ne(γ,α)16O followed by 16O(α,γ)20Ne, 20Ne(α,γ)24Mg, and (α,p)/(p,γ) chains on Na-Mg. Net: 2 20Ne → 16O + 24Mg.

**Oxygen burning (T ≳ 1.5–2×10⁹ K).** 16O+16O → 28Si+α, 31P+p, 31S+γ; plus 16O+16O channels to 28Si+p+... Produces Si, P, S, Cl, Ar, K, Ca, and the Fe-peak via secondary reactions.

**Silicon burning (T ≳ 3×10⁹ K).** Quasi-equilibrium clusters: Si → S → Ar → Ca → Ti → Cr → Fe. Ends in nuclear statistical equilibrium (NSE) favoring 56Ni (Z=28, N=28, doubly magic-ish) — the most tightly bound nucleus per nucleon accessible at Ye ≈ 0.5. Explosive Si burning in CCSNe and hydrostatic Si burning in very massive stars both terminate at the iron peak.

**Systematics of hydrostatic burning.** Several patterns recur across the advanced stages. (i) *α-chains*: most products are α-nuclei (multiples of 4) because each stage ends in an (α,γ) or rearrangement that conserves nucleon groups of four — this is why O, Ne, Mg, Si, S, Ca, Ti are over-abundant relative to neighbors ("α-element enhancement"). (ii) *Neutron excess*: as the core burns, neutronization (electron captures on 22Ne, 24Mg, 27Al; weak interactions) drives Ye below 0.5, shifting products toward neutron-rich isotopes and explaining the isotopic diversity inside the Fe peak. (iii) *Odd-even staggering*: elements with odd atomic number are systematically under-abundant because their isotopes have lower binding energy per nucleon (pairing effect) — Na, P, Cl, K, Sc, V, Mn are all produced but suppressed relative to adjacent even-Z α-elements. (iv) *Ignition thresholds*: each stage requires roughly the temperature at which the Coulomb barrier for the key reaction is overcome, giving the characteristic ordering 10⁷ K (pp) → 10⁸ K (3α) → 10⁹ K (C/Ne) → 2–3×10⁹ K (O/Si) — and explaining why stars below ~8–10 M☉ never reach advanced stages and end as C-O white dwarfs rather than supernovae [MULTI-OBSERVATION SUPPORTED + THEORETICALLY DERIVED]. (v) *Hydrostatic vs. explosive*: identical reaction networks operate in both, but explosive burning at higher entropy and density produces α-rich freeze-out (more 44Ti, 48Cr, 64Zn, odd-Z isotopes) and different neutronization than the slow quasi-equilibrium of hydrostatic burning [STRONGLY SUPPORTED INCOMPLETE for quantitative split].

### 5.3 s-Process — slow neutron capture

The s-process builds elements along the valley of stability between Fe and Pb. Requirements: a neutron source and a seed distribution of iron-peak nuclei at ~solar proportions.

**Neutron sources:**
- 13C(α,n)16O — the dominant main-s-process source in low-mass AGB stars (1.5–4 M☉), operating in the 13C pocket formed by partial mixing of protons into the intershell after third dredge-up; T ≈ 0.9×10⁸ K, neutron densities ~10⁷–10⁸ cm⁻³, exposures τ ~ 0.15–0.3 mb⁻¹. Produces the main s-component: Sr, Y, Zr, Ba, La, Ce, Pb.
- 22Ne(α,n)25Mg — activated in more massive AGB stars (T ≈ 2.5–3×10⁸ K, n_n ~ 10¹⁰–10¹¹ cm⁻³); contributes the weak/main-s at high masses and some light s-nuclei (Sr-Y-Zr region, "light s-process").
- 13C(α,n) also in "hot" 13C pockets; branching nuclei (85Kr, 134Cs, 147Pm, 151Sm, 163Dy, 179Ta, 185W) encode n_n and T.

**Products:** roughly half of all nuclei with A > 90 are s-only — shielded from the r-process by stable isobars. Canonical s-only isotopes (Käppeler et al. 2011 review) include 86Kr, 87Rb, 88Sr, 89Y, 90Zr, 110Cd, 116Sn, 118Sn, 134Ba, 136Ba, 138Ba, 152Gd, 154Gd, 160Dy, 170Er, 186W, 208Pb. At the element level, the s-process dominates production for Sr, Y, Zr (light s-component) and Ba, La, Ce, Nd-region, and Pb (heavy s-component), with major contributions across 34 ≲ Z ≲ 83. AGB stars also make **primary** 12C (via triple-alpha in the He shell), 13C, 14N (CNO processing of dredged-up C/O), 22Ne, and 26Al (mainly via 25Mg(p,γ)26Al during H-shell burning; the live 26Al observed in the ISM also receives major input from massive-star winds and CCSNe). [MULTI-OBSERVATION SUPPORTED; the 13C-pocket mechanism remains STRONGLY SUPPORTED INCOMPLETE because it is calibrated, not derived from first principles.]

**Branch points as diagnostics.** Along the s-path there are nuclei where the neutron-capture rate and the β-decay rate are comparable — "branch points" (85Kr, 86Rb, 134Cs, 147Pm, 151Sm, 163Dy, 179Ta, 185W, 192Ir, 204Tl). Whether a nucleus captures another neutron or β-decays depends on n_n and T, so the final abundance ratio of the branch-point isotope to its daughter is a thermometer/densitometer for the s-process site. For example, the 147Pm/147Sm and 186Os/187Os-style systematics (and the branching at 134Cs controlling 134Ba/136Ba) constrain the main-s neutron density to ~10⁷–10⁸ cm⁻³ — consistent with 13C pockets but too low for 22Ne(α,n) in low-mass AGB stars, a strong argument that the two neutron sources operate in different mass regimes [MULTI-OBSERVATION SUPPORTED]. The branchings also mean the s-process path is not strictly along the valley of stability but makes small excursions toward more neutron-rich isotopes at high n_n, seeding later r-process-like flow in the heaviest regions [THEORETICALLY DERIVED].

**Weak s-process in massive stars:** during core He and C burning, 22Ne(α,n)25Mg supplies modest neutron exposures producing the light s-nuclei (A ≲ 90) and contributing to e.g. 63,65Cu, 64–70Zn region. [MULTI-OBSERVATION SUPPORTED.]

### 5.4 r-Process — rapid neutron capture

The r-process produces roughly half of all nuclei heavier than iron, including **all actinides** (Th, U, Pu) and the heaviest elements. The classic abundance pattern shows peaks at A ≈ 80 (waiting-point region near N=50), A ≈ 130 (N=82), and A ≈ 195 (N=126), plus fission recycling of material back to A ~ 130–140.

**Candidate sites (CONTESTED which dominates):**
1. **Neutron-star mergers (NSMs).** Dynamical ejecta (tidal tails, shocked interface) have Ye ~ 0.1–0.3 — ideal r-process conditions; post-merger disk winds add a broader Ye distribution. GW170817/AT2017gfo: kilonova light curve + spectra showed lanthanide-rich (red) then lanthanide-poor (blue) components, consistent with ~0.01–0.05 M☉ of r-process ejecta [DIRECTLY OBSERVED event; yield STRONGLY SUPPORTED INCOMPLETE]. GRB-associated kilonovae (GRB 130603B, GRB 211211A) corroborate [OBSERVATIONALLY INFERRED].
2. **Rare subclasses of core-collapse supernovae.** Magnetorotational (millisecond magnetar-driven) explosions and collapsar/jet-driven SNe can reach Ye ~ 0.2–0.5 and neutron densities sufficient for a "weak" or full r-process in polar ejecta; some produce only light r-process (Sr–Ag) while others reach actinides [STRONGLY SUPPORTED INCOMPLETE; probably needed to explain early-universe enrichment before NSM delay times and r-process-enhanced metal-poor stars].
3. **Neutrino-driven winds in ordinary CCSNe.** Decades of modeling give Ye ≳ 0.5 or insufficient neutron density for a robust r-process [CONTESTED as the dominant site; may contribute weak r-process].
4. **Exotic channels** — neutron-star–black-hole mergers, collapsar disks, black-hole accretion disks — contribute at some level [PRELIMINARY/SPECULATIVE].

**Evidence anchors:** the r-process-only isotope 153Eu in metal-poor stars tracks the r-process pattern; actinide-rich stars (e.g., CS 31082-001, HE 1523-0901, MR 2251-0842, J2038-0023) show Th/U/Eu ratios consistent with a universal-ish r-process pattern but with actinide "boosts" [DIRECTLY OBSERVED via high-resolution spectroscopy]. The 129I/182Hf ratio in the early solar system (now extinct; see §8) probes the last r-process input before Solar System formation. [The universality of the r-process pattern across events is MULTI-OBSERVATION SUPPORTED but not exact — actinide variations remain unexplained.]

**Waiting points, freeze-out, and fission recycling.** The r-process path is a staircase of (n,γ) captures interrupted by β-decays at "waiting-point" nuclei where the capture cross section drops or the β-decay lifetime is shorter than the capture interval. Near closed neutron shells (N = 50, 82, 126) capture cross sections plummet (small level densities), so material accumulates — producing the observed abundance peaks at A ≈ 80, 130, 195. When the neutron supply shuts off, the highly neutron-rich nuclei β-decay back toward stability on timescales of seconds to days; during freeze-out the relative flow through branchings and late neutron captures sets final isotopic ratios (e.g., the 195Pt/196Pt or 134Ba/136Ba systematics). In the heaviest reaches (A ≳ 240) neutron-induced and β-delayed fission recycle material back to A ~ 130–150 and A ~ 190–200, reshaping the pattern and setting the Th/U and actinide/lanthanide ratios. The resulting pattern is robust across many simulations: roughly solar-scaled r-process residuals from A ~ 120 to the actinides within factor ~2, with event-to-event scatter at the light end (A ≲ 100) where the "weak r-process" and charged-particle channels compete [MULTI-OBSERVATION SUPPORTED pattern; quantitative yield per event STRONGLY SUPPORTED INCOMPLETE].

### 5.5 p-Process and related proton-rich channels

The ~35 p-nuclei are the proton-rich isotopes shielded from both s- and r-process paths. The canonical p-nuclei list (Rauscher et al. 2013; Arcones & Thielemann 2023 review) includes: 74Se, 78Kr, 84Sr, 92Mo, 94Mo, 96Mo, 96Ru, 98Ru, 102Pd, 106Cd, 108Cd, 112Sn, 114Sn, 115Sn, 120Te, 124Xe, 126Xe, 130Ba, 132Ba, 144Sm, 146Sm, 156Dy, 158Dy, 162Er, 164Er, 168Yb, 174Hf, 180Ta(m), 190Pt, 192Pt, 196Hg, 203Tl — with 180W, 184Os, and 204Pb sometimes included in extended lists (status CONTESTED for those three). The **classical γ-process** — photodisintegration (γ,n)/(γ,p)/(γ,α) of pre-existing s- and r-seed nuclei in the O/Ne layers of massive stars at T ~ 2–3.5 GK — produces these in principle but systematically **underproduces the light p-nuclei (Mo–Ru region) and the rare-earth p-nuclei by factors of ~3–10** [CONTESTED/STRONGLY SUPPORTED INCOMPLETE: "the p-process problem"]. Supplementary channels now studied: the **ν-process** (neutrino spallation, e.g., 20Ne(ν,ν′p)19F — also the main 19F source; 138La, 180Ta via neutrino reactions), the **rp-process** on accreting neutron stars (can reach Sn–Te region), the **i-process** (intermediate neutron density ~10¹⁵ cm⁻³, candidate sites: rapidly accreting WDs, AGB + ingestion events, super-AGB), and proton captures in Type Ia/CCSN hot envelopes. Which channel dominates which p-nucleus is unresolved. [MULTI-OBSERVATION SUPPORTED that multiple channels contribute; site allocation UNKNOWN.]

### 5.6 rp-Process and related proton captures

The **rp-process** (rapid proton capture) operates on accreting neutron stars (and possibly in X-ray bursts) where hydrogen-rich material piles onto the surface and ignites degenerately. At T ~ 10⁹ K and densities ~10⁶ g cm⁻³, proton captures race β-decays (the mirror of the r-process), climbing the proton-rich side until it stalls at waiting-point nuclei near closed shells (notably 64Ge, 68Se, and the Sn–Te cycle near A ~ 100–110 where (p,γ)/(p,α) cycles bottleneck). Products terminate around A ~ 100–110 and do not reach the heavy p-nuclei in large quantities [MULTI-OBSERVATION SUPPORTED as the explanation of X-ray burst light curves; contribution to cosmic abundances PRELIMINARY]. The related **νp-process** (proton captures on neutron-rich nuclei during the ν-driven wind, with (n,p) converting back) can make some proton-rich isotopes in CCSNe [STRONGLY SUPPORTED INCOMPLETE]. The **i-process** (intermediate neutron-capture process) occupies the regime between s and r: neutron densities ~10¹³–10¹⁵ cm⁻³ — high enough to push matter off the stability valley but low enough to avoid full r-process freeze-out — producing a distinctive abundance pattern that can explain anomalies in post-AGB/RV Tauri stars, extreme He stars, and possibly some actinide-boost stars. Candidate i-process sites include rapidly accreting white dwarfs in symbiotic binaries, hydrogen ingestion events into He shells of super-AGB stars or low-metallicity AGB stars, and neutron-star accretion disk outflows [PRELIMINARY — site allocation CONTESTED; yield tables incomplete].

### 5.7 Explosive nucleosynthesis

Explosive burning occurs in the shock-heated layers of supernovae and in nova thermonuclear runaways:

- **Core-collapse supernovae (CCSNe).** Explosive Si/O/Ne/C burning processes the star's onion-skin structure. NSE at high entropy favors 56Ni (decaying to 56Fe — the observed iron-group abundance and the SN light-curve engine), plus 44Ti (observable γ-ray lines; e.g., Cassiopeia A, SN 1987A) and 48Cr/49Mn/52Fe short-lived species. Explosive O/Ne burning makes the α-elements: O, Ne, Mg, Si, S, Ar, Ca — the classic [α/Fe] enhancement of metal-poor stars [DIRECTLY OBSERVED abundance pattern; yields MULTI-OBSERVATION SUPPORTED]. Proton-rich freeze-out and α-rich freeze-out (low density, high entropy — favored in hypernovae/jet-driven explosions) produce the odd-Z and neutron-rich isotopes around 55Mn, 59Co, 64Zn, 64Ge region and enhance Zn relative to Fe [STRONGLY SUPPORTED INCOMPLETE; hypernova contribution CONTESTED].
- **Type Ia supernovae.** Thermonuclear disruption of C-O white dwarfs. Chandrasekhar-mass models burn to NSE at Ye ≈ 0.5 producing 56Ni (~0.5–0.8 M☉), plus stable Fe-peak isotopes: 54Fe, 58Ni, and neutron-rich species 57Fe, 62Ni. Sub-Chandrasekhar double-detonation and merger models produce different Mn/Cr/Ni ratios. SNe Ia are the dominant source of *stable* iron-peak nuclei in the solar mix and supply much of the galaxy's Mn and Ni; they are delayed (Gyr) relative to CCSNe — the origin of the [α/Fe] knee [MULTI-OBSERVATION SUPPORTED].
- **Classical novae.** Thermonuclear runaway on accreting WDs: TNR at T ~ 2–4×10⁸ K produces 13C, 15N, 17O, 18F (γ-ray emitters), 7Li (via 7Be transport — the "cosmic lithium" factory; Cameron & Fowler 1971 mechanism), 22Na (γ-ray line), and some heavy isotopes via the NeNa/MgAl cycles and possibly 26Al [MULTI-OBSERVATION SUPPORTED for isotopes; nova contribution to bulk abundances small except 7Li/15N debates].
- **Kilonovae / macronovae.** The radioactive decay of freshly synthesized r-process nuclei (heating from β-decays, fission, and α-decays) powers the thermal UV/optical/IR transient over days–weeks — the first direct electromagnetic confirmation of heavy-element synthesis in action [DIRECTLY OBSERVED, GW170817].
- **Pair-instability supernovae.** Very massive low-metallicity stars (M ≳ 140–260 M☉) undergo complete explosive disruption; they produce α-elements and some odd-Z nuclei but no compact remnant and no Fe-peak beyond what incomplete Si burning yields [PRELIMINARY — candidates identified spectroscopically; e.g., SN 2007bi-class events].
- **Stellar mergers / stellar collisions** contribute some nucleosynthesis (e.g., Thorne-Żytkow-like objects, R Coronae Borealis star mergers producing 18O/13C anomalies) [PRELIMINARY].

### 5.8 Cosmic-ray spallation

High-energy protons and α-particles (Galactic cosmic rays, GCRs, E ~ 100 MeV–TeV) collide with interstellar C, N, O (and heavier) nuclei and fragment them. Because the GCR flux is dominated by protons/α and the ISM by H/He with ~1% CNO, spallation of CNO produces the light elements **Li, Be, B** — the only significant astrophysical source of 9Be, 10B, and 11B (plus 6Li, 7Li additions) — and also contributes secondary Li-6, and minor contributions to odd-Z elements (Sc, V) and F [DIRECTLY OBSERVED via CR composition + meteorite isotope ratios]. The characteristic signature: Be/B ratio and 11B/10B ≈ 4 (≈ pure spallation value; some 10B from neutrino processes), and the steep rise of Be/B with [Fe/H] because spallation is secondary (∝ metallicity² in the simplest scaling) while Fe is primary. Energetic-particle irradiation in the early solar nebula adds a presolar component [MULTI-OBSERVATION SUPPORTED]. Note that cosmic-ray interactions also *produce* some D and 3He and destroy light nuclei; and spallation within supernova ejecta/WR winds contributes to 6Li and possibly 7Li [STRONGLY SUPPORTED INCOMPLETE details].

### 5.9 ν-Process (neutrino nucleosynthesis)

The enormous neutrino flux of a CCSN (~10⁵³ erg in ν of all flavors) drives neutral-current spallation and charged-current reactions on nuclei in the outer layers: 20Ne(ν,ν′p)19F is the leading 19F production channel; also 11B from 12C(ν,ν′p), 138La, 180Ta (the only stable Ta isotope, produced almost entirely by neutrinos), 7Li, and some odd-Z isotopes [MULTI-OBSERVATION SUPPORTED for 19F/138La/180Ta; yields depend on neutrino spectra — STRONGLY SUPPORTED INCOMPLETE].

### 5.10 Dust formation, survival, and destruction

Every element heavier than helium that ends up in a rocky planet or a biological molecule first has to pass through the dust phase in at least some environments. Dust is where nucleosynthetic yields are sorted by volatility: refractory elements (Ca, Al, Ti, Mg, Si, Fe — the "rocky" elements) condense into grains while volatiles (C, N, O in ices; H, noble gases) remain in gas or freeze onto grain surfaces later [MULTI-OBSERVATION SUPPORTED].

**Formation channels.**
- **AGB star winds.** The dominant source of interstellar dust. In O-rich AGB stars (C/O < 1) dust is silicate- and oxide-dominated (olivine/pyroxene stoichiometry Mg₂SiO₄–Fe₂SiO₄, plus corundum Al₂O₃ and spinel); in C-rich AGB stars (C/O > 1, after third dredge-up) carbon dust (amorphous carbon, graphite) and silicon carbide (SiC) dominate. AGB dust carries the star's freshly synthesized 12C and s-process isotopes into the ISM — this is exactly what makes mainstream presolar SiC grains identifiable as AGB products [DIRECTLY OBSERVED via infrared spectra of AGB stars and grain isotopes].
- **Core-collapse supernovae.** CCSNe produce dust in their ejecta (condensation of Si, O, C, Mg, Fe compounds in the cooling, mixed layers) and in post-shock interaction regions. Dust masses inferred from sub-mm emission in remnants (Cas A, SN 1987A, SN 1998S, SN 2003gd, the Crab) range from ~0.1 M☉ to ~1 M☉ per event [OBSERVATIONALLY INFERRED; values CONTESTED because cold-dust mass depends on assumed opacity and temperature]. Some models suggest CCSNe may dominate the early-universe dust budget at z ≳ 5 because AGB stars have not yet evolved [STRONGLY SUPPORTED INCOMPLETE].
- **Luminous blue variables, Wolf-Rayet stars, and red supergiant winds** contribute refractory dust, especially in star-forming regions.
- **The ISM itself** reprocesses dust: grain growth by accretion of heavy elements in dense clouds, shattering in shocks, and (re)formation in photodissociation regions.

**Dust as a nucleosynthesis archive.** Presolar grains in meteorites are literal stardust: SiC and oxide grains with anomalous C, N, Si, and s-process isotopic signatures identify their parent AGB stars; rare "X-grains" (SiC) carry 28Si and 44Ti excesses identifying supernova origins; nova grains carry 22Ne-enriched signatures. Mainstream grains sample the same AGB stars whose s-process yields the surface-abundance community studies — two independent windows on the same channel [DIRECTLY OBSERVED, experimentally established via NanoSIMS/SIMS on meteoritic grains].

**Destruction and the dust budget problem.** Supernova shocks, stellar winds, and hot-phase sputtering destroy grains on timescales ~10⁷–10⁸ yr in the diffuse ISM — comparable to or shorter than the injection timescale, so the observed ISM dust mass implies either efficient grain growth in dense clouds or additional survival channels [CONTESTED; the dust budget problem]. The refractory-element inventory locked in dust is invisible to optical/UV abundance studies; correcting for depletion (e.g., Jenkins 2009 depletion patterns) is essential when using ISM abundances as nucleosynthetic diagnostics [OBSERVATIONALLY INFERRED].

### 5.11 Isotopic abundances and fractionation

Elemental abundances give one number per species; isotopic abundances give a fingerprint. Three classes of isotope information matter for nucleosynthesis:

1. **Absolute solar-system isotopic composition.** The Lodders, Palme & Gail (2009) compilation and successor works give isotope ratios for essentially all stable nuclei in CI chondrites and the solar photosphere. Isotope ratios are far more robust than elemental abundances because they are immune to fractionation during solar-system formation and to measurement systematics [EXPERIMENTALLY ESTABLISHED].

2. **Nucleosynthetic isotope anomalies.** Small (parts-per-thousand to percent-level) deviations from solar ratios record the specific channels that made the material:
   - *s-process signatures* in mainstream SiC grains and some meteorite inclusions (enhanced 96,98Mo, deficits in r-only isotopes);
   - *r-process/rich anomalies* in CAIs and some chondrules (e.g., 50Ti, 54Cr, 62Ni excesses tied to iron-group supernova condensates);
   - *extinct radionuclide daughter products* — the anomalies left behind when 26Al, 53Mn, 60Fe, 146Sm, 182Hf, 129I, 244Pu, 247Cm decayed after incorporation into early solar-system solids. Because these half-lives are Myr–100 Myr, their presence/absence dates the interval between the last nucleosynthetic input and solidification (the CAI age, 4567.30 ± 0.16 Myr) [EXPERIMENTALLY ESTABLISHED].
   - *mass-independent fractionation* in oxygen isotopes of CAIs (Δ17O anomalies) records heterogeneous mixing of presolar carriers, not nucleosynthesis per se, but constrains the diversity of stellar sources feeding the protosolar cloud [MULTI-OBSERVATION SUPPORTED].

3. **Live and extinct radioactivity.** Isotopes with half-lives between ~10⁵ and ~10¹⁰ yr serve dual roles: 26Al (t½ = 0.717 Myr) and 60Fe (t½ = 2.6 Myr) are observed *live* in the ISM via γ-ray lines (1.809 MeV and 1.173/1.332 MeV; COMPTEL, INTEGRAL/SPI) and in meteorites/ice cores as extinct; longer-lived ones — 87Rb (4.9×10¹⁰ yr), 147Sm (1.06×10¹¹ yr), 176Lu (3.6×10¹⁰ yr), 187Re (4.3×10¹⁰ yr), 232Th (1.4×10¹⁰ yr), 235U (7.0×10⁸ yr), 238U (4.5×10⁹ yr), 244Pu (8.0×10⁷ yr) — provide radiometric clocks for stellar ages, galactic chemical evolution, and planet formation [EXPERIMENTALLY ESTABLISHED for the decay constants; astrophysical interpretation MULTI-OBSERVATION SUPPORTED]. The Th/U and U isotope ratios in metal-poor stars are direct probes of r-process universality and GCE delay times [OBSERVATIONALLY INFERRED].

**Fractionation caveats.** Chemical and physical fractionation in the ISM, stellar atmospheres, and instrument pipelines can mimic or mask small isotope effects; nucleosynthetic claims require mass-spectrometric precision (better than ~0.1‰) and careful reference to standards. In stellar spectroscopy, isotope ratios are measurable only for a few elements with resolved lines (e.g., 12C/13C in giants, 16O/18O in AGB stars, 24Mg/25Mg/26Mg in Al-rich stars) — and even then NLTE effects are a leading systematic [STRONGLY SUPPORTED INCOMPLETE for precision cosmochemistry].

### 5.12 Prebiotic and planetary relevance

The elements that make life possible are themselves nucleosynthetic products with specific, sometimes narrow, origins:

- **CHNOPS and the volatile budget.** Carbon (triple-alpha + AGB), nitrogen (CNO cycle + AGB hot-bottom burning), oxygen (He burning + O burning), phosphorus (weak s-process + O/Ne burning — P is underproduced relative to simple expectations, the so-called "phosphorus problem" [CONTESTED]), and sulfur (O/Si burning) are all required in bulk for biochemistry. The cosmic C/O ratio — set by the 12C(α,γ)16O rate — controls whether planet-forming material is carbon-rich (carbides, organics) or oxygen-rich (silicates, water) and hence which prebiotic chemistry pathway dominates [MULTI-OBSERVATION SUPPORTED].
- **Trace bioessential metals.** Fe (redox catalysis, heme), Zn (enzyme catalysis), Cu, Mo (nitrogenase cofactor), Ni, Co, Mn, Se are all explosive/late-stage products; their bulk delivery to planets is tied to the Fe-peak inventory and s-process yields of the natal molecular cloud's generation of stars [MULTI-OBSERVATION SUPPORTED].
- **Isotopic fingerprints in the early solar system.** Extinct 26Al and 60Fe provided short-lived heating that drove parent-body differentiation, dehydration, and possibly aqueous alteration — setting the thermal and redox environment in which prebiotic chemistry ran [MULTI-OBSERVATION SUPPORTED]. The presence of live 26Al requires a nearby massive star or an unusually efficient Galactic background [CONTESTED whether a single nearby SN triggered the solar system's formation].
- **D/H and water.** The deuterium abundance of Earth and comets is a fossil of where the water condensed: D/H ≈ 1.5–3×10⁻⁴ in comets/terrestrial oceans vs ~2.6×10⁻⁵ primordial — the enrichment reflects ISM chemistry and thermal processing rather than nucleosynthesis (D is only BBN + spallation), but it links planetary water to the nucleosynthetic inventory [OBSERVATIONALLY INFERRED].
- **Radioactive heat engines.** 40K, 232Th, 235U, 238U, and extinct-but-once-present 26Al/60Fe drive planetary differentiation, mantle convection, and dynamo generation; the long-term heat budget of rocky planets is literally a function of nucleosynthetic yields [MULTI-OBSERVATION SUPPORTED].
- **Iodine, bromine, and the CHNOPS-adjacent set.** I (r-process) and Br are needed for thyroid chemistry in animals; their abundances track r-process yields of the Sun's birth cloud — an indirect way in which kilonovae in the Milky Way's history reached terrestrial biology [OBSERVATIONALLY INFERRED; SPECULATIVE as a causal claim beyond the chemical chain].

## 6. Classification Systems

**By process:** BBN (A ≤ 7); hydrogen burning (→ 4He); helium burning (→ 12C, 16O, 22Ne); advanced hydrostatic burning C→Si (→ Ne through Fe peak); explosive burning (→ α-elements + Fe peak); s-process (A ~ 56–209 along stability); r-process (neutron-rich side, A ~ 70–260); p-process (proton-rich isotopes); rp-process (proton-rich, A ≲ 110); i-process (intermediate, A ≲ 140); ν-process (specific isotopes: 19F, 138La, 180Ta, 11B, 7Li); spallation (Li–B + rare isotopes); cosmic-ray primary spallation products.

**By site:** primordial plasma; main-sequence stars; red giants/AGB; massive-star cores (pre-SN); CCSNe; SNe Ia; novae; NS mergers; rare/magnetar SNe; accreting neutron stars (bursts); stellar mergers; the ISM (spallation, dust processing).

**By abundance pattern role:** α-elements (O–Ca, even-Z, hydrostatic+explosive); odd-Z light elements (Na, Al, P, Cl, K, Sc — partly primary, partly explosive); Fe-peak (Cr–Zn — hydrostatic Si + explosive + SNe Ia + weak s); light s-elements (Sr–Zr); heavy s-elements (Ba–Pb); r-process elements (Eu–Lu peak + actinides); p-nuclei (specific isotopes); H/He/Li/Be/B (BBN + spallation + stellar).

**By timescale/metallcity:** BBN products exist at [Fe/H] → −∞ with fixed ratios; primary stellar products appear at lowest [Fe/H] with flat ratios; secondary products rise steeply with metallicity; s-process requires prior Fe seeds (delayed ~Gyr); r-process in NSMs delayed by merger timescales; p-process requires s+r seeds (high-Z only).

## 7. Observational Evidence

- **BBN:** primordial D/H from quasar absorption systems (D/H ≈ 2.5×10⁻⁵); 4He mass fraction from H II regions + CMB (Planck Y_p = 0.2453±0.0026); 7Li from metal-poor turnoff stars (Spite plateau). [DIRECTLY OBSERVED.]
- **Stellar burning:** solar neutrino fluxes (SNO, Super-K, Borexino) confirm pp-chain branching; helioseismology confirms solar structure; surface abundances of red giants show CNO-processed material (low 12C/13C, N enhancements) and s-process enhancements (Ba, La overabundances in AGB stars, Tc lines proving ongoing nucleosynthesis). [DIRECTLY OBSERVED.]
- **Explosive nucleosynthesis:** SN light curves powered by 56Ni→56Co→56Fe decay (SN 1987A definitive; γ-ray lines of 56Co detected by SMM/INTEGRAL-era instruments); 44Ti γ-ray lines (68, 78, 1157 keV) mapped in Cas A by NuSTAR/INTEGRAL; late-time nebular spectra of SNe showing Fe-peak/α-element ratios; SN Ia spectra (Si II λ6355 etc.) + light-curve widths constraining 56Ni masses. [DIRECTLY OBSERVED.]
- **s-process:** branchings + isotopic ratios in presolar SiC/X grains from AGB stars (measured in meteorites — mainstream grains carry s-process signatures); spectroscopic Ba/La ratios in AGB and post-AGB stars; Tc detection (Merrill 1952; later many red giants). [DIRECTLY OBSERVED.]
- **r-process:** metal-poor-star abundances (Sneden, Cayrel, Christlieb groups; high-resolution VLT/Keck/UVES spectra); actinide abundances (Th, U via UV lines); GW170817 kilonova spectra (Sr I line at ~1 μm reported; lanthanide opacities); future: gravitational-wave standard sirens + kilonova yields. [DIRECTLY OBSERVED.]
- **Spallation:** meteoritic 9Be/10B/11B isotope ratios; the Be vs [Fe/H] slope ≈ linear in log (secondary behavior); CR composition measured by AMS-02, PAMELA, ACE; 10Be in ice cores as a CR-proxy. [DIRECTLY OBSERVED.]
- **ν-process:** 26Al 1.8 MeV γ-ray line mapped by COMPTEL/INTEGRAL/SPI (live 26Al in the ISM); 60Fe 1.17/1.33 MeV lines (INTEGRAL/SPI; also 60Fe in deep-sea sediments and ferromanganese crusts as live+extinct signature); 44Ti lines; 22Na/26Al in novae (γ-ray line detections remain PRELIMINARY). [DIRECTLY OBSERVED where cited; several nova γ lines remain PRELIMINARY.]

## 8. Experimental Methods and Instrumentation

- **Nuclear physics:** accelerator measurements of (p,γ), (α,γ), (n,γ), and inverse reactions at deep-underground facilities (LUNA — Laboratory for Underground Nuclear Astrophysics, Gran Sasso — for 3α, 14N(p,γ), CNO bottleneck reactions) to suppress cosmic-ray background; storage rings (CSR, ESR) for unstable beams; radioactive beam facilities (FRIB, FAIR, RIBF, GANIL/SPIRAL2) for r-process waiting points; indirect methods (Coulomb dissociation, surrogate reactions, transfer) for exotic nuclei; Hauser-Feshbach statistical models fill gaps.
- **Meteorite/nuclear-archaeology mass spectrometry:** secondary-ion mass spectrometry (SIMS) and resonant ionization MS on presolar SiC/oxide grains and CAIs; extinct radionuclide chronometry (26Al–26Mg, 53Mn–53Cr, 182Hf–182W, 129I–129Xe, 244Pu–244Cm, 60Fe–60Ni, 146Sm–142Nd, 247Cm–235U) giving formation intervals and last nucleosynthetic input times before Solar System formation (CAI age 4567.30 ± 0.16 Myr). [EXPERIMENTALLY ESTABLISHED.]
- **Stellar spectroscopy:** high-resolution echelle spectrographs (UVES/VLT, HIRES/Keck, GALAH, APOGEE, Gaia-ESO, GHOST, future ELT/ANDES) measuring thousands of lines for detailed abundances incl. actinides; Tc line at 4238/4262/4297 Å as an s-process clock.
- **Nuclear γ-ray astronomy:** INTEGRAL/SPI (all-sky 26Al, 60Fe maps), COMPTEL, NuSTAR (44Ti), Fermi/GBM (GRB/kilonova prompt), future e-ASTROGAM/COSI.
- **Multi-messenger:** LIGO/Virgo/KAGRA for NSM triggers; JWST + VLT/GRAVITY+ for kilonova spectroscopy (Sr, lanthanides); DECam/ZTF/LSST for kilonova searches.
- **BBN probes:** Keck/HIRES, VLT/UVES quasar D/H; SDSS/Planck CMB.
- **Cosmic rays:** AMS-02 (ISS), CALET, DAMPE, PAMELA, ACE-CRIS, balloon payloads (SuperTIGER, CREAM) measuring isotopic composition of Li–Ni.

## 9. Theoretical Models

- **Stellar evolution codes:** MESA, GENEC, KEPLER, FRANEC — full nucleosynthesis networks coupled to structure; provide hydrostatic and (via parameterized explosions) explosive yields. Uncertainties: 12C(α,γ)16O, 22Ne(α,n), 13C-pocket calibration, convection boundaries.
- **Explosive nucleosynthesis:** parameterized piston/thermal-bomb models + multi-D neutrino-driven explosion models; NSE codes; α-rich freeze-out networks.
- **r-process networks:** SkyNet, WinNet, PRISM, NETGEN — 5000+ isotopes to drip line; sensitivity studies show yields dominated by nuclear masses, β-decay rates, fission fragments near A ~ 130–150 and A ~ 195.
- **GCE models:** one-zone analytic models → multi-zone (Vincenzo et al.), hydrodynamic cosmological simulations with on-the-fly chemistry (EAGLE, IllustrisTNG, FIRE, NIHAO), and semi-analytic "chemical tagging" models; key inputs IMF (Kroupa/Chabrier/Salpeter — systematic ~0.1–0.2 dex), stellar lifetimes, yields, inflow/outflow prescriptions, and delay-time distributions for SNe Ia.
- **BBN codes:** PArthENoPE, PRyMordial — standard BBN with up-to-date nuclear rates; predicted abundances as functions of Ω_b h² and N_eff.
- **Spallation models:** GALPROP/DRAGON for CR propagation; analytic cross-section fits (W03/Gen93 parameterizations of Read & Viola systematics); presolar-irradiation models for the early solar system.

## 10. Important Discoveries

- **Hoyle state (1953 predicted; 1957 confirmed)** — triple-alpha requires a resonance at 7.65 MeV; Fred Hoyle's prediction and its experimental confirmation is a landmark of theory-experiment interplay. [DIRECTLY OBSERVED.] 
- **Technetium in red giants (Merrill 1952)** — first direct proof of ongoing nucleosynthesis in stars; all Tc isotopes are unstable, so detection meant live synthesis. [DIRECTLY OBSERVED.]
- **B²FH 1957** — organized the field: x (H burning), α (He burning), s, r processes; established stars as the element factories. [Historical fact.]
- **Solar neutrinos (1968–2002)** — Davis's deficit, resolved by SNO's neutral-current measurement (2001–2002), confirmed the pp-chain and neutrino oscillations simultaneously. [DIRECTLY OBSERVED.]
- **SN 1987A light curve + 56Co γ lines** — demonstrated radioactive decay powering and validated explosive nucleosynthesis yields. [DIRECTLY OBSERVED.]
- **Presolar grains in meteorites** — SiC X/A/B grains carry isotopic signatures of individual AGB stars and supernovae, letting us read stellar yields grain-by-grain. [DIRECTLY OBSERVED.]
- **Extinct radionuclides in meteorites** — 26Al, 60Fe, 53Mn, 182Hf, 129I, 247Cm, 244Pu systematics date the last nucleosynthetic events before the Sun's birth and show live radioactivity was present in the protosolar nebula. [EXPERIMENTALLY ESTABLISHED.]
- **GW170817 / AT2017gfo (2017)** — first multimessenger NSM; kilonova spectra + light curve confirmed r-process ejecta and gave the first direct empirical anchor for kilonova yields. [DIRECTLY OBSERVED.]
- **Live 26Al and 60Fe γ-ray mapping** — COMPTEL/INTEGRAL/SPI showed recent massive-star/SN activity in the Galaxy and demonstrated that freshly synthesized isotopes circulate in the ISM on Myr timescales. [DIRECTLY OBSERVED.]

## 11. Major Scientific Contributors

- **Fred Hoyle** — triple-alpha/Hoyle state prediction; B²FH synthesis paper; stellar evolution.
- **William A. Fowler** — Caltech nuclear astrophysics laboratory; measured key reaction rates (14N(p,γ), 12C(α,γ), triple-alpha); Nobel Prize 1983 (with Chandrasekhar) for stellar nucleosynthesis theory.
- **E. Margaret Burbidge & Geoffrey Burbidge** — B²FH; s-process/r-process theory, quasar abundances.
- **Al Cameron** — independent 1957 synthesis; 13C(α,n) neutron source; nova/Cameron-Fowler 7Li mechanism.
- **Hans Bethe** — pp-chain and CNO cycle (1939); Nobel 1967.
- **David Arnett** — explosive nucleosynthesis, supernova theory, NSE.
- **Stan Woosley, Frank Timmes, Sam Fuller** — modern yields, GCE, weak s-process.
- **Ken'ichi Nomoto** — SNe Ia models, GCE.
- **Maria Lugaro, Brad Gibson** — AGB s-process and GCE.
- **Chris Sneden, John Cowan, Rebecca Surman, Anna Frebel, Ian Roederer** — r-process observations in metal-poor stars.
- **Daniel Kasen, Brian Metzger, Luke Roberts, Rodrigo Fernandez** — kilonova/r-process modeling.
- **Karl-Ludwig Kratz & Maurice Arnould** — s-process branchings and branch-point systematics.
- **E. Margaret Burbidge** — co-discovered quasar/AGN abundances and early GCE ideas.
- **David Schramm & Gary Steigman** — BBN theory and light-element nucleosynthesis.
- **Brian Fields** — Li/Be/B and light-element nucleosynthesis (Fields 2011 review).

## 12. Important Objects and Systems

- **The Sun** — pp+CNO burning; helioseismic + neutrino verification of hydrostatic burning.
- **SN 1987A** — CCSN in LMC; 56Co γ-lines, 44Ti, light curve; nearest modern CCSN.
- **Cas A (G111.7-2.1)** — young Galactic SNR; 44Ti γ mapping; reverse-shock dust.
- **GW170817 / AT2017gfo** — NSM + kilonova; r-process anchor.
- **GRB 130603B, GRB 211211A** — kilonova candidates in long/short GRBs.
- **Metal-poor halo stars** — CS 31082-001, HE 1523-0901, BD +17°3248, HD 122563, HD 140283, J2038-0023, MR 2251-0842 — r-process and actinide laboratories.
- **AGB stars** — e.g., RX Leporis, IRAS 06500-0013 (post-AGB), presolar-grain parent stars.
- **Novae** — V1974 Cyg (1992), V382 Vel, V339 Del, V959 Mon (γ-line searches).
- **CI chondrites / CAIs / presolar grains** — solar-system nucleosynthetic archive; FUN/CAI isotopic anomalies.
- **H II regions & damped Lyman-α systems** — primordial/near-primordial abundance probes.

## 13. Representative Case Studies

1. **Triple-alpha and the origin of carbon.** Without the Hoyle-state resonance, essentially no carbon would be made in stars and carbon-based chemistry would not exist. The 7.65 MeV level (Jπ = 0⁺, width ~8.5 eV) enables 8Be + α → 12C* → 12C + γ; the subsequent 12C(α,γ)16O rate sets the C/O ratio that controls later burning and dust chemistry. [EXPERIMENTALLY ESTABLISHED + THEORETICALLY DERIVED.]
2. **AGB s-process and the main component.** A 2 M☉ solar-metallicity AGB star undergoes ~10–20 thermal pulses; each dredges He-burning products (12C, 16O) to the surface and exposes 13C pockets to α-capture neutrons. The σN ≈ const rule plus branchings reproduces the solar main s-process pattern (Sr–Pb) to ~10–20%. Tc lines in the same stars prove live s-processing. [MULTI-OBSERVATION SUPPORTED; 13C-pocket mechanism calibrated not ab initio.]
3. **GW170817 kilonova.** BNS merger at 40 Mpc; ejecta ~0.01–0.05 M☉ with Ye distribution producing blue (lanthanide-poor, early) and red (lanthanide-rich, late) components; Sr detected; total r-process yield ≈ one solar r-process inventory per ~few×10³–10⁴ mergers per galaxy per Myr — consistent with GCE requirements [DIRECTLY OBSERVED + MODEL-DEPENDENT yield.]
4. **The solar r-process pattern and actinides.** Metal-poor stars preserve an r-process abundance pattern that matches scaled solar r-process residuals for Z ≥ 56 within ~0.1–0.3 dex, but actinide ratios (Th/Eu, U/Th) vary star-to-star — either multiple r-sites with different Ye/fission recycling or late-time variations in the last r-event [DIRECTLY OBSERVED variation; site allocation CONTESTED.]
5. **Extinct 26Al and live 26Al.** CAIs show 26Al/27Al ≈ 5×10⁻⁵ at formation → live 26Al (t½ = 0.717 Myr) was present; the isotope is produced mainly by massive stars via 25Mg(p,γ)26Al during H-shell burning, with additional contributions from Wolf-Rayet winds, AGB stars, and CCSNe. [DIRECTLY OBSERVED + EXPERIMENTALLY ESTABLISHED production channel; contribution fractions CONTESTED.]
6. **Solar Li problem.** BBN predicts 7Li/H ≈ 5.5×10⁻¹⁰; the Spite plateau gives ~1.7–2×10⁻¹⁰ uniformly across hundreds of metal-poor stars — too uniform for standard stellar depletion; candidates: pre-main-sequence depletion, BBN nuclear-rate shifts, or nonstandard early-universe physics (e.g., late-decaying particles) [CONTESTED.]

## 14. Current Research

i-Process nucleosynthesis and its site(s); fission cycling and actinide production in r-process; the p-process problem and alternative p-channels (νp, rp, i-process); weak r-process vs main r-process division; GCE yield calibration with multi-zone models; 3D supernova explosion models and their nucleosynthetic yields; 12C(α,γ)16O rate; 13C-pocket physics in AGB; radioactive isotopes as GCE clocks (129I, 182Hf, 247Cm, 244Pu vs GCE); live ISM radioactivity (60Fe, 26Al, 41Ca); isotopic abundance measurements in exoplanet atmospheres (future JWST/ELT); prebiotic delivery (see §15).

## 15. Competing Theories and Uncertainties

- **r-process site:** NSM-only vs NSM+rare-SN mix vs collapsar/magnetar channels — currently the field favors NSMs as the dominant heavy-r source with a rare-SN subclass contributing early/actinide-boosted events, but the quantitative mix is unconstrained. [CONTESTED.]
- **p-process:** classical γ-process underproduces light p-nuclei → new channels (i-process, rp, νp, proton-ingestion) actively investigated. [STRONGLY SUPPORTED INCOMPLETE.]
- **Lithium problem:** stellar depletion vs BBN physics — unresolved; both sides presented; evidence status CONTESTED.
- **s-process site details:** 13C-pocket formation (partial mixing, rotation, magnetic fields) is calibrated empirically; first-principles predictions vary by factors of a few. [STRONGLY SUPPORTED INCOMPLETE.]
- **Light-element isotopes:** 6Li in metal-poor stars (some detections may be 6Li/7Li ≈ 0.05 — pre-Galactic or cosmic-ray origin debated); 9Be evolution; B isotope ratios vs ν-process contributions. [CONTESTED details.]
- **GCE systematics:** IMF choice, outflow mass-loading, radial migration, and yield tables shift predicted [X/Fe] tracks by 0.1–0.3 dex; "chemical tagging" relies on yield fidelity. [MULTI-OBSERVATION SUPPORTED with model spread.]
- **Fe-peak origin:** exact split between hydrostatic Si burning, explosive Si burning, SNe Ia, and weak s-process for each Fe-peak isotope remains uncertain at ~20–50% level. [STRONGLY SUPPORTED INCOMPLETE.]

## 16. Unsolved Problems

- Which sites produce the actinides and whether r-process yields are universal.
- The astrophysical site(s) of the i-process.
- The origin of the p-nuclei (which process dominates which isotope).
- The resolution of the cosmological lithium problem.
- First-principles prediction of AGB neutron exposures (13C pocket).
- The early-universe r-process enrichment timescale (how metal-poor stars got r-rich so early — delay-time problem).
- Exact production of 7Li (BBN vs cosmic rays vs novae vs AGB Cameron-Fowler) as function of metallicity.
- Role of magnetars/jet-driven SNe and collapsar disks in heavy-element synthesis.
- Isotopic abundances of exoplanet host-star material as nucleosynthetic probes.
- Whether the weak r-process and main r-process share sites.

## 17. Interdisciplinary Relationships

Nucleosynthesis links: nuclear physics (cross sections, masses, decay rates — 05_PHYSICAL_FOUNDATIONS, 23_PARTICLE_ASTROPHYSICS), stellar evolution (13_STELLAR_ASTROPHYSICS, 14_STELLAR_EVOLUTION_AND_DEATH), compact objects and mergers (15_COMPACT_OBJECTS, 24_GRAVITATIONAL_WAVES, 25_TRANSIENT_ASTRONOMY), ISM and astrochemistry (16_INTERSTELLAR_MEDIUM, 26_ASTROCHEMISTRY — see cosmic_elemental_abundances.md, isotopic_abundances.md, chemical_evolution_of_galaxies.md there), galactic archaeology (37_MILKY_WAY_ARCHIVE, GCE), planetary science (delivery of volatiles vs refractories — 10/11), astrobiology (CHNOPS + P/S budgets, isotopic biosignature considerations — 27_ASTROBIOLOGY), and cosmology (BBN + CMB baryon density — 20_COSMOLOGY).

## 18. Future Research Directions

i-process site identification via abundance signatures in post-AGB/RV Tauri stars; direct r-process yield constraints from more kilonovae (Rubin/LSST era); live-radioactivity γ-ray mapping improvements (e-ASTROGAM); isotopic measurements in presolar grains and meteorites (NanoSIMS, atom probe); high-resolution actinide spectroscopy with ELT/ANDES; neutron-capture cross-section measurements at rare-isotope facilities; GCE models coupled to cosmological simulations; isotopic characterization of exoplanet atmospheres and host-star pollution by engulfed planets.

## 19. Comprehensive Synthesis

The elements are a layered archive. The first layer — hydrogen, helium, and trace lithium — was written in the first three minutes of cosmic history and is verified to ~1% by BBN theory matched to CMB and quasar absorption. The second layer — carbon through iron — was written in stars over billions of years: quiescent pp/CNO burning made helium and (via CNO) nitrogen; triple-alpha made carbon and oxygen; advanced burning in massive stars and explosive burning in supernovae made the α-elements and iron-peak nuclei that dominate rocky-planet chemistry. The third layer — elements heavier than iron — was written by neutron capture: slow capture along stability in AGB stars made roughly half of them (the s-process, with characteristic magic-number peaks); rapid capture far from stability in neutron-rich ejecta made the rest (the r-process, now empirically tied to neutron-star mergers via GW170817 plus a possible rare-SN subclass); and proton-rich isotopes required special channels (γ-process, ν-process, rp/i/νp variants). A fourth thin layer — lithium, beryllium, boron, fluorine, and exotic isotopes like 26Al — was written by cosmic rays, neutrinos, novae, and stellar flares. Galactic chemical evolution mixes and dilutes these yields: metal-poor stars preserve nearly pure CCSNe signatures ([α/Fe] high, r-process variations star-to-star), while the solar neighborhood shows the delayed SNe Ia contribution flattening [α/Fe] and enriching Mn, Ni, Cr, Fe. Dust grains condense from AGB winds and SN ejecta, sequestering refractory elements and preserving presolar isotopic memories in meteorites; shocks and photodissociation destroy and reform them. Finally, the inventory of radioactive nuclei (26Al, 60Fe, 53Mn, 129I, 182Hf, 244Pu, 247Cm, 146Sm) acts as clocks recording the last nucleosynthetic events before the Sun's birth. Every element in your body heavier than helium — the carbon in your proteins, the calcium in your bones, the iron in your blood, the zinc in your enzymes — was made in a star that lived and died before the Sun formed; the hydrogen and most of the helium are primordial. The table in `element_origins.csv` compresses this layered history into per-element assignments, and the contested frontiers — the r-process site mix, the p-process problem, the lithium problem, the i-process site, and first-principles AGB neutron exposures — mark where the archive is still being written.

## 20. Bibliography

*(Representative; prefer ADS/NASA ADS for full retrieval.)*

**Books / reviews:**
- Burbidge, E. M., Burbidge, G. R., Fowler, W. A., & Hoyle, F. 1957, Rev. Mod. Phys. 29, 547 — "Synthesis of the Elements in Stars" (original B²FH paper).
- Arnett, W. D. 1996, *Supernovae and Nucleosynthesis* (Princeton Univ. Press).
- Rolfs & Rodney 1988, *Cauldrons in the Cosmos* (Univ. of Chicago Press) — nuclear astrophysics.
- Arcones & Thielemann 2023, A&ARv 31, 1 — review of p/r/i process nucleosynthesis [verify exact volume/pages].
- Cowan, Sneden & Lawler 2021, ARAA 59, 1 — origin of the heaviest elements (r-process review).
- Iliadis 2007, *Nuclear Physics of Stars* (Wiley).

**Original / key papers:**
- Hoyle 1954, ApJS 1, 121 — triple-alpha/Hoyle state argument.
- Fowler, Caughlan & Zimmerman 1967, ARAA 5, 525 — thermonuclear reaction rates.
- Cameron 1957, PASP 69, 201; Cameron 1982 Ap&SS 82, 123 — 13C(α,n) s-process source.
- Ulrich 1973, in *Exploring the Universe* — AGB s-process site.
- Käppeler, Gallino & Bisterzo 2011, Rev. Mod. Phys. 83, 157 — s-process review.
- Arnould, Goriely & Takahashi 2007, Phys. Rep. 450, 97 — r-process review.
- Woosley, Heger & Weaver 2002, RvMP 74, 1015 — supernova nucleosynthesis yields.
- Travaglio et al. 2004, ApJ 601, 864 — GCE with AGB+SNe yields.
- Molaro et al. / Cyburt, Fields & Olive 2016, Rev. Mod. Phys. 88, 015004 — BBN review.
- Fields 2011, ARAA 49, 119 — light-element nucleosynthesis (Li/Be/B) review.
- Prantzos 2012, A&A Rev. 20, 67 — chemical evolution review.
- Smartt 2009, ARAA 47, 63; Janka 2012, ARNPS 62, 407 — CCSN theory.
- Thielemann et al. 1986 ApJ 309, 102; Nomoto, Thielemann & Yokoi 1984 ApJ 286, 644 — SNe Ia yields.
- Metzger 2019/2020 reviews — kilonovae (ARA&A or Living Rev).
- Abbott et al. 2017, PRL 119, 161101 — GW170817 discovery; Cowperthwaite et al. 2017 ApJL 848, L17 — AT2017gfo; Smartt et al. 2017 Nature 551, 75 — kilonova spectra.
- Clayton 1983, *Principles of Stellar Evolution and Nucleosynthesis* (Univ. of Chicago Press).

**Data / archives:**
- Planck 2018 results (A&A 641, A6) — CMB baryon density + Y_p.
- Lodders, Palme & Gail 2009, Landolt-Börnstein VI/4B — solar system abundances.
- Asplund et al. 2009, ARAA 47, 481 — solar photospheric abundances.
- Fields, Olive & Yeh 2020, J. Phys. G 47, 054001 — BBN review (alternative to Cyburt et al. 2016).
- JINA REACLIB database (Rauscher & Thielemann) — reaction rates.
- STARLIB (Sallaska et al. 2013, ApJS 207, 18) — thermonuclear rates.
- KADoNiS (Dillmann et al.) — neutron-capture cross sections.
- NSCL/FRIB evaluation of r-process nuclear data.

**Mark [UNVERIFIED] where uncertain** — none intentionally fabricated; consult ADS before citing page numbers in downstream use.

## 21. Glossary

- **BBN:** Big Bang nucleosynthesis — element production in the first ~20 minutes.
- **s-process:** slow neutron capture along stability valley.
- **r-process:** rapid neutron capture far from stability.
- **p-process:** proton-rich isotope production (γ-process + variants).
- **rp-process:** rapid proton capture on accreting neutron stars.
- **i-process:** intermediate neutron density (~10¹³–10¹⁵ cm⁻³) capture.
- **ν-process:** neutrino-induced nucleosynthesis.
- **NSE:** nuclear statistical equilibrium.
- **α-rich freeze-out:** explosive regime producing excess α-nuclei/odd-Z.
- **σN rule:** s-process equilibrium abundance ∝ 1/cross section.
- **13C pocket:** proton-ingested region in AGB intershell hosting the main s-process.
- **Waiting point:** neutron-rich isotope where (n,γ) stalls pending β-decay in r-process.
- **Kilonova/macronova:** radioactive-powered transient from merger ejecta.
- **Presolar grain:** dust grain predating the Sun, carrying stellar isotopic signatures.
- **Extinct radionuclide:** short-lived nucleus present at Solar System formation, now decayed (26Al, 60Fe, 53Mn, 129I, 182Hf, 244Pu, 247Cm, 146Sm).
- **Spallation:** fragmentation of heavy nuclei by energetic particles.
- **GCE:** galactic chemical evolution.
- **[X/Fe], [Fe/H]:** logarithmic abundance ratios (dex).
- **Metallicity (Z):** mass fraction of elements heavier than He.
- **IMF:** initial mass function of stars.
- **Ye:** electron fraction = n_p/(n_p+n_n) in nuclear matter.

## 22. Equation and Symbol Index

- dY_i/dt reaction network (§4.1): Y_i abundance; ρ g cm⁻³; N_A; <σv> cm³ mol⁻¹ s⁻¹.
- σ_A N_A ≈ const (§4.2): s-process equilibrium; σ in mbarn; τ = ∫v_T n_n dt [mb⁻¹].
- Y_p ≈ 0.247 (§5.1): primordial 4He mass fraction.
- ε_pp ∝ ρX²T⁴; ε_CNO ∝ ρ X X_CNO T^15–20 (§4.5).
- Triple-α T^{30–40} sensitivity, Q = 379.5 keV, E_x(Hoyle) = 7.654 MeV, Γ = 8.5 eV (§4.4).
- Z = y ln(1/f_g) closed-box GCE (§4.6).
- [X/Fe] = log10(N_X/N_Fe)_star − log10(N_X/N_Fe)_sun (§1).
- 56Ni→56Co→56Fe decay chain t½: 6.075 d / 77.2 d powering SN light curves (§5.7).
- 26Al t½ = 0.717 Myr; 60Fe t½ = 2.6 Myr; 44Ti t½ = 60 yr (γ-ray chronometers).

## 23. Suggested Further Study

Read B²FH 1957 in original; Clayton's textbook for stellar structure; Iliadis for nuclear physics; Cowan et al. 2021 ARAA for r-process; Käppeler et al. 2011 RMP for s-process; Fields 2011 ARAA for light elements; Prantzos 2012 A&ARv for GCE; companion corpus files 26_ASTROCHEMISTRY/cosmic_elemental_abundances.md, isotopic_abundances.md, chemical_evolution_of_galaxies.md; and element_origins.csv in this directory for per-element assignments.
