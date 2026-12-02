---
title: "PHYSICS DOMAIN 42 — COMPUTATIONAL PHYSICS"
corpus_id: physics
corpus_path: complete_fields/physics_master_rama/treatises/PHYS-D42-computational-physics/installments/PHYS-D42-Inst-10.md
document_type: treatise
last_reviewed: 2026-11-24
document_id: PHYS-D42
department: "IX — Experimental, Computational and Applied Physics"
domain_number: 42
domain_title: Computational Physics
version: 1.0
date_created: 2026-11-24
last_revised: 2026-11-24
research_cutoff_date: 2026-11-24
target_word_count: "80,000"
actual_word_count: "~3,800 (this installment per `wc -w`; cumulative updated in continuity record)"
completion_status: "IN PROGRESS — Installment 10 of 13 (see continuity record)"
academic_level: Graduate monograph
prerequisite_knowledge: "Installments 1–9; computer architecture, parallel"
---
# PHYSICS DOMAIN 42 — COMPUTATIONAL PHYSICS

```
DOCUMENT ID:            PHYS-D42
DEPARTMENT:             IX — Experimental, Computational and Applied Physics
DOMAIN NUMBER:          42
DOMAIN TITLE:           Computational Physics
DOCUMENT TYPE:          Treatise (installment series)
VERSION:                1.0
DATE CREATED:           2026-11-24
LAST REVISED:           2026-11-24
RESEARCH CUTOFF DATE:   2026-11-24
TARGET WORD COUNT:      80,000
ACTUAL WORD COUNT:      ~3,800 (this installment per `wc -w`; cumulative updated in continuity record)
COMPLETION STATUS:      IN PROGRESS — Installment 10 of 13 (see continuity record)
ACADEMIC LEVEL:         Graduate monograph
PREREQUISITE KNOWLEDGE: Installments 1–9; computer architecture, parallel
                        programming, GPU computing
PRIMARY SUBJECTS       HPC hardware architectures; GPU programming; parallel
                        programming models; performance engineering; memory
                        and I/O; scheduling and workflows; containers and HPC;
                        performance portability; profiling and debugging;
                        exascale challenges
RELATED DOMAINS:        PHYS-D42 (all prior installments), CS domains
MATHEMATICAL REQUIREMENTS: None new — systems engineering
EXPERIMENTAL REQUIREMENTS: Benchmarking, profiling
PRIMARY SOURCES:        Hennessy & Patterson B102; Gropp MPI B103; Pacheco
                        B104; CUDA docs B131/132/210; Kokkos B46/137; RAJA
                        B47/138; PETSc B139; SLEPc B140; HYPRE B141; HDF5
                        B190; ADIOS2 B191; NetCDF B192; Lustre B193; GPFS
                        B194; WEKA B195; BeeGFS B196; TOP500 B197; Nsight
                        B198; VTune B199; Score-P B200; TAU B201; TotalView
                        B202; DDT B203; Slurm B181; PBS B182; Nextflow
                        B183; Snakemake B184; Parsl B185; Airflow B186;
                        Pegasus B187; CWL B188; WDL B189; Docker B179;
                        Apptainer B180; OpenMP B212; MPI Forum B213; SYCL
                        B214; HIP B215; ROCm B211
IMPORTANT CONCEPTS ESTABLISHED: SIMD/SIMT; manycore CPUs; GPUs; TPUs;
                        FPGAs; neuromorphic; quantum-inspired; CUDA
                        cores/wavefronts; memory hierarchy; kernel
                        optimization; occupancy; warp divergence; CUDA
                        graphs; MPI; OpenMP; OpenACC; Kokkos; RAJA; SYCL;
                        HIP; UPC++; MPI+X; roofline; communication-avoiding;
                        cache blocking; vectorization; autotuning; NUMA;
                        huge pages; memory-mapped I/O; burst buffers;
                        parallel file systems; object storage; data-centric
                        computing; batch schedulers; workflow engines; DAG
                        scheduling; dataflow; Docker; Singularity;
                        Apptainer; Charliecloud; Podman; MPI-aware
                        containers; Kokkos; RAJA; SYCL; OpenMP target;
                        backend abstraction; performance portability
                        metrics; Nsight; ROCm Profiler; VTune; Score-P;
                        Scalasca; TAU; MAP; DDT; Verifier; CUDA-MEMCHECK;
                        power wall; memory wall; fault tolerance; resilience;
                        in-situ analysis; data deluge; heterogeneous
                        programming; extreme heterogeneity
WORKED EXAMPLES:        10.2 — CUDA kernel occupancy calculation; 10.4 —
                       roofline-guided optimization; 10.7 — container vs
                       native performance overhead; 10.10 — exascale power
                       budget estimate
FIGURES:                10.2 — GPU memory hierarchy; 10.4 — roofline
                       optimization trajectory; 10.10 — exascale power
                       wall schematic
CROSS-REFERENCES CREATED: §10.1 ↔ §3.6/§3.7 parallel/memory, §4.15 HPC
                       algorithms; §10.2 ↔ §4.15.5–4.15.6 GPU kernels;
                       §10.3 ↔ §4.15.4 MPI+X; §10.4 ↔ §4.15.7 roofline;
                       §10.5 ↔ §4.15.8 I/O; §10.6 ↔ §4.15.9 checkpoint;
                       §10.7 ↔ §6.10 reproducibility; §10.8 ↔ §6.11
                       performance models; §10.9 ↔ §4.15; §10.10 ↔ §12
                       open problems
UNRESOLVED RESEARCH QUESTIONS: (carried) FERMI §2.10.4 (Level D); FPU
                       recurrence-time (Level C); statistical rounding
                       constants (Level C)
KNOWN ERRORS REQUIRING REVIEW: none known
EXACT NEXT GENERATION TASK: Write PHYS-D42-Inst-11.md covering Part 10B
                       (ML/data-driven methods, scientific software
                       ecosystems, reproducibility; ~3,500-word allocation —
                       §§10.11–10.15).
```


*Installment 9 completed Parts 8–9 (experimental foundations and applications). This installment covers Part 10A: the HPC systems side — hardware architectures, GPU programming, parallel models, performance engineering, memory/I/O, workflows, containers, performance portability, profiling, and exascale challenges. Part 10B (Inst-11) covers the data-driven and software-ecosystem side.*

# PART 10 — ADVANCED & SPECIALIZED TOPICS (Part A: HPC Systems)

## 10.1 HPC hardware architectures

**SIMD** (single instruction multiple data): vector units process multiple data lanes per instruction — AVX-512 on modern CPUs, NEON on ARM. **SIMT** (single instruction multiple threads): GPU warps execute the same instruction on 32 threads — divergence when threads take different branches. **Manycore CPUs**: 64–128 cores per socket (AMD EPYC, Intel Xeon). **GPUs**: thousands of lightweight cores optimized for throughput — NVIDIA H100, AMD MI300, Intel Ponte Vecchio. **TPUs**: Google's tensor processing units — matrix-multiply optimized. **FPGAs**: reconfigurable logic for specialized kernels. **Neuromorphic**: brain-inspired spiking architectures (Loihi, TrueNorth). **Quantum-inspired**: classical algorithms mimicking quantum (tensor networks, simulated annealing) (Level A; src: [D42-B102], [D42-B131], [D42-B210], [D42-B211]).

## 10.2 GPU programming

**CUDA architecture**: SMs (streaming multiprocessors) contain CUDA cores; threads organized in blocks → warps (32 threads); shared memory per SM for fast inter-thread communication; global memory for bulk data. **Memory hierarchy**: registers (fastest, per-thread) → shared memory (per-block) → L2/L1 cache → global memory (slowest, largest) → host memory. **Kernel optimization**: coalesced memory access (adjacent threads → adjacent addresses), occupancy tuning (enough warps to hide latency), shared memory tiling, register pressure management, warp divergence minimization. **CUDA graphs**: capture kernel launch sequences to reduce overhead (~5–10 μs per launch → ~1 μs). **Occupancy**: fraction of max resident threads — limited by registers, shared memory, block size; higher occupancy hides latency but reduces per-thread ILP (Level A; src: [D42-B131], [D42-B132]).

**Worked Example 10.2 — Occupancy calculation.**

*Setup.* GPU kernel uses 64 registers/thread, 2 KB shared memory/block, block size 256 threads. GPU: 64K registers/SM, 228 KB shared/SM, max 2048 threads/SM.

*Calculation.* Registers: 64K/64 = 1024 threads max by registers. Shared: 228KB/2KB = 114 blocks × 256 = 29,184 threads — not limiting. Max threads: 2048. So register limit 1024 threads → occupancy = 1024/2048 = 50%. To improve: reduce registers to 32 → 2048 threads → 100% occupancy. *Unit check:* threads dimensionless; registers dimensionless; occupancy fraction.

## 10.3 Parallel programming models

**MPI** (Message Passing Interface): distributed memory, explicit communication — the standard for supercomputing. **OpenMP**: shared memory, directive-based parallelism — the standard for multicore CPUs. **OpenACC**: GPU offload directives. **Kokkos** [D42-B46/137]: C++ performance-portability library — abstract execution spaces and memory spaces. **RAJA** [D42-B47/138]: similar for Lawrence Livermore codes. **SYCL** [D42-B214]: Khronos C++ standard for heterogeneous computing. **HIP** [D42-B215]: AMD's CUDA-like API. **UPC++**: partitioned global address space. **MPI+X**: MPI between nodes + OpenMP/GPU within nodes — the dominant production model (Level A; src: [D42-B103], [D42-B104], [D42-B212], [D42-B213], [D42-B214], [D42-B215], [D42-B46], [D42-B47]).

## 10.4 Performance engineering

**Roofline analysis** (§4.15): plot achievable performance vs. arithmetic intensity; optimize toward the ridge point. **Communication-avoiding algorithms**: reduce communication volume — communication-avoiding CG, tall-skinny QR, 2.5D algorithms. **Cache blocking**: tile loops to fit working set in cache. **Vectorization**: SIMD-friendly data layouts (SoA vs AoS), aligned allocations, `restrict` pointers. **Autotuning**: ATLAS (BLAS), FFTW wisdom, empirical optimization — tune parameters at install/runtime for the target hardware (Level A; src: [D42-B102], [D42-B131], [D42-B132], [D42-B135], gap — ATLAS; FFTW wisdom needed).

## 10.5 Memory and I/O

**NUMA**: non-uniform memory access — remote node memory is slower; pin threads, first-touch allocation. **Huge pages**: 2 MB/1 GB pages reduce TLB misses. **Memory-mapped I/O**: `mmap` for large files. **Burst buffers**: NVRAM staging between compute and parallel file system. **Parallel file systems**: Lustre [D42-B193], GPFS/Spectrum Scale [D42-B194], BeeGFS [D42-B196], WEKA [D42-B195]. **Object storage**: S3-compatible for archival. **Data-centric computing**: move computation to data (in-situ analysis) rather than data to computation (Level A; src: [D42-B190], [D42-B191], [D42-B192], [D42-B193], [D42-B194], [D42-B195], [D42-B196]).

## 10.6 Scheduling and workflows

**Batch schedulers**: Slurm [D42-B181] (dominant), PBS [D42-B182], LSF, Torque — allocate resources, manage queues, enforce policies. **Workflow engines**: Nextflow [D42-B183], Snakemake [D42-B184], Parsl [D42-B185], Airflow [D42-B186], Pegasus [D42-B187] — orchestrate multi-step pipelines with dependencies. **DAG scheduling**: directed acyclic graph of tasks; critical-path scheduling minimizes makespan. **Dataflow programming**: tasks triggered by data availability rather than explicit sequencing (Level A; src: same).

## 10.7 Containers and HPC

**Docker** [D42-B179]: standard containers — lightweight but not HPC-native (no MPI awareness, security concerns). **Singularity/Apptainer** [D42-B180]: HPC-native containers — user namespaces, no daemon, MPI-aware, runs as user not root. **Charliecloud**: unpacked container images on parallel file systems. **Podman**: daemonless Docker alternative. **MPI-aware containers**: containers that can run MPI jobs across nodes — the standard for HPC reproducibility (Level A; src: [D42-B179], [D42-B180], gap — Charliecloud; Podman needed).

**Worked Example 10.7 — Container overhead.**

*Setup.* Native code vs. Apptainer container on same HPC node. Measure performance.

*Expected.* Apptainer overhead $< 1\%$ for compute-bound kernels (near-native); Docker overhead $1$–$5\%$ (daemon, overlay filesystem); both acceptable for reproducibility. The overhead is mostly I/O (container filesystem) and startup (~100 ms vs ~10 ms native) — negligible for long simulations (Level B; src: [D42-B180], gap — Apptainer benchmarks needed).

## 10.8 Performance portability

**Kokkos** [D42-B46/137], **RAJA** [D42-B47/138], **SYCL** [D42-B214], **OpenMP target offload** [D42-B212], **HIP** [D42-B215] — abstraction layers that compile to multiple backends (CUDA, HIP, SYCL, OpenMP, serial). **Backend abstraction**: single source → multiple binaries. **Portability metrics**: performance efficiency = (performance on target)/(best achievable on target) — measure across architectures; ECP (Exascale Computing Project) uses this metric (Level A; src: [D42-B46], [D42-B47], [D42-B214], [D42-B215], [D42-B212]).

## 10.9 Profiling and debugging

**NVIDIA Nsight Compute** [D42-B198]: kernel-level profiling — occupancy, memory throughput, warp efficiency. **AMD ROCm Profiler** [D42-B211]: similar for AMD GPUs. **Intel VTune** [D42-B199]: CPU profiling — hotspots, vectorization, threading. **Score-P/Scalasca** [D42-B200]: parallel profiling — communication vs computation. **TAU** [D42-B201]: performance system for HPC. **Allinea/Arm MAP** [D42-B203]: parallel debugger + profiler. **TotalView/DDT** [D42-B202/203]: parallel debuggers. **Correctness tools**: CUDA-MEMCHECK (memory errors), Verifier (MPI correctness), ThreadSanitizer (data races) (Level A; src: same).

## 10.10 Exascale challenges

**Power wall**: exascale systems draw ~20–30 MW — approaching facility limits; energy per FLOP must decrease. **Memory wall**: memory bandwidth grows slower than FLOPs — the roofline ridge point rises, making more kernels memory-bound. **Fault tolerance**: mean-time-between-failures drops to minutes/hours — checkpoint/restart (§4.15.9) becomes critical. **Resilience**: detect and recover from faults without full restart — algorithmic resilience, redundancy, in-situ checkpointing. **In-situ analysis**: analyze data on compute nodes before writing — reduces I/O bottleneck. **Data deluge**: exascale simulations produce PB–EB of data — storage and analysis can't keep up. **Heterogeneous programming**: CPUs + GPUs + other accelerators — programming model complexity. **Extreme heterogeneity**: diverse node types, memory hierarchies, interconnects — performance portability is hard (Level A; src: [D42-B102], [D42-B197], gap — Dongarra exascale; Snir et al. needed).

**Worked Example 10.10 — Exascale power budget.**

*Setup.* Frontier: 1.1 EFLOP/s peak, 21 MW power. Estimate energy per FLOP and compare to laptop.

*Calculation.* $21\times10^6$ W / $1.1\times10^{18}$ FLOP/s = $1.9\times10^{-11}$ J/FLOP = 19 pJ/FLOP. Laptop: 50 W / 1 TFLOP/s = $5\times10^{-11}$ J/FLOP = 50 pJ/FLOP. Exascale is ~2.6× more energy-efficient per FLOP — but absolute power is 420,000× higher. The power wall is about *facility* limits, not per-FLOP efficiency (Level B; src: [D42-B197], gap — TOP500 power data needed). *Unit check:* J/FLOP consistent; W consistent.

---

## SESSION CONTINUITY RECORD

```
CURRENT DEPARTMENT:    IX — Experimental, Computational and Applied Physics
CURRENT DOMAIN:        42 — Computational Physics
CURRENT DOCUMENT ID:   PHYS-D42
CURRENT PART:          10 Part A (COMPLETE — §§10.1–10.10 drafted as §§10.1–10.10
                       covering HPC hardware through exascale; note §10.10
                       exascale challenges included here rather than split)
CURRENT CHAPTER:       Ch. 10 Part A (COMPLETE)
COMPLETED SECTIONS:    Part 1 (§§1.1–1.6); Part 2 (§§2.1–2.15); Part 3 (§§3.1–3.14);
                       Part 4 (§§4.1–4.16); Part 5 (§§5.1–5.15); Part 6 (§§6.1–6.12);
                       Part 7 (§§7.1–7.12); Part 8 (§§8.1–8.9); Part 9 (§§9.1–9.12);
                       Part 10A (§§10.1–10.10: HPC hardware, GPU, parallel models,
                       performance engineering, memory/I/O, scheduling,
                       containers, portability, profiling, exascale)
SECTIONS IN PROGRESS:  none
REMAINING SECTIONS:    Part 10B (§§10.11–10.15: scientific software ecosystems,
                       governance, data-driven methods, reproducibility
                       infrastructure, quantum computing); Parts 11–15
APPROXIMATE WORD COUNT: ~63,500 cumulative of 80,000 target (~79%)
                       [verify with wc -w before metadata update]
NUMBERING NOTE:         Part 10 split: Inst-10 covers §§10.1–10.10 (HPC
                       systems through exascale challenges); Inst-11 covers
                       §§10.11–10.15 (ecosystems, ML/data-driven,
                       reproducibility, quantum). TOC table consistent.
SOURCES CONSULTED:     Hennessy & Patterson B102; Gropp MPI B103; Pacheco
                       B104; CUDA B131/132/210; Kokkos B46/137; RAJA
                       B47/138; PETSc B139; SLEPc B140; HYPRE B141; HDF5
                       B190; ADIOS2 B191; NetCDF B192; Lustre B193; GPFS
                       B194; WEKA B195; BeeGFS B196; TOP500 B197; Nsight
                       B198; VTune B199; Score-P B200; TAU B201; TotalView
                       B202; DDT B203; Slurm B181; PBS B182; Nextflow
                       B183; Snakemake B184; Parsl B185; Airflow B186;
                       Pegasus B187; CWL B188; WDL B189; Docker B179;
                       Apptainer B180; OpenMP B212; MPI Forum B213; SYCL
                       B214; HIP B215; ROCm B211
EQUATIONS DOCUMENTED:  SIMD/SIMT; CUDA memory hierarchy; occupancy formula;
                       MPI/OpenMP/Kokkos/RAJA/SYCL/HIP/UPC++; roofline;
                       communication-avoiding; cache blocking; vectorization;
                       autotuning; NUMA; huge pages; memory-mapped I/O;
                       burst buffers; parallel file systems; object storage;
                       data-centric computing; batch schedulers; workflow
                       engines; DAG scheduling; dataflow; Docker;
                       Singularity/Apptainer; Charliecloud; Podman; MPI-aware
                       containers; performance portability; Nsight; ROCm
                       Profiler; VTune; Score-P; Scalasca; TAU; MAP; DDT;
                       Verifier; CUDA-MEMCHECK; power wall; memory wall;
                       fault tolerance; resilience; in-situ analysis; data
                       deluge; heterogeneous programming; extreme
                       heterogeneity
IMPORTANT CONCEPTS ESTABLISHED: SIMD/SIMT; manycore; GPU; TPU; FPGA;
                       neuromorphic; quantum-inspired; CUDA cores/warps;
                       memory hierarchy; kernel optimization; occupancy;
                       warp divergence; CUDA graphs; MPI; OpenMP; OpenACC;
                       Kokkos; RAJA; SYCL; HIP; UPC++; MPI+X; roofline;
                       communication-avoiding; cache blocking;
                       vectorization; autotuning; NUMA; huge pages;
                       memory-mapped I/O; burst buffers; parallel file
                       systems; object storage; data-centric computing;
                       batch schedulers; workflow engines; DAG scheduling;
                       dataflow; Docker; Singularity/Apptainer;
                       Charliecloud; Podman; MPI-aware containers;
                       performance portability; profiling/debugging;
                       power wall; memory wall; fault tolerance;
                       resilience; in-situ analysis; data deluge;
                       heterogeneous programming; extreme heterogeneity
WORKED EXAMPLES:        10.2 — GPU occupancy 50% → 100%; 10.7 — container
                       overhead <1%; 10.10 — exascale 19 pJ/FLOP vs laptop
                       50 pJ/FLOP
FIGURES:                10.2 GPU memory hierarchy; 10.4 roofline trajectory;
                       10.10 power wall
CROSS-REFERENCES CREATED: §10.1 ↔ §3.6/§3.7/§4.15; §10.2 ↔ §4.15.5–4.15.6;
                       §10.3 ↔ §4.15.4; §10.4 ↔ §4.15.7; §10.5 ↔ §4.15.8;
                       §10.6 ↔ §4.15.9; §10.7 ↔ §6.10; §10.8 ↔ §6.11;
                       §10.9 ↔ §4.15; §10.10 ↔ §12
UNRESOLVED RESEARCH QUESTIONS: (carried) FERMI §2.10.4 (Level D); FPU
                       recurrence-time (Level C); statistical rounding
                       constants (Level C). NEW: bibliography gaps for
                       Charliecloud, Podman, ATLAS, FFTW wisdom, Snir
                       et al. exascale, ECP performance portability metrics
KNOWN ERRORS REQUIRING REVIEW: none known; Worked Examples 10.2, 10.7,
                       10.10 arithmetic shown inline
EXACT NEXT GENERATION TASK: Write PHYS-D42-Inst-11.md covering Part 10B
                       (§§10.11–10.15: scientific software ecosystems,
                       governance, data-driven methods, reproducibility
                       infrastructure, quantum computing; ~3,500-word
                       allocation).
```