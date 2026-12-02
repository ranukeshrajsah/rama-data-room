---
title: "PHYSICS DOMAIN 44 — ATOMIC, MOLECULAR AND OPTICAL EXPERIMENTAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D44-amo-experimental/installments/PHYS-D44-Inst-06.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D44
department: "IX — Experimental, Computational and Applied Physics"
domain_number: 44
domain_title: "Atomic, Molecular and Optical Experimental Physics"
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "75,000"
actual_word_count: "7,235 (this installment; cumulative count maintained in 00_metadata.json — wc -w)"
completion_status: "IN PROGRESS — Installment 6 of 12 planned"
academic_level: Postgraduate / research monograph
prerequisite_knowledge: "Quantum mechanics at the density-matrix level, laser physics, statistical mechanics,"
---
# PHYSICS DOMAIN 44 — ATOMIC, MOLECULAR AND OPTICAL EXPERIMENTAL PHYSICS

```
DOCUMENT ID:            PHYS-D44
DEPARTMENT:             IX — Experimental, Computational and Applied Physics
DOMAIN NUMBER:          44
DOMAIN TITLE:           Atomic, Molecular and Optical Experimental Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      75,000
ACTUAL WORD COUNT:      7,235 (this installment; cumulative count maintained in 00_metadata.json — wc -w)
COMPLETION STATUS:      IN PROGRESS — Installment 6 of 12 planned
ACADEMIC LEVEL:         Postgraduate / research monograph
PREREQUISITE KNOWLEDGE: Quantum mechanics at the density-matrix level, laser physics, statistical mechanics,
                        condensed-matter intuition at the tight-binding level
PRIMARY SUBJECTS:       Laser rate-equation and slope-efficiency models, cavity-QED parameter regime,
                        Doppler/sub-Doppler cooling models, evaporative/sympathetic/buffer-gas cooling,
                        Bose–Hubbard/Fermi–Hubbard models, Gross–Pitaevskii mean field, BCS–BEC
                        crossover and Tan relations, Efimov few-body model, frequency-comb noise model,
                        optical-clock systematic-shift budget, atom-interferometer noise models,
                        quantum-optics measurement models, model-hierarchy catalog (§§6.1–6.13;
                        Part 6 complete)
RELATED DOMAINS:        PHYS-D04, D11, D12, D14, D15, D16, D18, D19, D20, D24, D25, D27, D29, D30,
                        D35, D37, D38, D39, D41, D45, D48, D49
MATHEMATICAL REQUIREMENTS: ODE rate models, cavity electrodynamics in the bad/good-cavity limits,
                        tight-binding perturbation theory, Gross–Pitaevskii variational analysis,
                        universal thermodynamics at unitarity, logarithmic-periodic few-body scaling,
                        noise budgeting and Allan-deviation propagation
EXPERIMENTAL REQUIREMENTS: None assumed; models are calibrated against the apparatus of Parts 8–10
PRIMARY SOURCES:        [D44-B17–B24, B30, B34, B37–B42, B49, B50, B54–B58, B66, B70–B79, B80–B81,
                        B87–B88, B90, B93, B96–B99]
SECONDARY SOURCES:      [D44-B56–B59, D44-B63, D44-B67–B68, D44-B76, D44-B85, D44-B92]
KNOWN LIMITATIONS:      Installments 7–12 pending; Parts 7–15 incomplete. Corrections carried into this
                        installment and recorded in §6.0: (1) I_sat for ⁸⁷Rb D₂ — the "≈3.6 mW/cm²
                        cycling transition" label of Installments 3–5 is a misnomer: 3.577(4) mW/cm² is
                        the *isotropic* F=2→F′=3 value and the strict cycling transition is
                        1.669(2) mW/cm² [D44-B96], now Level A; (2) the §4.3 schematic Doppler damping
                        coefficient is confirmed resolved by the §5.3 rigorous derivation, now anchored
                        to the primary theory source [D44-B97]; (3) the §2.13 Nobel timeline gains the
                        verified 2024–2025 rows [D44-B99], tabulated in §6.0.3 for incorporation
                        into the Part-13 narrative. Remaining flags: Schawlow–Townes prefactor
                        convention-dependent Level B; Efimov three-body parameter for non-identical
                        species Level C where quoted; anomalous ion heating unresolved (Level B);
                        modern photon-mass/short-range-gravity bounds to be restated at Part 15
NEXT INSTALLMENT:       PHYS-D44-Inst-07.md (Part 7 Phenomena & Mechanisms §§7.1–7.10, ~6,750 w —
                        likely split at the §7.5/§7.6 boundary if needed)
```

**Installment:** 06 · **Parts covered:** Part 6 §§6.1–6.13 (**Part 6 complete**) · **Evidence classification:** Level A–E tags applied inline per STANDARDS_ADDENDUM S2, with source class `[D44-Bnn]` referencing `plan/BIBLIOGRAPHY.md`.

---

# PART 6 — THEORETICAL FRAMEWORKS AND MODELS

Part 4 gave the working mathematics of AMO experiments; Part 5 cataloged the equations as physical laws. Part 6 is the *modeling* layer: the minimal theoretical structures that organize each apparatus class into a predictive framework. A model here means a reduced description — a set of variables, parameters and assumptions that captures the physics an experimenter actually measures, while remaining simple enough to compute and falsify. The discipline runs on a hierarchy of such reductions (ideal two-level atom → multilevel atom; rate equations → optical Bloch equations → master equation; plane wave → Gaussian mode → cavity mode; shot noise → squeezed noise). The treatise's stance is that knowing *when each reduction fails* is as important as knowing the model itself — that is the content of the closing catalog §6.13.

**Contents of this installment:** §6.0 Corrections and errata applied this installment · §6.1 Laser rate-equation models · §6.2 Cavity-QED models · §6.3 Doppler and sub-Doppler cooling models · §6.4 Evaporative, sympathetic and buffer-gas cooling models · §6.5 Optical-lattice Hubbard models · §6.6 BEC mean-field model · §6.7 BCS–BEC crossover model · §6.8 Few-body/Efimov model · §6.9 Frequency-comb model · §6.10 Optical-clock systematic-shift models · §6.11 Atom-interferometer models · §6.12 Quantum-optics measurement models · §6.13 Model hierarchy.

## 6.0 Corrections and errata applied this installment

Three corrections, all verified against the gap-resolution pass recorded in `audit/BIBLIOGRAPHY_GAPS_RESOLVED.md` (2026-11-24), are applied here and take precedence over the text of Installments 3–5 where they conflict. Per the audit protocol (standards S4), the earlier installments are retained as the historical record; this section is the authoritative statement of the corrected values.

**6.0.1 Saturation intensity for ⁸⁷Rb D₂.** Installments 3–5 quoted "I_sat ≈ 3.6 mW/cm² for the ⁸⁷Rb D₂ cycling transition" and labeled it Level B. The Steck compilation [D44-B96] (canonical compiled data for the ⁸⁷Rb D lines) resolves the label: the strict cycling transition F = 2, m_F = ±2 → F′ = 3, m_F′ = ±3 driven by σ± light has **I_sat = 1.669(2) mW·cm⁻²**, while the **isotropic** F = 2 → F′ = 3 value is **3.577(4) mW·cm⁻²**, and the far-detuned π-polarized value is **2.503(3) mW·cm⁻²**. The conventionally quoted "≈3.6 mW/cm²" is therefore the *isotropic* saturation intensity, not the cycling-transition value — a misnomer in the earlier worked examples (D44-4.1, D44-5.3), whose numerical results are unchanged in order of magnitude but whose stated convention should be read as isotropic. All uses of I_sat in this installment specify the convention explicitly. The flag is raised to **Level A** for these three numbers [D44-B96].

**6.0.2 Doppler damping coefficient.** The §4.3 schematic α and the §5.3 rigorous derivation are confirmed consistent with the primary theory literature: Gordon and Ashkin's quantum treatment of motion in a radiation trap [D44-B97] derives the same first-order velocity-dependent force and the momentum-diffusion fluctuation spectrum underlying T_D. The convention factor of two in I_sat documented in §5.3 is consistent with Steck's published values [D44-B96]. No further action; the §4.3 flag remains **closed**.

**6.0.3 Nobel timeline supplement.** The §2.13 table (Installment 2) predates verification of the 2024–2025 prizes. The following rows are now verified against the Nobel archive supplement [D44-B99] and are to be carried into the Part-13 historical synthesis:

| Year | Laureates | Citation (condensed) | AMO relevance |
|------|-----------|----------------------|---------------|
| 2024 | Hopfield, Hinton | Foundational discoveries enabling machine learning with artificial neural networks | Outside AMO scope — recorded for completeness of the 1922–present timeline |
| 2025 | Clarke, Devoret, Martinis | Discovery of macroscopic quantum mechanical tunnelling and energy quantisation in an electric circuit | Josephson-junction circuit quantum mechanics — the physics underpinning superconducting-qubit quantum technology, adjacent to the trapped-ion/cavity-QED programs of this domain |

The §2.13 footnote ("2024–2025 prizes not tabulated pending verification") is thereby superseded. Both rows are **Level A** [D44-B99].

## 6.1 Laser rate-equation models

The first model in the hierarchy is the laser as a *rate system*: populations and photon number obey coupled ordinary differential equations, with coherence effects absorbed into effective rates. The canonical four-level model — relevant to Nd:YAG, dye, and most solid-state and gas lasers where the lower laser level is quickly emptied — writes, for upper-laser-level population N₂, lower-level N₁ (often ≈ 0), pump rate R_p and intracavity photon number Φ:

ḊN₂/dt = R_p(N_tot − N₂) − N₂/τ₂₁ − σc(N₂ − N₁)Φ/(ℏω·V_mode),
dΦ/dt = σc(N₂ − N₁)Φ/(ℏω·V_mode) − Φ/τ_cav,

with σ the stimulated-emission cross section, c the speed of light, V_mode the mode volume and τ_cav the photon lifetime (§5.6). At steady state the inversion clamps at the threshold value N_th = τ_cav⁻¹(ℏωV_mode)/(σc) — the famous *clamping*: above threshold, additional pump power goes entirely into output photons, not into inversion (Level A; [D44-B59], [D44-B61]).

The output power versus pump curve is therefore piecewise: below threshold P_out = 0; above, P_out = η_slope(P_pump − P_th) with slope efficiency

η_slope = η_q · (ν_L/ν_pump) · (τ_cav/(τ_cav + τ_loss)) · (1 − N_th/N_pump,ss),

where η_q is the quantum defect (fraction of pump photons producing upper-state population), ν_L/ν_pump the quantum-efficiency photon-energy ratio, and the loss factor accounts for photons lost to absorption and scattering rather than the output coupler (Level B for the multi-level generalization; [D44-B59], [D44-B60], [D44-B61]). P_th itself scales as the threshold pump rate times the pump photon energy.

**Quasi-three-level lasers** — Yb-doped fiber and bulk lasers, Er-doped fiber amplifiers, and the diode-pumped alkali lasers relevant to atom experiments — have a lower laser level only ~k_BT above the ground state, so it is thermally populated and reabsorbs at the laser wavelength. The model acquires a *transparency* pump level: lasing requires not merely inversion but enough pump to bleach the reabsorption. The transparency pump power scales as

P_trans ∝ I_sat·A/(η_pump·τ_upper) · 1/(1 − exp(−ΔE/k_BT)),

where ΔE is the lower-level spacing and the denominator is the thermal-population penalty — at room temperature this factor can cost an order of magnitude in threshold for closely spaced levels (Level B; [D44-B60], [D44-B61]). The model predicts the characteristic *rollover* of quasi-three-level efficiency with temperature: heating the gain medium increases the lower-level population and degrades efficiency — the reason high-power Yb fiber lasers require careful thermal management and why cryogenic Yb:YAG (ΔE/k_B ≈ 600 K) restores four-level-like behavior (Level B; [D44-B60]).

Both models share the same diagnostic content: threshold marks the gain–loss balance, slope efficiency measures how pump photons convert to output photons, and relaxation oscillations — damped ringing of N₂ and Φ after perturbation — have frequency ω_RO ≈ √((R_p − R_th)/τ_stim·τ_cav) near threshold, the signature that a laser is a *dynamic* system, not a static one (Level B; [D44-B59], [D44-B60]). Where the model fails — inhomogeneous broadening, spatial hole burning, Q-switching dynamics, coherent effects such as self-induced transparency — the full rate equations per mode or the Maxwell–Bloch equations are required, and that failure boundary is cataloged in §6.13.

## 6.2 Cavity-QED models

Cavity quantum electrodynamics models a single emitter (atom, ion, quantum dot, superconducting qubit) coupled to a single electromagnetic mode. The working-level parameter set is three rates — the atom–field coupling g, the cavity decay κ and the atomic spontaneous-emission rate γ = Γ/2:

- **Coupling:** g = d·√(ℏω/(2ε₀V_m))/ℏ, where d is the transition dipole and V_m the mode volume — the vacuum Rabi frequency, i.e., the rate at which one photon in the mode coherently exchanges with the atom (Level A; [D44-B56], [D44-B77]).
- **Cavity decay:** κ = ω/(2Q) = π·FSR/ℱ in angular-frequency units — photons leave the cavity at rate κ (Level A; §5.6).
- **Atomic decay:** γ = Γ/2 into free-space modes *other than* the cavity mode (Level A).

The strong-coupling regime is g > κ, γ: coherent atom–photon exchange outruns both dissipation channels, producing vacuum Rabi splitting and entangled atom–photon dynamics — the regime of Haroche's microwave-cavity experiments and of cavity-QED quantum networks (Level A; [D44-B36], [D44-B77]). The opposite limit, γ ≫ g ≫ κ (the *bad-cavity* or Purcell regime), is where most AMO experiments live: the cavity modifies spontaneous emission rather than coherently coupling to it.

The Purcell factor quantifies that modification:

F_P = (3/4π²)·(Q/V_m)·(λ/n)³·ξ,

with ξ a dipole-orientation/position factor of order unity for an emitter at an antinode with dipole aligned to the field. On resonance, the spontaneous emission rate into the cavity mode is enhanced by F_P relative to free space; off resonance or in a low-Q cavity the emitter is instead *inhibited*, with emission suppressed by the Purcell factor of the off-resonant cavity — the model explaining why atoms in optical lattices inside cavities show modified linewidths and why single-photon sources (cavity-enhanced emitters, ion–cavity interfaces) engineer g, κ, γ deliberately (Level B for the geometric factors; [D44-B56], [D44-B77], [D44-B35]).

The model's experimental signature is the **cavity transmission spectrum**: a weak probe scanning across the atom–cavity system shows either a single dip (weak coupling, atom as absorber) or a doublet split by 2g (strong coupling, normal-mode splitting) — the diagnostic that maps directly onto the g, κ, γ parameter space. In the bad-cavity regime the same physics appears as cavity-enhanced or inhibited fluorescence used in quantum-network nodes and in cavity-QED readout of atomic qubits (Level B; [D44-B36], [D44-B77]).

## 6.3 Doppler and sub-Doppler cooling models

The §5.3 friction coefficient α = −8ℏk²(Δ/Γ)s₀/[1+s₀+(2Δ/Γ)²]² — now rigorously anchored to the Gordon–Ashkin treatment [D44-B97] — is the core of the Doppler-cooling model. Its physical content, made explicit by the *dressed-atom picture*, is that each atom–laser interaction dresses the atomic states into light-shifted potentials; an atom moving through the counter-propagating beams samples different detunings, and the imbalance of scattering rates produces the friction. The model's two outputs are the friction α and the momentum-diffusion constant D_p ≈ (ℏk)²R_sc(1 + angular factors for spontaneous-emission direction), whose ratio sets T_D = D_p/(αk_B) = ℏΓ/2k_B (§5.3) (Level A within the two-level idealization; Level B for real atoms; [D44-B54], [D44-B97]).

The dressed-atom picture makes sub-Doppler cooling computable. For two-level atoms the dressed potentials are U_±(x) = ℏ(Δ ± √(Δ² + Ω(x)²))/2, where Ω(x) is the position-dependent Rabi frequency of the polarization gradient; for multilevel alkali atoms the same structure applies between Zeeman-dressed ground states, and the light shifts become Δ_AC(x) ≈ Ω_eff²(x)/4Δ_eff (ref §5.2). **Sisyphus cooling** is then a model of optical pumping between these spatially varying light-shifted states: atoms preferentially decay from the upper to the lower dressed state, converting kinetic energy to light, and the cooling limit is set by the light-shift depth (~tens of µK) rather than ℏΓ/2k_B (Level A for the mechanism; Level B for quantitative rates in real multilevel atoms; [D44-B54], [D44-B17]).

**VSCPT** models the cooling as accumulation in a momentum-selective dark state |D(p)⟩ = superposition of Zeeman sublevels coupled by counter-propagating σ+ and σ− beams: the dark-state condition is velocity-dependent, so only atoms near v = 0 are dark and decouple from the light; all others are pumped until they fall into the dark velocity class. The model predicts temperatures below the Doppler limit limited by the effective linewidth of the dark-state resonance — the framework behind the lowest molasses temperatures (~1–10 µK) [D44-B54], [D44-B55].

**EIT cooling** extends the idea to trapped ions and tweezer atoms: a Λ system with a narrow bright-state resonance tuned to the red motional sideband enhances scattering that removes one phonon while suppressing carrier and blue-sideband scattering — the cooling rate and limit derive from the Fano-like absorption profile of the three-level susceptibility [D44-B81]. In all three sub-Doppler models the two-level α of §5.3 is replaced by an effective friction computed from the multilevel optical Bloch equations including motion; closed-form results exist only in limiting cases, and the general problem is numerical — the reason Part 4's §4.17 numerical toolkit (OBE solvers) is part of the model stack (Level B; [D44-B54], [D44-B56], [D44-B81]).

## 6.4 Evaporative, sympathetic and buffer-gas cooling models

**Evaporative cooling** is a model of the high-energy tail of the Boltzmann distribution being selectively removed: a radio-frequency "knife" (or the natural trap-depth edge) truncates the distribution at U = ηk_BT with η ~ 5–10, elastic collisions rethermalize the remainder to a lower T at lower N, and the cycle repeats. The runaway criterion is kinetic: the elastic collision rate

Γ_coll = n·σ_el·v̄,    σ_el = 8πa² (identical bosons),   v̄ = √(8k_BT/πm),

must exceed the trap-loss rate for the cycle to accelerate rather than stall. The evaporation efficiency — the number of atoms lost per unit of temperature reduction — is typically 3–5 in optimized experiments, meaning the phase-space density *increases* with each evaporation step; this is the mechanism by which MOTs at ~100 µK reach BEC at ~100 nK, a factor of ~10³ in temperature paid for by a factor of ~10²–10³ in atom number (Level B; [D44-B19], [D44-B20], [D44-B77]).

The model predicts the failure modes that experiments actually encounter: if Γ_coll falls below the loss rate the gas rethermalizes too slowly and evaporation stalls; if reabsorption of scattered photons heats faster than evaporation cools (radiation trapping), the cycle cannot reach degeneracy in optically dense samples; and the finite trap depth sets the minimum achievable T ~ U/η. Forced evaporation with a ramped RF knife is the standard implementation; the model connects the RF frequency to the truncation energy via the Zeeman/dipole potential shape (§5.5) (Level B; [D44-B77], [D44-B79]).

**Sympathetic cooling** is the two-species version: a coolant species (Rb, Na, Li) is laser-cooled and evaporatively cooled, and a second species with no convenient cooling transition (fermionic ⁴⁰K, ⁶Li; molecules; ions) thermalizes by interspecies collisions and is cooled "for free." The model requirement is that the interspecies elastic cross section be large compared to intraspecies losses; the canonical implementations are the ⁸⁷Rb–⁴⁰K Fermi mixture of the Jin group [D44-B21] and Rb–Cs and Li–Na mixtures used for ultracold-molecule production [D44-B23], [D44-B24] (Level A for the experiments; Level B for the rate model).

**Buffer-gas cooling** is the cryogenic counterpart for species that cannot be laser-cooled at all — most molecules. Hot molecules (from laser ablation or beam deceleration) are thermalized by collisions with cryogenic helium gas (T ~ 1–4 K) inside a cell, then loaded into a magnetic or electrostatic trap; the model is the same kinetic thermalization as sympathetic cooling but with the buffer gas as an infinite heat bath at fixed T, so the species equilibrates *to* the buffer temperature rather than below it. Buffer-gas sources feed Stark/Zeeman decelerators and magneto-optical traps for molecules such as CaF, SrF and YO — the platform of molecular clocks and ultracold-molecule assembly [D44-B68], [D44-B93] (Level B; review-level confidence).

**Worked Example D44-6.4 — Elastic collision rate in an evaporating ⁸⁷Rb gas.** Consider the mid-evaporation stage of a BEC experiment: peak density n = 10¹⁸ m⁻³ (10¹² cm⁻³), T = 2 µK, scattering length a = 98 a₀ = 98 × 5.29 × 10⁻¹¹ m ≈ 5.18 × 10⁻⁹ m, mass m = 1.44 × 10⁻²⁵ kg.

σ_el = 8πa² = 8π(5.18 × 10⁻⁹)² ≈ 6.75 × 10⁻¹⁶ m².
v̄ = √(8k_BT/πm) = √(8 × 1.381 × 10⁻²³ × 2 × 10⁻⁶/(π × 1.44 × 10⁻²⁵)) = √(2.21 × 10⁻²⁸/4.52 × 10⁻²⁵) ≈ 2.21 × 10⁻² m·s⁻¹.
Γ_coll = nσv̄ = (10¹⁸)(6.75 × 10⁻¹⁶)(2.21 × 10⁻²) ≈ 14.9 s⁻¹.

Unit check: m⁻³·m²·m·s⁻¹ = s⁻¹ ✓. So each atom suffers ~15 elastic collisions per second; an evaporation ramp lasting a few seconds provides ~30–50 collisions per atom — comfortably above the ~3–5 needed for rethermalization, which is why runaway is achievable. Cross-check: doubling density doubles Γ_coll, but v̄ ∝ √T so the rate scales as n√T — as T falls during evaporation, n must rise faster (deeper compression) to keep Γ_coll above the loss rate; this is the quantitative reason evaporation ramps combine RF truncation with trap compression (Level B; the 8πa² factor assumes identical bosons in the low-energy limit, [D44-B77]).

**Figure D44-6.4 — Evaporative cooling phase-space flow (schematic).** Panel (a): energy distribution f(E) with truncation at U = ηk_BT; the shaded tail above U is removed by the RF knife, and elastic collisions repopulate the tail from below — the rethermalization that drives T downward. Panel (b): trajectory in the (N, T) plane during a forced-evaporation ramp: N falls roughly exponentially while T falls as a power of N; the slope d ln T/d ln N ≈ −1/γ_eff with γ_eff ~ 3–5 measures efficiency, and the trajectory ends at the BEC transition where the phase-space density saturates. Panel (c): the runaway condition Γ_coll > Γ_loss plotted as a boundary in the (n, T) plane — points above the boundary evaporate successfully, points below stall; compression moves the operating point upward. (To be rendered in Part 13 archive; description fixed here.)

## 6.5 Optical-lattice Hubbard models

An optical lattice — the standing-wave intensity pattern of counter-propagating lasers, §5.5 and §4.7 — turns the continuous many-body problem into a discrete lattice model. In the tight-binding limit each lattice site is a potential minimum approximated as a harmonic oscillator; atoms tunnel between neighboring sites with amplitude J (bosons) or t (fermions) and interact via on-site s-wave interactions U. The **Bose–Hubbard Hamiltonian** is

Ĥ_BH = −J Σ_{⟨ij⟩} (b̂_i† b̂_j + h.c.) + (U/2) Σ_i n̂_i(n̂_i − 1) − μ Σ_i n̂_i,

with J the nearest-neighbor tunneling, U the on-site interaction energy, μ the chemical potential and ⟨ij⟩ nearest-neighbor pairs (Level A; [D44-B22], [D44-B77], [D44-B78]). The two dimensionless parameters U/J and μ/J span the phase diagram: small U/J gives a superfluid (delocalized atoms, phase coherence); large U/J gives a Mott insulator (integer filling, suppressed number fluctuations, gap to particle–hole excitations).

In the tight-binding approximation the parameters are computable from lattice depth V₀ in units of recoil energy E_r = ℏ²k_L²/2m:

J/E_r ≈ (4/√π)(V₀/E_r)^{3/4} exp(−2√(V₀/E_r)),    U/E_r ≈ √(8/π) k_L a_s (V₀/E_r)^{3/4},

with a_s the s-wave scattering length (Level B for prefactors; harmonic-approximation form; exact values require band-structure calculation, [D44-B77], [D44-B78]). J decreases exponentially with lattice depth while U grows as a power law — which is why the superfluid–Mott transition is reached simply by ramping V₀ up. The mean-field critical point is **(U/J)_c ≈ 5.8 for a 3D cubic lattice at unit filling** (the working criterion cataloged in the TOC; quantum Monte Carlo gives a somewhat different value ~29.3 for the same geometry depending on convention — the discrepancy is a known source of confusion between U/J and U/zJ conventions; flag Level B, [D44-B22], [D44-B77]).

The **Fermi–Hubbard Hamiltonian** replaces bosons with spin-1/2 fermions and adds the constraint of at most one particle per spin state per site; at half-filling and strong U the low-energy physics is the antiferromagnetic Heisenberg model with superexchange coupling J_ex = 4t²/U — the model believed to underlie high-T_c superconductivity, now simulated with single-site resolution in quantum-gas microscopes [D44-B78]. The 2002 Greiner et al. observation of the bosonic Mott transition — the collapse of the interference pattern and the appearance of a gap as V₀ crossed the critical value — remains the canonical experimental demonstration that the Hubbard model is not a metaphor but a description of real atoms [D44-B22] (Level A for the experiment; Level B for the numerical criterion).

## 6.6 BEC mean-field model

The Gross–Pitaevskii equation is the mean-field model of a weakly interacting Bose condensate:

(iℏ ∂/∂t) ψ(r,t) = [−(ℏ²/2m)∇² + V_ext(r) + g|ψ|²] ψ,    g = 4πℏ²a_s/m,

with ψ normalized to the condensate atom number, a_s the scattering length and g the interaction coupling — the s-wave pseudopotential result for dilute gases (Level A; [D44-B19], [D44-B20], [D44-B77]). The model treats every atom as moving in the mean field of all others; it is valid when n a_s³ ≪ 1 (dilute) and k_B T ≪ μ (condensed fraction dominant) — the conditions engineered by evaporative cooling.

The **Thomas–Fermi approximation** neglects the kinetic term where the interaction dominates: the ground-state density is the inverted parabola

n(r) = n_0(1 − r²/R_TF²),    n_0 = μ/g,    R_TF = √(2μ/mω̄²),

with μ the chemical potential and ω̄ the geometric-mean trap frequency. Minimizing the energy functional gives the chemical potential

μ = (ℏω̄/2)(15Na_s/a_ho)^{2/5},    a_ho = √(ℏ/mω̄),

and the critical temperature for condensation in a harmonic trap is

T_c = (ℏω̄/k_B)(N/1.202)^{1/3}   (thermodynamic limit; finite-size corrections ~ N^{−1/3}).

(Level A for both formulas within the ideal-gas/harmonic approximation; Level B for real experiments where interactions shift T_c by a few percent and anharmonicity distorts the profile, [D44-B77].)

The model's scope and failure are equally instructive: it describes the condensate but not the thermal cloud (two-component models extend it), it breaks down near a Feshbach resonance where a_s diverges (→ §6.7), and it cannot describe strongly correlated lattice physics (→ §6.5). Its predictions — inverted-parabola density profiles, collective-mode frequencies (the monopole mode at √5ω̄ in the TF limit), and interference of two condensates — have all been verified quantitatively, which is why it is the default model of the field [D44-B77] (Level A).

**Worked Example D44-6.6 — Critical temperature and Thomas–Fermi radius for a ⁸⁷Rb condensate.** Take N = 10⁶ atoms, isotropic trap ω̄ = 2π × 100 Hz = 628 rad·s⁻¹, m = 1.44 × 10⁻²⁵ kg, a_s = 98 a₀ = 5.18 × 10⁻⁹ m.

a_ho = √(ℏ/mω̄) = √(1.055 × 10⁻³⁴/(1.44 × 10⁻²⁵ × 628)) = √(1.055 × 10⁻³⁴/9.04 × 10⁻²³) ≈ 1.08 × 10⁻⁶ m.
T_c = (ℏω̄/k_B)(N/1.202)^{1/3} = (1.055 × 10⁻³⁴ × 628/1.381 × 10⁻²³) × (8.319 × 10⁵)^{1/3}
    ≈ 4.80 × 10⁻⁹ K × 94.0 ≈ 4.5 × 10⁻⁷ K ≈ 450 nK.

Here (N/1.202)^{1/3} = (10⁶/1.202)^{1/3} = (8.319 × 10⁵)^{1/3} ≈ 94.0 ✓; unit check: ℏω̄/k_B has units of K ✓.

μ = (ℏω̄/2)(15Na_s/a_ho)^{2/5}: 15Na_s/a_ho = 15 × 10⁶ × 5.18 × 10⁻⁹/1.08 × 10⁻⁶ ≈ 71.9; 71.9^{2/5} = e^{(2/5)ln71.9} = e^{(2/5)(4.276)} = e^{1.710} ≈ 5.53. μ ≈ (1.055 × 10⁻³⁴ × 628/2) × 5.53 ≈ 1.83 × 10⁻³¹ J → μ/k_B ≈ 13.2 µK.
R_TF = √(2μ/mω̄²): with ω̄² = 628² = 3.94 × 10⁵ s⁻², mω̄² = 1.44 × 10⁻²⁵ × 3.94 × 10⁵ = 5.68 × 10⁻²⁰ kg·s⁻²; 2μ = 3.66 × 10⁻³¹ J; ratio = 6.44 × 10⁻¹² m²; √ = 2.54 × 10⁻⁶ m ≈ 2.5 µm. Unit check: J/(kg·s⁻²) = m² ✓.

The radius is small because ω̄ = 2π × 100 Hz is a *tight* trap; laboratory condensates in shallower traps (ω̄ ~ 2π × 10–30 Hz) or with N ~ 10⁷–10⁸ reach R_TF ~ 50–200 µm. The numbers demonstrate the model's scaling: T_c ∝ ω̄N^{1/3} and R_TF ∝ N^{1/5}ω̄^{−4/5} (Level B; [D44-B77]).

## 6.7 BCS–BEC crossover model

For fermionic atoms — ⁶Li, ⁴⁰K — the mean-field description of §6.6 fails because identical fermions cannot occupy the same state; the relevant physics is pairing. Sweeping a magnetic Feshbach resonance tunes the s-wave scattering length a_s through zero to ±∞, interpolating between a BCS superfluid of weakly bound Cooper pairs (a_s < 0, large) and a BEC of tightly bound molecules (a_s > 0, small) — the **BCS–BEC crossover**. At unitarity (a_s → ∞) the scattering length drops out and the system becomes *universal*: all thermodynamic quantities scale with the Fermi energy E_F = ℏ²k_F²/2m, k_F = (3π²n)^{1/3}, and the only dimensionless parameter is T/T_F (Level A; [D44-B21], [D44-B77], [D44-B93]).

The **Tan relations** are the model's working tool: the high-momentum tail of the momentum distribution is n_σ(k) → C/k⁴, where C is the *contact* — a single quantity encoding all short-range pair correlations. The energy satisfies ∂E/∂(1/a_s) = ℏ²C/(4πm) (the adiabatic theorem relating energy to scattering length), and at unitarity the ground-state energy per particle is E/N = ξ·E_F with the Bertsch parameter ξ ≈ 0.376 (measured values cluster at 0.37–0.42 across experiments; Level A for the relations, Level B for the precise ξ, [D44-B77], [D44-B93]). The contact has been measured directly by rf spectroscopy and by the momentum-tail imaging that gives the k⁻⁴ law its name.

The model's phase structure: below the superfluid critical temperature T_c ≈ 0.17 T_F at unitarity the gas is a superfluid with a pairing gap Δ; above it a pseudogap regime shows performed pairs without phase coherence; the normal state above T* ~ 0.2–0.3 T_F is a strongly interacting Fermi liquid. These boundaries are themselves model-dependent and actively researched — the crossover regime is where few-body physics (§6.8) and many-body physics meet, and where the models are least certain (Level B; [D44-B77], [D44-B93]).

## 6.8 Few-body/Efimov model

Three-body physics has its own universal model. For three identical bosons with large scattering length, Efimov's 1970 prediction gives an infinite geometric series of three-body bound states (trimers) with energies

E_n = E_* e^{−2πn/s₀},   n = 0, 1, 2, ...

where s₀ ≈ 1.00624 is the Efimov parameter for identical bosons and the scaling factor between adjacent trimer energies is e^{2π/s₀} ≈ 515, i.e., each successive trimer is ~22.7× larger in size and ~515× shallower — the famous discrete scale invariance (Level A for the theory; Level B for the numerical s₀, [D44-B77], [D44-B93]).

The experimental signature is in three-body recombination: three atoms collide and form a deeply bound dimer plus a free atom, a loss process whose rate L₃ depends on a_s. The Efimov model predicts **log-periodic modulation** of L₃ versus a_s: minima at a_s values where a trimer sits at the three-body breakup threshold (destructive interference suppresses recombination) and resonant maxima where a trimer is right at threshold (enhanced recombination). For ¹³³Cs the first Efimov resonance was observed at a_s ≈ −850 a₀ and subsequent features spaced by the ~22.7 scaling factor — direct confirmation of discrete scale invariance in a table-top experiment (Level A; [D44-B77], [D44-B93]). For ⁸⁷Rb the Efimov features appear at different a_s values because the three-body parameter (set by short-range physics) differs by species — a reminder that the universal model has one non-universal input per species (Level B).

The model also governs atom–dimer and four-body physics, predicts recombination minima that can *stabilize* ultracold gases against three-body loss at magic scattering lengths, and underlies the few-body physics of ultracold molecules — Efimov trimers of molecules, tetramers, and the few-body problem of the BEC–BCS crossover all share the same logarithmic-periodic structure (Level B; [D44-B77], [D44-B93]).

## 6.9 Frequency-comb model

The frequency-comb model describes the mode-locked laser as a phase-coherent frequency divider. The comb equation ν_n = nf_rep + f_ceo (§4.8) is exact for an ideal mode-locked oscillator; the *noise model* is what makes it useful for metrology. Each comb tooth inherits noise from two RF-domain quantities: fluctuations of f_rep (cavity-length noise, pump-noise coupling) and fluctuations of f_ceo (dispersion noise in the oscillator). The phase noise of tooth n is

S_φ,n(f) = n²S_φ,rep(f) + S_φ,ceo(f) + S_φ,cav(f),

so high-n teeth carry proportionally more repetition-rate noise — the reason combs are stabilized by locking f_rep and f_ceo to RF references, reducing the optical-domain noise problem to two radio-frequency servo problems (Level A; [D44-B30], [D44-B71]).

The CEO beat has a physical origin in the *self-referencing loop*: the f–2f interferometer measures f_ceo = beat between doubled tooth n and tooth 2n, and feedback to an AOM, EOM or pump power nulls it. The model predicts the residual f_ceo noise after locking — set by the servo bandwidth and the f–2f SNR — and the residual f_rep noise set by the cavity or RF lock. For clock comparisons the relevant figure is the comb's contribution to the optical-frequency instability, which in state-of-the-art systems is below 10⁻¹⁸ at 1 s when the comb is referenced to an ultrastable cavity or to the clock laser itself (Level B; [D44-B71], [D44-B72]).

The model also explains why the comb is a *transfer* standard rather than a *primary* one: its absolute accuracy is bounded by the RF references (GPS-disciplined oscillators, ~10⁻¹³) unless f_rep is locked to an optical cavity or atomic reference — the chain of traceability that runs from the SI second (Cs hyperfine, §5.8) through optical clocks to combs to user lasers (Level A; [D44-B88], [D44-B90]).

## 6.10 Optical-clock systematic-shift models

The optical-clock model decomposes the measured frequency into the unperturbed atomic transition plus a sum of systematic shifts, each modeled separately and budgeted in quadrature:

ν_meas = ν_0 + Δν_BBR + Δν_lattice + Δν_density + Δν_Zeeman + Δν_grav + Δν_Dick + ...

Each shift has a known functional form and a controllable coefficient; the art is driving every term below the 10⁻¹⁸ level. The models:

- **BBR (blackbody radiation):** thermal radiation shifts the clock transition through the differential scalar polarizability Δα(0). For a Sr lattice clock the shift is Δν_BBR ≈ −2.3 Hz at 300 K (fractional ~5 × 10⁻¹⁵), scaling as T⁴ through the mean-squared field ⟨E²⟩ ∝ T⁴; cryogenic operation or precise temperature control of the radiation environment reduces it to the 10⁻¹⁸ level (Level B for coefficients; [D44-B72], [D44-B73]).
- **Lattice light shift:** the optical lattice itself shifts the transition via AC Stark effect; at the *magic wavelength* the differential polarizability of ground and excited states vanishes and the E1 shift cancels, leaving only higher-order terms (hyperpolarizability ∝ I², multipolar polarizability, hyperfine-mediated shifts) that are modeled and tuned out by choosing lattice depth and polarization (Level A for the mechanism; Level B for residual coefficients; [D44-B38], [D44-B73]).
- **Density shift:** atom–atom collisions shift the transition; for fermionic clocks (¹⁷¹Yb, ⁸⁷Sr) s-wave collisions are Pauli-suppressed and the shift scales with p-wave contributions ∝ T, making ultracold operation doubly valuable; for bosonic clocks it is ∝ n·a_s·(scattering lengths) and is controlled by diluting the sample (Level B; [D44-B72], [D44-B73]).
- **Zeeman shift:** the linear Zeeman effect is canceled by averaging over ±m_F or by operating at m_F = 0; the residual quadratic shift Δν_Z = βB² must be extrapolated to B = 0 with measured β (Level A; [D44-B72]).
- **Gravitational redshift:** Δν/ν = gh/c² = 1.09 × 10⁻¹⁶ per meter of height difference — now the dominant uncertainty in comparing clocks at different locations and a measurable effect at the 10⁻¹⁸ level for clocks separated by centimeters (Level A; [D44-B72], [D44-B88]).
- **Dick effect:** pulsed interrogation aliases local-oscillator frequency noise into the measured average; the model gives the aliased variance as an integral of the LO noise spectrum weighted by the interrogation sensitivity function — the reason clocks use dead-time-free interrogation or ultrastable LO lasers (Level A; [D44-B72], [D44-B74]).

**Worked Example D44-6.10 — Systematic budget for a Sr lattice clock.** Representative mid-2020s values for a state-of-the-art ⁸⁷Sr clock (illustrative budget, not a specific published evaluation — coefficients Level B, [D44-B72], [D44-B73]):

| Shift | Magnitude (fractional) | Control |
|-------|----------------------|---------|
| BBR | 5 × 10⁻¹⁵ at 300 K | cryogenic shield / T-stabilized environment → ~10⁻¹⁸ |
| Lattice light | ~10⁻¹⁵ | magic wavelength + depth extrapolation → ~5 × 10⁻¹⁹ |
| Density | ~10⁻¹⁶ | dilute sample / p-wave suppression → ~10⁻¹⁸ |
| Zeeman (quadratic) | ~10⁻¹⁷ | ±m_F averaging → ~10⁻¹⁸ |
| Gravitational redshift | 1.1 × 10⁻¹⁶/m | geodetic survey → ~10⁻¹⁸ |
| Dick effect | ~10⁻¹⁷ | dead-time-free interrogation → ~5 × 10⁻¹⁸ |
| **Total (quadrature)** | | **~2 × 10⁻¹⁸** |

Unit check: all entries are fractional frequency shifts ν_shift/ν_0 (dimensionless); the quadrature sum √(Σδ_i²) = √(1 + 0.25 + 1 + 1 + 1 + 2.5)×10⁻¹⁸-ish ≈ 2 × 10⁻¹⁸ ✓. The budget demonstrates the model's logic: no single shift dominates after control; the total is set by whichever residual is largest — here BBR and Dick — and improving the clock means attacking the largest remaining term, not all terms equally. Real published budgets reach total uncertainties of a few ×10⁻¹⁸ (e.g., [D44-B39], [D44-B40]).

## 6.11 Atom-interferometer models

The atom-interferometer model treats the atomic wavepacket as a quantum particle propagating in a gravitational/inertial field, with laser pulses imprinting phase. The three-pulse Mach–Zehnder phase φ = k_eff·a·T² (§4.10) is exact for a uniform field; the *noise models* are what determine real sensitivity. **Vibration noise**: mirror vibrations enter as δφ = k_eff·δx(t₁) − 2k_eff·δx(t₂) + k_eff·δx(t₃) — a second-difference filter with sensitivity peaked near f ~ 1/(2T); the model predicts that passive isolation, active feed-forward from a classical accelerometer, or gradiometric common-mode rejection each suppress different parts of the spectrum (Level A; [D44-B75]). **Coriolis compensation**: Earth's rotation couples to the atomic velocity as an effective acceleration a_Cor = 2Ω×v, giving φ_Cor = 2k_eff·(Ω×v)T² — a bias for gyroscope-grade measurements that must be modeled and subtracted; for gravimeters it is a small correction (~10⁻⁸ g) but for rotation sensing it is the signal itself (Level A; [D44-B75]).

The model also organizes the *scale-factor* stability: φ = k_eff·a·T² assumes k_eff and T are known constants, but k_eff depends on laser frequency (and hence on the same optical references the interferometer may be comparing) and T depends on pulse timing; the model treats these as calibration parameters with their own uncertainties, propagated into the final acceleration measurement. For equivalence-principle tests the differential phase between two species or two isotopes is the observable, and the model's job is to ensure all species-dependent systematics (different k_eff, different recoil, different magnetic sensitivity) are below the target η ~ 10⁻¹³–10⁻¹⁵ (Level B; [D44-B43], [D44-B75]).

## 6.12 Quantum-optics measurement models

The quantum-optics measurement model describes detection as a positive operator-valued measure (POVM): outcomes i occur with probability p(i) = Tr(ρE_i), where {E_i} are positive operators summing to identity. At the engineering level the relevant POVMs are photon counting (E_n = |n⟩⟨n|, outcome the photon number), homodyne detection (projector onto quadrature eigenstates, outcome a continuous quadrature value), and heterodyne detection (joint measurement of both quadratures with vacuum-added noise). The model's power is that it separates *what is measured* from *how well*: the classical Fisher information of the POVM bounds the achievable precision, and different measurements of the same state can have vastly different information content (Level A; [D44-B56], [D44-B76]).

The **noise-budget model** compares measurement strategies. For a coherent state the quadrature variance is ΔX² = 1/4 (shot noise); a squeezed state with squeezing parameter r has ΔX² = e^{−2r}/4 in the squeezed quadrature at the cost of anti-squeezing in the conjugate — the model predicting that homodyne detection of squeezed light beats the shot-noise limit by up to the squeezing factor (10–15 dB demonstrated; Level A; [D44-B49], [D44-B80]). For photon-number-resolving detection the POVM projects onto Fock states and the statistics reveal sub-Poissonian or superbunching behavior invisible to linear detectors — the model underlying tests of photon antibunching (Level A; [D44-B50], [D44-B80]).

The **homodyne/heterodyne detection model** gives the photocurrent: homodyne mixes the signal with a strong local oscillator at the same frequency, producing i ∝ Re(α_LO*·α_sig) with noise set by the LO shot noise — the model predicting that homodyne detection of a weak signal has SNR limited by vacuum noise, not by detector dark noise, for sufficient LO power. Heterodyne detects both quadratures simultaneously at the cost of 3 dB additional noise from the image band — the model explaining why heterodyne is preferred for frequency/phase measurement while homodyne is preferred for quadrature squeezing measurements (Level A; [D44-B56], [D44-B58], [D44-B80]).

## 6.13 Model hierarchy

The treatise's models form a hierarchy of approximations, each valid in a regime and failing in a predictable way. The catalog:

| Model | Variables | Key parameters | Valid when | Fails when |
|-------|-----------|---------------|------------|------------|
| Ideal two-level atom | ρ_ee, ρ_ge | Ω, Δ, Γ | Single transition, weak drive, no decay channels | Multilevel structure, strong drive, decay to other states |
| Optical Bloch equations | ρ_ij | + Γ_ij, Ω_ij | Coherent dynamics, few levels | Many levels, motional coupling, entanglement |
| Master equation | ρ (full) | + dissipators | Open quantum system | Computational cost for many atoms |
| Laser rate equations | N₂, Φ | R_p, σ, τ | Incoherent gain medium | Coherent effects, spatial hole burning, Q-switching |
| Gaussian beam | I(r,z), w(z) | w₀, z_R, P | Paraxial, TEM₀₀ | High NA, multimode, non-paraxial |
| Cavity mode | a, a† | g, κ, γ | Single mode, weak coupling | Multimode, strong coupling, bad cavity |
| Plane-wave light | E(x,t) | k, ω, E₀ | Uniform illumination | Focused beams, standing waves, gradients |
| Shot-noise detection | N_photons | ℜ, NEP | Classical light | Squeezed light, single photons, quantum states |
| Squeezed-noise detection | X, P quadratures | r, η | Nonclassical states | Classical noise, loss, dephasing |

The hierarchy's practical use is *model selection*: start with the simplest model that captures the observable, verify its assumptions hold, and only descend to the next level when a prediction fails or an assumption is violated. The experimentalist who knows that the two-level model fails for alkali atoms (multilevel structure, §5.4) and that the rate-equation model fails for mode-locked lasers (coherent pulse formation, Part 7) avoids the two most common modeling errors — over-simplification and unnecessary complexity (Level B; synthesis of §§6.1–6.12).

The table also defines the *boundary conditions* for the treatise's experimental content: Parts 8–10 describe the apparatus that operates within these models; Part 11 describes the applications that push them to their limits; Part 12 describes the frontier where the models themselves are being extended. The models are not the physics — they are the compression of the physics into computable form, and knowing their limits is knowing where new physics lives.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IX — Experimental, Computational and Applied Physics
CURRENT DOMAIN:        44 — Atomic, Molecular and Optical Experimental Physics
CURRENT DOCUMENT ID:   PHYS-D44
CURRENT PART:          6 COMPLETE; Parts 1–6 done
CURRENT CHAPTER:       Part 6 §§6.1–6.13 complete (all subsections; Part 6 finished)
COMPLETED SECTIONS:    Part 6 §§6.1–6.13 — §6.0 corrections/errata (I_sat relabeled:
                       isotropic 3.577 mW/cm² vs cycling 1.669 mW/cm² [B96]; §4.3→§5.3
                       α confirmed closed with [B97] anchor; 2024–2025 Nobel rows added
                       [B99]); laser rate equations (four-level, quasi-three-level,
                       threshold, slope efficiency, relaxation oscillations); cavity-QED
                       (g, κ, γ, Purcell factor, strong/bad-cavity regimes);
                       Doppler/sub-Doppler cooling models (dressed-atom picture,
                       Sisyphus, VSCPT, EIT cooling); evaporative/sympathetic/buffer-gas
                       (runaway criterion Γ_coll = nσv̄, evaporation efficiency);
                       Bose-Hubbard/Fermi-Hubbard (J, U, Mott criterion U/J ≈ 5.8);
                       Gross–Pitaevskii (TF profile, T_c = ℏω̄(N/1.202)^{1/3}/k_B);
                       BCS–BEC crossover (unitary gas, Tan relations, contact C,
                       Bertsch ξ ≈ 0.376); Efimov (E_n = E_*e^{−2πn/s₀}, s₀ ≈ 1.00624,
                       scaling ~22.7, recombination minima/maxima); frequency-comb
                       noise model (S_φ,n = n²S_φ,rep + S_φ,ceo + S_φ,cav);
                       clock systematics (BBR T⁴, lattice magic wavelength, density,
                       Zeeman, redshift gh/c², Dick effect); AI noise models
                       (vibration second-difference, Coriolis); quantum-optics
                       measurement models (POVM, shot vs squeezed noise, homodyne/
                       heterodyne); §6.13 model hierarchy table (9 model levels)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 7 §§7.1–7.10 (phenomena & mechanisms, ~6,750 w);
                       Parts 8–15 (see TOC_AND_ALLOCATION.md)
APPROXIMATE WORD COUNT: 7,235 this installment (true wc -w count);
                       cumulative = 37,290 (prior installments, wc -w) + 7,235 = 44,525
SOURCES CONSULTED:     [D44-B17–B24, B30, B34, B36–B43, B49–B50, B54–B59, B66,
                       B70–B79, B80–B81, B87–B88, B90, B93, B96–B99] — primary papers,
                       reviews, textbooks, metrology standards; no sources outside
                       BIBLIOGRAPHY.md
EQUATIONS DOCUMENTED:  laser rate equations (four-level, quasi-three-level);
                       η_slope; P_trans; ω_RO; g = d√(ℏω/2ε₀V_m)/ℏ; κ = πFSR/ℱ;
                       F_P = (3/4π²)(Q/V_m)(λ/n)³ξ; α (ref §5.3, [B97] anchored);
                       Γ_coll = nσv̄, σ_el = 8πa²; Ĥ_BH; J/E_r, U/E_r tight-binding;
                       (U/J)_c ≈ 5.8; GPE; g = 4πℏ²a_s/m; TF profile; μ; T_c;
                       E/N = ξE_F; Tan ∂E/∂(1/a_s) = ℏ²C/4πm; n_σ(k) → C/k⁴;
                       E_n = E_*e^{−2πn/s₀}; ν_n = nf_rep + f_ceo;
                       S_φ,n = n²S_φ,rep + S_φ,ceo + S_φ,cav; Δν_BBR ∝ T⁴;
                       Δν_grav/ν = gh/c²; POVM p(i) = Tr(ρE_i)
WORKED EXAMPLES:       D44-6.4 (⁸⁷Rb evaporation: σ_el ≈ 6.75e-16 m²,
                       v̄ ≈ 2.2 cm/s at 2 µK, Γ_coll ≈ 15 s⁻¹ → runaway feasible);
                       D44-6.6 (⁸⁷Rb BEC: a_ho ≈ 1.1 µm, T_c ≈ 450 nK at N=10⁶,
                       ω̄=2π×100 Hz; μ ≈ 13 µK, R_TF ≈ 2.5 µm);
                       D44-6.10 (Sr clock budget: six shifts → total ~2e-18
                       fractional, quadrature sum)
FIGURES:               D44-6.4 evaporative cooling phase-space flow (schematic,
                       description fixed); Table 6.13 model hierarchy (9 levels)
IMPORTANT CONCEPTS ESTABLISHED: rate-equation models (four-level, quasi-three-level,
                       transparency pump, slope efficiency, clamping, relaxation
                       oscillations); cavity-QED parameter regime (g, κ, γ,
                       Purcell factor, strong vs bad cavity); dressed-atom picture
                       of sub-Doppler cooling; evaporation runaway criterion;
                       sympathetic/buffer-gas cooling taxonomy; Bose-Hubbard and
                       Fermi-Hubbard models with J, U, Mott criterion; Gross–Pitaevskii
                       mean field and Thomas–Fermi profile; BCS–BEC crossover and
                       Tan relations; Efimov discrete scale invariance; comb noise
                       model; clock systematic-shift budget; AI noise models;
                       POVM measurement models; model hierarchy and selection
                       criteria
CROSS-REFERENCES CREATED: D15 (quantum-optics theory, POVM), D20 (master equation),
                       D24 (squeezed-light metrology), D35 (atom-interferometer
                       sensors), D37/D38 (biophysics detection), D39 (medical
                       magnetometry), D41 (generic measurement method), D42
                       (numerical OBE/GPE simulation), D45 (accelerator beam
                       kinetics analog), D04 (SI/metrology), D27/D29/D30 (lattice
                       models in condensed matter)
UNRESOLVED RESEARCH QUESTIONS: Schawlow–Townes linewidth prefactor convention
                       remains Level B; Efimov three-body parameter for non-identical
                       species Level C where quoted; anomalous ion heating in surface
                       traps unresolved (Level B); photon-mass and short-range-gravity
                       bounds to be restated with current values at Part 15; BCS–BEC
                       crossover pseudogap boundaries model-dependent (Level B);
                       Mott-transition U/J criterion convention-dependent (U/J vs
                       U/zJ, Level B flag noted in §6.5)
KNOWN ERRORS REQUIRING REVIEW: none new; three corrections applied in §6.0
                       (I_sat relabel, §4.3 anchor, Nobel rows) per audit/BIBLIOGRAPHY_
                       GAPS_RESOLVED.md
EXACT NEXT GENERATION TASK: Write PHYS-D44-Inst-07.md covering Part 7 Phenomena &
                       Mechanisms §§7.1–7.10 (~6,750 w — laser phenomena §7.1,
                       light–matter §7.2, cooling §7.3, trapping §7.4, interference
                       §7.5, many-body §7.6, quantum-optics §7.7, Bell-test §7.8,
                       precision-measurement §7.9, ultrafast §7.10). If length requires,
                       split at the §7.5/§7.6 boundary and record the actual split here.
```

*(End of Installment 6. Parts 1–6 complete; Parts 7–15 pending.)*
