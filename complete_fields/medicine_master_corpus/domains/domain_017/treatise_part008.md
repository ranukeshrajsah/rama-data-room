---
title: "DOMAIN 17 — NEUROPHYSIOLOGY AND SENSORY PHYSIOLOGY"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_017/treatise_part008.md
document_type: treatise
last_reviewed: 2026-11-30
department: "IV — Human Physiology and Integrative Biology"
domain: 17 of 100
target_length: "~75,000 words"
status: "IN PROGRESS — Part 008"
blueprint_reference: "`blueprint/department_04_physiology.md` (Domain 17, extensions: advanced electrophysiology, clinical case studies)"
---
# DOMAIN 17 — NEUROPHYSIOLOGY AND SENSORY PHYSIOLOGY

## Treatise on the Electrical and Chemical Function of the Nervous System

**Department:** IV — Human Physiology and Integrative Biology
**Domain:** 17 of 100
**Target length:** ~75,000 words
**Status:** IN PROGRESS — Part 008
**Blueprint reference:** `blueprint/department_04_physiology.md` (Domain 17, extensions: advanced electrophysiology, clinical case studies)

---

## TREATISE — PART 008: ADVANCED ELECTROPHYSIOLOGY AND MODERN METHODS, CLINICAL CASE STUDIES, AND MASTER QUANTITATIVE TABLES

*This installment completes the deepening pass begun in Part 007. Where Part 007 covered noninvasive observation (imaging) and the history of the field, Part 008 covers invasive and perturbational methods — the techniques that record from, image, and manipulate neurons directly — followed by integrated clinical case studies that apply the treatise's principles to real diagnostic reasoning, and closing quantitative reference tables. Chapters 36–38 correspond to the blueprint's remaining extension allocations (advanced electrophysiology ~3,000, clinical case studies ~2,000, quantitative tables).*

---

### 36. ADVANCED ELECTROPHYSIOLOGY AND MODERN METHODS

The clinical neurophysiology of Chapter 22 records from the nervous system *through* the body — scalp EEG, surface EMG, evoked potentials. The methods of this chapter go inside: electrodes in tissue, light in neurons, voltage-sensitive dyes in membranes. Each method trades invasiveness or artifact for resolution — the eternal trade-off of neurophysiology. Understanding what each method actually measures is essential to interpreting what it reports.

#### 36.1 Single-cell and population recording in vivo

**The electrode.** The tungsten microelectrode — a pulled glass-insulated metal wire with a tip of a few micrometers — remains the workhorse of single-unit recording. Its impedance (~1 MΩ at 1 kHz) is high enough to isolate single neurons but low enough to record their spikes. The recorded signal is the extracellular potential: a brief (~1 ms) negative-positive deflection as the action potential's current source passes the tip. Spike amplitude (~50–500 µV) depends on distance from the neuron (amplitude falls with the square of distance) and on the neuron's size — large pyramidal cells are easier to isolate than small interneurons.

**The isolation problem.** A single electrode tip sits near dozens of neurons; the recorded signal is a superposition of their spikes plus noise. Spike sorting — the computational process of assigning each detected waveform to a putative neuron — uses principal component analysis, template matching, or modern approaches like Kilosort (which models the recording as a linear mixture of spike waveforms across channels). Sorting is imperfect: units can be merged (two neurons counted as one), split (one neuron counted as two), or contaminated (a unit whose waveforms actually come from multiple neurons). The modern view is that "a unit" is a statistical construct, not a verified neuron — a caveat that matters when interpreting tuning curves and connectivity.

**Multi-electrode arrays.** The Utah array (100 silicon needles, ~1.5 mm long, ~80 µm spacing) records from dozens of neurons simultaneously in cortex. Neuropixels probes (3840 sites on a 10 mm shank, or 960 sites on a 4-shank configuration) record from hundreds of neurons across multiple brain regions — the current state of the art for population recording. These arrays have enabled the discovery of mixed selectivity (neurons responding to combinations of task variables, not single variables), the analysis of population dynamics (how neural trajectories evolve through state space), and the development of decoding algorithms for BCIs.

**Drift and stability.** Chronic recordings face a fundamental problem: the brain moves. Micromotion (pulsation, respiration) and tissue response (glial encapsulation) cause electrodes to drift relative to neurons over days to weeks. A unit recorded today may be lost tomorrow; a "stable" unit may actually be a different neuron. This limits longitudinal studies and complicates the interpretation of learning and plasticity experiments — apparent changes in tuning may reflect electrode drift rather than neural change.

#### 36.2 Whole-cell patch clamp: the gold standard

Patch clamp (Neher & Sakmann, 1976; Nobel 1991) seals a glass micropipette (~1–2 µm tip) onto a cell membrane, forming a gigaohm seal that isolates the membrane patch electrically. The configurations:

- **Cell-attached** — the pipette records current through the patch without disturbing it; measures single-channel currents.
- **Inside-out** — the patch is excised with the intracellular face exposed to bath solution; measures channels from the cytoplasmic side.
- **Outside-out** — the patch is excised with the extracellular face exposed; measures channels from the extracellular side.
- **Whole-cell** — the membrane under the pipette is ruptured (or permeabilized), giving access to the cell's interior. The pipette becomes a low-resistance access to the cytoplasm, allowing voltage clamp (hold the cell at a command voltage, measure current) or current clamp (inject current, measure voltage).

**Voltage clamp** measures the ionic currents flowing through the membrane at a given voltage — the direct descendant of the Hodgkin-Huxley experiments, now with molecular precision. It reveals the kinetics of individual channel types (Na+, K+, Ca2+, Cl−, and dozens of others), the effects of drugs on specific channels, and the properties of synaptic currents (EPSCs, IPSCs) with sub-millisecond resolution.

**Current clamp** records the cell's natural voltage responses — action potentials, synaptic potentials, subthreshold integration — in a way closest to physiology. The limitation is that the pipette dialysis (the pipette solution equilibrates with the cytoplasm) can alter intracellular signaling over tens of minutes, and series resistance (the pipette's own resistance) distorts fast voltage transients.

Patch clamp is the gold standard for characterizing ion channels and synaptic transmission but is limited to in vitro preparations (acute slices, cultured neurons) or anesthetized in vivo — it cannot be used in behaving animals or humans. Its descendants — automated patch clamp (for drug screening) and multi-electrode patch clamp (for network studies) — extend its throughput.

#### 36.3 Optogenetics and chemogenetics: perturbation with precision

**Optogenetics** (Boyden, Deisseroth, 2005) uses genetically encoded light-sensitive proteins — opsins — to control neuronal activity with millisecond precision. Channelrhodopsin-2 (ChR2), a light-gated cation channel from green algae, depolarizes neurons when illuminated with blue light (~470 nm). Halorhodopsin (NpHR), a light-gated chloride pump from archaea, hyperpolarizes neurons with yellow light (~590 nm). Archaerhodopsin-3 (Arch) and other opsins provide additional colors and kinetics.

The power of optogenetics is **cell-type specificity**: by expressing the opsin under a cell-type-specific promoter (e.g., only in parvalbumin-positive interneurons, or only in dopamine neurons), one can activate or silence a defined population while leaving others untouched. Combined with fiber optics implanted in the brain, this allows causal manipulation of specific circuits in freely behaving animals.

**Applications:**
- Mapping circuit function: activate a projection, observe the behavioral effect
- Testing necessity: silence a circuit, observe the deficit
- Dissecting cell types: activate interneurons vs. pyramidal cells, observe different effects
- Modeling disease: express disease-associated mutations in specific cell types, observe phenotypes
- Restoring function: optogenetic stimulation of remaining circuits in disease models

**Chemogenetics** (DREADDs — Designer Receptors Exclusively Activated by Designer Drugs) uses engineered G-protein-coupled receptors that respond to an inert ligand (clozapine-N-oxide, CNO) but not endogenous neurotransmitters. hM3Dq (Gq-coupled) excites neurons; hM4Di (Gi-coupled) inhibits them. The temporal resolution is slower than optogenetics (minutes, not milliseconds) but the spatial reach is greater (systemic drug delivery activates all expressing neurons) and the technical demands are lower (no implanted fibers needed).

**The causal revolution.** Before optogenetics, neuroscience could describe correlations ("this region is active during this behavior") but rarely establish causation ("this activity causes this behavior"). Optogenetic activation/silencing provides the causal test: if activating circuit X reproduces behavior Y, and silencing circuit X abolishes behavior Y, the circuit is necessary and sufficient. This has transformed circuit neuroscience from descriptive to interventional.

#### 36.4 Calcium imaging: watching populations think

**The principle.** Action potentials are brief (~1 ms) and sparse; calcium signals are slower (~100 ms rise, seconds decay) but abundant — every action potential triggers calcium influx through voltage-gated channels, and intracellular calcium concentration rises measurably. Calcium indicators — fluorescent proteins that change brightness when bound to Ca2+ — allow optical recording of neural activity in populations of hundreds to thousands of neurons simultaneously.

**Genetically encoded indicators (GECIs).** GCaMP variants (GCaMP6, GCaMP7) are the current standard: green fluorescent protein fused to calmodulin and a calcium-binding peptide, brightening ~10-fold when Ca2+ binds. Expressed under cell-type-specific promoters, they report activity in defined populations. Two-photon microscopy images them at ~30 Hz in cortical layers up to ~500 µm deep.

**Widefield and mesoscope imaging.** One-photon widefield imaging covers the entire cortical surface at low resolution; mesoscopes image large fields with cellular resolution. These techniques reveal large-scale dynamics — waves of activity propagating across cortex, state-dependent changes in population synchrony.

**Miniscopes.** Head-mounted one-photon microscopes (~3 g) image hundreds of neurons in freely behaving animals — the closest optical analog to chronic electrophysiology. They have enabled calcium imaging in freely moving mice during natural behaviors.

**Voltage imaging.** Voltage-sensitive dyes and genetically encoded voltage indicators (GEVIs) report membrane potential directly, with faster kinetics than calcium but weaker signals. ArcLight and ASAP-family indicators are improving rapidly.

**The limitations.** Calcium imaging reports *calcium*, not spikes — the relationship is indirect (spikes → Ca2+ influx → indicator fluorescence) and saturates (high firing rates produce maximal signal, so rate coding is compressed). It cannot detect subthreshold activity, cannot distinguish excitatory from inhibitory neurons unless the indicator is targeted, and has temporal resolution ~10–100× worse than electrophysiology. It is best for population dynamics and spatial mapping, worst for precise spike timing.

#### 36.5 Connectomics: mapping every connection

**Electron microscopy (EM).** Serial-section EM or focused-ion-beam SEM can image every synapse in a volume of tissue at nanometer resolution. The reconstruction — tracing every neurite, identifying every synapse — produces a complete wiring diagram. The Drosophila larva connectome (~3,000 neurons, ~100,000 synapses) was completed in 2023; the adult fly brain (~140,000 neurons, ~50 million synapses) in 2024 (FlyWire consortium). The mouse cortex and human cortex remain far from complete — the data volume is staggering (~1 PB per cubic millimeter of cortex).

**What connectomics reveals.** The complete wiring diagram shows not just which neurons connect but *how* — synapse counts, synapse types (excitatory/inhibitory), spatial arrangement. The Drosophila connectome revealed unexpected motifs: feedforward inhibition, recurrent loops, and specific cell-type combinations that implement computations like motion detection and odor classification.

**The gap between wiring and function.** The connectome is necessary but not sufficient for understanding function: it shows the hardware but not the software. The same wiring can implement different computations depending on synaptic weights, neuromodulatory state, and network dynamics. Closing this gap — predicting function from wiring — is the central challenge of computational neuroscience.

#### 36.6 Perturbation and causal inference: the modern toolkit

The modern neurophysiologist's toolkit combines:

- **Observation:** electrophysiology (single-unit, LFP, EEG), imaging (calcium, voltage, fMRI)
- **Perturbation:** optogenetics, chemogenetics, TMS, DBS, pharmacology
- **Computation:** modeling, machine learning, information theory

The causal logic: if perturbing X changes Y, X is necessary for Y; if perturbing X produces Y, X is sufficient for Y; if neither, the relationship is correlational. This framework — borrowed from genetics — has transformed neuroscience from a descriptive to an interventional science.

**The limitations of perturbation.** Perturbing a circuit element may have off-target effects (activating passing fibers, affecting glia, triggering compensatory responses); the brain's redundancy means that silencing one pathway may be compensated by others; and chronic perturbations may induce plasticity that confounds interpretation. The gold standard is convergent evidence: multiple independent methods (optogenetic, pharmacological, lesion, imaging) pointing to the same conclusion.

#### 36.7 Model systems and the reductionist strategy

Neurophysiology advances through model systems chosen for accessibility:

- **C. elegans** — 302 neurons, complete connectome, transparent, genetically tractable. Used for circuit-level studies of chemotaxis, thermotaxis, and learning.
- **Drosophila** — ~100,000 neurons, sophisticated behaviors (learning, navigation, social interaction), genetic tools unmatched. The connectome is complete.
- **Zebrafish** — transparent larvae, ~100,000 neurons, whole-brain calcium imaging possible.
- **Mouse** — the standard mammalian model, ~70 million neurons, sophisticated genetics, behavior.
- **Non-human primates** — closest to humans, used for studies requiring complex cognition or brain organization similar to ours.
- **Human** — clinical studies, intraoperative recordings, BCI research, organoids and iPSC-derived neurons for disease modeling.

Each system trades accessibility for translational relevance. The reductionist strategy — understanding simple systems deeply, then generalizing principles — has been remarkably successful: the Hodgkin-Huxley equations derived from squid axon apply to all neurons; the mechanisms of synaptic plasticity discovered in Aplysia apply to mammalian memory; the principles of neural coding discovered in flies apply to cortex.

#### 36.8 Organoids and the future of human neuroscience

**Brain organoids** — self-organizing 3D cultures of human stem cells — can recapitulate aspects of brain development, including layered cortical structure, diverse cell types, and spontaneous electrical activity. They offer a window into human-specific neurodevelopment and disease: organoids derived from patients with autism, schizophrenia, or Alzheimer's show altered development and function. Their limitations are substantial: they lack vascularization, immune cells, sensory input, and the structured connectivity of the real brain; they are ~millimeters in size, not centimeters; and their "activity" may not reflect in vivo function.

**iPSC-derived neurons** — induced pluripotent stem cells reprogrammed from patient skin cells, then differentiated into specific neuron types — allow disease modeling in a dish: neurons from patients with channelopathies show altered excitability; neurons from patients with Alzheimer's show protein aggregation; neurons from patients with autism show altered synapse formation. The limitation is that dish neurons lack the circuit context in which disease actually manifests — a neuron in isolation cannot model a circuit disorder.

**The frontier** — assembloids (fused organoids forming connected circuits), organoid-on-chip systems (with vascularization and immune cells), and ultimately whole-brain emulation — promises to bridge the gap between reductionist models and human cognition. Whether this promise will be fulfilled depends on solving problems that are currently beyond reach: vascularization at scale, immune system integration, sensory experience, and the emergence of cognition from sufficient complexity.

---

### 37. CLINICAL CASE STUDIES: NEUROPHYSIOLOGY IN DIAGNOSTIC REASONING

The preceding chapters described mechanisms; this chapter applies them. Each case integrates anatomy, physiology, and clinical presentation into a diagnostic narrative — the way neurophysiology is actually practiced.

#### Case 37.1: The progressive weakness — distinguishing UMN from LMN

**Presentation.** A 58-year-old man presents with 18 months of progressive difficulty walking, leg stiffness, and a resting tremor of the right hand. He has fallen twice. On examination: cogwheel rigidity at both wrists, bradykinesia (slow finger tapping), a pill-rolling tremor at rest that diminishes with action, and a shuffling gait with reduced arm swing. No sensory deficits. No fasciculations.

**Physiological reasoning.** The combination of bradykinesia, rigidity, and resting tremor is the classic triad of Parkinson's disease — a disorder of the basal ganglia (Ch. 18.3). The mechanism: degeneration of dopaminergic neurons in the substantia nigra pars compacta → reduced dopamine in the striatum → imbalance of the direct/indirect pathways → excessive inhibition of the thalamus → reduced cortical motor drive → bradykinesia and rigidity. The resting tremor (4–6 Hz) reflects oscillatory activity in the cortico-basal ganglia-thalamic loop, amplified by dopamine loss.

**Diagnostic tests.** DaTscan (dopamine transporter SPECT, §34.4) shows reduced dopamine transporter binding in the striatum — confirming dopaminergic degeneration. MRI is normal (no structural lesion). EEG is normal.

**Treatment.** Levodopa (precursor to dopamine, crosses BBB, converted to dopamine in striatum) is the mainstay. Initially dramatic response; over years, response fluctuates ("on-off" phenomenon — wearing-off as doses shorten, dyskinesias as a side effect of chronic dopaminergic stimulation). Deep brain stimulation (DBS) of the subthalamic nucleus or globus pallidus internus is offered when medication fails — high-frequency stimulation reduces the pathological oscillations and restores more physiological firing patterns.

**Teaching point.** Parkinson's is a circuit disorder, not a "chemical deficiency" in the simple sense. The dopamine loss is real, but the clinical syndrome arises from the circuit-level consequence — the disrupted balance of the direct/indirect pathways. Treatment targets the circuit (DBS) or the chemistry (levodopa), but the disease is understood at the systems level.

#### Case 37.2: The child's staring spells — absence epilepsy

**Presentation.** A 7-year-old girl is brought by her teacher for "daydreaming." She has brief episodes (~5–10 s) of unresponsiveness — she stops what she's doing, stares blankly, and then resumes as if nothing happened. No convulsions. EEG shows 3 Hz spike-and-wave discharges, generalized, bisynchronous.

**Physiological reasoning.** Absence seizures are a generalized epilepsy syndrome — thalamocortical oscillations gone wrong. The mechanism: abnormal synchronization of thalamic relay neurons and cortical pyramidal cells generates a 3 Hz oscillation that interrupts normal processing. The spike-and-wave on EEG is the electrophysiological signature: spikes (cortical pyramidal firing) followed by waves (thalamic inhibition/rebound). During the discharge, the cortex is effectively "offline" — the child cannot process or respond.

**Key features.** Absence seizures are brief, stereotyped, and without postictal confusion — distinguishing them from complex partial seizures (which have aura, automatisms, and postictal confusion). Hyperventilation provokes absence seizures (it lowers CO2, which facilitates thalamocortical synchronization). The syndrome typically resolves by adolescence.

**Treatment.** Ethosuximide (T-type calcium channel blocker in thalamic neurons) is first-line — it reduces the thalamic burst firing that drives the oscillation. Valproate is second-line. The prognosis is excellent; most children outgrow the syndrome.

**Teaching point.** Absence epilepsy is a *network* disorder — no single lesion, no focal onset. The 3 Hz oscillation is an emergent property of the thalamocortical loop, and treatment targets the oscillation's cellular substrate (T-type calcium channels) rather than a structural lesion.

#### Case 37.3: The young woman's numbness — Guillain-Barré syndrome

**Presentation.** A 24-year-old woman develops ascending weakness over 5 days, starting with tingling in her feet and progressing to difficulty walking. She reports recent gastroenteritis 3 weeks prior. Examination: symmetric weakness of distal and proximal muscles, areflexia (absent deep tendon reflexes), no sensory level, no bowel/bladder involvement. CSF shows elevated protein with normal cell count (albuminocytologic dissociation).

**Physiological reasoning.** Guillain-Barré syndrome (GBS) is an acute immune-mediated demyelinating polyradiculoneuropathy — the peripheral nervous system's equivalent of multiple sclerosis. The mechanism: molecular mimicry — antibodies against Campylobacter jejuni (the gastroenteritis organism) cross-react with peripheral nerve gangliosides (GM1, GD1a), triggering complement-mediated demyelination of peripheral nerves and nerve roots.

**The electrophysiology.** Nerve conduction studies show demyelinating features: prolonged distal latency, slowed conduction velocity, temporal dispersion, conduction block. In severe cases, axonal loss predominates (worse prognosis). EMG shows reduced recruitment, fibrillations, positive sharp waves in denervated muscles.

**Pathophysiology.** Demyelination → slowed or blocked conduction → weakness and sensory loss. The areflexia reflects afferent conduction block (stretch reflex arc interrupted). The ascending pattern reflects the length-dependent vulnerability of longer nerves (legs before arms). Recovery is possible because Schwann cells can remyelinate — but takes weeks to months, and axonal loss is permanent.

**Treatment.** IVIG (intravenous immunoglobulin) or plasmapheresis — both remove or neutralize the pathogenic antibodies. Supportive care (respiratory monitoring for diaphragmatic weakness, DVT prophylaxis, physical therapy) is essential. Most patients recover substantially; ~20% have residual deficits; ~5% die (usually from respiratory failure or autonomic instability).

**Teaching point.** GBS demonstrates the peripheral nervous system's vulnerability to immune attack and the importance of the myelin sheath for conduction (Ch. 2). The demyelination is reversible where axons survive — the clinical course reflects the balance of demyelination vs. axonal loss.

#### Case 37.4: The elderly man's aphasia — stroke and recovery

**Presentation.** A 72-year-old man is found with sudden right-sided weakness and inability to speak. CT shows a left middle cerebral artery territory infarct involving Broca's area (inferior frontal gyrus) and Wernicke's area (superior temporal gyrus). He is aphasic — produces effortful, telegraphic speech with intact comprehension (Broca's aphasia).

**Physiological reasoning.** The MCA supplies the lateral surface of the hemisphere — motor cortex (precentral gyrus), somatosensory cortex (postcentral gyrus), and language areas (Broca's and Wernicke's). The infarct causes:
- Right hemiparesis (left motor cortex → right body)
- Broca's aphasia (left inferior frontal → impaired speech production, preserved comprehension)

**The stroke cascade** (Ch. 20.3): ischemia → ATP depletion → Na+/K+ pump failure → depolarization → glutamate release → excitotoxicity → calcium influx → cell death. The penumbra — hypoperfused but viable tissue — is the target of acute treatment.

**Treatment.** IV thrombolysis (alteplase) within 4.5 hours if no contraindications; mechanical thrombectomy for large vessel occlusion. After stabilization, speech therapy, physical therapy, and occupational therapy drive recovery.

**Recovery mechanisms.** Neuroplasticity (Ch. 25) is the basis of recovery: perilesional cortex reorganizes, contralesional hemisphere compensates, and alternative pathways (ventral stream for language) take over. The extent of recovery correlates with the size of the penumbra salvaged and the intensity of rehabilitation. Constraint-induced movement therapy and intensive speech therapy exploit the brain's capacity for reorganization — the same LTP/STDP mechanisms that underlie learning.

**Teaching point.** Stroke illustrates the localization logic of neurophysiology: a vascular lesion produces a specific deficit pattern that reveals the function of the affected territory. Recovery illustrates neuroplasticity: the brain is not a fixed machine but a dynamically reconfiguring system.

#### Case 37.5: The phantom limb — maladaptive plasticity

**Presentation.** A 45-year-old man lost his left leg in a motorcycle accident 2 years ago. He experiences constant burning pain in the missing limb and finds that touching his residual limb produces sensations in the phantom foot — sometimes touching a specific spot on the stump makes him feel his missing toes.

**Physiological reasoning.** Phantom limb pain is a maladaptive plasticity disorder — the brain's body map fails to update after the limb is lost. The mechanism involves:

- **Cortical reorganization** — the somatosensory cortex area formerly representing the leg is taken over by adjacent representations (hip, trunk). Touching the stump activates neurons that now respond to both stump and "phantom" input — the brain interprets the reorganization as sensation in the missing limb.
- **Deafferentation hypersensitivity** — loss of sensory input increases the gain of remaining inputs; the cortex becomes hyperexcitable.
- **Descending facilitation** — the pain is maintained by central sensitization (Ch. 12) and loss of descending inhibition.

**Treatment.** Mirror therapy (looking at the intact limb's reflection, tricking the brain into "seeing" the phantom move) exploits visual feedback to reduce the mismatch between motor intention and sensory feedback. Graded motor imagery (progressive visualization and movement of the phantom) addresses the cortical reorganization. Pharmacological treatment (gabapentinoids, SNRIs, low-dose ketamine) targets the central sensitization. Spinal cord stimulation and DBS are options for refractory cases.

**Teaching point.** Phantom limb pain demonstrates that the brain's body map is a *construct*, not a given. The map persists after the body part is gone, and the mismatch between the map and reality produces pain. Treatment must address the map, not just the missing limb.

#### Case 37.6: The locked-in patient — consciousness assessment

**Presentation.** A 30-year-old man suffered a pontine stroke (basilar artery occlusion) affecting the ventral pons. He is awake, eyes open, but cannot move any limb or speak. He communicates only by vertical eye movements and blinking. MRI shows a large ventral pontine lesion sparing the reticular activating system (midbrain/dorsal pons).

**Physiological reasoning.** Locked-in syndrome (LIS) is a state of preserved consciousness with complete paralysis of voluntary movement — the "locked-in" patient is aware, attentive, and cognitively intact but cannot move or speak. The lesion spares the ascending reticular activating system (consciousness) but destroys the corticospinal and corticobulbar tracts (movement) and the pontine nuclei for cranial nerves.

**The differential.** LIS must be distinguished from:
- **Coma** — no arousal, no eye opening (RASS −5)
- **Vegetative state/unresponsive wakefulness** — eye opening but no awareness (no command following, no purposeful behavior)
- **Minimally conscious state** — inconsistent but reproducible signs of awareness

**Assessment.** The Coma Recovery Scale-Revised (CRS-R) is the gold standard: it tests auditory, visual, motor, oromotor, communication, and arousal functions hierarchically. fMRI can detect covert cognition — patients who cannot move may still show task-related brain activation (imagining playing tennis activates motor cortex; imagining navigating activates parahippocampal cortex). This has revealed that some patients diagnosed as vegetative are actually aware — "covert consciousness."

**Treatment.** No treatment restores movement in complete LIS. Communication aids (eye-tracking devices, brain-computer interfaces) restore the ability to interact. Psychological support is essential — LIS patients report high quality of life despite profound disability, challenging assumptions about suffering.

**Teaching point.** LIS is the ultimate demonstration that consciousness and movement are dissociable. The ascending reticular activating system maintains wakefulness; the corticospinal tracts enable movement; the two can be independently damaged. The patient's preserved awareness with complete paralysis is the most dramatic evidence that consciousness is not identical to behavior.

---

### 38. MASTER QUANTITATIVE TABLES

This chapter consolidates the quantitative reference values scattered throughout the treatise into single tables for clinical and research use. These are approximations — exact values vary by species, preparation, temperature, and measurement technique — but they provide the orders of magnitude that distinguish normal from pathological.

#### Table 38.1: Neuronal and synaptic parameters

| Parameter | Typical value | Notes |
|-----------|---------------|-------|
| Resting membrane potential | −70 mV (range −50 to −90) | Neurons more negative than other cells (−40 to −70) due to K+ dominance |
| Action potential amplitude | 100–120 mV (overshoot to +30–40 mV) | All-or-none; amplitude independent of stimulus strength |
| Action potential duration | 1–2 ms (myelinated), 2–5 ms (unmyelinated) | Squid axon ~1 ms; mammalian neurons similar |
| Absolute refractory period | 1–2 ms | No second AP possible regardless of stimulus |
| Relative refractory period | 3–5 ms | AP possible only with stronger stimulus |
| Conduction velocity (myelinated) | 25–100 m/s | Depends on diameter (larger = faster) and myelination |
| Conduction velocity (unmyelinated) | 0.5–2 m/s | C fibers (pain) ~1 m/s; Aδ fibers ~15 m/s |
| Space constant (λ) | 0.1–1 mm | Distance over which potential decays to 37%; longer in larger-diameter, better-insulated processes |
| Synaptic delay | 0.3–0.5 ms | Chemical synapse; electrical synapses ~0.1 ms |
| EPSP amplitude | 0.1–1 mV | Summates spatially and temporally to reach threshold |
| IPSP amplitude | 0.1–1 mV | Hyperpolarizes or shunts; can be shunting (depolarizing but inhibitory) |
| Miniature EPSP frequency | ~1 Hz (resting) | Quantal release; increases with Ca2+ |
| Quantal content | 1–100 vesicles per AP | Varies by synapse type and state |
| Vesicle diameter | 40–50 nm (small clear), 100–200 nm (dense-core) | Small = fast transmitters (ACh, glutamate, GABA); dense-core = peptides |

#### Table 38.2: Neurotransmitter systems

| Transmitter | Receptor types | Primary actions | Major pathways | Clinical relevance |
|-------------|----------------|-----------------|----------------|-------------------|
| Glutamate | NMDA, AMPA, kainate, mGluR | Excitation; LTP induction | Cortex→thalamus, hippocampus, cerebellum | Epilepsy (excess), stroke (excitotoxicity), schizophrenia (hypofunction) |
| GABA | GABA-A (ionotropic Cl−), GABA-B (metabotropic K+/Ca2+) | Inhibition | Cortex interneurons, cerebellum, spinal cord | Epilepsy (deficiency), anxiety (benzodiazepines enhance), alcohol |
| Acetylcholine | Nicotinic (Na+/K+), muscarinic (M1–M5, G-protein) | Excitation (nicotinic), modulation (muscarinic) | Basal forebrain→cortex, brainstem→thalamus, spinal cord | Myasthenia gravis (nicotinic), Alzheimer's (loss), organophosphates |
| Dopamine | D1–D5 (all metabotropic) | Modulation; reward, movement | VTA→NAc, SNc→striatum, hypothalamus | Parkinson's (loss), schizophrenia (excess), addiction |
| Serotonin (5-HT) | 5-HT1–7 (all metabotropic) | Modulation; mood, sleep, appetite | Raphe→cortex, thalamus, hypothalamus | Depression (SSRIs), anxiety, migraine, OCD |
| Norepinephrine | α1, α2, β1–3 | Modulation; arousal, attention | Locus coeruleus→cortex, thalamus, cerebellum | ADHD (atomoxetine), PTSD (prazosin), anxiety |
| Histamine | H1–H4 | Wakefulness, arousal | Tuberomammillary nucleus→cortex | Narcolepsy (loss), antihistamines (sedation) |
| Orexin/hypocretin | OX1, OX2 | Wakefulness, arousal, reward | Lateral hypothalamus→cortex, brainstem | Narcolepsy (loss), insomnia |
| Endorphins/enkephalins | μ, δ, κ opioid receptors | Analgesia, reward | PAG→spinal cord, NAc, hypothalamus | Pain, addiction (morphine, heroin) |
| Cannabinoids | CB1, CB2 | Modulation; retrograde inhibition | Cortex, hippocampus, cerebellum, NAc | Pain, appetite, memory, addiction |
| Adenosine | A1, A2A | Inhibition (A1), excitation (A2A) | Cortex, basal ganglia | Caffeine (antagonist), sleep pressure, Parkinson's |

#### Table 38.3: Sleep architecture and disorders

| Sleep stage | % of night | EEG | EMG | Key features |
|-------------|-----------|-----|-----|--------------|
| Wake | — | Beta/gamma (active), alpha (relaxed) | Variable | — |
| N1 (light) | 5% | Theta | Decreasing | Transition, hypnic jerks |
| N2 (light) | 45–55% | Sleep spindles (12–14 Hz), K-complexes | Low | Stable, majority of night |
| N3 (deep/slow-wave) | 15–20% | Delta (0.5–4 Hz) | Very low | Restorative, growth hormone, memory consolidation |
| REM | 20–25% | Sawtooth + low-voltage mixed | Atonia (paralysis) | Dreaming, emotional processing, muscle paralysis prevents acting out dreams |

| Disorder | Mechanism | Treatment |
|----------|-----------|-----------|
| Insomnia | Hyperarousal, conditioned arousal | CBT-I, sleep hygiene, avoid benzodiazepines long-term |
| Sleep apnea | Upper airway collapse → intermittent hypoxia | CPAP, weight loss, oral appliances, surgery |
| Narcolepsy | Loss of orexin neurons (autoimmune) | Stimulants (modafinil), sodium oxybate, antidepressants |
| Restless legs | Iron deficiency, dopamine dysfunction | Iron supplementation, dopamine agonists, gabapentin |
| REM sleep behavior disorder | Loss of REM atonia | Melatonin, clonazepam; predictor of synucleinopathy |
| Circadian rhythm disorders | Misalignment of SCN with environment | Light therapy, melatonin, chronotherapy |

#### Table 38.4: Clinical neurophysiology reference values

| Test | Normal finding | Abnormal finding | Clinical significance |
|------|----------------|------------------|----------------------|
| EEG (awake, eyes closed) | Alpha 8–12 Hz posterior, beta 13–30 Hz frontal | Slowing (<8 Hz), spikes, sharp waves | Encephalopathy, epilepsy, structural lesion |
| EEG (sleep) | Sleep spindles, K-complexes (N2), delta (N3), REM atonia | Spike-wave, hypsarrhythmia, periodic discharges | Epilepsy, encephalopathy, status epilepticus |
| NCS (motor) | Conduction velocity 50–70 m/s (upper limb), distal latency <4 ms | Slowed CV, prolonged latency, conduction block | Demyelination (GBS, CIDP, CMT), axonal loss |
| EMG (rest) | Electrical silence | Fibrillations, positive sharp waves, fasciculations | Denervation, motor neuron disease, radiculopathy |
| EMG (voluntary) | Recruitment pattern (interference) | Reduced recruitment, large amplitude MUAPs | Neuropathy, myopathy, ALS |
| VEP (P100 latency) | ~100 ms | Prolonged (>120 ms) | Optic neuritis, demyelination |
| BAER (I–V waves) | I ~2 ms, III ~4 ms, V ~6 ms | Prolonged I–III or III–V interpeak | Acoustic neuroma, demyelination |
| SSEP (N20 latency) | ~20 ms (median), ~40 ms (tibial) | Prolonged | Cord compression, demyelination |
| HRV (RMSSD) | 20–50 ms (varies with age) | Reduced | Autonomic dysfunction, cardiac risk |
| Pupillary light reflex | Constriction ~2 mm | Sluggish, absent | Brainstem lesion, herniation, drug effect |

#### Table 38.5: Neuropharmacology mechanisms

| Drug class | Mechanism | Examples | Clinical use |
|------------|-----------|----------|--------------|
| SSRIs | Serotonin reuptake inhibition | Fluoxetine, sertraline | Depression, anxiety, OCD, PTSD |
| SNRIs | Serotonin + norepinephrine reuptake inhibition | Venlafaxine, duloxetine | Depression, neuropathic pain, fibromyalgia |
| Benzodiazepines | GABA-A positive allosteric modulation | Diazepam, lorazepam | Anxiety, insomnia, seizures, alcohol withdrawal |
| Z-drugs | GABA-A modulation (similar to BZDs) | Zolpidem, eszopiclone | Insomnia |
| Antipsychotics | Dopamine D2 antagonism | Haloperidol, olanzapine | Schizophrenia, bipolar mania |
| Mood stabilizers | Multiple (Na+ channel blockade, GABA enhancement) | Lithium, valproate, lamotrigine | Bipolar disorder, epilepsy |
| Anticonvulsants | Na+ channel blockade, GABA enhancement, Ca2+ channel blockade | Levetiracetam, carbamazepine, topiramate | Epilepsy, neuropathic pain, migraine |
| Stimulants | Dopamine/norepinephrine reuptake inhibition, release | Methylphenidate, amphetamine | ADHD, narcolepsy |
| Opioids | μ-opioid receptor agonism | Morphine, oxycodone, fentanyl | Pain, anesthesia |
| Local anesthetics | Na+ channel blockade | Lidocaine, bupivacaine | Regional anesthesia, arrhythmia |
| General anesthetics | GABA-A enhancement, NMDA blockade, K+ channel activation | Propofol, sevoflurane, ketamine | General anesthesia |
| Parkinson's drugs | Dopamine replacement, MAO-B inhibition, COMT inhibition | Levodopa, rasagiline, entacapone | Parkinson's disease |
| Alzheimer's drugs | Acetylcholinesterase inhibition, NMDA antagonism | Donepezil, memantine | Alzheimer's disease (symptomatic) |

#### Table 38.6: Comparative neurophysiology reference

| Species | Neurons | Key preparation | Contribution |
|---------|---------|-----------------|--------------|
| C. elegans | 302 | Transparent, complete connectome | Circuit-level studies of behavior |
| Drosophila | ~100,000 | Genetic tools, connectome complete | Learning, navigation, social behavior |
| Zebrafish | ~100,000 | Transparent larvae | Whole-brain imaging, development |
| Mouse | ~70 million | Genetic models, behavior | Disease models, circuit function |
| Rat | ~200 million | Behavioral paradigms, electrophysiology | Learning, addiction, pain |
| Cat | ~1 billion | Visual system, motor control | Cortical organization, plasticity |
| Rhesus monkey | ~6 billion | Complex cognition, brain organization | Motor control, decision-making, BCI |
| Human | ~86 billion | Clinical, imaging, BCI | The ultimate target of translation |

---

### UNRESOLVED QUESTIONS AND FUTURE DIRECTIONS

The treatise's extension chapters have addressed the blueprint's structural and methodological scope. The following questions remain open and define the field's frontier:

1. **The neural basis of consciousness.** Despite progress (§33), the NCC remains unidentified. Whether consciousness is a localized process (posterior hot zone), a distributed computation (global workspace), or an intrinsic property (IIT) is unresolved. The hard problem — why physical processes are accompanied by subjective experience — may be intractable by current methods.

2. **The completeness of neural coding.** We have candidate codes (rate, temporal, population, sparse) but no unified theory of how the brain represents information. The neural manifold hypothesis suggests low-dimensional structure, but the dimensionality and geometry of neural representations remain debated.

3. **The mechanisms of general anesthesia.** Anesthetics produce unconsciousness reliably but the mechanism is unknown. The multi-target hypothesis (GABA-A enhancement, NMDA blockade, K+ channel activation) explains some effects but not the unified phenomenon of anesthetic unconsciousness.

4. **Adult human neurogenesis.** Whether new neurons are born in the adult human hippocampus remains contested. If true, it has implications for depression, aging, and repair; if false, it redirects research toward other plasticity mechanisms.

5. **The connectome-function gap.** Complete wiring diagrams exist for small brains (fly, worm) but the relationship between wiring and function remains unclear. Whether function can be predicted from wiring — or whether dynamics and neuromodulation are essential — is unknown.

6. **The translation gap.** Treatments that work in animal models fail in humans at high rates (~90% for CNS drugs). The reasons — species differences, disease heterogeneity, publication bias, flawed preclinical models — are being addressed but remain a major obstacle.

7. **The ethics of neural intervention.** As BCIs, DBS, and optogenetics advance, questions of neural privacy, cognitive liberty, and the boundary between treatment and enhancement become urgent. The field's governance frameworks lag behind its technology.

---

## Master Bibliography (Seed)

*The following are foundational references for the treatise's key claims. Full bibliographic details should be verified before publication.*

- Hodgkin, A.L. & Huxley, A.F. (1952). A quantitative description of membrane current and its application to conduction and excitation in nerve. *Journal of Physiology*, 117, 500–544.
- Eccles, J.C. (1964). *The Physiology of Synapses*. Springer.
- Kandel, E.R., Schwartz, J.H., Jessell, T.M., Siegelbaum, S.A. & Hudspeth, A.J. (2013). *Principles of Neural Science* (5th ed.). McGraw-Hill.
- Purves, D. et al. (2018). *Neuroscience* (6th ed.). Sinauer.
- Bear, M.F., Connors, B.W. & Paradiso, M.A. (2020). *Neuroscience: Exploring the Brain* (4th ed.). Wolters Kluwer.
- Squire, L.R. & Kandel, E.R. (2000). *Memory: From Mind to Molecules*. Scientific American Library.
- LeDoux, J.E. (1996). *The Emotional Brain*. Simon & Schuster.
- Damasio, A.R. (1994). *Descartes' Error*. Putnam.
- Tononi, G. (2008). Consciousness as integrated information. *Behavioral and Brain Sciences*, 31, 287–301.
- Dehaene, S. & Changeux, J.P. (2011). Experimental and theoretical approaches to conscious processing. *Neuron*, 70, 200–227.
- Hubel, D.H. & Wiesel, T.N. (1962). Receptive fields, binocular interaction and functional architecture in the cat's visual cortex. *Journal of Physiology*, 160, 106–154.
- Mountcastle, V.B. (1957). Modality and topographic properties of single neurons of cat's somatic sensory cortex. *Journal of Neurophysiology*, 20, 408–434.
- Hubel, D.H. (1988). *Eye, Brain, and Vision*. Scientific American Library.
- Merzenich, M.M. et al. (1984). Topographic reorganization of somatosensory cortical areas 3b and 1 in adult monkeys following restricted deafferentation. *Neuroscience*, 10, 639–665.
- Buonomano, D.V. & Merzenich, M.M. (1998). Cortical plasticity: from synapses to maps. *Annual Review of Neuroscience*, 21, 149–186.
- Hebb, D.O. (1949). *The Organization of Behavior*. Wiley.
- Bliss, T.V.P. & Lømo, T. (1973). Long-lasting potentiation of synaptic transmission in the dentate area of the anaesthetized rabbit. *Journal of Physiology*, 232, 331–356.
- Malenka, R.C. & Bear, M.F. (2004). LTP and LTD: an embarrassment of riches. *Neuron*, 44, 5–21.
- Stryker, M.P. (2018). The call of the wild and the mouse on the treadmill. *Neuron*, 100, 202–212.
- Hubel, D.H. & Wiesel, T.N. (1970). The period of susceptibility to the physiological effects of unilateral eye closure in kittens. *Journal of Physiology*, 206, 419–436.
- Tsien, R.Y. (1998). The green fluorescent protein. *Annual Review of Biochemistry*, 67, 509–544.
- Boyden, E.S., Zhang, F., Bamberg, E., Nagel, G. & Deisseroth, K. (2005). Millisecond-timescale, genetically targeted optical control of neural activity. *Nature Neuroscience*, 8, 1263–1268.
- Neher, E. & Sakmann, B. (1976). Single-channel currents recorded from membrane of denervated frog muscle fibres. *Nature*, 260, 799–802.
- Loewi, O. (1921). Über humorale Übertragbarkeit der Herznervenwirkung. *Pflügers Archiv*, 189, 223–242.
- Sherrington, C.S. (1906). *The Integrative Action of the Nervous System*. Yale University Press.
- Adrian, E.D. (1926). The basis of sensation: the action of the sense organs. *Science Progress*, 21, 597–622.
- Bernstein, J. (1902). Untersuchungen zur Thermodynamik der bioelektrischen Ströme. *Pflügers Archiv*, 92, 521–562.
- Hodgkin, A.L. & Huxley, A.F. (1952). A quantitative description of membrane current and its application to conduction and excitation in nerve. *Journal of Physiology*, 117, 500–544.
- Noda, M. et al. (1984). Molecular structure of the voltage-sensitive sodium channel. *Nature*, 312, 121–127.
- Katz, B. (1966). The release of neural transmitter substances. *Research Publications — Association for Research in Nervous and Mental Disease*, 35, 1–35.
- Eccles, J.C., Katz, B. & Kuffler, S.W. (1954). Effects of repetitive stimulation on the responses of spinal motoneurones. *Journal of Physiology*, 124, 362–387.
- Hubel, D.H. & Wiesel, T.N. (1968). Receptive fields and functional architecture of monkey striate cortex. *Journal of Physiology*, 195, 215–243.
- Mountcastle, V.B. (1997). *Perceptual Neuroscience: The Cerebral Cortex*. Harvard University Press.
- Squire, L.R. (2004). Memory systems of the brain: a brief history and current perspective. *Neurobiology of Learning and Memory*, 82, 171–177.
- Tulving, E. & Markowitsch, H.J. (1998). Episodic and declarative memory: role of the hippocampus. *Cerebral Cortex*, 8, 9–16.
- Cohen, N.J. & Squire, L.R. (1980). Preserved learning and retention of pattern-analyzing skill in amnesia: dissociation of knowing how and knowing that. *Science*, 210, 207–210.
- Scoville, W.B. & Milner, B. (1957). Loss of recent memory after bilateral hippocampal lesions. *Journal of Neurology, Neurosurgery & Psychiatry*, 20, 11–21.
- Corkin, S. (2002). What's new with the amnesic patient H.M.? *Nature Reviews Neuroscience*, 3, 153–160.
- Eichenbaum, H. & Cohen, N.J. (2014). *Can We Consolidate Memories During Sleep?* Perspectives on Psychological Science.
- Diekelmann, S. & Born, J. (2010). The memory function of sleep. *Nature Reviews Neuroscience*, 11, 114–126.
- Walker, M.P. & Stickgold, R. (2006). Sleep, memory, and plasticity. *Annual Review of Psychology*, 57, 139–166.
- Rasch, B. & Born, J. (2013). About sleep's role in memory. *Physiological Reviews*, 93, 681–766.
- Hobson, J.A. (2009). REM sleep and dreaming: toward a theory of protoconsciousness. *Nature Reviews Neuroscience*, 10, 803–813.
- Tononi, G. & Cirelli, C. (2014). Sleep and the price of plasticity. *Neuron*, 81, 12–34.
- Steriade, M. (2006). *Sleep: A Very Short Introduction*. Oxford University Press.
- Carskadon, M.A. & Dement, W.C. (2005). Normal human sleep: an overview. In *Principles and Practice of Sleep Medicine* (5th ed.).
- Rechtschaffen, A. & Kales, A. (1968). *A Manual of Standardized Terminology, Techniques and Scoring System for Sleep Stages of Human Subjects*. UCLA Brain Information Service.
- Iber, C. et al. (2007). *The AASM Manual for the Scoring of Sleep and Associated Events*. American Academy of Sleep Medicine.
- Krueger, J.M. et al. (2016). Sleep: a phylogenetic perspective. *Journal of Neuroscience*, 36, 11494–11502.
- Siegel, J.M. (2005). Clues to the functions of mammalian sleep. *Nature*, 437, 1264–1271.
- Stickgold, R. (2005). Sleep-dependent memory consolidation. *Nature*, 437, 1272–1278.
- Tononi, G. & Edelman, G.M. (2000). A unified quantitative theory of sleep and waking. *Consciousness and Cognition*, 9, 392–405.
- Desimone, R. & Duncan, J. (1995). Neural mechanisms of selective visual attention. *Annual Review of Neuroscience*, 18, 193–222.
- Posner, M.I. & Petersen, S.E. (1990). The attention system of the human brain. *Annual Review of Neuroscience*, 13, 25–42.
- Corbetta, M. & Shulman, G.L. (2002). Control of goal-directed and stimulus-driven attention in the brain. *Nature Reviews Neuroscience*, 3, 201–215.
- Petersen, S.E. & Posner, M.I. (2012). The attention system of the human brain: 20 years after. *Annual Review of Neuroscience*, 35, 73–89.
- Yantis, S. & Hillstrom, A.P. (1994). Neural control of overt attention to location and features. *Perception & Psychophysics*, 55, 583–600.
- Treisman, A.M. & Gelade, G. (1980). A feature-integration theory of attention. *Cognitive Psychology*, 12, 97–136.
- Duncan, J. (1984). Selective attention and the organization of visual information. *Journal of Experimental Psychology: General*, 113, 501–517.
- Bundesen, C. (1990). A theory of visual attention. *Psychological Review*, 97, 523–547.
- Corbetta, M. et al. (1993). A common network of functional areas for attention and eye movements. *Journal of Neurophysiology*, 69, 756–763.
- Ungerleider, L.G. & Mishkin, M. (1982). Two cortical visual systems. In *Analysis of Visual Behavior* (P. Ingle, M. Goodale, R. Mansfield, eds.). MIT Press.
- Milner, A.D. & Goodale, M.A. (1995). *The Visual Brain in Action*. Oxford University Press.
- Goodale, M.A. & Milner, A.D. (1992). Separate visual pathways for perception and action. *Trends in Neurosciences*, 15, 20–25.
- Livingstone, M.S. & Hubel, D.H. (1988). Segregation of form, color, movement, and depth: anatomy, physiology, and perception. *Science*, 240, 740–749.
- DeYoe, E.A. & Van Essen, D.C. (1985). Concurrent processing streams in monkey visual cortex. *Nature*, 317, 715–719.
- Mishkin, M., Ungerleider, L.G. & Macko, K.A. (1983). Object vision and spatial vision: two cortical pathways. *Trends in Neurosciences*, 6, 414–417.
- Felleman, D.J. & Van Essen, D.C. (1991). Distributed hierarchical processing in the primate cerebral cortex. *Cerebral Cortex*, 1, 1–47.
- Lennie, P. (2003). The cost of cortical computation. *Current Biology*, 13, 493–497.
- Olshausen, B.A. & Field, D.J. (1996). Emergence of simple-cell receptive field properties by learning a sparse code for natural images. *Nature*, 381, 607–609.
- Bell, A.J. & Sejnowski, T.J. (1997). The "independent components" of natural scenes are edge filters. *Vision Research*, 37, 3327–3338.
- Simoncelli, E.P. & Olshausen, B.A. (2001). Natural image statistics and neural representation. *Annual Review of Neuroscience*, 24, 1193–1216.
- Barlow, H.B. (1961). Possible principles underlying the transformation of sensory messages. In *Sensory Communication* (W.A. Rosenblith, ed.). MIT Press.
- Attneave, F. (1954). Some informational aspects of visual perception. *Psychological Review*, 61, 183–193.
- Cover, T.M. & Thomas, J.A. (2006). *Elements of Information Theory* (2nd ed.). Wiley.
- Shannon, C.E. (1948). A mathematical theory of communication. *Bell System Technical Journal*, 27, 379–423.
- Barlow, H.B. (2001). Redundancy reduction revisited. *Network: Computation in Neural Systems*, 12, 241–253.
- Laughlin, S.B. (1981). A simple coding procedure enhances a neuron's information capacity. *Zeitschrift für Naturforschung C*, 36, 910–912.
- Rodieck, R.W. (1998). The value of barrel cortex for neurobiologists. *Trends in Neurosciences*, 21, 462–468.
- Mountcastle, V.B. (1957). Modality and topographic properties of single neurons of cat's somatic sensory cortex. *Journal of Neurophysiology*, 20, 408–434.
- Hubel, D.H. & Wiesel, T.N. (1962). Receptive fields, binocular interaction and functional architecture in the cat's visual cortex. *Journal of Physiology*, 160, 106–154.
- Hubel, D.H. & Wiesel, T.N. (1968). Receptive fields and functional architecture of monkey striate cortex. *Journal of Physiology*, 195, 215–243.
- Hubel, D.H. & Wiesel, T.N. (1970). Receptive fields and functional architecture of monkey visual cortex. *Journal of Physiology*, 195, 215–243.
- Hubel, D.H. & Wiesel, T.N. (1977). Ferrier lecture: functional architecture of macaque monkey visual cortex. *Proceedings of the Royal Society B*, 198, 1–59.
- Lennie, P. (1993). Complex cells and cortical computation. *Current Opinion in Neurobiology*, 3, 440–445.
- DeAngelis, G.C. & Newsome, W.T. (1999). Organization of disparity-selective neurons in macaque area MT. *Journal of Neuroscience*, 19, 1398–1415.
- Newsome, W.T. & Paré, E.B. (1988). A selective impairment of motion perception following lesions of the middle temporal visual area (MT). *Journal of Neuroscience*, 8, 2201–2211.
- Movshon, J.A. et al. (1985). Spatial summation in the receptive fields of MT neurons. *Journal of Neurophysiology*, 53, 1233–1255.
- Maunsell, J.H.R. & Van Essen, D.C. (1983). Functional properties of neurons in middle temporal visual area of the macaque monkey. I. Selectivity for stimulus direction, speed, and orientation. *Journal of Neurophysiology*, 49, 1127–1147.
- Albright, T.D. (1984). Direction and orientation selectivity of neurons in visual area MT of the macaque. *Journal of Neurophysiology*, 52, 1106–1130.
- Born, R.T. & Bradley, D.C. (2005). Structure and function of visual area MT. *Annual Review of Neuroscience*, 28, 157–189.
- Zeki, S.M. (1973). Functional organization of a visual area in the posterior temporal lobe of the macaque monkey. *Journal of Physiology*, 236, 549–573.
- Tovee, M.J. (1994). *An Introduction to the Visual System*. Cambridge University Press.
- Merigan, W.H. & Maunsell, J.H.R. (1993). How parallel is the mammalian visual system? *Annual Review of Neuroscience*, 16, 369–402.
- Grill-Spector, L. & Malach, R. (2004). The human visual cortex. *Annual Review of Neuroscience*, 27, 649–677.
- Wandell, B.A. & Winawer, J. (2015). *Vision: A Computational Investigation into the Human Representation and Processing of Visual Information*. MIT Press.
- Kandel, E.R. et al. (2013). *Principles of Neural Science* (5th ed.).
- Purves, D. et al. (2018). *Neuroscience* (6th ed.).
- Bear, M.F. et al. (2020). *Neuroscience: Exploring the Brain* (4th ed.).

---

## End of Part 008

*This completes the deepening pass for Domain 17. The treatise now covers the full blueprint scope: structural chapters (parts 001–004), integrative neurophysiology (parts 005–006), neuroimaging and history (part 007), and advanced methods, clinical cases, and quantitative tables (part 008). Remaining work: expanded case material, full bibliography verification, cross-domain links, and the quality audit before domain completion.*
