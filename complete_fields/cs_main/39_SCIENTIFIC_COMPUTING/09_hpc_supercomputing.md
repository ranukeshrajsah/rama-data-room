---
id: sc-009
title: "High-Performance Computing and Supercomputing"
domain: "Scientific Computing"
subdomain: "HPC"
abstract: "High-performance computing for scientific applications: parallel architectures, MPI and OpenMP, GPU acceleration, exascale computing, and the infrastructure that enables large-scale simulations."
keywords: ["HPC", "supercomputing", "parallel computing", "MPI", "OpenMP", "GPU", "exascale", "cluster", "HPC infrastructure"]
agent: "agent_emerging"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "Gropp, Lusk & Skjellum, 'Using MPI' (2014)."
  - "Herlihy & Shavit, 'The Art of Multiprocessor Programming' (2020)."
  - "TOP500 list, Green500 list."
verification_status: "unverified_draft"
evidence_class: "widely_accepted_practice"
related: ["sc-001", "sc-003", "sc-007", "sc-010"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/39_SCIENTIFIC_COMPUTING/09_hpc_supercomputing.md
document_type: document
last_reviewed: 2026-11-25
---

# High-Performance Computing and Supercomputing

## 1. HPC Fundamentals

### 1.1 Performance Metrics

- **FLOPS**: Floating-point operations per second.
- **LINPACK**: Standard benchmark.
- **Efficiency**: Actual vs peak performance.

### 1.2 Scaling

- **Strong scaling**: Fixed problem size, more processors.
- **Weak scaling**: Problem size grows with processors.
- **Amdahl's law**: Limits on speedup.

## 2. Parallel Architectures

### 2.1 Shared Memory (SMP)

- **Threads**: Multiple threads share memory.
- **OpenMP**: API for shared-memory parallelism.
- **Limitations**: Memory bandwidth, cache coherence.

### 2.2 Distributed Memory (DMP)

- **Processes**: Separate address spaces.
- **MPI**: Message passing interface.
- **Scalability**: Scales to thousands of nodes.

### 2.3 Hybrid

- **MPI + OpenMP**: Distributed + shared.
- **MPI + CUDA**: Distributed + GPU.

## 3. Programming Models

### 3.1 MPI (Message Passing Interface)

Standard for distributed memory:

```c
MPI_Init(&argc, &argv);
MPI_Comm_rank(MPI_COMM_WORLD, &rank);
MPI_Comm_size(MPI_COMM_WORLD, &size);
// ... computation ...
MPI_Send/Recv(...);
MPI_Finalize();
```

Collective operations: MPI_Bcast, MPI_Reduce, MPI_Allreduce.

### 3.2 OpenMP

Shared-memory parallelism:

```c
#pragma omp parallel for
for (int i = 0; i < N; i++) {
    // parallel computation
}
```

### 3.3 CUDA/OpenCL

GPU programming:

```cuda
__global__ void kernel(float* data) {
    // GPU computation
}
kernel<<<blocks, threads>>>(data);
```

## 4. HPC Infrastructure

### 4.1 Cluster Components

- **Compute nodes**: CPUs, GPUs, memory.
- **Interconnect**: InfiniBand, Omni-Path, Ethernet.
- **Storage**: Parallel file systems (Lustre, GPFS).
- **Scheduler**: Slurm, PBS, LSF.

### 4.2 Top Systems

- **Frontier**: ORNL, AMD EPYC + MI250X GPUs.
- **Aurora**: ANL, Intel Xe + Ponte Vecchio GPUs.
- **El Capitan**: LLNL, AMD EPYC + MI300A GPUs.

## 5. Exascale Computing

### 5.1 Definition

Exascale = 10¹⁸ FLOPS (one quintillion).

### 5.2 Challenges

- **Power**: ~20–30 MW per system.
- **Reliability**: Mean time between failures ~hours.
- **Software**: Scalability to millions of cores.
- **Data movement**: Memory bandwidth bottleneck.

### 5.3 Technologies

- **GPUs**: AMD MI250X, NVIDIA A100/H100.
- **CPU**: AMD EPYC, Intel Xeon.
- **Interconnect**: Slingshot, InfiniBand.

## 6. HPC Applications

- **Climate**: Weather forecasting, climate modeling.
- **Materials**: DFT, MD simulations.
- **Life sciences**: Protein folding, genomics.
- **Energy**: Fusion, fission, combustion.
- **AI**: Training large models.

## 7. Performance Optimization

### 7.1 Algorithm Optimization

- **Cache blocking**: Improve data locality.
- **Vectorization**: SIMD instructions.
- **Communication hiding**: Overlap computation and communication.

### 7.2 Profiling

- **Tools**: Intel VTune, NVIDIA Nsight, Allinea MAP.
- **Metrics**: FLOPS, memory bandwidth, communication time.

## 8. Cloud HPC

- **AWS**: P4/P5 instances with GPUs.
- **Azure**: HBv3 with InfiniBand.
- **GCP**: TPU, GPU instances.

## 9. Summary

HPC enables large-scale scientific computing through parallel architectures (shared and distributed memory), programming models (MPI, OpenMP, CUDA), and infrastructure (clusters, interconnects, storage). Exascale computing represents the current frontier, with systems delivering 10¹⁸ FLOPS. Challenges include power consumption, reliability, software scalability, and data movement. HPC applications span climate, materials, life sciences, energy, and AI, driving scientific discovery at unprecedented scale.

---

## 10. Deeper Foundations: Parallelism Taxonomy

### 10.1 Flynn's Taxonomy Applied to HPC Nodes

Flynn's classification is still the cleanest way to describe the inside of a modern compute node:

| Class | Instruction/Data streams | HPC example |
|---|---|---|
| SISD | 1 instruction / 1 data | A single CPU core running scalar code |
| SIMD | 1 instruction / many data | AVX-512 vector units, GPU SIMT lanes |
| MIMD | many instructions / many data | Multi-core CPUs, multi-GPU nodes, clusters |
| MISD | many instructions / 1 data | Rare; systolic-array pipelining is the closest analogue |

Almost all scientific HPC is MIMD at the node level, with SIMD inside each core. This duality matters: a "thread" on a CPU is a MIMD agent that internally issues SIMD vector operations. Performance code must exploit both — threads for concurrency, vector width (256/512 bits) for per-thread throughput.

### 10.2 Shared vs. Distributed Memory: The NUMA Caveat

Shared-memory SMP machines are not flat. A dual-socket server has two NUMA (Non-Uniform Memory Access) domains; a thread on socket 0 accessing memory attached to socket 1 pays a slower "remote" access path through the inter-socket interconnect. On large multi-socket nodes this can cost 1.5–2× memory latency. Consequences:

- Pin threads to sockets (`numactl --cpunodebind`, `OMP_PROC_BIND`, `I_MPI_PIN`); interleave memory (`--interleave=all`) or bind memory to the socket that uses it most.
- OpenMP's default placement is often fine, but MPI + OpenMP hybrid codes must choose whether MPI ranks or OpenMP threads own each socket.
- Bandwidth-bound codes (stencils, dense linear algebra) degrade more than latency-bound codes because every byte pays the remote penalty.

### 10.3 Programming Model Hierarchy

Modern HPC codes typically stack three models:

1. **Node-level parallelism** — MPI ranks (one per NUMA domain or GPU), each an independent process.
2. **Intra-node shared-memory parallelism** — OpenMP threads or CUDA blocks inside each rank.
3. **Accelerator parallelism** — CUDA/HIP kernels offloaded to GPUs.

The three levels have different cost structures: MPI communication is microseconds to milliseconds (network latency + protocol), OpenMP barrier costs are microseconds, and kernel launches are ~5–20 microseconds on the GPU path plus PCIe/NVLink transfer time. Design rule: parallelize across the cheapest boundary that provides enough work, and never pay a higher-level synchronization cost where a lower-level one suffices.

---

## 11. Scaling Laws: Amdahl and Gustafson

### 11.1 Amdahl's Law (Fixed Problem Size)

Let a program spend fraction `p` of its *serial* runtime on work that can be parallelized perfectly, and fraction `1 − p` that cannot. Running on `n` processors with perfect parallel efficiency, the ideal speedup is:

```
S(n) = 1 / ( (1 − p) + p/n )
```

The maximum speedup as `n → ∞` is `1/(1 − p)`. Worked example: if 95% of a CFD solver is parallelizable, even an infinite number of cores yields only 20× speedup. Amdahl is pessimistic for weak scaling (where problem size grows with `n`), which is why it was often misapplied to large simulations.

### 11.2 Gustafson's Law (Scaled Problem Size)

Gustafson's reformulation lets the parallel portion grow with `n`: scaled speedup is `S = (1 − p) + p·n`. The two laws describe different intents — Amdahl answers "how fast is *this* fixed job on more cores?", Gustafson answers "how much *more* work can `n` cores do in the same wall time?". Most capability computing ("solve the biggest problem possible in budget X") follows Gustafson logic; time-to-solution campaigns follow Amdahl logic.

### 11.3 Practical Scaling Table

| Config | p | n | Amdahl speedup | Ceiling (n→∞) |
|---|---|---|---|---|
| Stencil, mostly parallel | 0.98 | 1024 | ~32.3× | 50× |
| Solver with global reduction per step | 0.90 | 4096 | ~9.1× | 10× |
| I/O-heavy checkpointing job | 0.80 | 256 | ~4.3× | 5× |

The lesson: a *single* 10% serial or communication-heavy fraction dominates at scale. Profiling before scaling is mandatory.

### 11.4 Why Real Scaling Degrades Below Theory

Beyond serial fractions, real codes lose efficiency to:

- **Communication growth**: for a 3D stencil on a cubic domain split across `n` ranks, surface-to-volume ratio grows as `n^(1/3)`, so halo exchange fraction rises with scale.
- **Load imbalance**: adaptive meshes, AMR, or irregular geometry leave some ranks idle.
- **Memory bandwidth saturation**: adding cores does not add bandwidth proportionally.
- **OS noise / jitter**: on shared systems, "noisy neighbor" effects appear at exactly the scale where barriers synchronize everything.

---

## 12. MPI in Depth

### 12.1 Communication Modes

MPI provides several send modes that trade memory for safety:

| Mode | Semantics | Buffer requirement |
|---|---|---|
| `MPI_Send` | Blocking until buffer can be reused | Receiver or system buffer |
| `MPI_Isend` | Non-blocking send; returns request handle | Receiver buffer eventually |
| `MPI_Ssend` | Synchronous rendezvous | Both sides ready |
| `MPI_Bsend` | Buffered; never blocks on receiver | User-provided buffer |
| `MPI_Rsend` | Ready; receiver must already be waiting | Cheapest on some fabrics |

For performance, `MPI_Isend`/`MPI_Irecv` pairs plus `MPI_Waitall` let the application overlap communication with computation — the standard pattern for stencil codes.

### 12.2 Collectives

Collective operations synchronize a whole communicator and have cost models of their own:

- **`MPI_Bcast`**: one-to-all; cost ~ α·log(n) + β·m on tree algorithms.
- **`MPI_Reduce` / `MPI_Allreduce`**: reduction plus optional broadcast; `MPI_Allreduce` is the workhorse of iterative solvers (dot products, residual norms). Implementations use recursive doubling or Rabenseifner algorithms.
- **`MPI_Alltoall`**: transpose pattern; bandwidth-hungry and latency-sensitive — common in FFT and particle-mesh codes.
- **`MPI_Scan`** (prefix sum): ordered reductions; used in some linear algebra kernels.
- **Barrier (`MPI_Barrier`)**: forces global sync; should be rare in well-designed codes because it destroys overlap.

### 12.3 Communicators and Topology

A `MPI_Comm` defines a process group. Sub-communicators (e.g., `MPI_Comm_split` by node or by physics region) reduce communication scope. `MPI_Cart_create` maps ranks onto a virtual grid and exposes `MPI_Cart_shift` for neighbor exchanges, which lets the library choose optimal routes on fat-tree or torus fabrics.

### 12.4 Derived Datatypes and RMA

- **Derived datatypes** (`MPI_Type_create_subarray`, `MPI_Type_vector`) describe strided or non-contiguous data so that halos or matrix tiles can be sent without repacking on the application side — though for performance-critical paths, manual packing into contiguous buffers is often still faster.
- **One-sided RMA** (`MPI_Put`, `MPI_Get`, `MPI_Accumulate`, epochs/fences) lets a rank write into a neighbor's memory without the neighbor posting a receive. Exposed as MPI-3/RMA; used by libraries like OpenSHMEM-style programming and some PGAS models. RMA can overlap better but is harder to reason about (memory ordering, epochs).

### 12.5 Worked Example: 1-D Heat Equation Halo Exchange

```c
// Each rank owns interior [lo, hi); needs one ghost point each side.
MPI_Isend(&u[lo], 1, row, left,  tag, comm);
MPI_Irecv(&ghost_left, 1, row, left,  tag, comm);
MPI_Isend(&u[hi-1], 1, row, right, tag, comm);
MPI_Irecv(&ghost_right, 1, row, right, tag, comm);
// compute interior points that don't need ghost data
for (i = lo + 2; i < hi - 2; i++)
    u_new[i] = u[i] + r*(u[i-1] - 2*u[i] + u[i+1]);
MPI_Waitall(4, reqs, MPI_STATUSES_IGNORE);
u[lo-1] = ghost_left; u[hi] = ghost_right;
```

The inner-loop region excluding the boundary strip is what enables overlap; this is the standard "compute-then-communicate with interior/halo split" pattern.

---

## 13. OpenMP in Depth

### 13.1 Fork–Join Execution Model

An OpenMP parallel region forks a team of threads at entry and joins at exit. Worksharing constructs distribute iterations or tasks among the team:

```c
#pragma omp parallel for schedule(dynamic, chunk)
for (int i = 0; i < N; i++) work(i);
```

Key clauses:

- **`schedule(static|dynamic|guided|auto)`**: static gives contiguous chunks (low overhead, risk of imbalance); dynamic hands out chunks on demand (balances irregular work, more overhead); `guided` starts large and shrinks chunks.
- **`reduction(+:sum)`**: compiler creates per-thread private copies and combines at the barrier — cheaper than a critical section for reductions.
- **`num_threads(k)`** and **`if(cond)`**: control team size and conditional parallelism.
- **`private` / `firstprivate` / `shared` / `threadprivate`**: scoping controls; `firstprivate` copies the variable's value at fork time.
- **`collapse(2)`**: collapse nested perfectly-nested loops into one iteration space for better load balance.

### 13.2 Synchronization and Overhead

Implicit barriers after `for`/`sections` cost microseconds each and serialize the team. Over-synchronizing (a barrier inside a tight loop) is the most common OpenMP performance bug. Alternatives: `nowait` (remove barrier when dependencies allow), `atomic`/`critical` (only for short sections), `ordered` (rarely worth it), and tasking (`#pragma omp task`) for irregular parallelism.

### 13.3 OpenMP Tasks and Dependencies

```c
#pragma omp parallel
{
    #pragma omp single
    {
        #pragma omp task depend(out: a[0:N]) compute_A();
        #pragma omp task depend(out: b[0:N]) compute_B();
        #pragma omp task depend(in: a[0:N], b[0:N]) combine(a, b);
    }
}
```

The task runtime schedules ready tasks onto idle threads, enabling pipelined and DAG-structured parallelism within a shared-memory node.

---

## 14. Hybrid MPI + OpenMP

### 14.1 Decomposition Strategies

Two canonical placements:

- **MPI ranks = sockets, threads = cores**: `size` MPI ranks, each spawning `nthreads` threads confined to its socket. Best when the code has node-level parallelism that maps cleanly (e.g., spatial decomposition at socket granularity).
- **MPI ranks = GPUs, threads = SMs/blocks**: threads (or CUDA blocks) own GPU work; MPI handles inter-GPU communication.

The rule: choose MPI granularity so that communication volume per rank stays small relative to compute, and choose thread count so each rank's shared-memory work saturates its local memory bandwidth without oversubscribing.

### 14.2 Nested Parallelism Pitfalls

Nested OpenMP (threads spawning threads) is legal but usually a performance trap: oversubscription (more runnable threads than cores) causes context-switch storms. Flatten instead — one MPI rank per NUMA domain, one OpenMP team per rank, flat thread team.

---

## 15. Memory Hierarchy and the Roofline Model

### 15.1 The Memory Pyramid

| Level | Typical size (per core) | Latency (cycles) | Bandwidth |
|---|---|---|---|
| Registers | ~hundreds | 0–1 | highest |
| L1d | 32–48 KB | ~4 | ~2×128 B/cycle |
| L2 | 1–2 MB | ~14 | high |
| L3 (shared) | tens of MB | ~40–70 | shared, contended |
| DRAM | GBs–TBs | ~200–300 | ~50–100 GB/s per socket |
| NVMe/parallel FS | TBs+ | ~10⁵–10⁶ | depends on fabric |

A floating-point FMA takes ~4 cycles of latency but one issue slot; a cache miss to DRAM costs ~300 cycles. Arithmetic intensity (FLOPs per byte moved) determines whether a kernel is compute-bound or memory-bound. The **roofline model** plots attainable performance as `min(P_peak, I × B_mem)` — kernels below the ridge are bandwidth-limited, above it compute-limited. Most stencil and sparse kernels are memory-bound; dense GEMM is compute-bound.

### 15.2 Implications for Code Design

- **Cache blocking / tiling**: reorder loops so reused data stays in cache (classic for dense linear algebra; less relevant for streaming stencils where data is used once).
- **Prefetching**: software (`_mm_prefetch`, non-temporal loads) or hardware stride prefetchers; helps irregular access.
- **NUMA-aware allocation**: allocate buffers on the socket that will use them (`numactl`, `hwloc`).
- **Vectorization**: compilers auto-vectorize with `-O3 -march=native -ffast-math` where safe; intrinsics or compiler directives for stubborn loops.
- **Communication/computation overlap**: issue non-blocking sends, compute interior, then wait — as in §12.5.

---

## 16. I/O, Storage, and the Parallel Filesystem

### 16.1 Why I/O Dominates at Exascale

At exascale, checkpoint sizes reach tens of terabytes; writing them every few hours across tens of thousands of ranks stresses the storage fabric. Parallel filesystems (Lustre, GPFS/Spectrum Scale, BeeGFS, Weka) stripe files across many object-storage targets (OSTs/NSDs) so aggregate bandwidth scales with the number of storage nodes.

### 16.2 Collective I/O

MPI-IO lets a communicator coordinate I/O so that many small per-rank writes coalesce into large sequential transfers — essential for checkpointing. Two-phase I/O and data sieving reduce the number of requests hitting the filesystem. Without MPI-IO, checkpoint write times can exceed compute time by an order of magnitude.

### 16.3 Burst Buffers and Node-Local Storage

Modern systems layer fast NVMe "burst buffers" between DRAM and the parallel filesystem. Applications write checkpoints to local NVMe, the burst buffer asynchronously flushes to the parallel filesystem, and reads can be satisfied from either tier. This decouples application I/O rate from the (often saturated) global filesystem.

---

## 17. Job Scheduling and Resource Management

### 17.1 Slurm (Simple Linux Utility for Resource Management)

Slurm is the dominant open-source workload manager. Key concepts:

- **Partition**: a named set of nodes with a policy (e.g., `gpu` partition with A100 nodes, `cpu` partition with large-memory nodes).
- **Job**: a user submission (`sbatch script`, `srun` for interactive). Jobs request nodes, tasks per node, GPUs, walltime, memory.
- **QoS / fairshare**: limits and priorities; prevents one user/group from monopolizing the machine.
- **Backfill**: small jobs are scheduled into gaps left by large reservations, improving utilization.
- **Array jobs**: `sbatch --array=1-1000` runs parameter sweeps efficiently.

### 17.2 Common Commands

```bash
sinfo -Nel                 # node states
squeue -u $USER            # my jobs
sbatch --nodes=64 --ntasks-per-node=8 --gres=gpu:4 job.sh
scancel <jobid>
sacct -j <jobid>           # accounting after completion
```

### 17.3 GPU Scheduling

`--gres=gpu:N` reserves GPUs; `CUDA_VISIBLE_DEVICES` exposes only the allocated GPUs to the job. MIG (Multi-Instance GPU) partitions an A100/H100 into smaller GPU instances for fractional use.

---

## 18. Reliability, Fault Tolerance, and Resilience

### 18.1 The Exascale Reliability Problem

Mean-time-between-failures on a system with O(10⁵–10⁶) components drops to hours. Applications cannot assume hardware is perfect; they must tolerate node, link, and GPU failures.

### 18.2 Techniques

- **Checkpoint/restart**: write full or incremental state periodically; restart from last checkpoint on failure. Costs I/O time and loses work since last checkpoint — the checkpoint interval trades lost work against I/O overhead.
- **Redundant computation**: run critical sections twice and compare (algorithm-based fault tolerance); cheaper than checkpointing for some codes.
- ** MPI-level resilience**: ULFM (User-Level Failure Mitigation) extensions let MPI continue after rank failures by shrinking the communicator; requires application-level recovery logic.
- **System-level**: node draining, proactive replacement of degrading components, and hot spares for critical services.

### 18.3 Silent Data Corruption

As devices shrink, bit flips and logic errors can corrupt results without crashing. Detection requires checksums, redundant computation, or application-level invariants. Exascale applications increasingly build in verification because silent corruption undermines scientific trust.

---

## 19. Energy Efficiency and Green HPC

### 19.1 Power as a First-Class Constraint

Top systems draw 20–30+ MW; power and cooling often cap deployment more than chip count. The **Green500** ranks systems by FLOPS/Watt alongside TOP500's FLOPS ranking.

### 19.2 Levers

- **GPU/accelerator dominance**: GPUs deliver more FLOPS/Watt than CPU-only code for throughput-bound kernels.
- **Dynamic voltage and frequency scaling (DVFS)**: reduce clocks on memory-bound phases; modern systems expose this via software.
- **Job scheduling for energy**: schedule power-hungry jobs when renewable supply is high; some centers expose "green" queues.
- **Algorithmic efficiency**: communication-avoiding algorithms reduce both time and energy.

Amdahl's law applies to energy too: if a job wastes power on serial overhead, adding cores wastes more power, not less.

---

## 20. Benchmarking: TOP500, LINPACK, and Beyond

### 20.1 TOP500 / LINPACK

TOP500 ranks systems by the LINPACK benchmark — dense LU factorization of a large matrix (HPL) measured in double-precision FLOPS. It is reproducible and comparable but increasingly criticized: it measures peak dense-algebra throughput, not the sparse/communication-heavy workloads most science codes use. Modern lists report **HPL-MxP** (mixed precision) and energy metrics alongside classic HPL.

### 20.2 Application-Level Benchmarks

- **HPCG** (High Performance Conjugate Gradient): sparse-matrix-heavy, closer to real scientific workloads; ranks on a separate list.
- **Graph500**: graph traversal; exposes irregular-access performance.
- **Application proxies**: mini-apps (e.g., miniFE for finite elements, XSBench for Monte Carlo) run faster than full codes and predict scaling.

### 20.3 Interpreting Numbers

A system's TOP500 score is the *best achieved* LINPACK run, not sustained application performance. Real codes typically achieve 5–30% of peak on memory-bound kernels and 60–90% on dense compute-bound ones. Always benchmark with your own mini-app on your target partition.

---

## 21. HPC in the Cloud vs. On-Premises

### 21.1 When Cloud Wins

- **Burst capacity**: need 10,000 cores for a week, not permanently.
- **No capex**: avoid buying and housing hardware.
- **Specialized instances**: access to latest GPUs (H100, TPU) before on-prem refresh.
- **Geographic distribution**: data or users spread out.

### 21.2 When On-Premises Wins

- **Sustained utilization**: a system running at 80% utilization for years is cheaper owned.
- **Interconnect**: on-prem InfiniBand/Slingshot fabrics beat cloud Ethernet for tightly-coupled MPI.
- **Data gravity**: petabytes of data make egress costly.
- **Custom hardware**: FPGA, custom ASICs, or non-standard memory.

### 21.3 Hybrid Reality

Most large centers now mix: on-prem flagship systems for capability runs, cloud for overflow, burst, or specialized accelerators. Cloud providers also offer "supercomputer-as-a-service" (e.g., large InfiniBand-connected GPU clusters) that blur the line.

---

## 22. Common Pitfalls and Anti-Patterns

| Anti-pattern | Symptom | Fix |
|---|---|---|
| OpenMP barrier in inner loop | Poor scaling, low CPU utilization | Hoist barriers; use `nowait`, tasks, or restructure |
| Blocking MPI in compute loop | Serialization, no overlap | `MPI_Isend/Irecv` + `Waitall` after interior compute |
| One MPI rank per core on shared-memory node | Oversubscription, cache thrash | Rank per socket/NUMA domain + threads inside |
| Unaligned GPU transfers | Low PCIe/NVLink bandwidth | 256-byte aligned allocations, pinned memory, batching |
| Checkpointing to global FS every step | I/O-bound job | Burst buffer / node-local NVMe + async flush |
| Profiling only the kernel | Miss communication bottleneck | Profile MPI + I/O too (Darshan, Score-P) |
| Assuming peak FLOPS = app FLOPS | 10× performance disappointment | Roofline model; measure arithmetic intensity |

---

## 23. Exercises

1. **Amdahl calculation.** A solver spends 92% of runtime parallelizable. Compute speedup at 256 and 4096 cores under Amdahl, and the asymptotic ceiling. Then suppose weak scaling: problem size doubles when cores double — recompute effective speedup under Gustafson's framing.

2. **MPI halo exchange.** Extend §12.5 to a 2-D five-point stencil. Identify which points can be computed before ghosts arrive (the "inner" region) and write the `MPI_Isend/Irecv` sequence for left/right/up/down neighbors.

3. **OpenMP schedule choice.** Given a loop where iteration cost varies by 100× (adaptive mesh), compare `schedule(static)`, `dynamic`, and `guided` in terms of overhead and load balance. Sketch the pseudo-code for a `taskloop` alternative.

4. **Roofline analysis.** A stencil kernel does 8 FLOPs per grid point and streams 4 bytes of input + 4 bytes of output per point from DRAM at 60 GB/s on a machine with 50 GFLOPS peak per core. Compute arithmetic intensity and determine whether it is memory- or compute-bound. What change (if any) makes it compute-bound?

5. **Checkpoint interval optimization.** A job has MTBF of 4 hours, spends 10 minutes checkpointing, and loses work since last checkpoint on failure. Derive the optimal checkpoint interval that minimizes expected lost time per unit of productive work.

6. **Hybrid decomposition.** A dual-socket node has 2×64 cores and 4 GPUs. Propose an MPI+OpenMP+CUDA decomposition for a stencil code and justify the rank/thread/GPU counts.

---

## 24. Further Reading

- Gropp, Lusk & Skjellum, *Using MPI* (3rd ed., 2014) — the standard MPI text.
- Herlihy & Shavit, *The Art of Multiprocessor Programming* (2020) — shared-memory algorithms.
- William Gropp et al., *Using Advanced MPI* — derived types, neighborhoods, RMA.
- Kirk & Hwu, *Programming Massively Parallel Processors* (2017) — GPU architecture and CUDA.
- Williams, Waterman & Patterson, "Roofline: An Insightful Visual Performance Model" (CACM 2009).
- Snir & Tullsen, "The Performance Impact of Inefficient Symmetric Multithreading" and related NUMA literature.
- TOP500 / Green500 / HPCG lists — current system rankings and trends.
- Lawlor et al., ULFM MPI fault tolerance papers (Argonne).
- Documentation: OpenMPI, MPICH, Slurm, CUDA Toolkit docs.
