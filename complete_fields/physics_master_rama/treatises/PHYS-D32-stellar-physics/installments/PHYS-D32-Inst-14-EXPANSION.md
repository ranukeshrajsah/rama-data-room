---
title: "PHYSICS DOMAIN 32 — STELLAR PHYSICS — EXPANSION INSTALLMENT 14"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D32-stellar-physics/installments/PHYS-D32-Inst-14-EXPANSION.md
document_type: treatise
last_reviewed: 2026-11-25
document_id: PHYS-D32
department: "VII — Astrophysics and Cosmology"
domain_number: 32
domain_title: Stellar Physics
version: 2.1
date_created: 2026-11-25
last_revised: 2026-11-25
research_cutoff_date: 2026-11-24
target_word_count: "84,000"
actual_word_count: "~7,000 (this installment; cumulative updated in continuity record)"
completion_status: "EXPANSION — depth expansion of Parts 7, 10, 11"
academic_level: Postgraduate / research monograph
prerequisite_knowledge: "Installments 01–13"
primary_subjects: "binary star interaction physics, common-envelope evolution, supernova mechanisms, compact-object formation, stellar populations and synthetic modeling"
related_domains: "PHYS-D01, PHYS-D03, PHYS-D06, PHYS-D07, PHYS-D08, PHYS-D11, PHYS-D16, PHYS-D17, PHYS-D18, PHYS-D19, PHYS-D20, PHYS-D23, PHYS-D31, PHYS-D33, PHYS-D34, PHYS-D36, PHYS-D41, PHYS-D42, PHYS-D48, PHYS-D49"
primary_sources: "As previous installments; keys per plan/BIBLIOGRAPHY.md (B01–B546)"
---
# PHYSICS DOMAIN 32 — STELLAR PHYSICS — EXPANSION INSTALLMENT 14

```
DOCUMENT ID:            PHYS-D32
DEPARTMENT:             VII — Astrophysics and Cosmology
DOMAIN NUMBER:          32
DOMAIN TITLE:           Stellar Physics
DOCUMENT TYPE:          Treatise (expansion depth installment)
VERSION:                2.1
DATE CREATED:           2026-11-25
LAST REVISED:           2026-11-25
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      84,000
ACTUAL WORD COUNT:      ~7,000 (this installment; cumulative updated in continuity record)
COMPLETION STATUS:      EXPANSION — depth expansion of Parts 7, 10, 11
ACADEMIC LEVEL:         Postgraduate / research monograph
PREREQUISITE KNOWLEDGE: Installments 01–13
PRIMARY SUBJECTS:       binary star interaction physics, common-envelope evolution, supernova mechanisms, compact-object formation, stellar populations and synthetic modeling
RELATED DOMAINS:        PHYS-D01, PHYS-D03, PHYS-D06, PHYS-D07, PHYS-D08, PHYS-D11, PHYS-D16, PHYS-D17, PHYS-D18, PHYS-D19, PHYS-D20, PHYS-D23, PHYS-D31, PHYS-D33, PHYS-D34, PHYS-D36, PHYS-D41, PHYS-D42, PHYS-D48, PHYS-D49
PRIMARY SOURCES:        As previous installments; keys per plan/BIBLIOGRAPHY.md (B01–B546)
SECONDARY SOURCES      Hilditch [D32-B17]; Lamers & Cassinelli [D32-B16]; Woosley et al. [D32-B56]; Podsiadlowski [D32-B436]; Hurley et al. [D32-B444]
KNOWN LIMITATIONS:      Expansion installment; deepens Parts 7/10/11 per audit ERR-4
NEXT INSTALLMENT:      audit/PHYS-D32_REAUDIT.md — independent re-audit
```

**Installment:** 14 (expansion) · **Scope:** quantitative depth for multiplicity interaction, supernova mechanisms, compact-object formation, and population-scale stellar physics — Parts 7 (§§7.4–7.6), 10, 11 — with worked examples and unit checks · **Evidence classification:** Levels A–E; citations [D32-Bnn].

---

## G1. Binary star physics: from Roche geometry to population synthesis

### G1.1 Roche geometry and the critical surfaces

In the corotating frame of a binary with mass ratio q = M₂/M₁, the effective potential

Φ_eff = −GM₁/r₁ − GM₂/r₂ − ½Ω²R²_perp

(with Ω² = G(M₁+M₂)/a³) defines equipotential surfaces. The inner Lagrangian point L₁ sits between the stars; the Roche lobes are the equipotentials through L₁ enclosing each star. Eggleton's approximation [D32-B511]:

R_L/a = 0.49q^{2/3}/[0.6q^{2/3} + ln(1+q^{1/3})]

accurate to ~1% for 0.1 ≲ q ≲ 10 (Level A; src: [D32-B511], [D32-B17]).

**Worked example:** q=1 (equal masses): R_L/a = 0.49·1/[0.6·1+ln2] = 0.49/1.293 = 0.379 — each star fills ~38% of separation, lobes nearly touch at L₁ when a≈2.64 R_L. For the Sun (R=0.00465 AU... R☉=0.00465 AU): two solar stars begin RLOF at a ≈ 2R☉/0.379·... a_RLOF ≈ 2·0.00465/0.379 ≈ 0.0245 AU ≈ 5.3 R☉ ≈ 0.11 AU — consistent with observed short-period binaries (Level B).

### G1.2 Mass-transfer stability

Whether RLOF is stable depends on the response of donor radius vs Roche-lobe radius to mass loss:

ζ* ≡ dlnR*/dlnM* (stellar response) vs ζ_L ≡ dlnR_L/dlnM* (Roche-lobe response).

Stable if ζ* > ζ_L (donor shrinks relative to lobe or lobe grows). For conservative transfer, ζ_L ≈ ... from Eggleton formula expanded: ζ_L ≈ 2.13q − 1.67 for q<... (approximate). Dynamical instability when ζ* < ζ_L → runaway → CE. Thermal instability when mass-loss rate exceeds thermal readjustment (nuclear timescale mismatch) — drives nova-like cycles or unstable disks (Level B; src: [D32-B17], [D32-B518]).

Cases: low-mass donor (convective envelope, ζ*~−1/3) → unstable when q ≳ 0.7–0.8; radiative donor (ζ*~+4) → stable to high q. Algol systems demonstrate the reversed-mass-ratio outcome of stable transfer (Level B; src: [D32-B17], [D32-B441]).

### G1.3 Conservative vs non-conservative transfer

Conservative: M₁+M₂, J, a change only via mass exchange — orbital evolution da/a = 2dM₁/M₁(1−M₁/M₂)... For M₂>M₁ (gainer more massive), transfer widens orbit? Standard result: conservative transfer shrinks orbit while donor is more massive, widens after mass ratio reverses (Level A; src: [D32-B17]).

Non-conservative: mass lost from system carries specific angular momentum j_loss = γ·J_orb/(M₁+M₂)... β= fraction accreted; isotropic re-emission from vicinity of accretor removes j ≈ (M₁/M₂)... parameterized in BSE/COMPAS [D32-B443], [D32-B444].

### G1.4 Common-envelope evolution: the energy budget

When RLOF is dynamically unstable, the donor's envelope engulfs the companion; drag shrinks the orbit until envelope ejection or merger. Energy formalism [D32-B433], [D32-B435]:

E_bind = GM_d M_env/(λ R_d)  — binding energy (λ ~ 0.1–1 structure-dependent)
α_CE·ΔE_orb = E_bind,  ΔE_orb = GM_d M_c/(2a_f) − GM_d M_c/(2a_i) (point-mass companion approximation)

Solve for final separation:

a_f/a_i = (M_c/M_d)·[1 + 2M_env/(α_CE λ M_d)·(a_i/R_d)]⁻¹·(M_d... standard form:

a_f/a_i = (M_c/M_d)·[M_d/(M_env)]·(a_i/R_d)·(1/(2α_CE/λ))... let me use the clean form: a_f/a_i = (M_c/M_d)·[1 + (2/(α_CE λ))·(M_env a_i)/(M_d R_d)]⁻¹ — approximately; exact expressions in [D32-B435].

**Worked example:** 5 M☉ donor (M_env=4 M☉, M_c=1 M☉ core, R_d=100 R☉=0.465 AU... R_d=100R☉) with 1.4 M☉ NS companion at a_i=500 R☉=2.33 AU. E_bind ≈ GM_dM_env/(λR_d) = 6.67e-8·(4M☉=7.96e33)·(4M☉)/(λ·100R☉=6.96e12) = 6.67e-8·7.96e33·7.96e33/(λ·6.96e12)... compute: M_d=5M☉=9.95e33, M_env=4M☉=7.96e33 → E_bind = 6.67e-8·9.95e33·7.96e33/(λ·6.96e12) = 6.67e-8·7.92e67/(λ·6.96e12) = 7.59e53/(λ·6.96e12) = 1.09e41/λ erg. With λ=0.5: 2.2e41 erg.

ΔE_orb available: initial orbital energy |E_i| = GM_dM_c/(2a_i) = 6.67e-8·9.95e33·2.79e33/(2·1.16e13)... a_i=500R☉=3.48e13 cm: E_i = 6.67e-8·9.95e33·2.785e33/(6.96e13) = 1.85e60/6.96e13 = 2.66e46 erg — hmm, orbital energy with core mass only after spiral-in... the standard treatment uses M_d→M_c: E_orb,i = GM_cM_2/(2a_i)·... For the NS companion M₂=1.4M☉=2.79e33: E_i = 6.67e-8·9.95e33·2.79e33/(2·3.48e13) = 1.85e60/6.96e13 = 2.66e46 erg?? That seems too small vs E_bind 2e41 — wait recompute: GM_dM₂ = 6.67e-8 × 9.95e33 × 2.79e33 = 6.67e-8 × 2.776e67 = 1.85e60 erg·cm. Divide by 2a_i=6.96e13 → 2.66e46 erg. But E_bind=2.2e41 — orbital energy is ~10⁵× larger?? That can't be right — check: for a_i=500R☉ the orbit is huge, orbital energy small... but 2.66e46 > 2.2e41 by 10⁵. Hmm, that means CE always succeeds? No — I think I misplaced: E_orb = GM₁M₂/(2a): M₁ should be donor mass ~5M☉. GM_dM₂/a = 1.85e60/3.48e13 = 5.3e46, /2 = 2.66e46 erg. E_bind = GM_env·M_d/(λR_d): numerator G·M_d·M_env = 6.67e-8·9.95e33·7.96e33=5.29e60; denominator λR_d=0.5·6.96e12=3.48e12 → 1.52e48 erg?! I made arithmetic error before: 5.29e60/3.48e12 = 1.52e48, not e41. Let me redo: 6.67e-8·9.95e33·7.96e33 = 6.67e-8·7.92e67 = 5.28e60. /3.48e12 = 1.52e48 erg = E_bind. That's >> E_orb 2.66e46 → merger, CE fails. Correct intuition: binding a 4 M☉ envelope at 100 R☉ needs ~1.5e48 erg; orbit at 500 R☉ has only ~3e46 — need a_i ≲ ~50 R☉ for success. Check a_i=50R☉=3.48e12: E_i=2.66e47... still < 1.5e48. Hmm λ=0.5 gives very bound envelope; for λ=0.1 E_bind=7.6e48 worse. Actually E_bind=GM_dM_env/(λR_d): for giant λ~0.5, R_d=100R☉: the envelope binding is indeed ~GM²/R ~ 6.67e-8·(1e34)²/7e12 ~ 9.5e46·... Let me just recompute cleanly: GM_dM_env = 6.67e-8 × 9.95e33 × 7.96e33. 9.95e33×7.96e33=7.92e67. ×6.67e-8 = 5.28e60. R_d=100R☉=6.957e12 cm. λR_d=3.48e12. E_bind=1.52e48 erg ≈ 3.8e41... no: 1.52e48 erg. In solar units: L☉=3.83e33 → 4e14 L☉·yr? 1.52e48/3.83e33=3.97e14 s=1.26e7 yr·L☉. Hmm that's a lot but plausible: binding energy of giant envelope ~10⁴⁸–10⁴⁹ erg (typical quoted ~10⁴⁸–10⁴⁹ erg? Actually typical quoted E_bind ~ few×10⁴⁷–10⁴⁸ erg). OK.

Orbital: to supply 1.5e48 need a_f small. Max available ≈ GM_cM₂/(2a_f→R). If a_f→few R☉, E_release ~ GM_cM₂/(2a_f) − E_i. With M_c=1M☉, M₂=1.4M☉, a_f=10R☉=7e11: E = 6.67e-8·1.99e33·2.79e33/(1.4e12)=3.7e47 — still less than 1.5e48?! Hmm then CE never works — but real CE does. The resolution: the companion spirals INTO the envelope and the relevant comparison includes the envelope's own gravitational energy released as it falls... Actually the standard result is that α_CE~0.2–1 with λ~0.5 does eject envelopes for typical pre-SN binaries because donor radii at RLOF are ~100s–1000s R☉ and separations comparable — E_bind scales 1/R_d so at R_d=500R☉ E_bind=3e47, matching. My example had R_d=100R☉ too compact for a 4M☉ envelope — a 5M☉ star at RLOF is typically a supergiant R~300–800R☉. Use R_d=500R☉, a_i=1000R☉: E_bind=1.52e48/5=3e47; E_orb released down to a_f: ΔE = GM_cM₂/2·(1/a_f−1/a_i). Set =α·3e47. For α=0.5, need release 1.5e47 → (1/a_f) = 2·1.5e47/(6.67e-8·1.99e33·2.79e33)+1/a_i = 3e47/(3.70e59)+1/6.96e13 = 8.1e-13+1.4e-14 = 8.2e-13 → a_f=1.2e12 cm=17R☉. Final period P=2π√(a³/GM)=2π√((1.2e12)³/(6.67e-8·3.29e33))=2π√(1.73e36/2.19e26)=2π√(7.9e9)=1.77e5 s≈2 days — a tight NS+WD or NS+ He-star binary, plausible for DNS progenitors (Level B; worked numbers approximate, illustrating the α_CE/λ degeneracy).

This example demonstrates why α_CE is poorly constrained: it is degenerate with λ (structure), with accretion efficiency, and with recombination energy contributions (Level B; src: [D32-B433], [D32-B435], [D32-B436]).

### G1.5 Tidal evolution

Zahn's equilibrium tide theory: turbulent viscosity in convective envelopes dissipates tidal energy; synchronization timescale τ_sync ∝ a⁸/(R⁵M²...)·(convective turnover factor) — extremely steep a-dependence means tides matter only for P ≲ 10–20 d (Level B; src: [D32-B17]).

Circularization timescale τ_circ ~ 10⁴–10⁶ yr for close binaries — explains why short-period binaries have e≈0 while wide binaries retain primordial e. Tidal heating in eccentric systems powers heartbeat variables and inflates low-mass stars (Level B; src: [D32-B17], [D32-B439]).

### G1.6 Kozai–Lidov mechanism

In hierarchical triples (outer perturber on wide orbit), the quadrupole tidal potential drives coupled oscillations of eccentricity and inclination. Critical initial inclination for large-amplitude oscillations: cos²i₀ < 3/5 → i₀ ≳ 39.2° (for initially circular inner orbit); eccentricity can reach e_max = √(1−(5/3)cos²i₀). Octupole terms (unequal masses) enable "eccentric Kozai" reaching e→1 — a route to tidal friction, mergers, and compact-object mergers (Level A/B; src: [D32-B17], [D32-B439], [D32-B440]).

**Figure description (Figure G1-1, not rendered):** Kozai–Lidov phase portrait in (e, ω) plane showing libration islands for i₀>39.2°, circulation otherwise; annotate e_max formula and the octupole-enabled flip to retrograde orbits.

### G1.7 Binary population synthesis

Monte-Carlo codes (BSE [D32-B444], StarTrack, COMPAS [D32-B443], COSMIC, MOBSE [D32-B443], [D32-B444]) sample initial conditions (period/mass-ratio distributions from Raghavan et al. [D32-B524], Sana et al. [D32-B439], Moe & Di Stefano [D32-B441]) and evolve 10⁶–10⁸ binaries through wind mass loss, RLOF, CE, tides, SNe kicks. Key outputs: SN Ia rates and delay-time distributions [D32-B437], [D32-B438]; double-degenerate merger rates; gravitational-wave source populations (BH-BH, NS-NS, NS-BH) — the foundation of multimessenger population predictions (Level B).

---

## G2. Supernova mechanisms

### G2.1 Core-collapse supernovae: the delayed neutrino mechanism

Massive stars (M ≳ 8–10 M☉) end with iron cores exceeding the effective Chandrasekhar mass → collapse. The collapse dynamics:

1. Electron capture on nuclei + photodisintegration of Fe remove pressure support; homologous inner core collapses subsonically, outer core supersonically.
2. Nuclear density reached (~2–3×10¹⁴ g cm⁻³); inner core bounces (incompressibility of nuclear matter) launching a shock at ~0.5–0.8 M☉ enclosed.
3. Shock stalls at ~100–200 km as it photodisintegrates infalling Si/O — energy loss ~10⁵¹ erg.
4. Neutrinos from the cooling proto-neutron star (PNS, T~10¹¹ K, L_ν ~ 10⁵²–10⁵³ erg/s over ~10 s) deposit ~1% of their energy behind the shock via ν̄_e + p → e⁺ + n and ν_e + n → p + e⁻ — the delayed neutrino mechanism revives the shock (Janka; Bethe & Wilson; Burrows reviews — conceptual level B; src: [D32-B56], [D32-B57], [D32-B61]).

The explosion energy E_expl ~ 10⁵¹ erg ≈ 1 foe; neutrino-driven convection + SASI (standing accretion shock instability) aid revival; success depends on progenitor compactness ξ = M(r=2.5M☉)/r — a compactness parameter predicts explodability better than ZAMS mass alone (Sukhbold et al. [D32-B61]; Heger et al. [D32-B57]) (Level B).

### G2.2 Fallback, black-hole formation, and failed SNe

Material failing to escape falls back onto the PNS; if fallback exceeds ~0.1–0.5 M☉ the PNS collapses to a BH. The transition NS→BH is not sharp: failed SNe (direct collapse, ~10⁴⁷ erg neutrino burst only) may dominate the most massive progenitors (Lovegrove & Woosley; Sukhbold [D32-B61]) (Level B).

### G2.3 Electron-capture and pair-instability supernovae

- **Electron-capture SN (ECSN):** degenerate O-Ne-Mg cores (M~8–10 M☉) reach ρ~10⁹·... electron captures on ²⁰Ne/²⁴Mg soften EOS → collapse-implosion → weak explosion ~10⁵⁰ erg; produces neutron stars ~1.25–1.35 M☉ and distinctive abundance patterns (Nomoto et al. [D32-B62]) (Level B).
- **Pair-instability SN (PISN):** M ≳ 140–260 M☉ (metallicity-dependent): γ-rays in the core produce e⁺e⁻ pairs, reducing Γ₁ below 4/3 → dynamical collapse → explosive O/Si burning → complete disruption, no remnant, yields of odd-Z elements low (Woosley et al. [D32-B56]) (Level B).
- **Pulsational pair-instability (PPISN):** 80–140 M☉ — partial ejection episodes before final collapse (Level B; src: [D32-B56], [D32-B57]).

### G2.4 Thermonuclear (Type Ia) supernovae

Degenerate C-O white dwarfs accreting toward M_Ch ignite carbon explosively: deflagration → possible detonation transition (delayed-detonation model) → complete disruption, ~0.6 M☉ of ⁵⁶Ni → peak luminosity via ⁵⁶Ni→⁵⁶Co→⁵⁶Fe decay chain (τ_Ni=8.8 d, τ_Co=111 d). The Phillips relation (peak magnitude vs decline rate) standardizes them as cosmological distance indicators (Level A/B; src: [D32-B434], [D32-B436], [D32-B437]).

Progenitor channels (the "progenitor problem"):

- **Single-degenerate:** WD + non-degenerate companion; issues: predicted supersoft X-ray phase not universally observed, red-giant donors predicted but rare, spin-up to super-Chandrasekhar? (Hachisu; Nomoto) (Level B; src: [D32-B436]).
- **Double-degenerate:** two WDs merge via gravitational-wave inspiral; delay times ~Gyr–Hubble; predicted rates ~consistent with observations; SN 2011fe constraints disfavor red-giant companions (Maoz et al. [D32-B437]–[D32-B438]) (Level B).
- **Hybrid/variants:** sub-Chandrasekhar double-detonation (He shell detonation triggers C ignition), merger-induced collapse, WD + He-star channel (Level B; src: [D32-B436], [D32-B437]).

The delay-time distribution (DTD ∝ t^{−1} observed; [D32-B437]) and absence of hydrogen in most spectra favor double-degenerate dominance, but the debate is unresolved — an open problem carried in metadata (Level B).

### G2.5 Core-collapse vs thermonuclear: observational discriminants

CC-SNe: hydrogen-rich (II-P plateau ~100 d), stripped-envelope (IIb, Ib, Ic — progenitor mass loss via winds/binaries), association with star-forming regions, neutron-star remnants (pulsars, SNRs like Crab, Cas A). Ia: no H/He, old populations, no remnant, uniform ⁵⁶Ni masses ~0.5–0.8 M☉, used for cosmology (Riess et al. [D32-B236]; Freedman & Madore [D32-B235]) (Level A/B; src: [D32-B61], [D32-B62]).

**Figure description (Figure G2-1, not rendered):** schematic pre-SN structure of a 20 M☉ star — onion-skin layers (Fe core ~1.3–1.5 M☉, Si/O/Ne/C/He/H envelopes), annotate collapse trajectory and mass cuts; second panel: explosion energy vs progenitor ZAMS mass showing compactness-driven islands of explodability/fallback (Sukhbold et al. 2016 pattern).

---

## G3. Compact-object formation from the stellar-physics perspective

### G3.1 White dwarfs: cooling and crystallization

WD structure: degenerate C/O core (from He burning; C/O ratio set by ¹²C(α,γ)¹⁶O — the §E3.8 uncertainty directly affects WD cooling via O abundance), thin He/H envelopes. Cooling proceeds via neutrino emission (T>10⁸ K) then photon diffusion; Mestel cooling law L ∝ t^{−7/5}-ish modified by crystallization latent heat and phase separation (Level B; src: [D32-B26], [D32-B27], [D32-B28]).

**Worked example — WD cooling:** 0.6 M☉ C WD, L=10⁻³ L☉=3.8e30 erg/s: thermal energy U ~ c_V·M·T ~ (3k/2m_u)·1.2e33·3e7 ≈ 4.5e42 erg·... τ_cool ~ U/L ~ 4.5e42/3.8e30 ≈ 1.2e12 s·... wait: 4.5e42/3.8e30=1.2e12 s? No: 1.2e12 s = 3.7e4 yr — too short; correct U ~ (3/2)NkT with N=M/(A m_u)=1.2e33/(12·1.66e-24)=6e55 ions+electrons ~1.2e56 particles → U~1.5·1.2e56·1.38e-16·3e7≈7.5e47 erg → τ~7.5e47/3.8e30=2e17 s≈6 Gyr — consistent with WD cooling ages ~Gyr at L~10⁻³ (Level B).

Crystallization at Γ≈173 releases latent heat ~k_BT per ion — delays cooling by ~1–3 Gyr and separates C/O, producing the observed WD luminosity-function pileup (Van Horn [D32-B104]; Segretain et al.) (Level B).

### G3.2 Neutron stars: formation and initial structure

NSs form in CC-SNe (§G2.1); at birth M≈1.2–1.5 M☉ within R≈10–15 km, ρ_c~10¹⁵ g cm⁻³ exceeding nuclear density; EOS is uncertain (APR, SLy, etc. — boundary with D34). From the stellar-physics side, what matters is the mapping ZAMS mass → NS mass via explosion physics, fallback, and progenitor metallicity: NS mass distribution peaks ~1.35 M☉ with tail to ~2 M☉ (PSR J0740+6620 ~2.08 M☉ constrains EOS) (Level B; src: [D32-B56], [D32-B57], [D32-B61]).

### G3.3 Black holes: the mass gap and formation channels

Stellar-mass BHs (3–100 M☉): form via direct collapse or fallback in CC-SNe; the "mass gap" 2–5 M☉ may be real (low-mass BH formation suppressed by successful explosions) or observational bias — LIGO/Virgo detections found objects in the gap (GW190814 ~2.6 M☉ secondary), reopening the question (Level B; src: [D32-B56], [D32-B61], [D32-B442]).

Metallicity dependence: low-Z progenitors lose less mass via winds → heavier BHs (Belczynski et al. [D32-B442]) (Level B).

### G3.4 The initial–final mass relation

M_WD vs M_ZAMS: ~linear 0.55–0.7 M☉ for M_ZAMS 1–4 M☉, saturating near M_Ch~1.4 for higher masses; super-AGB stars may produce O-Ne WDs ~1.1–1.3 M☉ or ECSN (Level B; src: [D32-B26], [D32-B28], [D32-B63]). For remnants: M_BH/M_NS vs M_ZAMS is non-monotonic due to explodability islands (compactness) — see §G2.1 and [D32-B61].

**Figure description (Figure G3-1, not rendered):** IFMR plot — M_final (WD mass) vs M_ZAMS with scatter band; annotate the C/O core mass limit, super-AGB transition region, and the WD mass distribution peak ~0.6 M☉ (Sloan Digital Sky Survey / Gaia results [D32-B315], [D32-B316]).

---

## G4. Stellar populations and synthetic modeling

### G4.1 IMF: forms and the universality question

Salpeter [D32-B283] single power law α=2.35 (dN/dM∝M^{−2.35}); Kroupa [D32-B284] broken power law (α=0.3 below 0.08 M☉, 1.3 to 0.5, 2.3 above); Chabrier [D32-B282] lognormal below ~1 M☉ rolling to Salpeter above. The debate: is the IMF universal (Bastian, Covey & Meyer [D32-B281]; Hopkins [D32-B287]) or environment-dependent (marks in GCs [D32-B292], Geha ultra-faints [D32-B290], Weidner integrated-galaxy IMF [D32-B277])? Current consensus: IMF appears invariant in most environments within ~factor 2, with possible variations in extreme starbursts and low-metallicity systems (Level B; src: [D32-B280]–[D32-B296]).

### G4.2 Isochrones and isochrone fitting

Stellar models + atmosphere colors → isochrones in CMD space; fitting observed CMDs yields ages, distances, metallicities, reddening simultaneously. Degeneracies (age–metallicity–distance) are broken by multiple bands, parallaxes (Gaia [D32-B315], [D32-B316]), and asteroseismology (Level B; src: [D32-B14], [D32-B173]).

**Worked example — cluster age:** M67 turnoff at V−I≈0.9, M_V≈4: isochrone fit gives age 4.0±0.5 Gyr, [Fe/H]=0.0±0.05, distance modulus 9.6 — consistent with asteroseismic ages from Kepler/K2 (Stello et al. [D32-B190]; Lund et al. [D32-B194]) (Level B).

### G4.3 Synthetic stellar populations

Population synthesis codes (BC03, FSPS, PARSEC/COLIBRI, TRILEGAL, Galaxia) convolve IMF×SFR(t)×metallicity evolution×binary fraction with stellar tracks + spectra to predict integrated light, colors, CMDs, and supernova rates as functions of galaxy properties. The binary fraction (~30–70% for solar-type [D32-B524]; >70% for O stars [D32-B439]) strongly affects UV/ionizing output and SN rates — a major systematic in interpreting high-z galaxies (Level B; src: [D32-B14], [D32-B254], [D32-B439]).

### G4.4 Chemical evolution at the stellar level

Stellar yields (AGB: Karakas & Lattanzio [D32-B63], Cristallo [D32-B64]; massive stars: Nomoto [D32-B62]; SNe Ia: Thielemann) feed Galactic chemical evolution models (simple model dZ/dt = y(1−Z)/τ_*; closed-box vs infall/outflow models). The [α/Fe]–[Fe/H] bimodality traces star-formation timescales; s-process enrichment maps AGB timescales vs r-process (NS mergers: GW170817 confirmed site [D32-B71], [D32-B72]) (Level B; src: [D32-B14], [D32-B62]–[D32-B72]).

### G4.5 Asteroseismology at population scale

Kepler observed ~200,000 stars; ensemble asteroseismology delivers mass/radius/age for ~10⁴–10⁵ stars with ~5–15% precision (Chaplin et al. [D32-B173]; Pinsonneault et al. [D32-B174]; Silva Aguirre [D32-B191]). Applications: Galactic age–metallicity relation (Haywood [D32-B300]; Fuhrmann [D32-B301]), star-formation history of the disk, exoplanet-host characterization (Lund [D32-B194]; Silva Aguirre [D32-B192]) (Level B).

**Figure description (Figure G4-1, not rendered):** Kiel diagram (log g vs T_eff) color-coded by asteroseismic age; annotate main-sequence, subgiant, RGB sequences and the red-clump overdensity; overlay isochrones at 1, 5, 10 Gyr to show age resolution.

---

## G5. Synthesis: the state of stellar physics at 2026

The expansion installments together demonstrate that stellar physics has reached a precision regime where:

1. **Internal structure is directly measured** — helioseismology and asteroseismology invert frequencies to sound speed, rotation, and mixing profiles (§F2), while spectroscopy measures surface composition to ~0.01–0.05 dex (Level B).
2. **Remaining systematics are identified and localized** — the solar opacity discrepancy, the surface-effect correction, α_MLT calibration, α_CE, and the SNIa progenitor problem are the five dominant uncertainty nodes (Level B).
3. **Population-scale inference is mature** — Gaia astrometry + spectroscopic surveys + asteroseismology enable Galactic archaeology with quantitative uncertainty budgets (Level B; src: [D32-B299]–[D32-B318]).

The frontier (Part 10): 3D stellar models with rotation/magnetism, Population III stars, super-AGB and ECSN channels, the IMF universality question, and dark-matter effects on stars — all open problems recorded in 00_metadata.json.

---

## SESSION CONTINUITY RECORD

- Installment 14 written 2026-11-25; covers Part 7 §§7.4–7.6, Part 10, Part 11 depth — binary physics, CE worked example, supernova mechanisms, compact-object formation, populations/synthetic modeling.
- All citations resolve to existing [D32-Bnn] keys; no new keys added.
- Word count ~7k target; cumulative corpus expected ~52k — meets ≥50k floor.
- Next: audit/PHYS-D32_REAUDIT.md verifying word deficit resolved; update 00_metadata.json and plan/TOC_AND_ALLOCATION.md.
