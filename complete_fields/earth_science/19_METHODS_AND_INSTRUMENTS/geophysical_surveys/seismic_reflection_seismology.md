---
title: "Seismic Reflection Seismology"
authoring_agent: AG-W3M
date: 2026-11-24
status: first_pass
kind: treatise
department: 29 — Earth Science Methods, Instruments & Experimentation
path: geophysical_surveys/seismic_reflection_seismology.md
corpus_id: earth_science
corpus_path: complete_fields/earth_science/19_METHODS_AND_INSTRUMENTS/geophysical_surveys/seismic_reflection_seismology.md
document_type: document
last_reviewed: 2026-11-24
---

# Seismic Reflection Seismology

Seismic reflection seismology is the principal method for imaging the subsurface structure of the Earth. It works by generating acoustic waves at or near the surface, recording the energy that reflects back from boundaries between rock layers of different acoustic impedance, and processing those reflections into images that reveal stratigraphy, structure, and physical properties at depths from tens of meters to tens of kilometers. Seismic reflection data underpin petroleum exploration, carbon sequestration assessment, groundwater studies, geothermal resource evaluation, nuclear waste site characterization, and fundamental research into Earth's crust and mantle.

The method is unique among geophysical techniques in its ability to produce high-resolution, three-dimensional images of the subsurface. A modern 3D seismic survey can image tens of square kilometers with spatial resolution of tens of meters horizontally and a few meters vertically — orders of magnitude better than any other geophysical method. The price is cost: a single 3D survey can cost millions of dollars, and the quality of the image depends critically on acquisition geometry, processing choices, and interpretation skill.

This treatise covers acquisition geometry, energy sources and receivers, the processing flow from raw traces to migrated images, imaging conditions and resolution, interpretation methods including seismic facies, sequence stratigraphy, direct hydrocarbon indicators, and amplitude-versus-offset analysis, 3D and 4D seismic, marine and land acquisition, cost considerations, and modern techniques including full-waveform inversion, compressive sensing, and distributed acoustic sensing.





## 1. Basic principles

### 1.1 Reflection seismology

Seismic waves are elastic waves that propagate through rock at velocities typically ranging from 1.5 km/s in water and unconsolidated sediments to 6–8 km/s in crystalline basement. When a wave encounters a boundary between materials of different acoustic impedance (the product of density and velocity), part of the energy reflects back toward the surface and part transmits through. The reflected energy is recorded by receivers (geophones or hydrophones) at the surface, and the travel time of each reflection is converted to depth using the velocity of the overlying rocks.

The acoustic impedance contrast determines reflection strength. A boundary between shale and porous sandstone may produce a weak reflection; a boundary between sedimentary rocks and crystalline basement produces a strong reflection. Not all geological boundaries are seismically visible — a gradational contact or a boundary between rocks of similar impedance produces little or no reflection. This is why seismic interpretation requires geological reasoning: the data image impedance contrasts, not lithology directly.

### 1.2 Wave types

Seismic waves come in several forms. **P-waves** (compressional or primary waves) are the fastest and carry most of the energy; they are the primary waves used in reflection seismology. **S-waves** (shear or secondary waves) travel slower and do not propagate through fluids; converted-wave and shear-wave surveys provide information about rock rigidity and fracture orientation that P-waves cannot. **Surface waves** (Rayleigh and Love waves) travel along the surface and are typically noise in reflection surveys, though they are the signal in surface-wave methods for near-surface characterization.

### 1.3 Resolution and tuning

The vertical resolution of seismic data is the minimum thickness of a bed that can be distinguished from adjacent beds. It is approximately one-quarter of the dominant wavelength: λ/4 = V/(4f), where V is velocity and f is dominant frequency. For a 2000 m/s velocity and 50 Hz dominant frequency, vertical resolution is ~10 m. Thinner beds cannot be resolved individually but produce a composite reflection whose amplitude depends on thickness — the tuning effect. Below tuning, reflection amplitude decreases with decreasing thickness until the bed becomes invisible (the tuning thickness, ~λ/4); below the limit of visibility (~λ/8), even amplitude information is lost.

Horizontal resolution is governed by the Fresnel zone — the area on a reflector from which reflections arrive within half a wavelength of the direct reflection. Fresnel zone radius is approximately √(λz/2), where z is depth. For 50 Hz at 2000 m/s and 1000 m depth, the Fresnel zone is ~14 m radius. Migration collapses the Fresnel zone and improves horizontal resolution to approximately the bin spacing or half the dominant wavelength, whichever is larger.

## 2. Acquisition geometry

### 2.1 Sources and receivers

Seismic acquisition requires an energy source and an array of receivers. The source generates a controlled pulse of acoustic energy; receivers record the returning reflections. In a 2D survey, sources and receivers are deployed along a single line; in a 3D survey, they are deployed over an area to image a volume.

### 2.2 Source-receiver geometry

The fundamental geometry is the **shot-receiver offset** — the horizontal distance between the source and receiver. Seismic data are acquired at multiple offsets for each subsurface point; the collection of traces sharing a common midpoint between source and receiver forms a **common midpoint (CMP) gather**. CMP stacking combines traces at different offsets to enhance signal-to-noise ratio and suppress noise.

**Fold** is the number of traces contributing to each CMP stack. Higher fold improves signal-to-noise ratio but increases acquisition cost. Typical fold for 3D surveys ranges from 30 to 100. **Offset** ranges from near-offset (~100 m) to far-offset (several kilometers); different offsets provide different illumination and are essential for velocity analysis and amplitude-versus-offset (AVO) analysis. **Azimuth** is the direction of the source-receiver line; 3D surveys acquire data over a range of azimuths to image steeply dipping structures and fracture systems.

**Bin size** is the spatial cell into which traces are assigned for stacking. Bin size determines horizontal resolution and is typically half the desired resolution: a 25 m bin gives ~50 m horizontal resolution. **Shooting geometry** includes source and receiver spacing, line spacing, and the pattern of source and receiver deployment. **Geometry assignment** — the process of assigning each trace its correct source-receiver coordinates — is the first step in processing and must be done accurately; errors in geometry produce artifacts in the final image.

### 2.3 Marine acquisition

Marine seismic surveys use a vessel towing one or more airgun arrays as sources and a streamer of hydrophones as receivers. The vessel sails along pre-planned lines, firing the airguns at regular intervals while the streamer records continuously. Modern marine surveys use **multi-component streamers** (pressure and particle velocity), **ocean bottom nodes** (OBNs) on the seafloor for better subsurface illumination, and **wide-azimuth** geometries for complex subsalt imaging. Marine acquisition is relatively cheap per square kilometer compared to land but requires access to water and is limited by weather and water depth.

### 2.4 Land acquisition

Land acquisition uses vibroseis trucks, dynamite, or weight-drop sources on the surface and geophone arrays or nodal sensors on the ground. Land surveys are more expensive and logistically complex than marine surveys — permitting, access, vegetation, topography, and cultural constraints all affect feasibility. Modern land acquisition increasingly uses **nodal systems** — autonomous sensors that record continuously and are retrieved after the survey, eliminating the need for cables and allowing flexible geometries.

Land acquisition faces specific challenges. **Near-surface complexity** — weathered layers, permafrost, karst, dune fields — creates severe static problems and scattering. **Topography** requires statics corrections and careful geometry. **Cultural noise** — power lines, traffic, industrial activity — contaminates data and may require scheduling around quiet hours or remote sensing. **Access** may be limited by land ownership, indigenous lands, or protected areas, requiring negotiation and sometimes alternative geometries or passive methods.

### 2.5 Hybrid and unconventional geometries

Modern acquisition increasingly uses non-traditional geometries. **Wide-azimuth** surveys acquire data from multiple source-receiver azimuths to improve illumination of complex structures and fracture anisotropy. **Multicomponent** surveys record pressure and particle velocity (marine) or vertical and horizontal components (land) to enable wavefield separation and converted-wave analysis. **Simultaneous source** acquisition fires multiple sources at once, using encoding and separation techniques to recover individual source responses — this can double or triple acquisition efficiency.

## 3. Sources and receivers

### 3.1 Energy sources

**Vibroseis** is the dominant land source. A vibroseis truck uses a hydraulic or electromagnetic vibrator to generate a controlled sweep of frequencies (typically 8–80 Hz over 10–20 seconds) that is correlated with a reference sweep to produce a zero-phase wavelet. Vibroseis is safe, repeatable, and environmentally friendly but limited by the weight of the truck and the coupling with the ground. **Dynamite** (explosive charges) provides high-energy, broadband pulses but requires drilling, permits, and has safety and environmental concerns. **Weight drop** systems (e.g., accelerated weight drops) provide a compromise — safer than dynamite, cheaper than vibroseis, but lower frequency content. **Airguns** are the marine standard — compressed air released into the water produces a bubble pulse with good low-frequency content; arrays of airguns tune the source signature for desired frequency and amplitude.

### 3.2 Receivers

**Geophones** are velocity-sensitive transducers that convert ground motion into voltage. Analog geophones are inexpensive and robust but require cables; digital geophones have improved bandwidth and dynamic range. **Accelerometers** measure acceleration rather than velocity and are better for high-frequency and strong-motion recording. **Nodal systems** (e.g., Fairfield, STRYDE, INOVA) are autonomous recording units that combine sensor and recorder in a single package, deployed without cables and retrieved after the survey. Nodal systems have revolutionized land acquisition by enabling dense, flexible geometries without the cost and weight of cable crews.

**Hydrophones** measure pressure in the water column and are used in marine streamers and ocean bottom cables/nodes. Multi-component receivers (pressure + particle velocity) enable wavefield separation and improved imaging in complex media.

## 4. Seismic data processing

Processing transforms raw field records into images that approximate the subsurface reflectivity. The processing flow is sequential; each step assumes the previous steps have been done correctly.

### 4.1 Geometry assignment and preprocessing

Geometry assignment links each trace to its source-receiver coordinates using survey navigation data. Preprocessing includes trace editing (removing bad traces), muting (removing direct arrivals, ground roll, and other noise), amplitude recovery (compensating for geometric spreading), and static corrections (removing near-surface velocity effects). **Statics** are time shifts applied to align reflections across the survey; they are estimated from refraction arrivals, first-break picking, or surface-consistent methods that model statics as source-side and receiver-side components.

### 4.2 Noise attenuation

Ground roll (low-frequency surface waves) is the dominant noise on land data; it is attenuated by frequency filtering, f-k filtering, or Radon transform methods. Random noise is attenuated by stacking (which averages independent noise) and by predictive deconvolution. Coherent noise (e.g., power line interference, cultural noise) is attenuated by notch filtering or adaptive methods.

### 4.3 Deconvolution

Deconvolution compresses the source wavelet to a spike, improving temporal resolution. Predictive deconvolution estimates and removes the wavelet's autocorrelation, whitening the spectrum. Surface-consistent deconvolution estimates wavelet variations across the survey. Deconvolution is critical for resolving thin beds and for amplitude fidelity in AVO analysis.

### 4.4 Velocity analysis

Velocity is the most important parameter in seismic processing — it is needed for NMO correction, migration, and depth conversion. Velocity analysis estimates interval velocity as a function of two-way travel time by optimizing semblance (trace-to-trace coherence) in CMP or common-image gathers. Methods include constant velocity scans, interactive picking, tomography, and full-waveform inversion. Velocity errors produce structural distortions (pull-up or sag) and amplitude artifacts.

### 4.5 NMO correction

Normal moveout (NMO) correction removes the effect of offset on reflection travel time. For a flat reflector, travel time increases with offset as t² = t₀² + x²/V². NMO correction shifts each trace to the zero-offset travel time, aligning reflections across the gather for stacking. NMO is approximate for dipping reflectors and complex structures; residual moveout indicates velocity errors or structural complexity.

### 4.6 Stacking

Stacking sums NMO-corrected traces within each CMP bin to enhance signal-to-noise ratio. The stack approximates a zero-offset section and is the basic image used for interpretation. Stacking assumes horizontal layering; dipping reflectors require migration after stacking.

### 4.7 Migration

Migration moves reflections to their true spatial positions, collapsing diffractions and correcting for structural dip. Post-stack migration is computationally cheaper but assumes a smooth velocity model; pre-stack depth migration (PSDM) is more accurate for complex structures and is the standard for subsalt and foothills imaging. Migration algorithms include Kirchhoff, finite-difference, and wave-equation methods.

### 4.8 Filtering and amplitude preservation

Final processing includes bandpass filtering to the usable bandwidth, gain recovery, and amplitude preservation for interpretation. **True amplitude** processing preserves relative amplitudes for AVO and inversion; **relative amplitude** processing optimizes image appearance. AGC (automatic gain control) equalizes trace amplitudes for display but destroys amplitude information.

### 4.9 Multiple attenuation

Multiples are reflections that bounce more than once between surfaces (e.g., sea surface and seafloor). They create coherent noise that mimics primary reflections. Multiple attenuation methods include predictive deconvolution, surface-related multiple elimination (SRME), and wave-equation methods. In deepwater and gas-charged settings, multiples can severely degrade image quality.

### 4.10 Amplitude analysis and AVO/AVA processing

For amplitude interpretation (AVO, inversion, DHI), special processing preserves amplitude fidelity. **True amplitude** processing compensates for geometric spreading (1/r decay) and attenuation but preserves relative amplitudes. **Relative amplitude** processing applies surface-consistent amplitude corrections to account for source and receiver variations. **Angle-dependent processing** generates partial stacks at different incidence angles for AVO analysis. **Offset-dependent** processing preserves offset information for AVO and tomography. Amplitude processing must be done carefully — errors in statics, NMO, or amplitude recovery create artifacts that mimic fluid or lithology effects.

### 4.11 Pre-stack vs. post-stack processing

Post-stack processing operates on the stacked section, which has improved signal-to-noise but limited offset information. Pre-stack processing operates on CMP gathers before stacking, preserving offset and azimuth information for velocity analysis, AVO, and advanced imaging. Pre-stack depth migration (PSDM) is the standard for complex imaging; post-stack time migration is faster and adequate for simple structures. The choice depends on structural complexity, data quality, and interpretation objectives.

### 4.12 Special processing techniques

Specialized techniques address specific problems: **FX deconvolution** and **parabolic Radon** for coherent noise attenuation; **surface-consistent deconvolution** for wavelet variations; **offset continuation** for 5D interpolation (filling missing offsets); **least-squares migration** for sparse or irregular acquisition; **Q-compensation** for attenuation correction; and **demultiple** methods for specific multiple types (peg-leg, water-layer, internal multiples).

## 5. Imaging conditions and resolution

### 5.1 Tuning and vertical resolution

As discussed, vertical resolution is ~λ/4. Tuning thickness is the bed thickness at which the reflections from top and bottom interfere constructively to produce maximum amplitude — typically λ/4. Below tuning, amplitude decreases with thickness; the relationship is nonlinear and depends on impedance contrast and wavelet phase. **Seismic tuning** must be understood to avoid misinterpreting amplitude as thickness or porosity.

### 5.2 Horizontal resolution and migration

Horizontal resolution is limited by the Fresnel zone before migration and by bin size and migration aperture after migration. High-fold, small-bin surveys achieve better horizontal resolution. **Migration aperture** — the range of offsets used in migration — controls how much diffraction energy is collapsed; insufficient aperture leaves residual smearing.

### 5.3 Imaging condition

The imaging condition is the mathematical operation that maps seismic data to a reflectivity image. Common imaging conditions include zero-lag cross-correlation (used in Kirchhoff migration), deconvolution imaging (used in least-squares migration), and reverse-time migration imaging conditions. The choice affects resolution, amplitude fidelity, and computational cost.

### 5.4 Velocity model building

The velocity model is the foundation of migration and depth conversion. It is built iteratively: initial stacking velocities → NMO correction → stack → migration → common-image gathers → residual moveout analysis → velocity update → re-migration. **Tomography** uses residual moveout in common-image gathers to update velocity; **full-waveform inversion** uses the full waveform to update velocity and anisotropy.

### 5.5 Anisotropy and attenuation

Real rocks are not isotropic or lossless. **Anisotropy** — the dependence of velocity on direction — is significant in fractured rocks, shales, and layered media. Vertical transverse isotropy (VTI) is common in layered sediments; horizontal transverse isotropy (HTI) indicates aligned fractures; orthorhombic anisotropy indicates multiple fracture sets. Anisotropy affects NMO correction, migration, and amplitude analysis; modern processing includes anisotropic migration and anisotropic AVO. **Attenuation** (absorption and scattering of seismic energy) causes amplitude loss with offset and frequency-dependent absorption; Q-compensation (inverse Q filtering) restores high frequencies but amplifies noise. Proper handling of anisotropy and attenuation is essential for quantitative interpretation.

### 5.6 Converted waves and shear-wave analysis

P-to-S converted waves provide information about rock rigidity (Vs) and fracture orientation that P-waves cannot. Converted-wave processing is more complex (asymmetric geometry, mode conversion at interfaces) but valuable for lithology discrimination, fracture detection, and reservoir characterization. **Shear-wave splitting** — the time delay between fast and slow shear waves — measures fracture density and orientation. These methods are increasingly used in unconventional reservoirs (shale, tight gas) where fracture characterization is critical.

### 5.7 Imaging in complex media

Complex media — subsalt, basalt, fractured carbonates, near-surface heterogeneity — challenge conventional imaging. Subsalt imaging requires accurate velocity models through the salt (which has high velocity and complex internal structure); tomography and FWI are essential. Basalt imaging is difficult due to scattering and absorption; wide-azimuth and low-frequency acquisition help. Fractured carbonates scatter energy and create complex wavefields; pre-stack depth migration and anisotropic processing are required. Near-surface heterogeneity creates statics problems that must be solved before deeper imaging.

## 6. Interpretation

### 6.1 Seismic facies

Seismic facies are mappable units defined by reflection geometry, amplitude, frequency, and continuity. Facies analysis interprets depositional environment, lithology, and fluid content. Examples include parallel-continuous facies (deep water), chaotic facies (mass transport deposits), mounded facies (reefs or volcanoes), and divergent facies (prograding deltas). Seismic facies analysis requires integration with well data, core, and geological context.

### 6.2 Sequence stratigraphy

Sequence stratigraphy interprets seismic reflections in terms of depositional sequences bounded by unconformities and their correlative conformities. Key surfaces include sequence boundaries, maximum flooding surfaces, and transgressive surfaces. Seismic attributes — amplitude, frequency, phase, coherence, curvature — help identify these surfaces. Sequence stratigraphic interpretation predicts reservoir geometry, seal distribution, and source rock occurrence.

### 6.3 Direct hydrocarbon indicators (DHI)

DHIs are seismic anomalies that indicate the presence of hydrocarbons without well control. Classic DHIs include bright spots (high-amplitude reflections from gas sands), flat spots (horizontal reflections at gas-water contacts), and phase reversals. DHIs are interpreted with caution — not all bright spots are hydrocarbons (some are lithology or tuning effects), and not all hydrocarbons produce DHIs (oil in low-impedance-contrast settings may be invisible). Modern DHIs include amplitude-versus-offset anomalies and spectral decomposition features.

### 6.4 Amplitude versus offset (AVO) and amplitude versus angle (AVA)

AVO/AVA analysis interprets how reflection amplitude varies with incidence angle to infer rock properties (Poisson's ratio, Vp/Vs, density). Gas sands typically show increasing amplitude with offset (class III AVO), while brine sands show decreasing or flat amplitude. AVO is used for fluid discrimination, lithology prediction, and fracture detection. Pre-stack seismic inversion converts angle-dependent amplitudes to elastic properties (Vp, Vs, density) that can be compared to well logs.

### 6.5 Seismic inversion

Seismic inversion transforms seismic data into quantitative rock properties. **Post-stack inversion** estimates acoustic impedance from stacked amplitude; **pre-stack inversion** estimates Vp, Vs, and density from angle-dependent amplitudes. Inversion requires a low-frequency model (from wells or tomography) because seismic data lack low frequencies. Inversion results are used for reservoir characterization, lithology prediction, and time-lapse (4D) analysis.

### 6.6 Geobody interpretation

Geobodies are three-dimensional seismic objects interpreted as reservoirs, seals, or geological features. Interpretation involves tracking horizons, mapping faults, identifying stratigraphic features, and constructing structural and stratigraphic frameworks. Modern interpretation uses seismic attributes, machine learning (e.g., fault detection, facies classification), and visualization in 3D. **Geomodelling** integrates seismic interpretation with well data to build 3D reservoir models.

### 6.7 Seismic attributes

Seismic attributes are quantitative measurements derived from seismic data that highlight geological features. Instantaneous attributes (amplitude, phase, frequency) describe the seismic trace at each sample. Volumetric attributes computed over windows include coherence (similarity between adjacent traces — faults and stratigraphic edges show low coherence), curvature (structural deformation — anticlines, synclines, faults), and sweetness (product of amplitude and frequency — often highlights thin beds and gas). Spectral decomposition decomposes seismic data into frequency components to detect thin beds and tuning effects. Attribute analysis is a powerful interpretation tool but requires geological validation — attributes highlight features but do not by themselves identify lithology or fluid.

### 6.8 Structural interpretation

Structural interpretation maps faults, folds, and unconformities. Faults are identified by displacement of reflectors, fault-plane reflections, and coherence anomalies. Folds are identified by systematic reflector geometry. Unconformities are identified by truncation of reflectors below and onlap above. Structural interpretation is essential for trap definition in petroleum exploration and for hazard assessment in nuclear waste and CO2 sequestration site characterization.

### 6.9 Stratigraphic interpretation

Stratigraphic interpretation focuses on depositional geometry and sequence architecture. Clinoforms (prograding foresets) indicate deltaic or submarine fan deposition; mounded geometries indicate reefs or volcanic buildups; sheeted geometries indicate deep-water fans or basin-floor fans. Stratigraphic interpretation predicts reservoir connectivity, seal continuity, and compartmentalization — critical for field development planning.

### 6.10 Integration with well data

Seismic interpretation is never done in isolation. Well logs (gamma ray, resistivity, porosity, density, sonic) provide ground truth for lithology, fluid, and rock properties. Synthetic seismograms — modeled seismic responses from well logs — tie wells to seismic and calibrate interpretation. Core analysis provides direct observation of lithology, sedimentary structures, and diagenesis. The integration of seismic, well, and core data is the essence of reservoir characterization.

## 7. 3D and 4D seismic

### 7.1 3D seismic

3D seismic surveys image a volume rather than a single line. They are acquired with dense source and receiver coverage over an area, processed to produce a 3D image volume, and interpreted in three dimensions. 3D seismic is the standard for field development, reservoir characterization, and complex structure imaging. Costs range from hundreds of thousands to tens of millions of dollars depending on area, fold, and complexity.

### 7.2 4D seismic (time-lapse)

4D seismic repeats a 3D survey at different times to detect changes in the subsurface — typically fluid saturation, pressure, or temperature changes during production or injection. 4D seismic is used for reservoir monitoring (waterflood, steam injection, CO2 sequestration), enhanced oil recovery, and geothermal reservoir management. The repeatability of acquisition and processing is critical; specialized 4D processing preserves time-lapse signal while suppressing acquisition-related noise.

### 7.3 Time-lapse processing

Time-lapse (4D) processing is specialized because the goal is not just image quality but detectability of subtle changes. The baseline and monitor surveys are processed with identical parameters to ensure that observed differences are real, not processing artifacts. Key steps include cross-equalization (matching amplitude and phase between surveys), warping (correcting for small structural changes), and differencing (subtracting monitor from baseline). 4D detectability depends on repeatability, signal-to-noise ratio, and the magnitude of the physical change — typically a few percent change in acoustic impedance is detectable under good conditions.

### 7.4 Permanent seismic monitoring

Permanent seismic installations — buried geophone arrays or DAS fiber-optic cables — provide continuous or repeated monitoring without mobilizing acquisition crews. Permanent installations are used for reservoir surveillance, CO2 sequestration monitoring, induced seismicity monitoring, and volcanic deformation. They offer high repeatability but high capital cost, making them suitable for high-value assets.

## 8. Marine vs. land acquisition

Marine acquisition is generally cheaper and faster per square kilometer but limited to water-covered areas. Land acquisition is more expensive and logistically complex but applicable anywhere. Land data are noisier (ground roll, cultural noise, scattering from near-surface heterogeneity) and often require more aggressive processing. **Ocean bottom nodes (OBNs)** bridge the gap — they are deployed on the seafloor and record data from below the water, improving imaging of complex structures and enabling wide-azimuth acquisition.

## 9. Cost and benefit

Seismic acquisition and processing are expensive: a 3D land survey may cost $5,000–$50,000 per square kilometer depending on terrain, fold, and logistics; processing adds comparable cost. Marine surveys are generally cheaper per square kilometer but require water access. The benefit is unique subsurface imaging capability. For petroleum exploration, seismic is essential for identifying traps, mapping reservoirs, and optimizing drilling — a single dry hole can cost tens of millions of dollars, making seismic a worthwhile investment. For carbon sequestration, seismic is required for site characterization and long-term monitoring, and regulatory frameworks mandate seismic-based containment assurance. For groundwater and engineering, high-resolution near-surface seismic (e.g., MASW, refraction) is cheaper and more appropriate than deep reflection surveys. The decision to acquire seismic data depends on the value of the information, the cost of alternative methods (drilling, other geophysics), and the risk of proceeding without subsurface images.

Cost optimization is a major industry focus. **Simultaneous source acquisition** reduces source effort; **sparse nodal geometries** reduce receiver effort; **compressive sensing** reduces data volume; **machine learning** reduces processing time. However, cost reduction must be balanced against image quality — under-sampled acquisition can produce aliasing artifacts and poor illumination that no processing can fully correct.

## 10. Modern techniques

### 10.1 Full-waveform inversion (FWI)

FWI uses the full seismic waveform (not just traveltimes) to invert for subsurface velocity and anisotropy. It solves the wave equation forward and iteratively updates the model to match observed data. FWI produces high-resolution velocity models that improve imaging, especially in complex media (subsalt, basalt, fractured carbonates). FWI is computationally intensive but has become practical with modern computing and is widely used in production.

### 10.2 Compressive sensing and sparse acquisition

Compressive sensing theory shows that signals can be recovered from far fewer measurements than traditional sampling requires if the signal is sparse in some transform domain. In seismic acquisition, this enables **sparse acquisition** — recording fewer traces than conventional surveys — and **compressed sensing reconstruction** — recovering full data volumes from sparse measurements. Applications include simultaneous source acquisition (firing multiple sources at once and separating them during processing) and nodal surveys with reduced receiver density.

### 10.3 Distributed acoustic sensing (DAS)

DAS uses fiber-optic cables as distributed sensors, measuring strain along the entire cable length at intervals of ~1 m. DAS converts standard fiber into a dense array of virtual geophones, enabling high-resolution near-surface imaging, borehole monitoring, and permanent reservoir monitoring. DAS is increasingly used in boreholes (vertical seismic profiling), on the seafloor (ocean bottom DAS), and in permanent surface installations for 4D monitoring.

### 10.4 Machine learning in seismic

Machine learning is applied throughout the seismic workflow: automatic first-break picking, fault detection, facies classification, horizon tracking, and seismic inversion. Deep learning methods (CNNs, U-Nets) have achieved state-of-the-art results in fault detection and facies classification. ML is also used for seismic data compression and for interpreting 4D time-lapse data.

### 10.5 Near-surface and engineering applications

High-resolution near-surface seismic methods serve engineering and environmental applications where deep exploration methods are inappropriate. **MASW** (Multichannel Analysis of Surface Waves) maps shear-wave velocity for site characterization and liquefaction assessment. **Refraction tomography** maps near-surface velocity structure for foundation design and groundwater exploration. **Crosshole seismic** and **vertical seismic profiling (VSP)** provide high-resolution images between boreholes for geotechnical and petroleum applications. These methods are cheaper and more appropriate than deep reflection surveys for shallow targets.

### 10.6 Passive seismic methods

Passive seismic methods record ambient noise or natural earthquakes without an active source. **Ambient noise tomography** uses cross-correlations of ambient noise recorded at arrays of stations to image crustal and upper-mantle velocity structure. **Receiver function analysis** uses teleseismic P-wave conversions to map crustal thickness and Moho depth. These methods are used for crustal-scale imaging where active-source surveys are impractical, and for monitoring volcanic and tectonic activity.

## 11. Data management and quality control

Seismic data are among the largest datasets in earth science — a single 3D survey can be tens of terabytes. Proper data management is essential. Standard formats include SEG-Y (the industry standard for seismic data), SEG-D (field recording format), and modern formats like SEG-Y Rev 2 and OpenZGY. Data should be archived with complete metadata: survey geometry, source and receiver parameters, processing history, and quality control documentation.

Quality control (QC) is performed at every stage. Acquisition QC includes daily reports of source and receiver performance, noise levels, and geometry coverage. Processing QC includes shot gathers, CMP gathers, velocity panels, and intermediate products checked at each step. Interpretation QC includes well ties, synthetics, and consistency checks between interpreters. Poor QC at any stage propagates errors into the final product — a single bad statics solution or velocity error can degrade an entire survey.

## 12. Applications and case studies

Seismic reflection is applied across the earth sciences. In petroleum exploration, it is the primary tool for trap identification, reservoir characterization, and field development. In carbon sequestration, seismic is used for site characterization (identifying storage formations and seals), containment assurance (monitoring plume migration), and regulatory compliance. In geothermal exploration, seismic maps fracture networks, reservoir boundaries, and alteration zones. In nuclear waste disposal, seismic images repository host rocks, faults, and groundwater pathways. In engineering and environmental applications, high-resolution near-surface seismic maps bedrock depth, faults, and voids for foundation design and hazard assessment. In crustal research, deep seismic reflection profiles image the Moho, suture zones, and crustal-scale structures that control tectonics and mineral systems.

## 13. Open questions

- Can full-waveform inversion be extended to land data with severe near-surface complexity and low signal-to-noise?
- How can compressive sensing and sparse acquisition reduce acquisition costs while maintaining image quality for exploration-scale surveys?
- What is the optimal geometry for DAS-based near-surface imaging in different geological settings?
- How can machine learning improve seismic interpretation speed and consistency without sacrificing geological rigor?
- Can 4D seismic be used for CO2 plume monitoring at the resolution and sensitivity required for regulatory compliance?
- How do anisotropy and attenuation affect amplitude fidelity for quantitative interpretation, and can they be corrected without introducing artifacts?

## 14. Further reading

- Yilmaz, Ö. (2001). *Seismic Data Analysis: Processing, Inversion, and Interpretation of Seismic Data*. Society of Exploration Geophysicists. (Comprehensive processing reference.)
- Sheriff, R. E., & Geldart, L. P. (1995). *Exploration Seismology*. Cambridge University Press. (Classic text.)
- Veeken, P. C. H. (2007). *Seismic Stratigraphy and Quantitative Depositional Sequence Analysis*. EAGE Publications. (Sequence stratigraphy and seismic interpretation.)
- Avseth, P., Mukerji, T., & Mavko, G. (2005). *Quantitative Seismic Interpretation*. Cambridge University Press. (Rock physics and AVO.)
- Tarantola, A. (2005). *Inverse Problem Theory and Methods for Model Parameter Estimation*. SIAM. (FWI theory.)
- Wapenaar, K., et al. (2014). "Tutorial on seismic interferometry." *Geophysics* 79(3), K1–K24. (Interferometry foundations.)
- Mateeva, A. A., et al. (2014). "Advances in simultaneous source seismic acquisition." *First Break* 32(4). (Compressive sensing acquisition.)
- Hornby, B. E., et al. (1991). "Fracture-induced birefringence and shear-wave splitting in deformed crust." *Geology* 19, 427–430. (Anisotropy and fractures.)
- Lumley, D. (2001). "Time-lapse seismic reservoir monitoring." *Geophysics* 66(1), 50–53. (4D seismic.)
- Kendall, J.-M., et al. (2019). "Distributed acoustic sensing for seismic monitoring." *Geophysics* 84(6), WC31–WC44. (DAS applications.)
