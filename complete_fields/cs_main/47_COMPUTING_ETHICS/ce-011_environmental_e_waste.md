---
id: ce-011
title: "Environmental Costs of Computing: Energy, E-Waste, and Sustainability"
domain: computing_ethics
subdomain: environmental_ethics
abstract: "Computing consumes significant energy and generates substantial electronic waste. This treatise covers the environmental footprint of computing (data centers, networks, devices), energy consumption and carbon emissions, e-waste and its hazards, sustainable computing practices (energy efficiency, circular economy), and the tension between digital innovation and environmental sustainability."
keywords: [environmental impact, energy consumption, carbon emissions, e-waste, sustainable computing, data centers, circular economy]
agent: agent_society_history
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["IEA Data Centres and Data Transmission Networks report", "Global E-waste Monitor (UN)", "Andrae & Edler, 'On Global Electricity Usage of Communication Technology' (2015)", "MIT Technology Review environmental coverage"]
evidence_class: empirically_measured
related: [ce-012, ce-009]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/47_COMPUTING_ETHICS/ce-011_environmental_e_waste.md
document_type: document
last_reviewed: 2026-11-25
---

# Environmental Costs of Computing: Energy, E-Waste, and Sustainability

Computing consumes significant energy and generates substantial electronic waste. From data centers consuming as much electricity as small countries to the 50+ million tonnes of e-waste generated annually, the environmental footprint of computing is substantial. This treatise covers the environmental impacts of computing and the movement toward sustainable computing.


## Energy consumption

### Data centers

Data centers are among the largest consumers of electricity:

- **Global consumption**: data centers consumed ~1% of global electricity in 2020; projected to reach 3–4% by 2030.
- **AI training**: training large AI models requires enormous energy. GPT-3 training estimated at ~1,287 MWh.
- **AI inference**: serving AI models at scale requires continuous GPU compute.
- **Cloud growth**: cloud computing is growing 20%+ annually.

### Networks

- **Internet infrastructure**: data transmission consumes significant energy.
- **5G networks**: higher bandwidth but potentially higher energy consumption.
- **Submarine cables**: global internet backbone.

### Devices

- **Smartphones**: billions of devices charging daily.
- **Computers**: desktops, laptops, servers.
- **IoT devices**: billions of connected devices.
- **Cryptocurrency mining**: Bitcoin mining consumes more electricity than some countries.

## Carbon emissions

### Scope of emissions

- **Direct emissions**: electricity consumed by devices and data centers.
- **Indirect emissions**: manufacturing, transportation, end-of-life.
- **Lifecycle emissions**: production, use, disposal.

### Carbon intensity of electricity

The carbon footprint depends on the electricity source:

- **Coal**: high carbon intensity.
- **Natural gas**: moderate.
- **Renewables**: low/zero carbon.

Data centers in regions with clean electricity have lower carbon footprints.

## E-waste

### Scale of e-waste

- **53.6 million tonnes** of e-waste generated globally in 2019 (Global E-waste Monitor).
- **Only 17.4%** formally collected and recycled.
- **Growth**: e-waste growing 3–4× faster than population.

### Hazards

E-waste contains hazardous materials:

- **Lead**: in solder, CRT displays.
- **Mercury**: in fluorescent backlights.
- **Cadmium**: in batteries.
- **Brominated flame retardants**: in plastics.

Improper disposal contaminates soil, water, and air, harming health and environment.

### Informal recycling

Much e-waste is exported to developing countries for informal recycling, exposing workers to hazardous materials.

## Sustainable computing practices

### Energy efficiency

- **Efficient hardware**: low-power processors, energy-efficient GPUs.
- **Software optimization**: efficient algorithms, code optimization.
- **Virtualization**: consolidating workloads.
- **Green data centers**: renewable energy, efficient cooling.

### Circular economy

- **Design for disassembly**: products designed for easy recycling.
- **Repair and refurbishment**: extending product lifetimes.
- **Recycling**: recovering materials from e-waste.
- **Product-as-a-service**: leasing rather than selling.

### Carbon-aware computing

- **Time-shifting**: scheduling compute when renewable energy is available.
- **Location-shifting**: running workloads in regions with clean electricity.
- **Carbon-aware routing**: routing requests to low-carbon data centers.

## Industry initiatives

### Cloud providers

- **Google**: carbon-neutral since 2007, 24/7 carbon-free energy goal by 2030.
- **Microsoft**: carbon negative by 2030.
- **Amazon/AWS**: 100% renewable energy by 2025.

### Hardware manufacturers

- **Apple**: carbon neutral by 2030, recycled materials.
- **Dell**: circular economy initiatives.
- **HP**: sustainable products and packaging.

## The tension between innovation and sustainability

### Digital vs. physical

Digital technologies can reduce environmental impact (remote work, e-commerce, dematerialization) but also increase it (energy consumption, e-waste, rebound effects).

### AI's environmental cost

AI requires enormous computing resources. The environmental cost of AI training and inference is significant, raising questions about sustainability.

## Assessment

Computing has a significant environmental footprint, but also offers solutions for sustainability (smart grids, climate modeling, efficiency optimization). The challenge is balancing innovation with sustainability, reducing energy consumption and e-waste while maximizing the environmental benefits of digital technology.

## Quantifying the footprint: lifecycle analysis and key metrics

To manage environmental impact, engineers use standardized metrics and lifecycle thinking:

### Lifecycle stages of a computing device

1. **Raw material extraction**: mining for rare earths (neodymium, tantalum), lithium, cobalt, copper, gold, and other elements. Mining is energy-intensive and often occurs under weak environmental and labor regulation.
2. **Manufacturing**: fabrication of chips, assembly of devices, packaging. Semiconductor fabrication (fabs) are among the most energy- and water-intensive industrial processes on earth — a single advanced fab can consume tens of millions of gallons of ultrapure water daily.
3. **Distribution**: shipping devices globally; transportation emissions are relatively small per unit but add up at billion-device scale.
4. **Use phase**: electricity consumption during operation — for many devices (especially servers and data-center equipment) this dominates total lifecycle emissions; for small devices (smartphones, laptops) manufacturing often dominates.
5. **End of life**: e-waste generation, recycling (or lack thereof), and any recovery of materials.

### Key metrics

- **Power Usage Effectiveness (PUE)**: total data-center energy / IT equipment energy. A PUE of 1.0 is perfect (all energy goes to computing); typical values range 1.1–1.6, with older facilities above 2.0. Improving PUE is one of the most tractable efficiency levers.
- **Carbon intensity**: grams of CO₂-equivalent per kilowatt-hour of electricity, which varies enormously by region and grid mix.
- **Energy per computation**: a historically declining metric — the energy needed for a given computation has fallen by orders of magnitude over decades, yet total consumption rises because demand grows faster (Jevons' paradox).
- **Embodied carbon**: emissions from manufacturing, often expressed per device; for a smartphone, lifecycle emissions are typically tens of kg CO₂e, dominated by manufacturing and use.
- **E-waste intensity**: mass of e-waste per unit of product or per capita.

## The Jevons paradox in computing

Jevons' paradox — where efficiency improvements increase rather than decrease total resource consumption — is central to computing's environmental dilemma. Each generation of chips delivers more computation per watt, yet global compute demand grows faster than efficiency gains. Examples:

- More efficient servers enable more services, which drive more usage.
- Cheaper, more efficient smartphones enable more devices per capita and more intensive use.
- AI model efficiency improvements (better architectures, quantization, distillation) reduce the cost of inference, which enables deployment at scales that would have been infeasible before — total inference energy still rises.

This is not an argument against efficiency — efficiency is necessary but not sufficient. The rebound effect means efficiency must be paired with demand-side constraints (carbon pricing, usage caps, regulation) to reduce absolute emissions.

## Data centers in depth

Data centers deserve dedicated analysis because they are the largest concentrated consumers:

### Energy anatomy

A data center's energy goes to: IT equipment (servers, storage, networking — typically 60–75%), cooling (10–30%), and other overhead (lighting, security, power conversion losses). AI workloads have shifted the balance: GPU-dense AI clusters generate far more heat per rack than traditional servers, making cooling a dominant constraint. NVIDIA's GB200 NVL72 rack systems, for example, pack hundreds of kilowatts into a single rack — requiring liquid cooling and purpose-built facilities.

### Water consumption

Evaporative and cooling-tower systems consume significant water — a single large data center can use millions of gallons annually. In drought-prone regions (e.g., parts of the US Southwest, where major cloud regions are located), this creates competition with agriculture and municipalities. Some operators are moving to air-cooled or closed-loop systems to reduce water use.

### Siting and grid impact

Data-center construction can strain local grids: a single hyperscale facility may draw hundreds of megawatts — comparable to a small city. This has prompted grid upgrades, dedicated power purchase agreements (PPAs) for new generation, and in some cases delays to other industrial projects. Siting decisions now factor in grid capacity, water availability, and the carbon intensity of the local grid mix.

### Renewable energy and 24/7 carbon-free goals

Cloud providers have made aggressive commitments — Google targets 24/7 carbon-free energy by 2030, Microsoft aims for carbon negative by 2030, Amazon targets 100% renewable by 2025. Achieving 24/7 carbon-free power (matching consumption to clean generation hour-by-hour rather than annually) is substantially harder than annual matching and is driving investment in storage, long-duration batteries, and clean firm generation.

## AI's environmental footprint

AI deserves separate treatment because its energy profile is unusual:

### Training vs. inference

- **Training**: a single large model training run can consume energy equivalent to hundreds of US households' annual electricity use (estimates vary widely by model size and methodology). Training is a one-time cost per model version, but frontier models are retrained frequently.
- **Inference**: serving trained models at scale can consume more energy over the model's lifetime than training, because inference runs continuously for every user query. As AI adoption grows, inference is projected to dominate total AI energy use.

### Efficiency levers

- **Model compression**: quantization, pruning, and distillation reduce model size and energy per inference.
- **Specialized hardware**: TPUs, GPUs, and emerging AI accelerators deliver far better performance-per-watt than general-purpose CPUs for AI workloads.
- **Batching and caching**: serving many queries together and caching common responses reduces redundant computation.
- **Smaller models**: the trend toward smaller, specialized models (rather than one giant general model) reduces per-query energy.

### The rebound question for AI

If AI makes computation cheap enough to deploy everywhere, total energy could rise even as per-query energy falls. The environmental outcome depends on whether AI's applications (e.g., optimizing grids, accelerating drug discovery, reducing travel through remote work) generate offsetting emissions reductions — a question that remains empirically open.

## E-waste: the other half of the problem

### Scale and growth

Global e-waste reached roughly 60 million tonnes annually in recent Global E-waste Monitor reports, growing several times faster than the general waste stream. Only about a fifth is formally collected and recycled; the rest is landfilled, informally recycled, or exported.

### Composition and hazards

E-waste is a complex mixture: circuit boards (copper, gold, silver, lead, brominated flame retardants), batteries (lithium, cobalt, cadmium), displays (mercury, lead glass), plastics (halogenated flame retardants). When burned or crudely dismantled, these release dioxins, heavy metals, and other toxins. Informal recycling — often in low-income countries — exposes workers, frequently including children, to severe health hazards.

### Regulatory frameworks

- **Basel Convention**: controls transboundary movements of hazardous waste, including e-waste; its Ban Amendment prohibits export of hazardous waste from developed to developing countries.
- **WEEE Directive (EU)**: mandates separate collection, recycling targets, and producer responsibility for electronics sold in the EU.
- **Extended Producer Responsibility (EPR)**: shifts end-of-life costs to manufacturers, creating incentives for design for recyclability.
- **US**: no comprehensive federal e-waste law; state-level programs (e.g., California, Washington) fill the gap.

### Design-for-circularity

- **Modularity**: phones and laptops designed for component-level repair (e.g., Framework laptops) extend lifetimes.
- **Standardized parts**: reducing proprietary fasteners and adhesives enables repair and upgrade.
- **Material passports**: documenting material composition to enable efficient recycling.
- **Leasing/service models**: shifting from product sales to service provision aligns manufacturer incentives with durability and recyclability.

## Sustainable computing in practice

Concrete practices engineers and organizations can adopt:

- **Energy-proportional computing**: hardware that scales power consumption with workload (modern CPUs and GPUs already do this well; older equipment does not).
- **Carbon-aware scheduling**: shifting batch jobs (training runs, backups, rendering) to times and regions with low-carbon electricity — implemented in practice by major cloud providers.
- **Right-sizing**: matching provisioned capacity to actual demand rather than over-provisioning "just in case."
- **Code and algorithm efficiency**: efficient algorithms can reduce computation orders of magnitude; "green software" is an emerging discipline.
- **Hardware longevity**: extending server and device lifetimes through maintenance, refurbishment, and second-life markets (e.g., repurposed servers for edge or AI inference).
- **Measurement and reporting**: organizations increasingly track and disclose Scope 1/2/3 emissions including IT infrastructure.

## Counterexamples and tensions

- **The dematerialization argument**: digital services can displace physical goods (e-books vs. print, streaming vs. physical media, remote work vs. commuting). Whether net emissions fall depends on whether the digital alternative is actually less resource-intensive — streaming a movie can consume more energy than buying a DVD if done inefficiently.
- **Rebound in device counts**: efficiency gains in smartphones have coincided with more devices per capita and shorter replacement cycles — total device energy and e-waste may rise even as per-device efficiency improves.
- **AI for climate vs. AI's climate cost**: AI is simultaneously a tool for climate solutions (grid optimization, climate modeling, materials discovery) and a major energy consumer. The net effect depends on deployment choices, not the technology in the abstract.
- **Greenwashing risk**: renewable-energy purchases and carbon offsets can mask continued fossil-fuel grid dependence; 24/7 matching and additionality are stricter standards that reveal the real picture.

## Emerging frontiers: quantum, neuromorphic, and beyond

New computing paradigms may change the environmental calculus:

### Quantum computing

Quantum computers promise certain computational advantages but have unusual energy profiles: the dilution refrigerators that keep qubits near absolute zero consume significant power continuously, and scaling to useful quantum computers may require substantial energy infrastructure. Whether quantum computers will be net energy-positive or negative depends on the applications they enable — if they accelerate materials discovery for clean energy, the indirect benefits could outweigh direct costs.

### Neuromorphic and edge computing

Neuromorphic chips (mimicking brain architecture) and edge computing (processing data locally rather than in centralized data centers) aim to reduce energy per computation. Edge computing shifts energy consumption from data centers to distributed devices, which may increase total device count but reduce data transmission energy.

### Photonic and analog computing

Emerging paradigms (photonic computing, analog in-memory computing) aim to reduce energy per operation by orders of magnitude, but remain largely experimental. Their environmental impact depends on whether they achieve commercial scale and displace existing technologies.

## Policy and governance of computing's environmental impact

### Regulatory approaches

- **Energy efficiency standards**: minimum efficiency requirements for data centers, servers, and devices (e.g., EU energy labeling, US ENERGY STAR).
- **Carbon pricing**: putting a price on carbon emissions incentivizes cleaner electricity and more efficient computing.
- **E-waste regulation**: extended producer responsibility, recycling mandates, export controls on hazardous e-waste.
- **Green procurement**: government purchasing requirements for low-carbon IT.
- **Data center moratoriums**: some communities have restricted new data-center construction due to grid and water concerns.

### Corporate governance

- **Sustainability reporting**: organizations increasingly disclose environmental impacts in annual reports and sustainability filings.
- **Science-based targets**: commitments to reduce emissions in line with climate science (e.g., net-zero by 2050).
- **Internal carbon pricing**: companies assign a shadow price to carbon to guide investment decisions.

## The ethics of environmental responsibility

Computing professionals face ethical obligations regarding environmental impact:

- **Intergenerational justice**: environmental costs are borne by future generations who did not choose the technology.
- **Global distributive justice**: e-waste and mining impacts disproportionately affect low-income countries and communities.
- **Precautionary principle**: when environmental harm is plausible but uncertain, caution may be warranted.
- **Professional responsibility**: engineers should consider environmental impact in design decisions, not treat it as an externality.

## Exercises

1. Calculate the approximate carbon footprint of a single large AI training run using published estimates (model size, training compute, grid carbon intensity). Compare it to everyday activities (a transatlantic flight, a year of driving). What does the comparison reveal about scale?
2. A data center has a PUE of 1.4 and draws 10 MW of IT load. How much total power does it consume? If cooling is improved to achieve PUE 1.2, how much energy is saved annually, and what is that worth in carbon terms at a typical grid intensity?
3. Design a "carbon-aware" workload scheduler: given a batch job that must complete within a 24-hour window and a forecast of grid carbon intensity, describe the algorithm that minimizes emissions while meeting the deadline.
4. Evaluate a proposed e-waste "recycling" program that ships devices to a developing country for manual dismantling. Identify the environmental and ethical problems and propose a more defensible alternative.

## Further reading

- IEA, *Data Centres and Data Transmission Networks* (2022) — authoritative energy data.
- Global E-waste Monitor (UNITAR) — biennial e-waste statistics.
- Andrae, A. & Edler, T., "On Global Electricity Usage of Communication Technology" *Challenges* (2015).
- Patterson, D., et al., "Carbon Emissions and Large Neural Network Training" (2021).
- Widdicks, K., et al., "The Energy Complexity of AI" — research on AI's computational energy footprint.

## Synthesis: the path to sustainable computing

The environmental challenge of computing is not that the technology is inherently unsustainable — it is that its benefits are currently delivered with unacceptable environmental costs, and that those costs are growing faster than efficiency improvements. The path forward requires action at multiple levels:

1. **Measurement**: organizations cannot manage what they do not measure. Carbon accounting for IT infrastructure is still immature; standardizing measurement (embodied carbon, lifecycle emissions, water use) is a prerequisite for improvement.

2. **Efficiency**: continuing to improve energy efficiency in hardware, software, and data-center design — necessary but not sufficient given Jevons' paradox.

3. **Demand management**: carbon pricing, usage caps, and regulatory limits on the most energy-intensive applications (e.g., proof-of-work cryptocurrency mining).

4. **Circularity**: designing products for longevity, repairability, and recyclability; extending producer responsibility; building recycling infrastructure.

5. **Siting and procurement**: locating data centers where grids are clean and water is abundant; powering them with 24/7 carbon-free energy rather than annual matching.

6. **Application-level thinking**: not all computing is equal — using AI and computing to solve environmental problems (grid optimization, materials discovery, climate modeling) can generate net benefits if deployed thoughtfully.

The fundamental tension remains: computing is simultaneously one of the most promising tools for environmental sustainability and one of the largest new sources of environmental pressure. Resolving that tension is not a technical problem alone — it requires governance, market design, and a collective decision about what kinds of computing we want to build and how we want to power it.
