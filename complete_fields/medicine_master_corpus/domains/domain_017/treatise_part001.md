---
title: "DOMAIN 17 — NEUROPHYSIOLOGY AND SENSORY PHYSIOLOGY"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_017/treatise_part001.md
document_type: treatise
last_reviewed: 2026-11-30
department: "IV — Human Physiology and Integrative Biology"
domain: 17 of 100
target_length: "~75,000 words"
status: "IN PROGRESS — Part 001"
blueprint_reference: "`blueprint/department_04_physiology.md` (Domain 17)"
---
# DOMAIN 17 — NEUROPHYSIOLOGY AND SENSORY PHYSIOLOGY

## Treatise on the Electrical and Chemical Function of the Nervous System

**Department:** IV — Human Physiology and Integrative Biology
**Domain:** 17 of 100
**Target length:** ~75,000 words
**Status:** IN PROGRESS — Part 001
**Blueprint reference:** `blueprint/department_04_physiology.md` (Domain 17)

---






## MASTER CHAPTER HIERARCHY AND WORD ALLOCATION

| Ch | Title | Allocation |
|----|-------|-----------|
| 0 | Domain charter, scope and method | 2,000 |
| 1 | Neuron electrophysiology | 6,000 |
| 2 | Synaptic transmission | 6,000 |
| 3 | Neural integration and coding | 4,000 |
| 4 | Glial cells and the neurovascular unit | 4,000 |
| 5 | Neural plasticity: LTP, LTD and learning | 5,000 |
| 6 | Brain organization: lobes, tracts, nuclei | 5,000 |
| 7 | Autonomic nervous system | 5,000 |
| 8 | Neuroendocrine integration | 4,000 |
| 9 | Motor control | 6,000 |
| 10 | Sleep and consciousness | 4,500 |
| 11 | Somatosensation and thermoreception | 4,500 |
| 12 | Pain physiology | 5,000 |
| 13 | Vision | 5,500 |
| 14 | Audition and vestibular function | 5,000 |
| 15 | Olfaction and gustation | 3,500 |
| 16 | Multimodal integration and sensory disorders | 3,000 |
| 17 | Clinical neurophysiology: EEG, EMG, evoked potentials | 5,000 |
| 18 | Neurophysiology of disease | 6,000 |
| 19 | Neuropharmacology and clinical correlates | 3,500 |
| 20 | Synthesis and reference archive | — |
| | **Total** | **~75,000** |

---

## TREATISE — PART 001: DOMAIN CHARTER AND CHAPTERS 0–8

### 0.1 Domain charter

This treatise examines the nervous system as a physical system: how neurons generate, propagate and integrate electrical and chemical signals; how sensory organs transduce physical energy into neural codes; how the brain organizes itself into lobes, tracts and nuclei; how autonomic and neuroendocrine systems regulate the internal milieu; and how these mechanisms fail in disease. Neurophysiology is the quantitative, mechanism-level study of neural function — the discipline that converts the brain from an anatomical object into a dynamical system with measurable voltages, currents, ion concentrations and neurotransmitter fluxes.

The treatise is organized in three movements. **Part One** (this installment and its immediate successor) establishes cellular and systems fundamentals: the electrophysiology of the single neuron, synaptic transmission, glial support, plasticity, gross brain organization, autonomic regulation, and neuroendocrine integration. **Part Two** addresses sensory physiology in depth: somatosensation, pain, vision, audition, vestibular function, olfaction, gustation, and multimodal integration, closing with clinical neurophysiology testing. **Part Three** (later installments) covers motor control, sleep and consciousness, the neurophysiology of disease, neuropharmacology, and synthesis.

A governing methodological principle is **quantitative mechanism**: wherever possible, claims are expressed in measurable quantities — millivolts, milliseconds, micromolar concentrations, conduction velocities in meters per second, receptor densities, frequency tuning curves. Neurophysiology is distinguished from clinical neurology by its level of analysis: neurology diagnoses and treats patients; neurophysiology explains *how* the system works and *why* it fails. The two are inseparable in practice — every clinical correlate cited here (epilepsy, neuropathy, vertigo, anosmia) is ultimately a statement about measurable physiology gone wrong.

Terminological discipline follows the corpus convention: a *sign* is an objective finding, a *symptom* a subjective experience; *upper* vs. *lower* motor neuron lesions are distinguished throughout; "neurotransmitter" claims always specify receptor and pathway, since the same molecule can be excitatory at one synapse and inhibitory at another.

---

### 1. NEURON ELECTROPHYSIOLOGY

#### 1.1 The neuron as an excitable cell

The neuron is the fundamental signaling unit of the nervous system, but it is not simply a passive conductor: it is an **electrochemical machine** that converts chemical and mechanical stimuli into patterned voltage changes, propagates those changes at near-lightning speed along its processes, and converts them back into chemical release at its terminals. A typical cortical pyramidal neuron integrates inputs from thousands of synapses, fires action potentials at rates up to ~200 Hz, and may extend an axon over a meter in length (sciatic motor axons). The human nervous system contains on the order of 86 billion neurons and a comparable number of glial cells, joined by an estimated 10^14–10^15 synapses.

The neuron doctrine — that the nervous system is composed of discrete, individually signaling cells — was established by Santiago Ramón y Cajal through Golgi-stained preparations in the late nineteenth century, against the reticular theory of Camillo Golgi, which held that nerve cells formed a continuous syncytium. Cajal's neuron doctrine was vindicated ultrastructurally (the synaptic cleft is a real, ~20–40 nm extracellular gap) and functionally (individual neurons generate all-or-none action potentials). The doctrine underlies every modern model of neural computation: the brain is a network of discrete cells communicating at defined junctions, not a continuous protoplasmic web.

Electrophysiology rests on three biophysical facts:

1. **Selective membrane permeability.** The neuronal membrane is ~5 nm thick, largely impermeable to ions, but studded with channels and pumps that make it selectively permeable to K⁺, Na⁺, Ca²⁺, Cl⁻ and a few others.
2. **Ion concentration gradients.** Extracellular Na⁺ (~145 mM) vastly exceeds intracellular (~15 mM); intracellular K⁺ (~140 mM) vastly exceeds extracellular (~5 mM); Ca²⁺ is kept ~10,000-fold higher outside than inside. These gradients are maintained by the Na⁺/K⁺-ATPase (3 Na⁺ out, 2 K⁺ in per ATP) and represent a stored electrochemical energy — the battery that powers every signal.
3. **Capacitance and resistance.** The membrane acts as a leaky capacitor: it can store charge (capacitor) and it leaks ions slowly (resistor). This RC property sets the timescale of voltage change and the space constant of signal spread.

#### 1.2 The resting membrane potential

Every neuron maintains a resting membrane potential of approximately **−70 mV** inside relative to outside — though it ranges from about −40 mV in some visceral afferents to −90 mV in skeletal muscle fibers. The potential arises because K⁺ leaks outward through always-open "leak" channels far faster than other ions leak in, and because the Na⁺/K⁺ pump maintains the concentration gradients that drive this leak. Charge separation is confined to the membrane surfaces, producing an enormous field: −70 mV across 5 nm corresponds to ~140,000 volts per meter.

**The Nernst equation** computes the equilibrium potential for a single ion — the membrane potential at which its electrical and chemical driving forces balance:

E_ion = (RT/zF) · ln([ion]_out / [ion]_in)

At 37 °C, RT/F ≈ 26.7 mV, giving, for monovalent ions, E ≈ 61.5 mV · log₁₀([out]/[in]):

- **E_K** ≈ 61.5 · log(5/140) ≈ **−90 mV** (potassium dominates resting potential because leak conductance to K⁺ is highest)
- **E_Na** ≈ 61.5 · log(145/15) ≈ **+60 mV**
- **E_Ca** (divalent, z=2): ≈ 31 · log(2/10⁻⁴) ≈ **+120 to +130 mV** — the largest electrochemical gradient in biology, which is why Ca²⁺ influx is such a powerful trigger for exocytosis.
- **E_Cl** varies with intracellular Cl⁻, which differs by neuron type — a fact of clinical importance, since the effect of GABA depends on E_Cl (see §2.4).

The resting potential is set closer to E_K than to E_Na or E_Cl because resting conductance is dominated by K⁺ leak channels; the small Na⁺ leak depolarizes the cell slightly above E_K, and the pump contributes a few millivolts directly (electrogenic, since it moves net one positive charge out per cycle).

**The Goldman-Hodgkin-Katz (GHK) voltage equation** generalizes Nernst to multiple permeant ions weighted by their relative permeabilities. It predicts that any change in relative ion conductance shifts the membrane potential — the fundamental principle behind all synaptic potentials. If Na⁺ conductance rises transiently, the potential moves toward E_Na (depolarization, EPSP); if K⁺ or Cl⁻ conductance rises, it moves toward their (negative) equilibrium potentials (hyperpolarization or shunting inhibition, IPSP).

**Clinical correlate:** inherited channelopathies. Mutations in K⁺ or Na⁺ channel genes cause episodic ataxia, hypokalemic periodic paralysis (Ca²⁺ channel mutations alter muscle excitability), and various epilepsies — direct evidence that the quantitative values above are physiologically real, not textbook abstractions.

#### 1.3 The action potential

When depolarization reaches a **threshold** (typically ~−55 mV), a regenerative, all-or-none event ensues — the action potential (AP). Its phases:

1. **Depolarizing upstroke.** Voltage-gated Na⁺ channels activate with sub-millisecond kinetics once threshold is crossed; Na⁺ floods in down its ~75 mV electrochemical gradient. Because Na⁺ channel activation is regenerative (influx depolarizes, which opens more channels), the upstroke is self-sustaining — this is why the AP is "all-or-none."
2. **Peak (~+40 mV).** Na⁺ channels inactivate (a separate "inactivation gate" closes) within ~1 ms even while depolarized; K⁺ channels begin to activate.
3. **Repolarizing downstroke.** K⁺ efflux dominates; the membrane returns toward E_K.
4. **Hyperpolarizing undershoot (afterhyperpolarization).** K⁺ conductance remains elevated briefly, driving the potential below resting level toward E_K (~−90 mV) before settling back.

The whole event lasts ~1–2 ms in myelinated axons, ~5 ms or more in unmyelinated fibers. AP amplitude is typically 80–120 mV, determined by E_Na and E_K — it is therefore essentially independent of stimulus strength (all-or-none), though subthreshold responses are graded.

**Voltage-gated channels are proteins with characteristic kinetics and pharmacology.** Na_v channels (nine α-subunit isoforms) are blocked by tetrodotoxin and local anesthetics (lidocaine, bupivacaine) — the basis of local anesthesia and of the diagnostic nerve-block test. K_v channels govern repolarization and firing frequency; many antiepileptics (phenytoin, carbamazepine, lamotrigine) enhance Na⁺ channel inactivation. Ca_v channels trigger transmitter release and are blocked by gabapentinoids' target machinery indirectly and by toxins like ω-conotoxin.

**Ion channelopathies are a major clinical category:** mutations in Na_v1.1 cause Dravet syndrome (severe infantile epilepsy); gain-of-function mutations in Na_v1.7 cause inherited erythromelalgia (severe burning pain); Na_v1.7 loss-of-function causes congenital insensitivity to pain — a dramatic demonstration that a single channel gene can determine whether pain is felt at all.

#### 1.4 Propagation: conduction velocity and saltatory conduction

An AP at one point of axon depolarizes adjacent membrane, bringing it to threshold — the impulse propagates without decrement because each segment regenerates the full AP. Two factors determine **conduction velocity**:

- **Axon diameter** — larger axons have lower internal resistance and faster conduction (velocity roughly scales with diameter for unmyelinated fibers).
- **Myelination** — the myelin sheath (oligodendrocytes in CNS, Schwann cells in PNS) insulates the axon, raising membrane resistance ~100-fold and reducing capacitance, so current flows passively between exposed nodes rather than leaking along the whole membrane.

In myelinated fibers the AP "jumps" from node of Ranvier to node of Ranvier — **saltatory conduction** — regenerating only at ~1-μm gaps where Na_v channels are concentrated. Conduction velocities:

| Fiber class | Myelination | Diameter | Velocity | Function |
|---|---|---|---|---|
| Aα | yes | 12–20 μm | 70–120 m/s | proprioception, motor |
| Aβ | yes | 5–12 μm | 40–75 m/s | touch, vibration |
| Aδ | thin myelin | 1–5 μm | 5–30 m/s | fast pain, temperature |
| C | none | 0.2–1.5 μm | 0.5–2 m/s | slow pain, autonomic |

The clinical consequence is the **double dissociation of pain**: a sharp, well-localized "first pain" carried by fast Aδ fibers arrives within tens of milliseconds, while a dull, burning "second pain" carried by slow unmyelinated C fibers trails by seconds — the perceptual basis of the two-stage pain experience and of the dissociated sensory loss seen in selective small-fiber neuropathies. Nerve conduction studies (Part II, §17) exploit these velocities diagnostically: demyelination slows conduction (e.g., Guillain-Barré syndrome, ~20–30 m/s or less), while axonal loss reduces amplitude.

**Myelination is also a plastic phenomenon:** activity-dependent myelination contributes to learning and skill acquisition, and its failure underlies multiple sclerosis — where autoimmune demyelination converts fast saltatory conduction into slow, decremental, eventually blocked transmission, producing the characteristic waxing-waning deficits of MS.

#### 1.5 Refractory periods

After an AP, the membrane cannot immediately fire another:

- **Absolute refractory period** (~1–2 ms): Na_v channels are inactivated; no stimulus, however strong, can trigger an AP. This enforces one-way propagation and caps maximum firing rate at ~500–1000 Hz (theoretical; real neurons rarely exceed ~200–400 Hz).
- **Relative refractory period** (~3–4 ms): residual K⁺ conductance hyperpolarizes the membrane, so a stronger-than-normal stimulus is needed.

Refractory physiology is why APs cannot propagate backward, why high-frequency firing is self-limiting, and why depolarization-block (persistent Na_v activation, e.g., in some toxins) causes paralysis rather than tetany.

#### 1.6 Subthreshold signaling: graded potentials and the RC neuron

Not all neural signaling is all-or-none. Dendrites and cell bodies generate **graded potentials** — receptor potentials, synaptic potentials — whose amplitude varies continuously with stimulus intensity and which decay with distance. The membrane's RC properties mean a distal dendritic input arrives attenuated and delayed; this is why neurons have elaborate dendritic trees (to maximize input collection) and why synapses cluster on proximal dendrites and soma for stronger influence. The integration of these graded signals — the subject of §3 — is the computational heart of the neuron.

**Clinical correlates:** Lambert-Eaton myasthenic syndrome (autoantibodies against presynaptic Ca_v2.1 channels → impaired transmitter release → fatigable weakness that improves with activity, opposite of myasthenia gravis); botulinum toxin cleaves SNARE proteins and abolishes acetylcholine release, causing flaccid paralysis — direct pharmacological proof that Ca²⁺-dependent vesicle fusion is the release mechanism.

---

### 2. SYNAPTIC TRANSMISSION

#### 2.1 Electrical vs. chemical synapses

Two modes of interneuronal communication exist:

- **Electrical synapses (gap junctions):** connexin hemichannels on adjacent cells form ~1.5–2 nm pores permitting direct ionic current flow — instantaneous, bidirectional, and metabolically cheap. They synchronize activity in circuits requiring tight timing (retinal horizontal cells, cardiac myocytes, inferior olive neurons). Their speed and reliability suit reflex-like functions but cannot amplify or selectively filter signals.
- **Chemical synapses:** the dominant mode (~99% of CNS synapses). A presynaptic terminal releases a diffusible neurotransmitter across a ~20–40 nm cleft that binds receptors on the postsynaptic cell. This mode permits **directionality, amplification (one vesicle → many receptors), integration (multiple transmitter types), and modulation** (receptor regulation, reuptake, metabolism) — the flexibility that makes complex computation possible.

#### 2.2 Chemical synaptic transmission: the vesicle cycle

Transmitter release is quantal and Ca²⁺-dependent:

1. An AP invades the presynaptic terminal, opening voltage-gated Ca_v2.1 (N-type) channels clustered at the active zone.
2. Ca²⁺ influx (the steep ~10,000-fold gradient makes this influx enormous despite brief opening) binds synaptotagmin on synaptic vesicles, triggering SNARE-mediated membrane fusion.
3. Vesicle contents (acetylcholine, glutamate, GABA, monoamines, neuropeptides) are released into the cleft.
4. Neurotransmitter diffuses across the cleft (sub-millisecond) and binds postsynaptic receptors; unbound transmitter is cleared by reuptake, enzymatic degradation, or diffusion.
5. Vesicle membrane is retrieved by clathrin-mediated endocytosis and refilled with transmitter — sustaining transmission at rates up to hundreds of quanta per second.

**Quantitative features:** a single vesicle contains ~1,000–5,000 transmitter molecules; quantal release is probabilistic (~0.25–0.5 release probability per AP at many CNS synapses, up to ~1 at the neuromuscular junction). The neuromuscular junction is the most powerful synapse in the body: one motor neuron AP releases enough acetylcholine to open thousands of nicotinic receptors and reliably trigger a muscle AP — safety factor ~5-fold, which is why partial blockade (e.g., in myasthenia gravis, where ~70–80% of receptors must be lost before weakness appears) produces characteristic fatigable weakness only after sustained effort.

**Synaptic delay** — the ~0.5–1 ms between presynaptic AP and postsynaptic response — is the price of chemical transmission; it is why reflex arcs have measurable latency and why polysynaptic pathways are slower than monosynaptic ones (the clinical basis of the ankle-jerk vs. abdominal-reflex distinction in localization).

#### 2.3 Neurotransmitter classes and receptors

Major fast transmitters and their receptor pharmacology:

| Transmitter | Receptor types | Primary actions |
|---|---|---|
| **Glutamate** | AMPA, NMDA, kainate (ionotropic); mGluR (metabotropic) | Excitation; NMDA is coincidence detector gating LTP |
| **GABA** | GABA-A (Cl⁻ channel), GABA-B (Gi/o, K⁺/Ca²⁺ modulation) | Inhibition; GABA-A is benzodiazepine/barbiturate target |
| **Acetylcholine** | Nicotinic (Na⁺/K⁺/Ca²⁺ channel), muscarinic M1–M5 (metabotropic) | NMJ excitation; CNS neuromodulation |
| **Dopamine** | D1–D5 (all metabotropic, Gs/Gi) | Reward, movement ( nigrostriatal), cognition (mesocortical) |
| **Serotonin (5-HT)** | 5-HT1–7 families (mostly metabotropic) | Mood, sleep, gut motility, platelet function |
| **Norepinephrine** | α1, α2, β1–3 (metabotropic) | Arousal, sympathetic, attention |
| **Histamine, orexin, neuropeptides** | various GPCRs | Wakefulness, appetite, pain modulation |

**Ionotropic receptors** are ligand-gated ion channels producing fast (ms) EPSPs/IPSPs — AMPA, NMDA, GABA-A, nicotinic ACh, some 5-HT3. **Metabotropic receptors** (GPCRs) act through second messengers (cAMP, IP₃/DAG, Ca²⁺) producing slow (100 ms–seconds) modulatory effects — muscarinic, dopamine, most serotonin, adrenergic receptors. This speed distinction maps onto function: ionotropic receptors mediate point-to-point fast transmission; metabotropic receptors broadcast state (arousal, mood, motivation) across wide areas.

**The NMDA receptor deserves special attention** as the molecular substrate of learning: it is a coincidence detector requiring *both* glutamate binding *and* postsynaptic depolarization to relieve Mg²⁺ block, then admits Ca²⁺ — implementing Hebbian plasticity ("neurons that fire together, wire together") at the molecular level. Its excitotoxic role in stroke — massive glutamate release → Ca²⁺ overload → cell death — is the rationale for the narrow time window of neuroprotective strategies in acute ischemia.

#### 2.4 EPSPs and IPSPs: the arithmetic of inhibition and excitation

At each synapse, transmitter binding produces a **postsynaptic potential** whose sign depends on receptor and ion gradients:

- **EPSP (excitatory postsynaptic potential):** Na⁺/K⁺ influx through AMPA or nicotinic channels depolarizes the membrane toward ~0 mV — graded, local, decaying over ~10–20 ms and over tens to hundreds of micrometers.
- **IPSP (inhibitory postsynaptic potential):** two mechanisms — (a) GABA-A opens Cl⁻ channels; in mature neurons intracellular Cl⁻ is low (kept low by KCC2 cotransporters), so Cl⁻ influx hyperpolarizes toward E_Cl (~−70 to −80 mV); (b) GABA-B and some others open K⁺ channels or inhibit Ca²⁺ channels, producing slow hyperpolarization; (c) "shunting inhibition" — opening channels that hold the membrane near rest, reducing input resistance so other EPSPs are shunted away without changing voltage much. Shunting inhibition is computationally powerful: it divides rather than subtracts inputs.

The EPSP/IPSP balance at the axon initial segment determines whether threshold is reached — this is **neural integration** (§3) and the pharmacological basis of countless drugs: benzodiazepines and barbiturates potentiate GABA-A (more inhibition → sedation, anxiolysis, at high dose respiratory depression); excitotoxic imbalance underlies seizures; SSRIs shift the monoamine balance.

**Developmental note with clinical weight:** in the fetus and neonate, KCC2 expression is low, intracellular Cl⁻ is high, and GABA is **excitatory** — which is why neonatal seizures are treated differently and why abrupt GABAergic withdrawal (e.g., in neonatal abstinence) produces hyperexcitability.

#### 2.5 Modulation of synaptic transmission

Transmission is not fixed — it is regulated at every stage:

- **Presynaptic autoreceptors** (e.g., α2-adrenergic, 5-HT1A, GABA-B on terminals) provide feedback inhibition of release — the mechanism by which many antidepressants and antipsychotics modulate transmitter levels indirectly.
- **Retrograde signaling:** postsynaptic cells release endocannabinoids or NO that suppress presynaptic release — a feedback mechanism now implicated in pain, appetite and addiction.
- **Reuptake transporters:** serotonin (SERT), dopamine (DAT), norepinephrine (NET) and glutamate (EAATs) clear transmitters; SSRIs block SERT; cocaine blocks DAT/NET/SERT producing euphoria; these are among the most successful molecular targets in medicine.
- **Enzymatic degradation:** acetylcholinesterase (target of nerve agents and donepezil), MAO/COMT for monoamines.
- **Volume transmission:** monoamines and neuropeptides diffuse beyond the synapse to act on distant receptors — the anatomical basis of the diffuse modulatory systems (locus coeruleus-norepinephrine, raphe-serotonin, ventral tegmental-dopamine, basal forebrain-acetylcholine) that set global brain state.

#### 2.6 Synaptic dysfunction in disease

- **Myasthenia gravis:** antibodies against postsynaptic nicotinic ACh receptors → fatigable weakness; treatable with acetylcholinesterase inhibitors, immunotherapy.
- **Lambert-Eaton:** antibodies against presynaptic Ca_v2.1 → proximal weakness improving with activity; associated with small-cell lung cancer.
- **Botulism/tetanus:** toxins cleave SNARE proteins — botulinum blocks release (flaccid paralysis), tetanus blocks inhibitory interneuron release (spastic paralysis, "lockjaw") — elegant proof that inhibitory synapses are essential for normal tone.
- **Epilepsy:** often a disorder of excitation/inhibition balance — channelopathies, receptor mutations, or structural lesions tipping the E/I ratio.
- **Excitotoxicity:** ischemic stroke releases glutamate → Ca²⁺ overload → delayed neuronal death; the mechanistic basis of the "time is brain" emergency doctrine (an estimated ~1.9 million neurons lost per minute of untreated large-vessel occlusion).

---

### 3. NEURAL INTEGRATION AND CODING

#### 3.1 The neuron as integrator

The axon initial segment (AIS) — the axon's first ~20–40 μm, enriched in Na_v channels — is the decision point: it sums EPSPs and IPSPs arriving from the entire dendritic tree and fires an AP only when depolarization reaches threshold. This arrangement implements a **threshold nonlinearity** that makes each neuron a binary output device driven by graded analog input — the fundamental computational motif of the nervous system.

Dendrites are not passive cables. They contain active channels and generate local spikes, implement coincidence detection (NMDA receptors again), and show location-dependent plasticity — inputs on distal dendrites may require temporal summation or dendritic spikes to reach the soma. This **active dendrite** computation multiplies each neuron's capacity far beyond a simple summer.

#### 3.2 Temporal and spatial summation

- **Spatial summation:** simultaneous EPSPs from multiple synapses sum (subthreshold EPSPs combine to reach threshold). This is how "population coding" works — weak inputs from many neurons collectively drive a response.
- **Temporal summation:** successive EPSPs within ~10–20 ms (before decay) sum. This implements **coincidence detection** — the biophysical basis of sound localization (the ~microsecond interaural time differences detected by medial superior olive neurons) and of many coincidence-dependent computations.

**Frequency coding:** many neurons encode stimulus intensity by firing rate (more depolarization → higher rate, up to saturation ~200 Hz) — "rate coding." Others encode by **timing** — precisely timed spikes relative to oscillations or to other neurons' spikes — "temporal coding," increasingly recognized as essential for sensory acuity, attention and consciousness.

#### 3.3 Population coding and receptive fields

Individual neurons rarely encode absolute values; populations encode stimuli relative to context. The visual system, for example, encodes contrast and edges, not raw luminance — center-surround receptive fields (excitatory center, inhibitory surround) implemented by horizontal and amacrine cells. This principle — the brain stores and transmits *differences*, not absolutes — explains contrast constancy, why we perceive edges rather than uniform surfaces, and why neural responses saturate and adapt. Receptive fields are mapped clinically: visual field defects localize lesions to specific tracts (Part II, §13).

#### 3.4 Neural oscillations

Coherent populations of neurons generate field potentials at characteristic frequencies: delta (0.5–4 Hz, deep sleep), theta (4–8 Hz, hippocampal memory, navigation), alpha (8–13 Hz, relaxed wakefulness, occipital), beta (13–30 Hz, sensorimotor processing, anxiety states), gamma (30–80+ Hz, feature binding, attention, consciousness correlates). These oscillations are not epiphenomena: they implement gain control, temporal coordination ("binding"), and communication routing between regions — and their disruption is implicated in epilepsy (synchronous hypersynchrony), Parkinson's (beta-band excess in basal ganglia-thalamocortical loops), and schizophrenia (gamma dysregulation hypotheses).

---

### 4. GLIAL CELLS AND THE NEUROVASCULAR UNIT

#### 4.1 The revised neuron doctrine: neurons + glia

Glia were long treated as passive "glue," but they are active partners in every neural function. The CNS contains roughly equal numbers of neurons and glia (~85 billion glia in the human brain), with region-specific ratios — cerebellar cortex is neuron-dominated, while the corpus callosum and spinal white matter are glia-dominated.

**Astrocytes** — star-shaped, ~20,000 fine processes each — perform:

- **Synaptic modulation:** they enwrap synapses (tripartite synapse), take up glutamate via EAAT2 (protecting against excitotoxicity), release gliotransmitters (glutamate, ATP, D-serine) that tune synaptic strength, and regulate extracellular K⁺ — terminating excess depolarization and preventing hyperexcitability.
- **Neurovascular coupling:** astrocytes translate neural activity into local blood-flow changes via Ca²⁺-dependent release of vasoactive signals — the physiological basis of the BOLD signal in fMRI and of functional hyperemia.
- **Blood-brain barrier:** astrocyte endfeet induce and maintain barrier properties of capillary endothelium; disruption contributes to edema and barrier failure in stroke and inflammation.
- **Metabolic support:** they shuttle lactate (the astrocyte-neuron lactate shuttle hypothesis) and glycogen-derived substrates to active neurons, and recycle glutamine for transmitter synthesis.

**Oligodendrocytes** produce CNS myelin — up to ~50 layers of membrane wrapping around axons, dramatically increasing conduction velocity and reducing metabolic cost. One oligodendrocyte myelinates up to ~50 axon segments; myelin failure underlies MS and leukodystrophies. **Schwann cells** do the same in the PNS, and each myelinates only one internode — their biology underlies Guillain-Barré (immune attack on Schwann/myelin) and Charcot-Marie-Tooth disease (genetic myelinopathies).

**Microglia** are the resident immune cells — surveilling the parenchyma with motile processes, phagocytosing debris and apoptotic cells, pruning synapses during development and after injury (complement-mediated synaptic pruning is implicated in schizophrenia and Alzheimer's hypotheses), and releasing cytokines that modulate neural function. Chronic microglial activation is implicated in neurodegeneration.

**Ependymal cells** line the ventricles and choroid plexus, producing CSF; **satellite glia** support peripheral ganglia.

#### 4.2 The neurovascular unit and the blood-brain barrier

The **blood-brain barrier (BBB)** is formed by tight junctions between capillary endothelial cells, reinforced by pericytes and astrocyte endfeet. It restricts ~98% of blood-borne molecules from brain parenchyma, permits lipid-soluble molecules and those with specific transporters (glucose via GLUT1, amino acids, iron via transferrin), and actively pumps out xenobiotics via P-glycoprotein (P-gp) — the efflux pump that complicates CNS drug delivery. Clinical consequences: most drugs don't cross the BBB (why many antibiotics and chemotherapeutics fail centrally); BBB breakdown after stroke contributes to vasogenic edema; circumventricular organs (area postrema, median eminence, OVLT) are the few BBB-free windows where blood-borne signals can reach neurons — which is why the area postrema mediates chemotherapy-induced vomiting and why it can be targeted by antiemetics.

#### 4.3 Glia in disease

- **Astrocytosis** (reactive astrocytes, GFAP upregulation) is the histological hallmark of CNS injury — protective acutely, but chronic gliosis forms glial scars that impede axonal regeneration after spinal cord injury.
- **Oligodendrocyte loss** in MS causes the characteristic demyelinated plaques.
- **Microglial priming** contributes to neuroinflammation in Alzheimer's, Parkinson's and chronic pain (spinal microglial activation after nerve injury → cytokine release → central sensitization, Part II §12).
- **Alexander disease, Pelizaeus-Merzbacher** — genetic disorders of myelin/gliogenesis.

#### 4.4 Glial-neuronal metabolic coupling

The brain consumes ~20% of the body's energy at rest (~20 W) despite being ~2% of body mass — a consequence of the enormous cost of maintaining ionic gradients (the Na⁺/K⁺-ATPase alone consumes a large fraction of neuronal ATP). Astrocytes buffer this demand: they store glycogen, recycle glutamate to glutamine (the glutamate-glutamine cycle, which also prevents excitotoxic accumulation), and couple blood flow to local metabolism. This coupling is the basis of functional neuroimaging and of the vulnerability of the brain to ischemia — neurons tolerate only ~minutes of interrupted glucose/oxygen before irreversible injury begins.

---

### 5. NEURAL PLASTICITY: LTP, LTD AND LEARNING

#### 5.1 Synaptic plasticity — the modification of strength

Neural circuits are not fixed: synaptic strength changes with use, implementing learning and memory. Two canonical phenomena:

**Long-term potentiation (LTP)** — persistent strengthening of synaptic transmission following correlated pre- and postsynaptic activity. First demonstrated by Bliss and Lømo (1973) in rabbit dentate gyrus, LTP requires NMDA receptor activation (the coincidence detector) → postsynaptic Ca²⁺ influx → CaMKII activation → AMPA receptor insertion into the postsynaptic membrane → larger EPSPs. LTP in hippocampal CA1 and CA3 is widely regarded as the cellular correlate of declarative memory formation; its pharmacological blockade (NMDA antagonists like ketamine, memantine) impairs memory encoding in ways that illuminate both physiology and drug action.

**Long-term depression (LTD)** — persistent weakening, produced by low-frequency stimulation or by uncorrelated activity; involves AMPA receptor removal and phosphatase signaling. LTD is thought to underlie forgetting, extinction of conditioned responses, and refinement during development — "use it or lose it" at the synaptic level.

**Spike-timing-dependent plasticity (STDP):** the precise timing of pre- and postsynaptic spikes determines whether LTP or LTD results — presynaptic firing *before* postsynaptic firing (causal) → LTP; postsynaptic before presynaptic (non-causal) → LTD. STDP is a biologically plausible implementation of Hebbian and anti-Hebbian learning rules, and it may underlie temporal coding and sequence learning.

#### 5.2 Structural plasticity and network remodeling

Beyond synaptic weight changes, the brain remodels structurally: dendritic spine formation/pruning, axonal sprouting, neurogenesis (in humans, convincingly demonstrated only in the hippocampal dentate gyrus and possibly striatum — adult cortical neurogenesis remains debated), and large-scale network reorganization after injury. Functional imaging shows that after stroke, surviving regions can reorganize to partially compensate — the mechanism behind recovery and the rationale for early intensive rehabilitation (constraint-induced movement therapy exploits this by forcing use of the affected limb, driving cortical reorganization).

#### 5.3 Critical periods and developmental plasticity

Early life offers maximal plasticity: ocular dominance plasticity in visual cortex (Hubel and Wiesel's Nobel-winning work), language acquisition windows, and sensitive periods in auditory cortex all demonstrate that experience shapes circuits most powerfully during defined developmental windows that later close as inhibition matures and perineuronal nets form. Plasticity never disappears but becomes more restricted — adult learning engages different mechanisms (slower, more effortful, relying on existing circuits rather than wholesale rewiring).

#### 5.4 Maladaptive plasticity and clinical correlates

- **Chronic pain and phantom limb:** cortical and spinal reorganization after deafferentation produces persistent pain without peripheral input — plasticity gone wrong.
- **Tinnitus:** maladaptive plasticity after cochlear damage generates phantom auditory percepts.
- **Addiction:** drug-induced potentiation of mesolimbic dopamine circuits produces persistent synaptic changes that outlast the drug — why addiction is a disorder of learning.
- **Epileptogenesis:** after brain injury, reorganized circuits can become hyperexcitable, generating spontaneous seizures.
- **Learning/memory disorders:** Alzheimer's disease involves early synaptic dysfunction (loss of dendritic spines, impaired LTP) before neuronal death — explaining why early intervention targets synaptic function.

#### 5.5 The molecular machinery of memory

Memory consolidation requires gene transcription and protein synthesis: CREB (cAMP response element-binding protein) is a master switch; late-LTP requires new proteins synthesized in the postsynaptic neuron and delivered to potentiated synapses. Systems consolidation gradually transfers memories from hippocampus to neocortex — the mechanism behind the temporally graded retrograde amnesia of hippocampal lesions (patient H.M., whose bilateral medial temporal lobectomy abolished new declarative memory formation while sparing remote memories and procedural learning — evidence that different memory systems have different neural substrates).

---

### 6. BRAIN ORGANIZATION: LOBES, TRACTS AND NUCLEI

#### 6.1 Gross organization

The human brain (~1.4 kg, ~86 billion neurons) is organized hierarchically: **cerebrum** (two hemispheres joined by the corpus callosum), **cerebellum**, and **brainstem** (midbrain, pons, medulla), enclosed by meninges and bathed in ~150 mL of CSF within the skull. The cerebrum's surface is folded into gyri and sulci — an adaptation packing ~2.5× more cortical area into the cranial vault (total human cortical surface ~2,500 cm²).

**Lobes and their canonical functions** (with the caveat that these are statistical, not absolute):

- **Frontal lobe:** executive function, planning, personality, motor control (precentral gyrus = primary motor cortex), speech production (Broca's area, dominant hemisphere, ~95% of right-handers and ~70% of left-handers), working memory, emotional regulation.
- **Parietal lobe:** somatosensory cortex (postcentral gyrus, somatotopic homunculus), spatial attention, multisensory integration, mathematics/proprioception, reading.
- **Temporal lobe:** primary auditory cortex (Heschl's gyrus), language comprehension (Wernicke's area), memory formation (hippocampus, entorhinal cortex), visual object recognition (ventral stream), emotion (amygdala).
- **Occipital lobe:** primary visual cortex (V1, striate cortex), visual processing hierarchy (V2–V5), visual field representation.

**Deep structures:** the thalamus (sensory relay and gateway to cortex — all sensory input except olfaction passes through it), hypothalamus (homeostasis, neuroendocrine control, autonomic regulation), basal ganglia (movement selection, reward — caudate, putamen, globus pallidus, substantia nigra, subthalamic nucleus), limbic system (hippocampus, amygdala, cingulate, fornix — memory and emotion), and brainstem nuclei (cranial nerve nuclei, reticular formation, autonomic centers).

#### 6.2 White matter tracts and disconnection

Information flows through myelinated fiber bundles: the **corpus callosum** (~200 million axons) connects homologous hemispheres; **internal capsule** carries corticospinal and thalamocortical fibers (lacunar infarcts here cause pure motor or pure sensory strokes); **corticospinal tract** carries voluntary motor commands; **spinothalamic tract** carries pain/temperature; **dorsal column-medial lemniscus** carries fine touch/proprioception; **optic radiation** carries vision; ** arcuate fasciculus** connects Broca's and Wernicke's areas. Disconnection syndromes — deficits caused by severing connections rather than destroying cortex — include conduction aphasia (arcuate fasciculus), split-brain phenomena after callosotomy, and the "disconnection" explanation of certain neuropsychiatric symptoms.

#### 6.3 Somatotopy and cortical maps

The motor and somatosensory cortices are organized as **homunculi** — point-to-point body maps where adjacent body parts map to adjacent cortex, but allocation is by receptor density, not physical size: lips, fingers and tongue occupy disproportionate cortex. Plasticity can remap these representations — after amputation, the cortical territory of the lost limb is taken over by adjacent representations, contributing to phantom limb phenomena.

#### 6.4 Hierarchy and parallel processing

Sensory information ascends through hierarchical processing: primary cortex extracts basic features, association cortex integrates across modalities, and the highest levels support abstract representation and top-down modulation. Parallel pathways process different feature dimensions simultaneously (ventral "what" vs. dorsal "where/how" visual streams; dorsal vs. ventral somatosensory streams for spatial vs. object properties). The brain's organization is therefore neither strictly serial nor strictly parallel but a **recurrent, distributed network** — consistent with modern connectomics showing rich-club hub structures and small-world topology optimized for both segregation and integration.

#### 6.5 Clinical neuroanatomy correlates

Localization follows tract logic: a left internal capsule lacunar infarct → pure motor hemiparesis; right parietal lesion → left hemispatial neglect; bilateral occipital infarction → cortical blindness with preserved pupillary light reflex (the retina and subcortical pathways survive); medial temporal resection → anterograde amnesia; cerebellar lesions → ipsilateral ataxia (the cerebellum projects ipsilaterally, unlike the contralateral cortex). These localizing principles remain the foundation of neurological diagnosis.

---

### 7. AUTONOMIC NERVOUS SYSTEM

#### 7.1 Organization: sympathetic, parasympathetic, enteric

The ANS innervates smooth muscle, cardiac muscle and glands — regulating visceral function largely outside conscious control. It has two antagonistic divisions plus a semi-independent gut system:

**Sympathetic division** — thoracolumbar outflow (T1–L2/L3), short preganglionic myelinated fibers → paravertebral sympathetic chain and prevertebral ganglia → long unmyelinated postganglionic fibers. Neurotransmitter: ACh at preganglionic terminals (nicotinic receptors), norepinephrine at most postganglionic terminals (adrenergic receptors) — except sweat glands and some vessels, which are cholinergic. Functions: "fight or flight" — pupillary dilation, bronchodilation, increased heart rate/contractility, vasoconstriction in skin/GI (but vasodilation in muscle), bronchodilation, glycogenolysis, sweating, inhibition of GI motility, adrenal medullary catecholamine release (the sympathetic preganglionic fibers synapse directly on chromaffin cells — a modified sympathetic ganglion secreting ~80% epinephrine/20% norepinephrine into blood).

**Parasympathetic division** — craniosacral outflow (CN III, VII, IX, X and S2–S4), long preganglionic fibers → terminal ganglia near target organs → short postganglionic fibers releasing **acetylcholine** onto muscarinic receptors. Functions: "rest and digest" — pupillary constriction, increased GI motility and secretion, salivation, lacrimation, urination, defecation, decreased heart rate.

**Enteric nervous system** — ~500 million neurons embedded in the gut wall ("second brain"), capable of autonomous motility and secretion control; modulated by but not dependent on CNS input.

#### 7.2 Autonomic neurotransmission and receptors

- **All preganglionic neurons** release ACh → nicotinic receptors on postganglionic neurons (and chromaffin cells). Ganglionic blockers (hexamethonium) and nicotine exploit this.
- **Most sympathetic postganglionic** release norepinephrine → α1 (vasoconstriction, mydriasis), α2 (presynaptic inhibition, some CNS), β1 (cardiac), β2 (bronchodilation, vasodilation in muscle) receptors. Adrenal medulla secretes epinephrine (β2-dominant effects).
- **All parasympathetic postganglionic** release ACh → muscarinic M2 (heart, ↓rate/contractility), M3 (glands, smooth muscle contraction), M1 (CNS, glands).

#### 7.3 Autonomic reflexes and baroreflex

The **baroreflex** is the canonical autonomic feedback loop: stretch receptors (baroreceptors) in carotid sinus and aortic arch detect blood pressure → signal via glossopharyngeal/vagus to nucleus tractus solitarius → adjust sympathetic/parasympathetic outflow to restore pressure within seconds. It is the physiological basis of orthostatic tolerance and of the blood-pressure variability seen with respiration and emotion. Other reflexes: chemoreflex (carotid/aortic bodies sense O₂/CO₂/pH → ventilatory and vasomotor responses), oculocardiac reflex, micturition and defecation reflexes.

#### 7.4 Autonomic pharmacology (clinical anchors)

- **β-blockers** (propranolol, metoprolol): antagonize β1 → ↓HR, ↓contractility, ↓renin release — cornerstone of hypertension, angina, heart failure, arrhythmias; also used for tremor, anxiety, migraine prophylaxis.
- **α-blockers** (prazosin): relax vascular smooth muscle → ↓BP, used in BPH and hypertension.
- **ACE inhibitors/ARBs:** block angiotensin II → vasodilation + ↓aldosterone — first-line antihypertensives.
- **Anticholinergics:** block muscarinic receptors → dry mouth, blurred vision, urinary retention, constipation, tachycardia — the side-effect profile of many psychiatric drugs (TCAs, antipsychotics) and of scopolamine (anti-motion-sickness, exploiting vestibular-autonomic link).
- **Cholinesterase inhibitors** (donepezil): ↑ACh at both NMJ and parasympathetic synapses — used for Alzheimer's (central) and myasthenia gravis (peripheral), with predictable cholinergic side effects.
- **Sympathomimetics:** epinephrine (anaphylaxis, cardiac arrest), albuterol (β2 bronchodilation), norepinephrine infusion (vasopressor in shock).

#### 7.5 Autonomic dysfunction

- **Orthostatic hypotension:** impaired baroreflex or volume depletion → BP drop on standing → dizziness, syncope; common in elderly, diabetics, Parkinson's, and with antihypertensive polypharmacy.
- **Autonomic neuropathy:** diabetes (most common cause — vagal neuropathy → gastroparesis, orthostasis; sympathetic → resting tachycardia, anhidrosis), amyloidosis, autoimmune.
- **Raynaud's phenomenon:** exaggerated vasoconstriction of digital arteries → color changes (white-blue-red) triggered by cold/emotion.
- **Hyperhidrosis:** sympathetic cholinergic overactivity → excessive sweating; treated with botulinum toxin injections or thoracic sympathectomy.
- **POTS (postural orthostatic tachycardia syndrome):** excessive tachycardia on standing without hypotension — a disorder of autonomic regulation with prominent functional overlap.

---

### 8. NEUROENDOCRINE INTEGRATION

#### 8.1 The hypothalamus as command center

The hypothalamus (~4 grams of tissue) integrates neural and endocrine function — it is the interface between the nervous and hormonal systems. It contains:

- **Parvocellular neurosecretory neurons** — synthesize releasing/inhibiting hormones (CRH, TRH, GnRH, GHRH, somatostatin, dopamine) that travel via the **hypophyseal portal system** (a capillary loop-to-capillary loop in the median eminence) to the anterior pituitary, where they control secretion of tropic hormones (ACTH, TSH, LH/FSH, GH, prolactin, MSH).
- **Magnocellular neurons** — synthesize oxytocin and vasopressin (ADH) in cell bodies of the supraoptic and paraventricular nuclei, transport them down axons through the infundibulum to the posterior pituitary for release into blood.
- **Autonomic and behavioral centers** — the hypothalamus regulates temperature (preoptic area), hunger/satiety (arcuate nucleus — POMC/AgRP neurons), thirst (OVLT — a circumventricular organ detecting plasma osmolality), circadian rhythm (suprachiasmatic nucleus, SCN — the master clock entrained by retinal light input via the retinohypothalamic tract), and stress responses (PVN → CRH → ACTH → cortisol).

#### 8.2 Hypothalamic-pituitary axes

Four major axes regulate peripheral endocrine glands:

| Axis | Hypothalamic hormone | Pituitary hormone | Peripheral gland | Feedback |
|---|---|---|---|---|
| HPA | CRH | ACTH | Adrenal cortex → cortisol | cortisol inhibits CRH/ACTH |
| HPT | TRH | TSH | Thyroid → T3/T4 | T3/T4 inhibit TRH/TSH |
| HPG | GnRH | LH, FSH | Gonads → sex steroids | steroids inhibit GnRH/LH/FSH |
| GH | GHRH/somatostatin | GH | Liver → IGF-1 | IGF-1 inhibits GHRH, stimulates somatostatin |

**Feedback loops** are the defining feature: peripheral hormones inhibit their own upstream regulators (negative feedback). Loss of feedback produces disease: e.g., cortisol-secreting pituitary adenoma → Cushing's (ACTH-driven hypercortisolism with loss of normal diurnal rhythm and dexamethasone suppression); primary adrenal failure → Addison's (loss of cortisol feedback → high ACTH → hyperpigmentation via MSH cross-reactivity). The anterior pituitary is "blind" to hypothalamic releasing hormones in the systemic circulation — it responds only to portal-system delivery, which is why pituitary adenomas can secrete autonomously and why exogenous steroids suppress ACTH via intact negative feedback.

#### 8.3 Neuroendocrine reflexes and behavior

- **Stress response:** psychological/physical stress → hypothalamic CRH + sympathetic activation → cortisol release → metabolic mobilization, immune modulation, cardiovascular support. Chronic activation → allostatic load → hypertension, insulin resistance, immunosuppression, hippocampal atrophy.
- **Oxytocin:** released during labor, lactation, social bonding, orgasm; intranasal oxytocin studied for autism/social deficits (evidence mixed); involved in trust and pair bonding (vole studies).
- **Vasopressin:** water retention (V2 receptors in collecting ducts → aquaporin-2 insertion); loss → diabetes insipidus (massive dilute urine); SIADH → concentrated urine and hyponatremia — both are neuroendocrine emergencies.
- **Melatonin:** pineal secretion driven by SCN darkness signal → sleep initiation; circadian disruption (shift work, jet lag) → metabolic and mood disorders.

#### 8.4 Clinical neuroendocrinology

- **Pituitary adenomas:** prolactinoma (galactorrhea, amenorrhea — treat with dopamine agonists), acromegaly (GH excess → enlarged hands/feet, insulin resistance, cardiomyopathy — treat with somatostatin analogs or surgery), Cushing's disease.
- **SIADH vs. diabetes insipidus:** both present with hyponatremia/polyuria but on opposite ends — SIADH concentrates urine inappropriately; DI dilutes it. Distinguishing them is a classic neuroendocrine diagnostic exercise.
- **Hypothyroidism/hyperthyroidism:** TSH is the screening test — primary thyroid disease shows abnormal T4 with abnormal TSH; central (pituitary/hypothalamic) disease shows low T4 with inappropriately normal/low TSH.
- **Pheochromocytoma:** catecholamine-secreting adrenal tumor → episodic hypertension, headache, palpitations, sweating; diagnosed by elevated metanephrines; surgical emergency if crisis.

#### 8.5 The limbic system and emotional neuroendocrinology

The limbic system (hippocampus, amygdala, cingulate, hypothalamus, fornix) integrates emotional experience with endocrine and autonomic responses — the anatomical substrate of the **psychosomatic** connection. Stress, grief, and chronic emotional states measurably alter cortisol, immune function, and autonomic tone — the mechanism by which depression is associated with inflammation, cardiovascular disease, and impaired wound healing. Conversely, psychiatric disorders show neuroendocrine signatures: dexamethasone suppression test abnormalities in melancholic depression, blunted ACTH response in PTSD.

---

## NEXT INSTALLMENT NOTE

**Part 002** continues with the sensory systems in full depth — somatosensation (mechanoreceptors, nociceptors, thermoreceptors, proprioceptors), pain physiology (gate control, descending modulation, central sensitization), vision (phototransduction, visual pathways, accommodation), audition (cochlear mechanics, frequency coding), vestibular function, olfaction and gustation, multimodal integration, sensory disorders, and clinical neurophysiology testing (EEG, EMG, evoked potentials) — concluding with a "next installment" pointer toward motor control, sleep and consciousness, and disease chapters.

*End of Part 001.*
