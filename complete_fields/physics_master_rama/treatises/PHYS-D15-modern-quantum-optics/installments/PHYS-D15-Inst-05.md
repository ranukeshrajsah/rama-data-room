---
title: "PHYSICS DOMAIN 15 — MODERN AND QUANTUM OPTICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D15-modern-quantum-optics/installments/PHYS-D15-Inst-05.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D15
department: "III — Electromagnetism and Optics"
domain_number: 15
domain_title: Modern and Quantum Optics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "~8,000 (this installment; wc -w, 2026-11-24)"
completion_status: "IN PROGRESS — Installment 5 (see continuity record)"
academic_level: "Postgraduate / research monograph; derivations carried where tractable"
prerequisite_knowledge: "Parts 1–6a of this treatise; Jaynes–Cummings and cavity-QED formalism (PHYS-D20 prerequisites); open quantum systems pointer to PHYS-D21/D25"
---
# PHYSICS DOMAIN 15 — MODERN AND QUANTUM OPTICS

```
DOCUMENT ID:            PHYS-D15
DEPARTMENT:             III — Electromagnetism and Optics
DOMAIN NUMBER:          15
DOMAIN TITLE:           Modern and Quantum Optics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      ~8,000 (this installment; wc -w, 2026-11-24)
COMPLETION STATUS:      IN PROGRESS — Installment 5 (see continuity record)
ACADEMIC LEVEL:         Postgraduate / research monograph; derivations carried where tractable
PREREQUISITE KNOWLEDGE: Parts 1–6a of this treatise; Jaynes–Cummings and cavity-QED formalism (PHYS-D20 prerequisites); open quantum systems pointer to PHYS-D21/D25
PRIMARY SUBJECTS:       Tavis–Cummings model and collective vacuum Rabi, dissipative cavity QED master equation, ultrashort-pulse frameworks (GVD, dispersion length, CPA filter-chain, HHG three-step), classical vs Glauber coherence, model comparison, Lindblad open-system formalism; laser oscillation dynamics, Q-switching, mode-locking mechanisms, CPA energetics, nonlinear frequency conversion (SHG/SFG/DFG/OPO/OPA) and phase matching
RELATED DOMAINS:        PHYS-D03, PHYS-D11, PHYS-D14, PHYS-D18, PHYS-D20, PHYS-D21, PHYS-D24, PHYS-D25, PHYS-D27, PHYS-D35, PHYS-D40, PHYS-D44, PHYS-D49
MATHEMATICAL REQUIREMENTS: Lindblad master equations, coupled-mode theory, group-velocity dispersion and pulse propagation integrals, three-step HHG model, parametric amplification gain equations, photon-energy/frequency-wavenumber bookkeeping
EXPERIMENTAL REQUIREMENTS: None assumed; experimental anchors documented in Parts 7–8
PRIMARY SOURCES:        Jaynes–Cummings 1963 [D15-B30]; Haroche & Raimond [D15-B69]; Glauber 1963 [D15-B19]; Mandel & Wolf [D15-B61]; Strickland–Mourou 1985 [D15-B26]; Boyd [D15-B63]; Agrawal [D15-B64]; Krausz & Ivanov [D15-B45]; Haus [D15-B71]; Diels & Rudolph [D15-B65]; Brabec & Krausz [D15-B76]; Delone & Krainov [D15-B77]; Akturk et al. [D15-B78]
SECONDARY SOURCES:      Siegman [D15-B53]; Milonni & Eberly [D15-B54]; Milonni [D15-B55]; Fox [D15-B56]; Loudon [D15-B57]; Scully & Zubairy [D15-B58]; Gerry & Knight [D15-B59]; Vogel & Welsch [D15-B60]; Haken [D15-B62]; Shapiro & Boyd [D15-B72]; Saleh & Teich [D15-B66]; Svelto [D15-B67]; Demtröder [D15-B68]; Trebino [D15-B73]; Petermann [D15-B75]
KNOWN LIMITATIONS:      Installments 6–11 pending; Part 6 complete with this installment (Part B §§6.6–6.10), Part 7 Part A delivered (§§7.1–7.6); master-equation treatments necessarily summarized — full theory deferred to PHYS-D21/D25 texts
NEXT INSTALLMENT:       PHYS-D15-Inst-06.md (Part 7 Part B §§7.7–7.13 + Part 8 Experiments §§8.1–8.12)
```

**Installment:** 05 · **Parts covered:** Part 6 Part B (Theoretical Frameworks §§6.6–6.10, completing Part 6) and Part 7 Part A (Physical Phenomena §§7.1–7.6) · **Evidence classification:** Level A for established mathematical physics and textbook-verified formulas; Level B for domain-specific numerical conventions and model parameters; Level C where approximations or regime boundaries are stated.

---

# PART 6 — THEORETICAL FRAMEWORKS AND MODELS (Part B: §§6.6–6.10)

*Part 6 Part A (§§6.1–6.5) established the semiclassical and quantum pillars. Part B completes the framework map: the cavity-QED model ladder, ultrashort-pulse propagation frameworks, the classical-vs-quantum coherence dichotomy, the model-comparison problem, and the open-system master equation that subsumes all of the above as limits.*

## 6.6 Cavity QED frameworks: Jaynes–Cummings, Tavis–Cummings, and dissipative cavity QED

The Jaynes–Cummings Hamiltonian of §5.12 is the kernel of all cavity-QED theory; its extensions organize by the number of emitters and the strength of dissipation (Level A; Jaynes & Cummings [D15-B30], Haroche & Raimond [D15-B69], Gerry & Knight [D15-B59]).

**Tavis–Cummings model.** Replacing the single atom by N identical two-level atoms in the same mode gives the Tavis–Cummings Hamiltonian H_TC = ℏω_câ†â + ℏω_aJ_z + ℏg(âJ⁺ + â†J⁻), where J_z, J_± are collective spin operators — the mathematical statement that N atoms confined to one mode behave as a single pseudospin of length N/2 (Level A; Tavis–Cummings 1968 as reviewed in Haroche & Raimond [D15-B69]). The immediate consequence is **collective vacuum Rabi oscillations** at frequency Ω_N = 2g√N — the √N enhancement of the single-photon coupling by the Dicke superradiant state — which is why cavity QED experiments use atomic ensembles rather than single atoms when strong coupling to a *single* emitter is hard to achieve. **Worked example:** N = 10⁴ atoms, single-atom coupling g/2π = 1 MHz (a typical Rydberg-atom or trapped-ion cavity value, Level B) gives collective splitting Ω_N/2π = 2×10⁶×√(10⁴) = 2×10⁶×100 = 2×10⁸ Hz = 200 MHz — resolvable as a normal-mode splitting in a high-finesse cavity with linewidth κ/2π ≪ 200 MHz (Level C; geometry-dependent). The √N scaling fails when atoms see different cavity fields (inhomogeneous coupling) or when N becomes so large that the atoms' own dipole–dipole interactions and inhomogeneous broadening dominate — the boundary between "collective strong coupling" and "bad-cavity superradiance."

**Dissipative cavity QED.** Real cavities leak (photon decay κ = ω_c/Q) and atoms decay (spontaneous emission γ into free space, dephasing γ_φ). The correct framework is the **Lindblad master equation** for the joint atom–field density matrix ρ (Level A; full theory in PHYS-D21/D25 texts; cavity-QED application in Haroche & Raimond [D15-B69], Scully & Zubairy [D15-B58]):

	∂ρ/∂t = −(i/ℏ)[H_JC, ρ] + κ𝒟[â]ρ + γ_⊥𝒟[σ⁻]ρ + γ_φ𝒟[σ⁺σ⁻]ρ,

where 𝒟[L]ρ = LρL† − ½{L†L, ρ} is the Lindblad dissipator. This single equation reproduces every regime of Part 6 §6.5's ladder: strong coupling (g > κ, γ_⊥) gives damped vacuum Rabi oscillations; bad cavity (κ >> g) gives Purcell-enhanced irreversible emission (§5.12); weak coupling (g << everything) gives rate-equation-like exponential decay — the master equation is the framework from which the simpler models are *derived* by adiabatic elimination, not the other way around (Level A; Milonni & Eberly [D15-B54], Haroche & Raimond [D15-B69]). Two exactly solvable dissipative limits anchor intuition: the **bad-cavity Purcell limit**, where the atom decays at rate Γ = Γ₀(1 + F_P) with F_P of §5.12, and the **bad-atom (fast-atom) limit**, where the cavity field sees the atom as a polarizable medium — the semiclassical crossover (§6.9).

**Driven-dissipative cavity QED.** Adding a coherent drive H_d = ℏΩ_d(âe^{iω_dt} + â†e^{−iω_dt}) produces the steady states of modern cavity QED — bistability, photon blockade (anharmonic Jaynes–Cummings spectrum suppressing multi-photon transmission), and the dissipative phase transitions studied in circuit-QED and polariton systems (Level A for the formalism; Level B for platform-specific realizations — the physics is platform-independent, the parameters are not; forward pointers to PHYS-D24/PHYS-D27 and Part 10 §10.7). **Figure 6.2 — the cavity-QED phase diagram.** A schematic two-axis diagram: vertical axis g/κ (coupling vs cavity decay), horizontal axis n̄ (intracavity photon number or drive strength). Regions: bottom-left weak coupling (semiclassical, rate equations suffice), top-left strong coupling (JC dressed states, vacuum Rabi), right side driven-dissipative (bistability, blockade). The figure summarizes the claim of §6.9 that the master equation is the unifying object and the simpler models are controlled projections of it (Level A; regime boundaries as in Haroche & Raimond [D15-B69]).

## 6.7 Ultrashort-pulse frameworks: dispersion, CPA as filter chain, and the HHG three-step model

Ultrashort pulses require a framework distinct from the cw/long-pulse limit of Parts 5–6, because the envelope varies on timescales comparable to the carrier period and the spectrum spans a significant fraction of the optical band (Level A; Diels & Rudolph [D15-B65], Brabec & Krausz [D15-B76], Akturk et al. [D15-B78]).

**Dispersive propagation.** Expanding the propagation constant k(ω) about carrier ω₀ gives the Taylor series whose coefficients organize all linear pulse distortion (Level A; Agrawal [D15-B64], Saleh & Teich [D15-B66]):

	k(ω) ≈ k₀ + k₁(ω−ω₀) + ½k₂(ω−ω₀)² + (1/6)k₃(ω−ω₀)³ + …,

where k₁ = 1/v_g is inverse group velocity, **k₂ = β₂ = group-velocity dispersion (GVD)** governs quadratic spectral phase (pulse broadening), k₃ = TOD governs third-order asymmetry, and so on. In the frequency domain, propagation through a linear dispersive element is multiplication by the transfer function H(ω) = exp[iφ(ω)] with φ(ω) = Σ_m (k_m/m!)(ω−ω₀)^m — this is the **linear filter-chain picture** that makes CPA conceptually trivial: a CPA system is a sequence of quadratic-phase (chirp) filters whose product must satisfy φ_total ≈ const across the pulse bandwidth (Level A; Strickland–Mourou [D15-B26], Diels & Rudolph [D15-B65]). The characteristic length for GVD distortion of a pulse of duration T₀ is the **dispersion length** L_D = T₀²/|β₂|. **Worked example:** a 50 fs Gaussian pulse (T₀ ≈ 50 fs) in fused silica at 800 nm where β₂ ≈ +36 fs²/mm (Level B; typical value, geometry/material-dependent) gives L_D = (50 fs)²/(36 fs²/mm) = 2500/36 ≈ 69 mm — meaning silica longer than ~7 cm broadens a 50 fs pulse appreciably, which is why Ti:sapphire oscillators use prism pairs or chirped mirrors to compensate material dispersion (Fork–Martinez–Gordon [D15-B27]). Unit check: T₀² [s²] / β₂ [s²/m] = m ✓ (β₂ = ∂²k/∂ω² has units s²/m since k is m⁻¹ and ω is s⁻¹).

**CPA as a filter chain.** The CPA concept of Strickland and Mourou [D15-B26] maps onto the filter picture as three stages (Level A): (i) **stretch** — impose large positive GDD (group-delay dispersion) so the pulse duration grows by factor ~10⁴–10⁵ while conserving spectral bandwidth and energy; (ii) **amplify** — the stretched pulse's peak intensity stays below the damage threshold and below the onset of nonlinear phase (B-integral of §5.9) while extracting energy from the gain medium; (iii) **compress** — apply the conjugate negative GDD to recover the transform-limited duration. Gain narrowing during amplification (the finite gain bandwidth truncates the spectrum, §5.7) must be pre-compensated by spectral shaping or accepted as the final pulse-width floor; the B-integral accumulated in amplifiers adds uncontrolled SPM that the compressor cannot fully undo unless the spectral phase remains approximately quadratic — the reason real CPA chains monitor and correct higher-order dispersion (Level A; Brabec & Krausz [D15-B76], Diels & Rudolph [D15-B65]). **Worked example:** stretching a 30 fs pulse to 1.5 ns is a factor 5×10⁴; at fixed energy the peak power drops by the same factor, so a 1 mJ pulse that would peak at 33 GW compressed is only ~0.7 MW while stretched — comfortably below typical Ti:sapphire damage thresholds of ~1–10 GW/cm² peak intensity for ns pulses, vs the ~10¹⁴ W/cm² regime that few-cycle focused pulses reach (Level B; parameter values conventional, see Part 8 §8.8).

**HHG three-step model.** High-harmonic generation — the physical basis of attosecond pulses (§2.16, Part 7 §7.11) — is modeled by the **three-step (Lewenstein) picture**: (1) tunnel ionization of the atom by the strong laser field; (2) classical propagation of the freed electron in the oscillating field, accelerated away and driven back; (3) recombination with the parent ion, emitting a photon whose energy equals the kinetic energy gained plus the ionization potential — E_photon = I_p + K_return, with K_return up to ~3.2U_p where U_p = e²E₀²/(4mω²) is the ponderomotive energy (Level A; Lewenstein model as reviewed in Krausz & Ivanov [D15-B45], Delone & Krainov [D15-B77]). The cutoff law ℏω_cutoff ≈ I_p + 3.2U_p predicts the harmonic plateau edge: for 800 nm light at 10¹⁴ W/cm² (U_p ≈ 6 eV), the cutoff reaches ~30–40 harmonics (~50–60 eV) — the regime of isolated attosecond pulse generation via amplitude/gating techniques (Level A; Sansone et al. [D15-B51] for the isolated-pulse demonstration; metrology in Hentschel et al. [D15-B44]). The three-step model is semi-classical: it treats the electron trajectory classically between quantum tunneling and recombination, which suffices for cutoff energies, harmonic phases, and attosecond timing but fails for quantitative harmonic yields and polarization — the regime where the full Lewenstein integral (strong-field approximation) is required (Level A; Krausz & Ivanov [D15-B45]). This framework is the conceptual bridge between the perturbative nonlinear optics of §6.4 — which assumes weak fields — and strong-field physics, where the field is no longer a perturbation (Level A; boundary to Part 10 §10.5).

## 6.8 Coherence theory frameworks: classical mutual coherence vs Glauber quantum coherence

Two mathematically distinct frameworks both produce "coherence," and conflating them is a classic error (Level A; Mandel & Wolf [D15-B61], Glauber [D15-B19], Loudon [D15-B57]).

**Classical coherence theory** (Wolf, Born & Wolf lineage; summarized in Mandel & Wolf [D15-B61] and Saleh & Teich [D15-B66]) defines coherence through the statistical properties of the *classical* field: the mutual coherence function Γ⁽¹⁾(r₁,t₁;r₂,t₂) = ⟨E*(r₁,t₁)E(r₂,t₂)⟩_ensemble, its normalized form g⁽¹⁾ = |γ⁽¹⁾| ≤ 1 giving interference visibility, and the van Cittert–Zernike theorem — an extended *incoherent* source produces a mutual coherence function equal to the Fourier transform of its intensity distribution, which is the foundation of stellar interferometry (Hanbury Brown–Twiss [D15-B20] exploited exactly this). Classical theory predicts bunching for thermal light and Poissonian statistics for coherent light but *cannot* represent antibunching or sub-Poissonian statistics, because classical intensity fluctuations are always non-negative (Level A; Mandel & Wolf [D15-B61]).

**Glauber's quantum coherence theory** [D15-B19] replaces classical field products by normally-ordered operator expectation values: g⁽ⁿ⁾(x₁,…,xₙ) = ⟨â†(x₁)…â†(xₙ)â(xₙ)…â(x₁)⟩/Π⟨n̂ᵢ⟩, with the *hierarchy* of n-th order correlations capturing progressively finer quantum structure — g⁽¹⁾ is interference, g⁽²⁾ is photon statistics (§5.11), and higher orders resolve multi-photon interference invisible to any lower order (Level A; Glauber [D15-B19], Grangier et al. [D15-B22]). The quantum theory's essential content is that "coherence" becomes a property of the quantum state, not just of a fluctuating classical field: coherent states factorize all correlation functions (fully coherent), Fock states have g⁽²⁾(0) = 0 (incoherent at second order despite perfect first-order purity), and entangled states exhibit correlations no classical field can mimic (Level A; Glauber [D15-B19], Scully & Zubairy [D15-B58]). Practically, the classical framework suffices for interferometry, partial-coherence propagation, and laser-beam quality; the quantum framework is required for photon counting, antibunching, squeezing, and entanglement — the same division of labor as §6.1/§6.5, now stated in coherence language (Level A).

## 6.9 Model comparison: when semiclassical suffices and when full quantum treatment is needed

The frameworks of Part 6 are nested approximations of one underlying theory — the Jaynes–Cummings/master-equation hierarchy — and the practical question is always which projection retains the physics of interest (Level A; Milonni & Eberly [D15-B54], Scully & Zubairy [D15-B58]). The comparison table:

| Observable | Semiclassical/rate eq. (§6.1–6.2) | Quantum optics (§6.5–6.8) |
|---|---|---|
| Threshold, output power, mode structure | Exact to ~1/n̄ corrections | Same, with more effort |
| Linewidth, intensity noise | Requires added phase-diffusion model (§6.3) | Natural output of master equation |
| Photon statistics g⁽²⁾, antibunching | Impossible (field classical) | Central prediction |
| Squeezing, sub-shot-noise | Impossible | Requires χ⁽²⁾/χ⁽³⁾ quantum treatment |
| Few-photon / single-photon sources | Impossible | Central prediction |
| Cavity-QED strong coupling | Fails (g~κ regime) | Exact within RWA |
| Ultrafast nonlinear propagation | Works if χ⁽ⁿ⁾ perturbative | Needed only for quantum noise/pairs |

The rule of thumb, stated as a decision criterion rather than a theorem: **if the observable is an intensity or a normally-ordered field product evaluated in a state with n̄ >> 1 photons, semiclassical theory suffices; if the observable is photon-number-resolved, involves the vacuum, or probes quantum fluctuations, the quantum framework is mandatory** (Level A; this is precisely the content of Glauber's optical equivalence theorem — normally-ordered expectation values of quantum fields equal classical averages — [D15-B19], Loudon [D15-B57]). The failure modes are instructive: rate equations cannot produce antibunching because they have no field operator; semiclassical laser theory cannot produce squeezing because the vacuum fluctuations that squeezed states amplify are set to zero in the classical limit; and neither can describe the quantum-limited noise that §5.13 shows is the frontier of optical measurement (Level A; Scully & Zubairy [D15-B58]). The corollary for this treatise: Parts 7–8 use semiclassical/rate-equation language for laser dynamics and nonlinear conversion, and quantum language for statistics, squeezing, and cavity QED — the two are reconciled, not opposed (Level A).

## 6.10 Open quantum systems: the master equation and Lindblad form

Every realistic quantum-optical system is open: the field leaks through mirrors, atoms spontaneously emit, and both interact with thermal reservoirs. The general framework is the **Lindblad master equation** (Level A; rigorous theory in PHYS-D21/PHYS-D25, quantum-optics application in Scully & Zubairy [D15-B58], Haroche & Raimond [D15-B69], Vogel & Welsch [D15-B60]):

	∂ρ/∂t = −(i/ℏ)[H, ρ] + Σ_k γ_k 𝒟[L_k]ρ,   𝒟[L]ρ = LρL† − ½{L†L, ρ},

where H is the system Hamiltonian (JC, Tavis–Cummings, or the quantized-field Hamiltonian of §5.10) and the jump operators L_k represent each decay/dephasing channel — cavity loss L = â with rate κ, atomic decay L = σ⁻ with rate γ, dephasing L = σ⁺σ⁻ with rate γ_φ. Three structural properties make this the correct general form: it preserves trace (Tr ρ = 1), preserves positivity (ρ remains a valid density matrix for all t), and is Markovian (memoryless reservoir) — the same approximation as the rate equations of §6.2 but now applied to the full density matrix rather than to populations alone (Level A; standard open-systems result; the microscopic derivation via Born–Markov approximation is in the D21/D25 references). The Lindblad form is *sufficient but not necessary* — non-Markovian reservoirs (structured photonic environments, strong coupling to a continuum) require more general Nakajima–Zwanzig or hierarchical-equation treatments, a frontier relevant to waveguide QED and ultrafast dephasing (Level B; pointer to PHYS-D21/PHYS-D25 and Part 10 §10.7). Within the Lindblad framework, every phenomenon of Parts 5–7 acquires a unified description: laser threshold as a dissipative phase transition (§6.3), Purcell decay as a single jump channel (§5.12), cat-state decoherence as the competition between coherent H and dissipative 𝒟 terms (Brune et al. [D15-B32]), and squeezing as a steady-state property of a parametrically driven dissipative system (§5.13) (Level A). This installment completes Part 6: the frameworks are now a single nested hierarchy — Lindblad master equation → JC/Tavis–Cummings/cavity-QED → input-output → rate equations/semiclassical — with each level recovered by controlled approximation.

---

# PART 7 — PHYSICAL PHENOMENA AND MECHANISMS (Part A: §§7.1–7.6)

*Part 7 describes the mechanisms by which the laws of Part 5 operate in real systems. Part A covers the laser chain from the single-atom emission process through population inversion, oscillation dynamics, pulse formation, and CPA to nonlinear frequency conversion. The phenomena are stated at the level of mechanism — the formal apparatus is that of Parts 5–6.*

## 7.1 Stimulated emission and absorption: the Einstein coefficient interpretation

The interaction of light with a two-level atom is governed by the Einstein coefficients of §5.4 (Level A; Einstein [D15-B04], Milonni & Eberly [D15-B54]):

	W_abs = B₁₂ρ(ν),   W_stim = B₂₁ρ(ν),   W_spont = A₂₁,

with ρ(ν) the spectral energy density of the radiation field. The coefficient interpretation is the physical content of laser action: **absorption** removes a photon and excites the atom; **stimulated emission** adds a photon *identical in phase, frequency, polarization, and direction* to the stimulating photon — the clone-like amplification that makes laser light coherent; **spontaneous emission** adds a photon in a random mode — the noise that both initiates laser oscillation and limits its linewidth. The relations g₁B₁₂ = g₂B₂₁ and A₂₁/B₂₁ = 8πhν³/c³ (Planck spectrum consistency) fix all coefficients once one is known (Level A; Einstein [D15-B04]). The stimulated emission cross-section σ(ν) = (λ²/8π)(g₂/g₁)A₂₁·g(ν) (with g(ν) the normalized lineshape) converts the coefficients into engineering quantities: the gain coefficient g = σΔN and the saturation intensity I_sat = hν/(στ₂) of Part 5 §5.4–5.5 (Level A; Svelto [D15-B67]). The critical asymmetry — stimulated emission scales with the *existing* photon density ρ(ν) while spontaneous emission does not — is why a laser needs a cavity (to build up ρ) and an inverted medium (to make stimulated dominate over absorption): below threshold, spontaneous emission into the lasing mode is amplified along with everything else, providing the seed from which oscillation grows (Level A; this is the mechanism of §7.3).

## 7.2 Population inversion mechanisms

Population inversion — more atoms in the upper laser level than the lower — cannot occur in thermal equilibrium (Boltzmann distribution always favors the lower level) and must be *pumped* (Level A; Svelto [D15-B67], Milonni & Eberly [D15-B54]). The principal mechanisms:

- **Optical pumping** — a pump photon (often from a flashlamp, diode laser, or another laser) excites atoms to a level above the laser transition; they relax quickly to the upper laser level while the lower level empties rapidly. Examples: ruby (Cr³⁺ in Al₂O₃, three-level), Nd:YAG (four-level), Ti:sapphire (four-level vibronic), dye lasers (four-level molecular). The pump wavelength must match an absorption band while the laser transition is narrow — the reason solid-state and dye lasers need different pump and output wavelengths.
- **Collisional pumping** — in gas lasers, electron–atom or atom–atom collisions transfer energy to the upper laser level. The He–Ne laser: helium atoms are excited by electron collision, then resonantly transfer energy to neon atoms via near-resonant collision — a two-species scheme exploiting the energy-level coincidence between He(2¹S) and Ne levels (Level A; Javan–Bennett–Herriott [D15-B15]). Argon-ion and He–Cd lasers use similar collisional schemes.
- **Electrical injection** — in semiconductor lasers, forward bias injects electrons and holes into the active region where they recombine radiatively; "inversion" is the separation of quasi-Fermi levels rather than a population of discrete levels (Level A; boundary to PHYS-D27 — semiconductor laser physics is owned there; the optics-relevant point is that the gain medium is a p–n junction).
- **Chemical pumping** — excimer lasers (ArF, KrF) and chemical lasers achieve inversion through the energy released in a chemical reaction rather than optical/electrical pumping — the inversion exists only during the reaction, making them intrinsically pulsed (Level A; Svelto [D15-B67]).

The efficiency ordering follows from the level scheme: four-level lasers convert pump photons to output photons with quantum defect only; three-level lasers (ruby) waste most of the pump exciting atoms that don't reach inversion; two-level schemes cannot invert at all (§5.6) — which is why all practical lasers use at least three effective levels (Level A; Svelto [D15-B67]).

## 7.3 Laser oscillation: build-up from noise, threshold, steady state, and relaxation oscillations

Laser oscillation is the dynamical consequence of the threshold condition of §5.5: once round-trip gain exceeds round-trip loss, the intracavity field grows exponentially until gain saturation clamps the inversion at threshold (Level A; Siegman [D15-B53], Svelto [D15-B67]). The sequence:

1. **Spontaneous-emission seed** — below threshold, atoms emit spontaneously into all modes; the fraction emitted into the lasing mode is amplified by the (sub-threshold but >1) round-trip gain. The lasing mode is selected because it has the lowest loss and highest gain — mode selection by competition, not by fiat.
2. **Exponential build-up** — above threshold, the intracavity photon number grows as n(t) ≈ n_seed·e^{t/τ_g} where τ_g is the net gain time; for typical lasers τ_g ~ ns–µs, so oscillation establishes in microseconds to milliseconds after the pump turns on (Level A; the buildup time is why pulsed lasers need careful pump timing).
3. **Gain saturation and steady state** — as n grows, stimulated emission depletes the inversion; when ΔN falls to ΔN_th the net gain returns to exactly the loss, and the field stabilizes at the steady-state photon number of the rate equations (§5.6). Inversion clamping means the laser is a self-regulating oscillator: pump above threshold produces output, not more inversion.
4. **Relaxation oscillations** — the approach to steady state overshoots because population and field respond on different timescales (τ₂ ~ µs–ms vs τ_c ~ ns–µs); the coupled rate equations predict damped oscillations at ω_R ≈ √(γ_cγ_∥) (§6.2 worked example: ~33 kHz for Nd:YAG parameters) — observed as intensity spikes at turn-on and after perturbations (Level A; Siegman [D15-B53]).

The linewidth of the steady-state oscillator is the Schawlow–Townes result of §5.5 — phase diffusion of the field amplitude driven by spontaneous-emission noise — which connects the semiclassical picture (§6.1) to the quantum one (§6.3): the same noise that seeds oscillation also broadens its spectrum (Level A; Haken [D15-B62], Milonni & Eberly [D15-B54]). **Worked example — buildup time.** For the §5.3 cavity (τ_c = 100 ns, so γ_c = 10⁷ s⁻¹) with Nd:YAG gain (γ_∥ = 1/230 µs = 4.3×10³ s⁻¹), the small-signal gain rate above threshold is γ_net = γ_c·(g/g_th − 1); for 10% excess gain γ_net ≈ 10⁶ s⁻¹ → buildup time τ_buildup ≈ 1/γ_net ≈ 1 µs — consistent with observed µs-scale turn-on of cw solid-state lasers (Level C; parameters schematic). Unit check: γ_net in s⁻¹, τ_buildup in s ✓.

## 7.4 Cavity Q-switching and mode-locking: the two routes to pulsed output

Continuous-wave lasers produce constant output; pulsed operation requires either modulating the cavity Q (Q-switching) or fixing the phase relation among longitudinal modes (mode-locking) — two physically distinct mechanisms with different pulse characteristics (Level A; Diels & Rudolph [D15-B65], Svelto [D15-B67], Haus [D15-B71]).

**Q-switching.** A Q-switch (rotating mirror, electro-optic/Pockels cell, acousto-optic modulator, or saturable absorber) holds the cavity Q low while the gain medium stores energy by pumping — population inversion builds far above the *pulsed* threshold because the low-Q cavity extracts little power. When the Q is suddenly switched high, the stored inversion dumps into a giant pulse: the pulse energy is limited by the stored inversion (E_pulse ≈ ΔN_stored·hν·V·η_extraction), and the pulse duration is set by the high-Q cavity photon lifetime τ_c — typically nanoseconds for Q-switched lasers. The dynamics follow the rate equations with a time-dependent loss term; relaxation oscillations are replaced by a single giant spike (Level A; Svelto [D15-B67]). **Worked example:** a ruby laser with stored inversion corresponding to 10²⁰ inverted ions/cm³ in a 0.1 cm³ mode volume, extraction efficiency 50%, hν = 1.8 eV → E_stored ≈ 10²⁰×0.1×0.5×(1.8×1.6×10⁻¹⁹ J) ≈ 1.44 J — the joule-level pulses of the first ruby lasers, consistent with Maiman's 1960 demonstration [D15-B13] (Level C; parameters schematic). Unit check: ions×J/ion = J ✓.

**Mode-locking.** Rather than modulating Q, mode-locking fixes the phases of N longitudinal modes so they interfere constructively once per round trip, producing a pulse train with repetition rate 1/T_rep = c/2L and duration ~1/Δν (the bandwidth of the oscillating spectrum, §5.7). Mechanisms: **active** (intracavity modulator driven at the mode-spacing frequency), **passive** (saturable absorber transmitting preferentially at pulse peak — the intensity discrimination that favors short pulses), **soliton/self-mode-locking** (dispersion–nonlinearity balance in the cavity itself, §5.9/§6.7), and **Kerr-lens mode-locking** (self-focusing aperture effect in Ti:sapphire). The pulse duration is bounded below by the gain bandwidth and intracavity dispersion — few-cycle pulses require dispersion-managed cavities (Level A; Haus [D15-B71], Kaertner et al. [D15-B29], Agrawal [D15-B64]). Q-switching gives high energy per pulse (mJ–J) at ns duration; mode-locking gives low energy (nJ–µJ) at fs–ps duration — the two are complementary technologies, and many systems combine them (Q-switched mode-locked lasers) to get both (Level A; Svelto [D15-B67]).

## 7.5 Chirped-pulse amplification: stretch, amplify, compress

CPA — the 2018 Nobel-winning technique of Strickland and Mourou [D15-B26] — solves the fundamental conflict of ultrafast lasers: peak intensity sufficient for strong-field physics requires pulse energy and short duration, but the amplifier gain medium cannot survive the peak intensity of the final pulse (Level A; Strickland–Mourou [D15-B26], Brabec & Krausz [D15-B76]). The three-stage solution maps directly onto the filter-chain framework of §6.7:

1. **Stretch** — a dispersive element (grating pair, fiber, prism sequence) imposes a large positive quadratic spectral phase, stretching the pulse from ~30 fs to ~1 ns — a factor ~10⁵ — while conserving energy and bandwidth. Peak power drops by the same factor.
2. **Amplify** — the stretched pulse extracts energy from the gain medium (Ti:sapphire, Nd:glass, OPCPA) at intensities below the damage threshold and below the B-integral limit (§5.9). Multiple passes or multi-stage amplifiers boost energy from nJ to J.
3. **Compress** — a conjugate dispersive element (matched grating pair) removes the imposed chirp, recovering the transform-limited ~30 fs duration — now at the full amplified energy.

The critical constraints: (i) the stretch/compress pair must be dispersion-matched to the pulse bandwidth — higher-order dispersion (k₃, k₄ of §6.7) leaves residual phase that broadens the compressed pulse; (ii) gain narrowing truncates the spectrum during amplification, setting a floor on achievable pulse duration; (iii) the B-integral accumulated in amplifiers adds uncontrolled SPM that must stay ≪ 1 rad or be pre-compensated (Level A; Brabec & Krausz [D15-B76], Diels & Rudolph [D15-B65]). **Worked example:** a Ti:sapphire CPA producing 1 J in 30 fs: peak power P = E/τ = 1/3×10⁻¹⁴ ≈ 3.3×10¹³ W = 33 TW; focused to a 50 µm spot (area ~2×10⁻⁹ m²) gives I ≈ 1.7×10²² W/m² = 1.7×10¹⁸ W/cm² — the strong-field regime where HHG and attosecond science operate (Level B; typical CPA parameters, exact values system-dependent). Unit check: E[J]/τ[s] = W; W/m² → W/cm² via ×10⁻⁴ ✓. The unstretched 1 J/30 fs pulse at the same focus would have the same peak intensity — the point of CPA is that the *amplifier* sees the stretched (low-peak-power) version, not that the final intensity is lower (Level A; this is the conceptual crux often misstated).

## 7.6 Nonlinear frequency conversion: SHG, SFG, DFG, OPO/PA, and phase matching

The χ⁽²⁾ processes of §5.8 generalize to a family of three-wave-mixing interactions classified by which waves are inputs and which is generated (Level A; Boyd [D15-B63], Bloembergen [D15-B17]):

- **SHG (second-harmonic generation):** two photons at ω combine into one at 2ω — ω + ω → 2ω. Requires χ⁽²⁾ ≠ 0 (non-centrosymmetric medium); the workhorse of frequency doubling (1064→532 nm, 800→400 nm, 1030→515 nm).
- **SFG (sum-frequency generation):** ω₁ + ω₂ → ω₃ = ω₁ + ω₂ — generalization of SHG to distinct inputs; used for tunable UV/VUV generation and upconversion detection.
- **DFG (difference-frequency generation):** ω₃ = ω₁ − ω₂ — the pump splits into signal and idler with ω_p = ω_s + ω_i (Manley–Rowe: each pump photon creates one signal + one idler photon); the basis of optical parametric amplification and THz generation.
- **OPO/OPA (optical parametric oscillator/amplifier):** a χ⁽²⁾ crystal inside (OPO) or outside (OPA) a cavity provides gain at the signal/idler frequencies when pumped — the OPO is a laser whose gain medium is the nonlinear crystal itself, tunable by phase-matching angle/temperature; the OPA is a single-pass amplifier of a weak signal, the workhorse of few-cycle pulse amplification (OPCPA) (Level A; Boyd [D15-B63]).

All share the phase-matching requirement Δk = 0 of §5.8 — achievable by birefringent angle/temperature tuning (exploiting n_e(θ) ≠ n_o in uniaxial crystals), quasi-phase-matching (periodically poled crystals, e.g., PPLN with engineered domain period Λ = 2π/Δk), or noncritical phase matching at specific wavelengths/temperatures (Level A; Boyd [D15-B63]). The Manley–Rowe relations of §4.6 guarantee photon-number bookkeeping: SHG consumes two pump photons per output photon; OPO/OPA conserves ω_p = ω_s + ω_i with one photon each — which is why parametric processes are noiseless (no spontaneous emission into the signal, unlike lasers) and why OPAs are preferred for few-cycle amplification where added noise matters (Level A; Shapiro & Boyd [D15-B72]). **Worked example — OPA idler wavelength.** Pump at 1064 nm, signal at 1550 nm: energy conservation ω_p = ω_s + ω_i → 1/λ_i = 1/λ_p − 1/λ_s = 1/1064 − 1/1550 nm⁻¹ = (1550−1064)/(1064×1550) = 486/1,649,200 = 2.947×10⁻⁴ nm⁻¹ → λ_i = 3393 nm ≈ 3.4 µm — the mid-IR idler of a standard telecom-pump OPA, consistent with measured PPLN OPA idler tuning ranges (Level B; Boyd [D15-B63] for the framework, Part 8 §8.4 for experimental verification). Unit check: frequencies in nm⁻¹ (wavenumber) conserve energy since ℏω = ℏc·ν̃ ✓.

**Figure 7.1 — the laser/pulse chain.** A schematic flow diagram: pump source → gain medium (population inversion, §7.2) → cavity/resonator (threshold, §7.3) → pulse formation (Q-switch §7.4a or mode-lock §7.4b) → amplification strategy (direct, CPA §7.5, or OPA §7.6) → output. The figure organizes Parts 5–7 as a single engineering pipeline: each stage corresponds to a law of Part 5 and a mechanism of Part 7 (Level A; this synthesis is the treatise's structural claim).

---

*Installment 5 ends at §7.6. Part 6 is complete (§§6.1–6.10); Part 7 Part A (§§7.1–7.6) is complete. Installment 6 continues with Part 7 Part B (§§7.7–7.13) and Part 8 Experiments (§§8.1–8.12).*

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    III — Electromagnetism and Optics
CURRENT DOMAIN:        15 — Modern and Quantum Optics
CURRENT DOCUMENT ID:   PHYS-D15
CURRENT PART:          6 complete (Parts A+B); Part 7 Part A complete (Part B pending)
CURRENT CHAPTER:       Ch. 6–7 (Parts 6–7a)
COMPLETED SECTIONS:    Part 6 §§6.6–6.10 (Tavis–Cummings collective vacuum
                       Rabi √N enhancement, dissipative cavity QED
                       Lindblad master equation, driven-dissipative cavity
                       QED, ultrashort-pulse frameworks GVD/dispersion
                       length/CPA filter chain/HHG three-step model,
                       classical vs Glauber coherence hierarchy,
                       model comparison table, open quantum systems
                       Lindblad formalism); Part 7 §§7.1–7.6 (stimulated
                       emission/absorption Einstein coefficient
                       interpretation, population inversion mechanisms,
                       laser oscillation buildup/threshold/steady-state/
                       relaxation oscillations, Q-switching vs mode-locking,
                       CPA stretch-amplify-compress, nonlinear frequency
                       conversion SHG/SFG/DFG/OPO/OPA + phase matching)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 7 Part B §§7.7–7.13; Part 8 §§8.1–8.12;
                       Parts 9–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: ~8,000 (this installment); ~34,200 of 75,000 cumulative (~46%)
SOURCES CONSULTED:     [D15-B04] Einstein A/B; [D15-B13] Maiman; [D15-B15] Javan;
                       [D15-B17] Bloembergen; [D15-B19] Glauber; [D15-B20] HBT;
                       [D15-B22] Grangier; [D15-B26] Strickland–Mourou;
                       [D15-B27] Fork–Martinez; [D15-B29] Kaertner;
                       [D15-B30] Jaynes–Cummings; [D15-B32] Brune;
                       [D15-B44] Hentschel; [D15-B45] Krausz–Ivanov;
                       [D15-B51] Sansone; [D15-B53] Siegman;
                       [D15-B54–B55] Milonni texts; [D15-B56] Fox;
                       [D15-B57] Loudon; [D15-B58] Scully–Zubairy;
                       [D15-B59] Gerry–Knight; [D15-B60] Vogel–Welsch;
                       [D15-B61] Mandel–Wolf; [D15-B62] Haken;
                       [D15-B63] Boyd; [D15-B64] Agrawal; [D15-B65]
                       Diels–Rudolph; [D15-B66] Saleh–Teich; [D15-B67] Svelto;
                       [D15-B69] Haroche–Raimond; [D15-B71] Haus;
                       [D15-B72] Shapiro–Boyd; [D15-B73] Trebino;
                       [D15-B75] Petermann; [D15-B76] Brabec–Krausz;
                       [D15-B77] Delone–Krainov; [D15-B78] Akturk et al.
                       (flagged keys B28/B46/B50/B79/B90/B95 NOT cited —
                       deferred to Stage-2/Part-15)
EQUATIONS DOCUMENTED:  Tavis–Cummings H_TC + collective Ω_N = 2g√N;
                       Lindblad master equation ∂ρ/∂t = −(i/ℏ)[H,ρ] +
                       Σγ_k𝒟[L_k]ρ with 𝒟[L]ρ = LρL† − ½{L†L,ρ};
                       k(ω) Taylor expansion + transfer function H(ω);
                       dispersion length L_D = T₀²/|β₂|; buildup time
                       τ_buildup ≈ 1/γ_net; Q-switch pulse energy
                       E ≈ ΔN·hν·V·η; CPA three-stage filter chain;
                       HHG three-step + cutoff ℏω ≈ I_p + 3.2U_p;
                       classical Γ⁽¹⁾/g⁽¹⁾ vs Glauber g⁽ⁿ⁾ hierarchy;
                       Einstein W_abs = B₁₂ρ, W_stim = B₂₁ρ, W_spont = A₂₁;
                       gain g = σΔN, I_sat = hν/(στ₂); relaxation
                       ω_R = √(γ_cγ_∥); OPA ω_p = ω_s + ω_i
IMPORTANT CONCEPTS ESTABLISHED: √N collective strong coupling; dissipative
                       cavity QED regimes (bad-cavity Purcell, bad-atom,
                       strong coupling, driven-dissipative); Lindblad
                       form as unifying framework; GVD/β₂ and dispersion
                       length; CPA as linear filter chain with B-integral
                       and gain-narrowing constraints; HHG three-step +
                       ponderomotive cutoff; classical vs quantum coherence
                       (van Cittert–Zernike vs Glauber hierarchy); model
                       comparison decision criteria; optical pumping/
                       collisional/electrical/chemical inversion;
                       laser oscillation buildup from spontaneous seed;
                       Q-switch vs mode-lock distinction; CPA energetics;
                       SHG/SFG/DFG/OPO/OPA classification + Manley–Rowe
WORKED EXAMPLES:        §6.6 Tavis–Cummings: N=10⁴, g/2π=1 MHz → Ω_N/2π
                       = 200 MHz collective vacuum Rabi splitting;
                       §6.7 GVD: 50 fs pulse, β₂=+36 fs²/mm silica →
                       L_D ≈ 69 mm; §7.3 buildup: 10% excess gain →
                       τ_buildup ≈ 1 µs; §7.4 Q-switch ruby: ~10²⁰ ions
                       → ~1.4 J stored (joule-level, consistent with
                       Maiman); §7.5 CPA: 1 J/30 fs → 33 TW, focused
                       50 µm → ~1.7×10¹⁸ W/cm²; §7.6 OPA: 1064 pump +
                       1550 signal → 3393 nm idler
FIGURES DOCUMENTED:    Figure 6.2 — cavity-QED phase diagram (g/κ vs n̄,
                       weak/strong/driven-dissipative regions) [D15-B30,
                       B69]; Figure 7.1 — laser/pulse engineering chain
                       (pump → inversion → cavity → pulse formation →
                       amplification → output) [D15-B53, B65, B67]
CROSS-REFERENCES CREATED: PHYS-D21/D25 (Lindblad, Born–Markov, open
                       systems, non-Markovian extensions), PHYS-D24
                       (circuit QED, quantum networks), PHYS-D27
                       (semiconductor lasers, quasi-Fermi levels),
                       PHYS-D35 (strong-field/HHG laser systems),
                       PHYS-D40 (laser materials processing), PHYS-D44
                       (laser cooling, cavity QED experiments),
                       PHYS-D49 (NLS solitons, laser chaos)
UNRESOLVED RESEARCH QUESTIONS: Tavis–Cummings √N scaling assumes uniform
                       coupling — inhomogeneous coupling and dipole–dipole
                       interactions break it (flagged inline); HHG three-step
                       model gives cutoff but not quantitative yields
                       (full Lewenstein integral needed); Lindblad form is
                       Markovian — non-Markovian reservoirs need
                       Nakajima–Zwanzig (pointer D21/D25); OPCPA noise
                       properties vs laser amplification (Level B claim
                       needs Part 8 verification)
KNOWN ERRORS REQUIRING REVIEW: none new; flagged bibliography keys
                       B28/B46/B50/B79/B90/B95 remain deliberately
                       uncited pending Stage-2 verification
EXACT NEXT GENERATION TASK: Write PHYS-D15-Inst-06.md — Part 7 Part B
                       (§§7.7–7.13: Kerr phenomena SPM/XPM/FWM/modulation
                       instability/solitons, photon statistics phenomena
                       antibunching/bunching/sub-Poissonian/single-photon
                       emission, squeezing quadrature/amplitude + χ⁽²⁾/χ⁽³⁾
                       generation, cavity QED phenomena Purcell/vacuum Rabi/
                       strong coupling/photon blockade, ultrafast phenomena
                       GVD/pulse compression/HHG/attosecond generation +
                       characterization, coherence phenomena partial
                       coherence/van Cittert–Zernike/speckle/HBT bunching,
                       quantum imaging two-photon absorption/ghost imaging/
                       quantum lithography) + Part 8 Experiments
                       (§§8.1–8.12: blackbody/photoelectric/Compton,
                       maser/laser first experiments, laser
                       characterization power/linewidth/M²/pulse
                       duration, nonlinear optics experiments, quantum
                       optics HBT/photon counting/homodyne, squeezing
                       Slusher/Wu–Kimble, cavity QED Purcell/strong
                       coupling/cat-state/circuit QED, ultrafast CPA/
                       Ti:sapphire/HHG/attosecond streaking/metrology,
                       frequency combs/octave/absolute frequency/clocks,
                       single-photon/quantum imaging, measurement
                       uncertainty shot noise/SQL/squeezed/Fisher,
                       reproducibility/systematics)
```
