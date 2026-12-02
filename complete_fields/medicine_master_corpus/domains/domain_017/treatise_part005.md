---
title: "DOMAIN 17 — NEUROPHYSIOLOGY AND SENSORY PHYSIOLOGY"
corpus_id: medicine
corpus_path: complete_fields/medicine_master_corpus/domains/domain_017/treatise_part005.md
document_type: treatise
last_reviewed: 2026-11-30
department: "IV — Human Physiology and Integrative Biology"
domain: 17 of 100
target_length: "~75,000 words"
status: "IN PROGRESS — Part 005"
blueprint_reference: "`blueprint/department_04_physiology.md` (Domain 17, Ch. 12)"
---
# DOMAIN 17 — NEUROPHYSIOLOGY AND SENSORY PHYSIOLOGY

## Treatise on the Electrical and Chemical Function of the Nervous System

**Department:** IV — Human Physiology and Integrative Biology
**Domain:** 17 of 100
**Target length:** ~75,000 words
**Status:** IN PROGRESS — Part 005
**Blueprint reference:** `blueprint/department_04_physiology.md` (Domain 17, Ch. 12)

---







## TREATISE — PART 005: INTEGRATIVE NEUROPHYSIOLOGY I — LARGE-SCALE BRAIN NETWORKS, NEURAL CODING AND INFORMATION PROCESSING, AND PREDICTIVE PROCESSING

*This installment opens the deepening pass on blueprint Ch. 12 (integrative neurophysiology). Part 005 covers large-scale brain networks, the coding problem of neural representation, and predictive processing. Part 006 will complete Ch. 12 with affective neuroscience, social neuroscience, and the neural correlates of consciousness. All three chapters build directly on mechanisms established earlier in the treatise — oscillations (Ch. 3), synaptic transmission (Ch. 2), sensory transduction (Chs. 11–16), sleep (Ch. 19), and neuroplasticity (Chs. 5, 25) — and set up the clinical and computational chapters that follow.*

---

### 28. LARGE-SCALE BRAIN NETWORKS

#### 28.1 From localization to networks

The chapters so far have treated the nervous system as a hierarchy of modules: retina → LGN → V1 → ventral/dorsal streams; cochlea → cochlear nucleus → superior olive → inferior colliculus → medial geniculate → A1; spinothalamic tract → thalamus → somatosensory cortex. Module localization remains indispensable clinically — a lesion at a known locus predicts a deficit (see Ch. 6, Ch. 20). But the modular picture is incomplete in two ways that network neuroscience has made quantitative.

First, most mental functions are not computed by a single module but emerge from coordinated activity across distributed regions. "Language," for instance, is not a place but a loop: posterior temporal cortex stores lexical-phonological representations, inferior frontal cortex performs articulatory sequencing and syntactic computation, premotor cortex contributes the articulatory code, and subcortical structures (basal ganglia, cerebellum) time and automate the output. Disconnect any node — Wernicke's area alone (fluent paraphasic speech with preserved comprehension of single words but not complex syntax), Broca's area alone (telegraphic, effortful speech with intact comprehension), or the arcuate fasciculus connecting them (conduction aphasia: fluent output, poor repetition, relatively preserved comprehension) — and a different, characteristic syndrome results. The deficit is in the *connection*, not the node.

Second, the brain's spontaneous activity — the ~20 watts of ongoing metabolic and electrical work measurable even in the absence of an external task — is not noise awaiting a task but structured, reproducible, and functionally meaningful. The discovery that resting-state functional MRI (rs-fMRI) reveals stable patterns of correlated blood-oxygen-level-dependent (BOLD) fluctuation, reproducible within individuals and largely conserved across species, transformed the field around 2005–2010. The brain, it turned out, is never "off." It maintains a set of large-scale networks whose coherence supports the functions it performs, and whose disruption precedes or accompanies disease.

#### 28.2 The canonical resting-state networks

Several large-scale networks recur across subjects, tasks, and laboratories. The following table summarizes the principal ones; the list is not exhaustive and boundary definitions vary between parcellation schemes (a methodological uncertainty we flag in §28.5).

| Network | Principal nodes | Core function | Signature activity |
|---|---|---|---|
| **Default mode network (DMN)** | Medial prefrontal cortex, posterior cingulate cortex/precuneus, angular gyrus, medial temporal lobe | Self-referential thought, autobiographical memory, mind-wandering, social cognition | High during rest and internally directed thought; suppressed during externally focused tasks |
| **Salience network (SN)** | Anterior insula (bilateral), dorsal anterior cingulate cortex | Detection and routing of behaviorally relevant events; switching between DMN and executive networks | Transient bursts when salient stimuli appear; links interoception to cognition |
| **Central executive network (CEN)** / frontoparietal | Dorsolateral prefrontal cortex, inferior parietal lobule, intraparietal sulcus | Working memory, goal-directed control, cognitive flexibility | Sustained during demanding external tasks |
| **Dorsal attention network (DAN)** | Intraparietal sulcus, frontal eye fields | Voluntary, top-down spatial attention | Active when attention is directed by goals |
| **Ventral attention network (VAN)** | Temporoparietal junction, ventral frontal cortex | Stimulus-driven reorienting to unexpected events | Active when attention is captured |
| **Sensorimotor network** | Primary sensorimotor cortex, supplementary motor area, cerebellum | Movement execution, somatosensation | Task-evoked, spatially organized (homuncular) |
| **Limbic network** | Amygdala, hippocampus, subgenual cingulate, orbitofrontal cortex | Emotion, memory consolidation, reward | Interacts with DMN and salience network |

Two organizational principles recur. First, networks are **anticorrelated**: when one network's activity rises, a functionally opposed network's falls. The DMN and the CEN/DAN are the canonical example — internal versus external attention is a push–pull dynamic mediated partly by the salience network, which appears to act as a switch: detecting a salient event in the anterior insula, it disengages the DMN and recruits the executive network. Second, networks are **hierarchical in time**: slower, low-frequency fluctuations (~0.01–0.1 Hz, the band where BOLD correlation is strongest) organize faster local processing — the same oscillation–hierarchy relationship described for cortical microcircuits in Ch. 3.

The DMN deserves special comment because it is the best-characterized and most clinically relevant network. Its activity peaks during quiet wakefulness, daydreaming, autobiographical recollection, imagining the future, and thinking about other people — and drops when attention is captured by the external world. Its posterior hub, the posterior cingulate/precuneus, is among the most metabolically expensive real estate in the brain and is among the first structures to show amyloid deposition in Alzheimer's disease (see Ch. 20), which may explain why early AD patients show DMN hypoconnectivity on rs-fMRI years before clinical diagnosis — though the causal direction (does amyloid cause disconnection, or does disconnection reflect early network vulnerability?) remains debated.

#### 28.3 Network neuroscience metrics

Network analysis applies graph theory — the mathematics of nodes and edges — to neuroimaging data. The resulting metrics have become standard vocabulary:

- **Degree / strength:** how many connections a region has (or how strong they are). Hubs — regions with unusually high degree — include posterior cingulate, medial prefrontal cortex, and inferior parietal cortex.
- **Betweenness centrality:** how often a region lies on shortest paths between others — a measure of how much "traffic" passes through it.
- **Modularity:** the degree to which the network partitions into densely connected communities with sparse connections between them. Brain networks are modular — sensorimotor, attention, and default-mode communities are relatively segregated.
- **Small-world architecture:** high local clustering (neighbors of a node are themselves interconnected, as in lattice-like tissue) combined with short global path lengths (any two regions are separated by few hops, as in random graphs). This architecture — formalized by Watts and Strogatz in 1998 and demonstrated in C. elegans anatomy, macaque cortex, and human imaging — optimizes both local specialization and global integration simultaneously. It is arguably the brain's defining organizational principle at the mesoscale.
- **Rich-club organization:** high-degree hubs are preferentially interconnected with each other, forming a backbone that integrates information across modules. Damage to rich-club nodes is disproportionately disruptive — a small number of hubs carry a large fraction of the brain's global traffic.

**Clinical relevance:** network metrics predict disease better than regional measures in several conditions. Schizophrenia shows reduced rich-club connectivity and excessive short-range connections with weakened long-range ones — a "disconnection syndrome" at the whole-brain level consistent with the dysconnectivity hypothesis (the modern descendant of Wernicke's disconnection theory, see Ch. 6). Autism spectrum conditions show altered local-overconnectivity/global-underconnectivity patterns, though findings are heterogeneous and the interpretation remains contested. Alzheimer's disease shows progressive DMN disintegration that tracks cognitive decline better than atrophy alone. Post-stroke recovery depends on the integrity of perilesional networks — patients with preserved contralesional compensation recover differently than those whose remaining networks are already compromised.

#### 28.4 Dynamic connectivity and metastability

Static connectivity maps average over minutes of recording, but the brain's network configuration is not fixed. Sliding-window analyses reveal that functional connections fluctuate on timescales of tens of seconds: the brain cycles through configurations — DMN dominant, executive dominant, transitional states — rather than sitting in one state. This **metastability** (the brain's tendency to occupy transient, non-stable configurations) may be essential to function: it allows the same anatomical substrate to support different computations at different times without rewiring.

The clinical correlate is instructive. Disorders of consciousness (see Ch. 19, §33 below) show reduced metastability — the brain is stuck in fewer configurations. Depression shows rigid DMN dominance and reduced switching flexibility. Epilepsy, at the microscale, is precisely a failure of metastable dynamics: local circuits lose the ability to remain in metastable states and collapse into hypersynchronous attractors (see Ch. 20). The same dynamical vocabulary — attractors, bifurcations, critical slowing — describes seizure onset, sleep state transitions, and possibly the ignition of conscious access.

#### 28.5 Methodological cautions

Several caveats deserve explicit flagging. First, rs-fMRI measures BOLD — an indirect, hemodynamic proxy (see Ch. 23 for the neurovascular coupling problem) — with spatial resolution of ~3 mm voxels and temporal resolution of ~2 s, far slower than the neural events it indexes. Second, correlation does not equal connectivity: two regions can correlate because both receive input from a third, because of vascular artifacts, or because of head-motion confounds — a notorious rs-fMRI artifact that disproportionately affects clinical populations. Third, parcellation schemes differ; "the DMN" has no single canonical boundary. Fourth, most network findings are correlational; causal inference requires perturbation (TMS, lesions, pharmacology) and is only beginning to be applied systematically. These are genuine uncertainties in the field, not minor caveats — treatise readers should hold network findings as probabilistic structure, not settled anatomy.

#### 28.6 Network development, aging and lifespan dynamics

Networks are not static hardware; they are sculpted by experience across the lifespan, and their trajectories differ by age, sex, and pathology.

**Development:** the infant brain is not a miniature adult. Early connectivity is local and diffuse — long-range tracts myelinate slowly, and functional networks emerge gradually. The DMN, for instance, is not detectable as a coherent network in the first year of life; its architecture consolidates through childhood and adolescence, paralleling the development of self-referential cognition and autobiographical memory. This protracted development has clinical implications: adolescent-onset psychiatric disorders (schizophrenia, depression, anxiety) emerge precisely during the window when prefrontal–limbic network integration is still maturing — a "developmental mismatch" hypothesis (limbic regions mature earlier, prefrontal control later) that explains both the emotional volatility of adolescence and the timing of psychiatric vulnerability. Whether this is causal or coincidental is debated; the correlation is robust.

**Aging:** healthy aging is associated with dedifferentiation — networks become less distinct, local connectivity declines while some long-range connections are maintained or even strengthened (the "posterior–anterior shift in aging" — older adults rely more on anterior/frontal resources for tasks younger adults handle posteriorly). This dedifferentiation is not merely decline: it may reflect compensatory recruitment, and its relationship to cognitive reserve (why some individuals maintain function despite pathology) is an active research area. The clinical correlate is visible in rs-fMRI: older adults show reduced DMN segregation and altered salience-network dynamics years before MCI diagnosis — though again, whether these changes cause, reflect, or compensate for pathology is unresolved.

**Sex differences:** male and female brains show broadly similar network architecture but differ in details — females tend to show stronger intra-hemispheric connectivity and more efficient local processing; males show stronger inter-hemispheric connectivity. These differences are small relative to within-sex variability and their functional significance is uncertain — the field has moved away from "male brain/female brain" essentialism toward recognizing that network differences are graded, overlapping, and shaped by hormonal, developmental, and experiential factors.

**Plasticity and networks:** networks are the substrate of neuroplasticity (Ch. 5, Ch. 25). Learning a new skill strengthens specific connections within relevant networks; training-induced plasticity is measurable as rs-fMRI connectivity changes. This has translational implications: network-level biomarkers (e.g., DMN connectivity as an early AD marker) could track intervention effects — though no connectivity biomarker has yet been validated for clinical use, a gap this treatise flags explicitly.

#### 28.7 From networks to interventions

Network neuroscience is beginning to translate into therapy, though most applications remain investigational:

- **Network-targeted neuromodulation:** transcranial magnetic stimulation (TMS) and transcranial direct current stimulation (tDCS) can modulate specific networks — e.g., high-frequency TMS to left dorsolateral PFC enhances CEN activity and is FDA-approved for treatment-resistant depression; low-frequency TMS to the same region can suppress maladaptive network activity in other contexts. The precision of targeting is limited by coil geometry and individual anatomical variability — a current bottleneck.
- **Network-guided surgery:** in epilepsy, stereo-EEG recordings identify the epileptogenic *network*, not just the focus — resection targets are chosen to disrupt the network's hypersynchronous dynamics rather than merely remove the anatomical onset zone. Outcome prediction improves when network metrics (connectivity, hub involvement) are incorporated.
- **Connectome-based prediction:** machine learning on rs-fMRI connectivity predicts individual cognitive traits, disease risk, and treatment response better than regional measures — the basis of "precision psychiatry" ambitions. Validation is incomplete; most studies are small and cross-validated within cohorts rather than prospectively tested.
- **Closed-loop neurostimulation:** sensing network state (e.g., via implanted electrodes or EEG) and stimulating to steer it toward healthier configurations is an active frontier — demonstrated in epilepsy (RNS device), depression (adaptive DBS), and Parkinson's (adaptive DBS adjusting to beta-band synchrony). Whether closed-loop approaches outperform open-loop ones long-term is unproven.

The overarching caution: network neuroscience is powerful for *understanding* but nascent for *intervening*. The leap from "this network is abnormal" to "modulating this network will help" requires causal evidence that is only beginning to accumulate. Treat network-targeted therapies as promising but investigational — consistent with this treatise's stance on predictive processing (§30.8).

---

### 29. NEURAL CODING AND INFORMATION PROCESSING

#### 29.1 The coding problem

Every chapter so far has implicitly answered "how does the neuron work?" Now the question becomes "what does the spike *mean*?" A sensory neuron firing at 50 Hz could encode stimulus intensity, stimulus identity, stimulus duration, the animal's behavioral state, or noise. The brain's fundamental computational problem is to extract behaviorally relevant information from spike trains — and the central debate of systems neurophysiology is which code the brain actually uses. There is no single answer; different stages of the pathway use different codes, and the "code" is best understood as a hierarchy of representations, each adapted to its computational demands.

#### 29.2 Rate coding

The simplest and most robust code: firing rate proportional to stimulus intensity. A Pacinian corpuscle fires faster to harder vibration; a stretch receptor fires faster to greater muscle length; a photoreceptor depolarizes more to brighter light (though see §29.4 — retina uses more than rate). Rate coding has three decisive advantages: it is robust to noise (averaging many spikes reduces variance), it is metabolically cheap (the brain spends ~80% of its energy on signaling — rate codes can be read by simple downstream integrators), and it is easily read out by synaptic integration — a downstream neuron summing EPSPs effectively computes a weighted average of presynaptic rates. Most early evidence for sensory coding — from Adrian's 1920s recordings of stretch receptors to Hartline's Limulus work (Ch. 24) — established rate coding as the primary code of the peripheral nervous system.

Its limitation is bandwidth: rate coding is slow. A neuron firing at 100 Hz can transmit at most ~100 bits/sec by rate alone (more precisely, the information rate of a Poisson spike train is limited by its mean rate), and changing the rate takes tens of milliseconds — too slow for behaviors requiring millisecond precision (sound localization uses interaural time differences of ~10 µs; see Ch. 14). Rate coding also wastes information: the exact spike times carry more information than the average rate alone.

#### 29.3 Temporal and spike-timing codes

At the other extreme, the **precise timing** of individual spikes — not just how many, but *when* — carries information. Evidence for temporal coding is strong in several systems:

- **Sound localization:** the medial superior olive computes interaural time differences by coincidence detection — neurons fire maximally when inputs from the two ears arrive within ~10–100 µs (the Jeffress model of delay lines, supported by anatomical evidence of axonal delay lines in the MSO). This is spike-timing coding at its most literal: the *timing* of arrival, not the rate, is the signal.
- **Thalamocortical relay:** thalamic neurons fire in bursts or tonic single spikes depending on behavioral state; the *mode* of firing — not just rate — determines whether cortex receives faithful sensory transmission or a "searchlight" of attention. Low-threshold calcium spikes produce burst firing that is more effective at driving cortex than tonic firing (see Ch. 3 for T-type calcium channels).
- **Hippocampal place cells:** place cells fire at specific locations with phase precession — spikes occur at progressively earlier phases of the ongoing theta oscillation as the animal traverses the place field. This phase code may be the substrate of sequence memory (see Ch. 25).
- **Cerebellar timing:** the cerebellum's forward model (Ch. 18) requires millisecond-precision timing; Purkinje cell simple-spike pauses are precisely timed to movement kinematics — a temporal code for motor error.

Spike-timing-dependent plasticity (STDP, Ch. 5, Ch. 25) provides the mechanistic substrate: if synapses learn from millisecond-scale timing differences, the brain must be *reading* millisecond-scale timing differences — otherwise STDP would have nothing to learn from. Whether cortex uses precise timing for *content* coding (what is perceived) or only for *coordination* (when regions communicate — see §29.6) remains actively debated.

#### 29.4 Population coding and receptive fields

No single neuron encodes a stimulus alone; information is distributed across populations. The **receptive field** — the region of sensory space that modulates a neuron's response — is the unit of population coding. In V1 (Ch. 13), each simple cell has an oriented edge receptive field at a specific retinal location; the population collectively tiles visual space. Population coding solves two problems: redundancy (no single neuron is essential — lesions produce graded, not catastrophic, deficits) and precision (averaging across many noisy neurons beats any single one).

The mathematics is elegant. For a population of N neurons with known tuning curves, an optimal linear decoder can reconstruct the stimulus with precision that improves roughly as 1/√N — the population averages out independent noise. This is the basis of **population vector** decoding (Georgopoulos's motor cortex work: the direction of arm movement is encoded by the weighted vector sum of preferred directions across hundreds of M1 neurons) and of modern brain–computer interfaces, which decode intended movement or speech from population activity (see Ch. 33, and Part 006).

The **grandmother cell** debate — whether perception of a specific entity (your grandmother's face) requires a single dedicated neuron — was settled by evidence that sparse but distributed codes suffice: a small population of ~100–1,000 face-selective neurons in macaque inferotemporal cortex, each tuned to different aspects (identity, expression, viewpoint), collectively represent faces with high fidelity. "Grandmother cells" exist only in the weak sense that some neurons are highly selective; the selectivity emerges from convergent tuning, not from dedicated hardware. The debate's resolution — sparse population coding — has direct implications for prosthetics: you don't need to stimulate the "right" neuron, you need to stimulate the right *pattern*.

#### 29.5 Sparse and efficient coding

Two further principles constrain the code. **Sparse coding:** at any moment, only a small fraction of neurons are active — V1 uses perhaps 1–5% of its neurons for any given stimulus; hippocampal place cells fire in ~1% of locations; olfactory bulb mitral cells are sparsely activated by odor (Ch. 15). Sparsity has computational advantages: it minimizes interference between stored patterns (the mathematical basis of associative memory — see Ch. 25), it maximizes information per spike (each spike is informative precisely because it is rare), and it reduces metabolic cost.

**Efficient coding:** the nervous system appears to have evolved to maximize information transmission given metabolic and anatomical constraints. Barlow's efficient coding hypothesis predicts that sensory systems remove redundancy: natural images have strong spatial correlations (neighboring pixels are similar), and V1's oriented receptive fields decorrelate these statistics — each neuron carries independent information. The retina's center-surround receptive fields remove redundancy in luminance; the cochlea's frequency decomposition removes redundancy in sound spectra. Predictive processing (§30) can be seen as the logical endpoint of efficient coding: if the brain can predict a stimulus, it need only transmit the *prediction error* — the surprising part — which is by definition the most informative part. Efficient coding and predictive processing are two faces of the same principle: represent only what cannot be predicted.

#### 29.6 Oscillations as a communication substrate

Ch. 3 introduced oscillations as emergent network phenomena. Here we make the functional claim explicit: oscillations may be the brain's mechanism for **selective communication**. The hypothesis — formalized as **communication through coherence** (Fries, 2005) — holds that two neural populations communicate effectively only when their oscillations are phase-aligned; the oscillation acts as a temporal gate that opens and closes synaptic efficacy at a chosen frequency.

The mechanism is biophysical: a presynaptic spike arriving at a postsynaptic neuron is most effective when it lands at the peak of the postsynaptic oscillation (when the neuron is closest to threshold), and least effective at the trough. If two populations synchronize their oscillations, their spikes preferentially arrive during each other's excitable phases — communication is enhanced. If they are out of phase, communication is suppressed. The oscillation frequency determines the timescale of communication: gamma (~30–80 Hz) for local cortical processing, beta (~13–30 Hz) for top-down signaling and motor control, theta (~4–8 Hz) for hippocampal–cortical memory transfer, delta (~1–4 Hz) for long-range integration during sleep.

Evidence is suggestive but not definitive: attention manipulations alter gamma-band coherence between V1 and frontal cortex; working memory load modulates theta–gamma coupling in prefrontal–hippocampal circuits; sleep spindles (sigma, ~12–15 Hz) are thought to gate memory consolidation by coordinating hippocampal–cortical dialogue (Ch. 19). The framework is powerful but should be flagged as partially speculative: coherence is often measured with methods (e.g., imaginary coherence to reject volume conduction) that are themselves debated, and causal tests (perturb the oscillation, observe the communication change) remain limited. The field's status: a compelling hypothesis with substantial correlational support, awaiting definitive causal demonstration.

#### 29.7 Information theory applied to neurons

Shannon information theory provides the quantitative vocabulary for neural coding. The **mutual information** between stimulus S and spike train R — I(S;R) = H(S) − H(S|R) — measures how much knowing the response reduces uncertainty about the stimulus. Applied to real neurons (de Ruyter van Steveninck, Bialek, and colleagues' work on fly visual neurons and rat barrel cortex), the measured information rates are surprisingly high: a single fly visual neuron transmits ~1–5 bits/spike; populations transmit tens of bits/sec — enough for the animal's behavioral needs with room to spare.

**The efficient coding principle quantified:** sensory systems appear to operate near the channel capacity of their axons given noise levels — Barlow's prediction made quantitative. The fly visual system, for instance, achieves near-optimal information transmission for its metabolic cost.

**Clinical relevance:** information-theoretic measures are being applied to neurodegenerative disease. Reduced mutual information between EEG channels predicts cognitive decline; altered information flow in thalamocortical circuits may underlie the disconnection of Alzheimer's and schizophrenia. These measures are promising but still research-stage — the translation from "less information" to "which information, lost where" is an open problem.

#### 29.8 Neural manifolds and latent dynamics

The most recent and philosophically striking development in neural coding: the observation that population activity, despite involving thousands of neurons, is constrained to a low-dimensional **manifold** — a curved surface within the high-dimensional space of possible activity patterns. In motor cortex, the population vector for arm movements lies on a low-dimensional manifold; in hippocampus, place-cell activity forms a manifold isomorphic to the environment's geometry; in prefrontal cortex during working memory, delay-period activity occupies a manifold whose geometry encodes the remembered stimulus.

The **latent dynamics** framework (Sussillo, Churchland, and colleagues) holds that the brain does not compute by reading out individual neuron rates but by evolving a low-dimensional state along a learned dynamical system — the manifold is the computation. This explains why individual neurons can be noisy and changing (representations are drift-tolerant across days) while population computation remains stable: the computation is in the geometry, not the neurons. For BCIs and neuroprosthetics, this is transformative — decode the manifold, not the neurons; the prosthesis remains accurate even as individual neurons turn over. The framework is young (dominant since ~2014) and its generality across brain regions and species is an open empirical question.

#### 29.9 Open problems in neural coding

Several fundamental questions remain unresolved and deserve explicit flagging:

- **The grandmother-cell question redux:** whether perception of specific entities requires sparse dedicated neurons or distributed population codes is settled at the population level (sparse population coding suffices) but the boundary — how sparse is sparse enough, whether truly "grandmother" neurons exist in association cortex — remains debated. Single-neuron recording in human cortex (rare, via epilepsy surgery or BCI implants) has found neurons selective for specific concepts (the "Jennifer Aniston neuron" — a neuron responding selectively to images of a specific actress), but even these are part of larger populations.
- **Temporal coding in cortex:** whether cortex uses precise spike timing for *content* (what is perceived) or only for *coordination* (when regions communicate) is unresolved. The evidence for timing-based content codes in cortex is weaker than in subcortical structures; most cortical codes appear rate-and-population based, with timing reserved for coordination.
- **The neural code for consciousness:** whether conscious perception requires a specific code (e.g., ignition of a global workspace — see Ch. 33) or merely sufficient information is an open question linking coding to consciousness theories.
- **Metabolic constraints on coding:** the brain's energy budget (~20 W, ~80% for signaling) constrains which codes are viable — sparse coding is metabolically cheap; dense rate coding is expensive. Whether the observed codes are optimal *because* of metabolic constraints or *despite* them is debated.

**Summary table — coding strategies:**

| Code | Timescale | Where dominant | Advantage | Limitation |
|---|---|---|---|---|
| Rate | Tens of ms | Peripheral sensory neurons, early sensory cortex | Robust, simple, metabolically cheap | Slow, wastes spike-timing info |
| Temporal/spike-timing | Sub-ms to ms | Sound localization, thalamocortical relay, cerebellum | High bandwidth, precise | Vulnerable to jitter, harder to decode |
| Population | Across neurons | All sensory and motor systems | Redundancy, precision, graceful degradation | Requires population readout |
| Sparse | Moment-to-moment | V1, hippocampus, olfactory bulb | Minimizes interference, maximizes info/spike | Requires precise connectivity |
| Oscillatory phase | 4–80 Hz cycles | Hippocampus (theta), cortex (gamma), sleep (spindles) | Temporal coordination, selective routing | Correlational evidence, causality debated |
| Manifold/latent | 100s of ms | Motor cortex, PFC, hippocampus | Drift-tolerant, computation as geometry | Framework young, generality uncertain |

---

### 30. PREDICTIVE PROCESSING AND THE BAYESIAN BRAIN

#### 30.1 The problem perception poses

The chapters on vision, audition, and somatosensation described transduction: photons → photoreceptor hyperpolarization → bipolar → ganglion → LGN → V1. But transduction answers "how does the signal get in," not "how does the brain know what it is seeing." The computational problem is deeper: the sensory input is *ambiguous*. The same retinal image could be produced by infinitely many combinations of object shape, lighting, viewpoint, and distance. Yet perception arrives already resolved — we see a coffee cup, not an ambiguous array of edges. How?

The classical answer was bottom-up: sensory data are progressively analyzed — edges in V1, contours in V2, objects in IT — until meaning emerges. The predictive processing framework proposes the opposite direction of computation: the brain does not passively receive and analyze; it *generates predictions* about what the input should be, and perception is the process of testing those predictions against actual sensory data. What we perceive is not the raw input but the brain's best guess, constrained by both sensory evidence and prior expectations.

#### 30.2 The free-energy principle

The theoretical foundation is Karl Friston's **free-energy principle** (formulated ~2006–2010, building on Helmholtz's 19th-century "unconscious inference" and on Bayesian brain hypotheses from Knill and Pouget). The claim: any self-organizing system that maintains its structure over time must minimize its *variational free energy* — a quantity mathematically related to surprise (negative log model evidence). For the brain, surprise = mismatch between prediction and input. Minimizing surprise means either updating the model (perception — change your beliefs to fit the world) or acting on the world (action — change the world to fit your beliefs). Perception and action are two strategies for the same goal: reduce prediction error.

The free-energy principle is deliberately general — it applies to any self-organizing system, from cells to societies — which is its strength (it unifies perception, action, learning, and homeostasis under one principle) and its vulnerability (generality makes it hard to falsify; critics note it can be made consistent with almost any behavior post hoc). The framework's status in neuroscience: influential, mathematically elegant, empirically productive in specific domains, but not yet a settled theory of brain function.

#### 30.3 Hierarchical predictive coding

The neural implementation proposed is **predictive coding**: a hierarchy of cortical levels, each of which predicts the activity of the level below. Bottom-up signals carry only *prediction error* — the difference between what was predicted and what arrived. Top-down signals carry predictions. Learning adjusts the predictions to minimize error; attention adjusts the *precision* (confidence) assigned to error signals.

The canonical circuit (Rao and Ballard's 1999 predictive coding model of V1) works like this: V1 neurons receive input from LGN (driving input) and send predictions to LGN (feedback); LGN relay cells compute the difference between their input and the prediction from V1 and send only the unexplained residual forward. Higher areas (V2, V4, IT) do the same with V1: they predict V1's activity, and V1's error signal is what propagates up. Perception is the equilibrium state where all levels' predictions match their inputs as closely as possible.

This explains several phenomena elegantly. **Extra-classical receptive field effects** — a V1 neuron responds differently to a stimulus depending on surrounding context — arise because the surrounding context is being predicted; the neuron's response is to the *error*, not the raw input. **End-stopping** — a bar that extends beyond the receptive field produces less response than a bar exactly fitting it — occurs because the extended bar is better predicted by the surround. **Bistable perception** — the Necker cube flipping between interpretations — reflects competition between two hypotheses, each generating its own predictions, with attention biasing which wins.

The hierarchy extends beyond vision. Auditory cortex predicts spectral content; somatosensory cortex predicts tactile input; even motor cortex predicts the sensory consequences of its own commands — the cerebellar forward model (Ch. 18) is a literal implementation of predictive coding for action, generating predictions of sensory feedback that are compared to actual feedback to compute motor error. The framework thus unifies perception and action: both are prediction-error minimization, differing only in whether the error is resolved by changing the model (perception) or changing the world (action).

#### 30.4 Precision weighting and attention

Not all prediction errors are equal. A prediction error from a reliable source should update beliefs more than one from an unreliable source — and the brain implements this via **precision weighting**: the gain (synaptic strength) of error units is modulated by the estimated precision (inverse variance) of the error signal. Attention, in this framework, is precision weighting: attending to a stimulus means increasing the gain of its prediction-error units, making the brain more sensitive to violations of prediction for attended inputs and less sensitive for unattended ones.

This explains the **cocktail party effect**: in a noisy room, you can attend to one voice among many not because the unattended voices are filtered out (they're not — their signals still reach cortex), but because attention increases the precision weighting of the attended stream's prediction errors, allowing the brain to track the attended speaker's predictions while ignoring the rest. It explains **change blindness**: unattended changes produce prediction errors, but with low precision weighting, they don't propagate far enough to reach awareness. It explains **inattentional blindness**: a gorilla walks through a basketball game unseen because attention has allocated precision to the ball, not the gorilla.

Precision weighting also connects to neuromodulation. Acetylcholine and norepinephrine — the neuromodulators of arousal and attention (Ch. 2) — are hypothesized to encode precision: high ACh/NE → high precision → strong updating; low → low precision → stable priors. Dopamine may encode the *value* of prediction errors (reward prediction errors — see Ch. 18, basal ganglia) rather than their precision. The mapping between specific neuromodulators and computational variables (precision vs. value vs. salience) is an active research area with incomplete consensus.

#### 30.5 Perception as inference: illusions and bistability

Predictive processing makes specific, testable predictions about perception — and the predictions largely hold. **Illusions** are cases where priors override or distort sensory evidence: the Müller-Lyer illusion (lines of equal length appear different because the brain predicts different 3D interpretations); the hollow-mask illusion (a concave mask is perceived as convex because the prior for faces is overwhelmingly convex); the McGurk effect (vision of lip movements alters perceived speech sounds because auditory predictions are biased by visual input). In each case, the "error" between sensation and perception reveals the operation of priors.

**Bistable perception** — Necker cube, Rubin vase, binocular rivalry — is the cleanest demonstration: identical sensory input supports two equally valid interpretations, and perception alternates between them. Predictive coding explains this as competition between two hypothesis sets, each generating predictions; attention and noise determine which wins at any moment, and adaptation (reduced precision for the currently dominant interpretation) causes the alternation. Binocular rivalry — different images to each eye — is particularly informative: the suppressed image is still processed (its predictions still generate some error signals) but fails to reach awareness because its precision is reduced. Rivalry is thus a window into the threshold between unconscious processing and conscious perception — relevant to anesthesia (Ch. 19) and disorders of consciousness (Ch. 33).

#### 30.6 Action as inference and active inference

If perception minimizes prediction error by updating beliefs, action minimizes it by changing the world. **Active inference** extends the framework: the brain doesn't just predict sensory input passively; it generates predictions about the sensory consequences of its own actions and selects actions that minimize expected prediction error. This unifies perception and action under a single imperative — minimize surprise — and explains why the motor system is deeply predictive: the cerebellar forward model generates sensory predictions for every movement; the basal ganglia evaluate the value of actions by their predicted outcomes (dopamine as reward prediction error); the prefrontal cortex plans by simulating future states.

Active inference also reframes **homeostasis**: the hypothalamus doesn't just regulate variables like temperature and glucose; it generates predictions about the sensory consequences of physiological states and acts to minimize interoceptive prediction error. Hunger, thirst, and fatigue are prediction errors about the body's state — the feeling of hunger is the brain's signal that its model of energy balance predicts a deficit. This is speculative but mathematically coherent — the framework's generality is both its appeal and its risk.

#### 30.7 Predictive processing in disease

The framework generates specific hypotheses about neurological and psychiatric disease — with varying evidence:

- **Schizophrenia:** the "aberrant salience" and "predictive coding" hypotheses propose that psychosis results from *imprecise precision weighting* — the brain assigns too much precision to prediction errors that should be ignored (internal noise, self-generated signals), producing hallucinations (false percepts driven by priors overwhelming sensory evidence) and delusions (false beliefs that explain away aberrant salience). This is consistent with the dysconnectivity findings (§28.3) and with the observation that dopaminergic drugs (which modulate precision/gain) can induce psychosis. Evidence is suggestive but not definitive — the framework is more a reinterpretation of existing findings than a source of novel predictions so far.
- **Autism spectrum conditions:** the "intolerance of uncertainty" and "weak priors" hypotheses propose that autistic individuals have *reduced reliance on priors* — perception is more dominated by raw sensory input, less shaped by expectations. This could explain both enhanced detail perception (less prior-based smoothing) and anxiety in uncertain environments (more prediction error to resolve). Empirical support is mixed — some studies find reduced prior dependence, others find typical or even enhanced priors. Genuinely contested.
- **Depression:** the "negative priors" hypothesis proposes that depression involves priors biased toward negative outcomes — the world is predicted to be bad, so ambiguous inputs are resolved negatively, and actions are selected to confirm the prediction (a self-fulfilling loop). Rumination is precision-weighting gone rigid: the same negative predictions are maintained with excessive precision, resisting updating. Plausible, correlational, not yet proven.
- **Chronic pain:** phantom limb pain and some centralized pain syndromes may involve *failed predictions* — the brain predicts sensory input from a limb that no longer exists, and the unresolvable prediction error is experienced as pain. Mirror therapy and graded motor imagery work by providing visual input that resolves the prediction error — consistent with the framework. Evidence from small trials is promising but preliminary.
- **Anxiety disorders:** excessive precision weighting of threat-related prediction errors — the world is predicted to be dangerous, and ambiguous stimuli are resolved as threats. Consistent with amygdala hyperreactivity findings (Ch. 31) but the computational account is a hypothesis, not a mechanism.

#### 30.8 Status of the framework

Predictive processing is the most ambitious unifying framework in contemporary neuroscience — and the most contested. Its strengths: mathematical elegance, explanatory reach (perception, action, learning, attention, emotion, psychosis all under one principle), and specific empirical predictions (some confirmed, some pending). Its weaknesses: generality (hard to falsify), the gap between the mathematical formalism (variational free energy) and the neural implementation (which neurons compute what, exactly?), and the risk of being a "just-so story" that can accommodate any finding.

The honest assessment for this treatise: predictive processing is a *research program*, not an established theory. It has reorganized how many neuroscientists think about perception and action, and it generates testable hypotheses that are being actively investigated. Whether it will survive as the correct framework, be absorbed into a different one, or be abandoned as a beautiful but wrong unification remains genuinely uncertain. What is not uncertain: the brain does predict, and perception is not passive reception — these core claims are now mainstream.

#### 30.9 Relationship to other frameworks

Predictive processing does not exist in isolation; it intersects and competes with several other theoretical frameworks:

- **Bayesian brain (Knill, Pouget, Clark):** the older and narrower tradition emphasizing probabilistic inference in perception; predictive processing generalizes it to action, learning, and homeostasis via free energy.
- **Efficient coding (Barlow):** predictive processing can be seen as efficient coding taken to its logical endpoint — if the brain can predict, it transmits only prediction error. The two frameworks are compatible but emphasize different aspects: efficient coding focuses on redundancy reduction; predictive processing on generative models.
- **Global workspace theory (Dehaene, Changeux):** consciousness as global broadcast of information; predictive processing explains *how* predictions are generated but not *why* some reach awareness. The two may be complementary — workspace selection could be implemented via precision weighting.
- **Reinforcement learning:** dopamine's reward prediction error (Ch. 18) is formally identical to the prediction-error signal in RL; predictive processing generalizes this to all sensory modalities and to precision (uncertainty) in addition to value (reward).
- **Active inference (Friston):** the action-oriented extension; unifies perception and action under surprise minimization but remains mathematically abstract — the mapping to specific neural circuits is incomplete.
- **4E cognition / embodied cognition:** predictive processing resonates with embodied approaches — the body is part of the generative model; interoception (Ch. 31) is prediction about physiological state.

The field's trajectory suggests convergence rather than replacement: predictive processing is likely to be absorbed into a broader computational neuroscience that includes reinforcement learning, dynamical systems, and network neuroscience — rather than remaining a standalone theory.

---

## DOMAIN 17 — STATUS UPDATE

**Installments complete:** Parts 001–005 (~26,500 words total)
**Coverage:** Domain charter; neuron electrophysiology; synaptic transmission; neural integration; glial cells; plasticity; brain organization; ANS; neuroendocrine; somatosensation; pain; vision; audition/vestibular; olfaction/gustation; multimodal integration; clinical neurophysiology (basic + deep); motor control; sleep/consciousness; neurophysiology of disease; neuropharmacology; quantitative neurophysiology; comparative neurophysiology; neuroplasticity mechanisms; synthesis; master glossary; **integrative neurophysiology I (large-scale networks, neural coding, predictive processing).**

**Remaining for ~75,000-word target:** approximately 48,500 words across deepening passes — integrative neurophysiology II (emotion, social neuroscience, consciousness — Part 006), expanded case material, quantitative tables, historical episodes (Galvani, Cajal, Hodgkin–Huxley detail), neuroimaging correlation (fMRI/DTI/TMS methods), full bibliography, and cross-domain links.

*End of Part 005.*
