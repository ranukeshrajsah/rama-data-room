---
title: "Parallel Programming Models: OpenMP, MPI, CUDA, OpenCL"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/18_CONCURRENCY_AND_PARALLELISM/10_parallel_programming_models.md
document_type: document
last_reviewed: 2026-11-25
id: conc-010
domain: concurrency_and_parallelism
subdomain: programming_models
abstract: "The major parallel programming models — OpenMP (shared memory), MPI (distributed memory), CUDA and OpenCL (GPU) — their APIs, execution models, and the trade-offs between portability, performance, and ease of use."
keywords: "[OpenMP, MPI, CUDA, OpenCL, parallel programming, shared memory, distributed memory, GPU, programming model]"
agent: agent_systems
created: 2026-11-24
updated: 2026-11-25
version: 0.2
sources: "[\"OpenMP specification\", \"MPI standard\", \"NVIDIA CUDA documentation\", \"Khronos OpenCL specification\"]"
evidence_class: widely_accepted_practice
related: "[\"conc-003\", \"conc-004\", \"conc-009\"]"
status: DRAFT COMPLETE
---

# Parallel Programming Models: OpenMP, MPI, CUDA, OpenCL

## 1. Introduction

Parallel programming models provide abstractions for writing parallel programs. The major models are OpenMP (shared memory), MPI (distributed memory), CUDA and OpenCL (GPU). Each model has its own API, execution model, and trade-offs between portability, performance, and ease of use.

This treatise compares the major parallel programming models: OpenMP, MPI, CUDA, and OpenCL. It builds on the shared/distributed memory and GPU computing treatises and complements the task parallelism treatise.

## 2. OpenMP

### 2.1 What is OpenMP?

OpenMP (Open Multi-Processing) is a directive-based parallel programming model for shared memory. It uses `#pragma omp` directives to specify parallel regions, work-sharing, and synchronization. OpenMP is widely used for scientific computing and data processing.

### 2.2 OpenMP execution model

OpenMP uses a fork-join model: a master thread forks worker threads for a parallel region, they execute in parallel, and join when done. The number of threads is controlled by the `OMP_NUM_THREADS` environment variable.

### 2.3 OpenMP directives

- `#pragma omp parallel`: create a parallel region.
- `#pragma omp for`: distribute loop iterations across threads.
- `#pragma omp sections`: execute different code sections in parallel.
- `#pragma omp task`: create a task for dynamic scheduling.
- `#pragma omp critical`: mutual exclusion.
- `#pragma omp barrier`: synchronization point.

### 2.4 OpenMP advantages and disadvantages

**Advantages**: easy to use, portable, good performance for shared memory.
**Disadvantages**: limited to shared memory, less control than explicit threading.

## 3. MPI

### 3.1 What is MPI?

MPI (Message Passing Interface) is the standard for distributed memory parallelism. It provides a portable, efficient API for message passing between processes. MPI is used in HPC, scientific computing, and distributed systems.

### 3.2 MPI execution model

MPI uses a SPMD (Single Program, Multiple Data) model: all processes run the same program but with different data. Each process has a rank (unique ID) and can send/receive messages to/from other processes.

### 3.3 MPI communication

- **Point-to-point**: `MPI_Send()`/`MPI_Recv()` for direct communication.
- **Collective**: `MPI_Bcast()`, `MPI_Reduce()`, `MPI_Scatter()`, `MPI_Gather()`, `MPI_Allreduce()`.
- **One-sided**: `MPI_Put()`/`MPI_Get()` for remote memory access.

### 3.4 MPI advantages and disadvantages

**Advantages**: scalable to thousands of machines, portable, standard.
**Disadvantages**: explicit communication, complex programming model.

## 4. CUDA

### 4.1 What is CUDA?

CUDA (Compute Unified Device Architecture) is NVIDIA's programming model for GPU computing. It allows developers to write C/C++ code that runs on GPUs. CUDA provides a high-level API for kernel launches, memory management, and synchronization.

### 4.2 CUDA execution model

CUDA uses a hierarchical execution model: grid (collection of blocks), block (group of threads), thread (individual execution unit). Kernels are launched from the host and execute on the device.

### 4.3 CUDA memory

CUDA provides functions for memory management: `cudaMalloc()`, `cudaMemcpy()`, `cudaFree()`, `cudaMemcpyAsync()`. It also provides shared memory, constant memory, and texture memory for optimized access.

### 4.4 CUDA advantages and disadvantages

**Advantages**: high performance on NVIDIA GPUs, mature ecosystem, good tooling.
**Disadvantages**: NVIDIA-specific, requires NVIDIA hardware.

## 5. OpenCL

### 5.1 What is OpenCL?

OpenCL (Open Computing Language) is a cross-platform standard for parallel programming on heterogeneous systems (CPUs, GPUs, FPGAs). It's vendor-neutral and supports multiple hardware platforms.

### 5.2 OpenCL execution model

OpenCL uses a similar execution model to CUDA: kernels, work-items, work-groups. It provides a standard API for kernel launches, memory management, and synchronization.

### 5.3 OpenCL advantages and disadvantages

**Advantages**: vendor-neutral, portable, supports multiple hardware platforms.
**Disadvantages**: less mature than CUDA, less optimized on NVIDIA hardware.

## 6. Comparison

| Model | Memory Model | Hardware | Portability | Performance | Ease of Use |
|---|---|---|---|---|---|
| OpenMP | Shared | CPU | High | Good | High |
| MPI | Distributed | CPU/Cluster | High | Excellent | Medium |
| CUDA | GPU | NVIDIA GPU | Low | Excellent | Medium |
| OpenCL | GPU/FPGA | Multiple | High | Good | Medium |

## 7. Hybrid Programming

### 7.1 OpenMP + MPI

Hybrid programming combines OpenMP (shared memory within a node) and MPI (distributed memory across nodes). This is common in HPC: each node runs an MPI process, and each process uses OpenMP for intra-node parallelism.

### 7.2 CUDA + MPI

CUDA + MPI combines GPU computing (CUDA) with distributed memory (MPI). Each node has a GPU, and MPI is used for inter-node communication.

## 8. A Formal Comparison Framework

Parallel programming models can be compared along five orthogonal axes:

1. **Memory model**: shared (OpenMP, CUDA within a block, threads) vs. distributed (MPI, partitioned-global-address-space models) vs. hierarchical (hybrid).
2. **Unit of parallelism**: threads/warps (CUDA), processes (MPI), loop iterations (OpenMP), work-items (OpenCL).
3. **Synchronization primitives**: barriers (`#pragma omp barrier`), collective operations (`MPI_Barrier`), block-level (`__syncthreads`), atomics, locks.
4. **Data locality**: implicit shared memory vs. explicit message buffers vs. explicit device memory with manual staging.
5. **Portability/performance trade-off**: standards-based and vendor-neutral (OpenMP, MPI, OpenCL) vs. vendor-tuned (CUDA, ROCm).

A useful formal lens is the **PRAM-style taxonomy**: OpenMP approximates a CRCW (concurrent-read/concurrent-write) PRAM with arbitrary interleaving; MPI approximates a distributed-memory message-passing model isomorphic to a network of PRAMs with O(message latency) communication; CUDA adds a SIMT constraint within warps. Understanding which abstraction a model exposes determines which optimizations are even expressible — e.g., in pure MPI there is no shared cache to exploit, so locality must be engineered through domain decomposition.

## 9. OpenMP in Depth

### 9.1 Directive anatomy

Every OpenMP directive has the form `#pragma omp <directive> [clause ...]`. The most important clauses on `parallel for`/`for` are:

- `schedule(static|dynamic|guided|runtime[, chunk])`: partitioning strategy. `static` divides iterations into chunks of size `chunk` assigned round-robin; `dynamic` hands out chunks at runtime, good for irregular work; `guided` starts with large chunks and shrinks, balancing overhead and adaptivity; `runtime` defers to `OMP_SCHEDULE`.
- `reduction(op : list)`: applies a user-specified reduction operator on shared variables at the end of the region. Supported operators include `+`, `*`, `min`, `max`, `&`, `|`, `^`, and user-defined ones in OpenMP 4.0+.
- `private(list)` / `firstprivate(list)` / `shared(list)` / `lastprivate(list)`: scoping control for variables.
- `nowait`: removes the implicit barrier at the end of the worksharing construct — a frequent source of bugs if a dependent region follows without explicit synchronization.

### 9.2 Tasks and dependencies

OpenMP 3.0 introduced **tasks**: units of work with explicit dependencies expressed via `depend(in: x)`, `depend(out: x)`, or `depend(inout: x)` clauses, plus `taskwait`, `taskgroup`, and task priorities (`priority(...)`). This supports irregular parallelism — recursive divide-and-conquer (e.g., FMM tree traversal, sparse direct solvers) — that loop-based directives cannot express. A task is typically executed by the encountering thread or stolen by another thread from the runtime's task queue.

### 9.3 SIMD and accelerator offload

OpenMP 4.0+ added `target`/`target data`/`target update` directives for GPU/accelerator offload and `simd`/`declare simd` for explicit vectorization. The `target` model is pointer-based like CUDA but managed by the runtime; `target data` maps host memory regions to the device once to avoid per-kernel copy overhead. OpenMP 5.0 added `taskloop`, `taskgroup` enhancements, `requires` clauses, and error handling; 5.1 added `masked`, atomic compare-exchange forms, and `interop` for calling CUDA/HIP kernels inside OpenMP regions.

## 10. MPI in Depth

### 10.1 Communicators and ranks

MPI's execution model is a set of processes (ranks), each with a rank in a **communicator** (an ordered group). `MPI_COMM_WORLD` is the default; users can create sub-communicators via `MPI_Comm_split` for hierarchical algorithms. Every collective operation (`MPI_Bcast`, `MPI_Reduce`, `MPI_Allreduce`, `MPI_Scatter`, `MPI_Gather`, `MPI_Alltoall`) is defined on a communicator and involves all members — mismatched collectives are the classic MPI deadlock source.

### 10.2 Point-to-point vs. collectives

Point-to-point operations (`MPI_Send`, `MPI_Recv`, `MPI_Isend`, `MPI_Irecv`) express arbitrary communication graphs and are required for irregular problems. Non-blocking variants return immediately and complete via `MPI_Wait`/`MPI_Test`/`MPI_Waitall`, enabling computation–communication overlap — essential at scale where latency dominates. **Derived datatypes** (`MPI_Type_create_subarray`, `MPI_Type_vector`, `MPI_Type_create_struct`) describe strided/gathered memory layouts so a single `MPI_Send` can ship non-contiguous halo regions without manual packing.

### 10.3 MPI-3 and beyond

MPI-3 (2012) added one-sided communication (RMA): `MPI_Put`, `MPI_Get`, `MPI_Accumulate` on windows with passive/active target synchronization — the basis of PGAS-style programming in MPI. MPI-3.1 added neighborhood collectives, `MPI_Comm_split_type`, and tool interfaces. MPI-4 (2021) added sessions (dynamic process management), partitioned collectives, and persistent communication improvements. Performance-critical deployments typically use an optimized MPI implementation — Open MPI, MPICH, MVAPICH — rather than the reference implementation.

## 11. CUDA/OpenCL as Models

CUDA's model is **grid–block–thread** hierarchy over a SIMT device; communication is via shared memory within a block, global memory with atomics across the grid, and cooperative launch for grid-wide barriers. OpenCL generalizes this: a **command queue** submits **NDRange** kernels of **work-items** grouped into **work-groups**, with explicit `cl_mem` buffers and events for host-side ordering. Both are *device models*: they assume an accelerator attached to a host, making them incomplete for multi-node computation without an outer MPI layer.

A subtlety worth noting: CUDA threads map to *warps* of 32 on NVIDIA hardware; OpenCL work-items have implementation-defined mapping. Portability therefore does not guarantee performance portability — a kernel achieving 80% of peak on one vendor's GPU may achieve 30% on another due to differences in warp size, memory hierarchy, and cache behavior. This is why libraries like Kokkos, Raja, and SYCL exist: they provide a single-source abstraction whose backends generate vendor-optimized code.

## 12. Choosing a Programming Model

| Criterion | OpenMP | MPI | CUDA | OpenCL |
|---|---|---|---|---|
| Memory model | Shared | Distributed | Device-global + block-shared | Device-global + workgroup-local |
| Unit of work | Loop iterations/tasks | Process ranks | Threads/warps | Work-items |
| Typical scale | 1 node, ≤ hundreds of threads | Thousands of ranks, multi-node | 1 GPU (thousands of threads) | 1 device (vendor-portable) |
| Communication | Implicit via shared vars | Explicit messages | Shared memory/atomics/streams | Buffers/events |
| Portability | High (many compilers) | High (standard + impls) | NVIDIA-centric (HIP/SYCL mitigate) | Highest (cross-vendor) |
| Peak perf. ceiling | Moderate (no accelerator control) | Network-bound | Highest for GPU workloads | High but vendor-dependent |
| Learning curve | Lowest | Moderate | Steep (memory mgmt) | Steep (explicit buffers) |

A practical decision procedure: if the problem fits in one node's memory and is loop- or task-parallel, start with OpenMP. If data exceeds single-node memory or must span machines, use MPI. If the hot loop is data-parallel and a GPU is available, use CUDA/OpenCL (or a directive model like OpenMP target / Kokkos). For multi-node GPU clusters — the common case in production — MPI+CUDA is the canonical combination.

## 13. Hybrid Models in Practice

### 13.1 MPI + OpenMP

In MPI+OpenMP, each MPI rank owns a subdomain and spawns OpenMP threads over its local data. Halo exchange happens once per rank per iteration at the MPI boundary, while OpenMP threads handle intra-node parallelism. This avoids oversubscription (threads ≫ cores) and keeps MPI message counts at rank granularity rather than thread granularity. Modern MPI implementations are thread-safe to varying degrees — MPI-3 standardized three levels (funneled, serialized, multiple) — and `MPI_THREAD_FUNNELED` is the common choice when only the master thread calls MPI.

### 13.2 MPI + CUDA

In MPI+CUDA, each rank drives one or more GPUs. The canonical pattern per iteration: pack halo data into pinned staging buffers → `cudaMemcpyAsync` H2D → launch halo-exchange kernel or `MPI_Isend`/`MPI_Irecv` on host buffers concurrently → unpack D2H → `MPI_Waitall` → launch compute kernel. GPU-aware MPI implementations (e.g., MVAPICH2-GDR, Open MPI with CUDA support) can pass device pointers directly to `MPI_Send`, eliminating staging copies and using GPUDirect RDMA for network transfers. Correct event/synchronization management — ensuring copies complete before MPI reads buffers — is the dominant source of bugs.

### 13.3 Communication-avoiding algorithms

At extreme scale, the programming model matters less than the algorithm: communication-avoiding formulations (2.5D/3D matrix multiplication, communication-avoiding Krylov methods, pipelined reductions) reduce or overlap messages so the model's bandwidth limits are not hit. Exa-scale systems increasingly rely on these algorithmic advances plus task-based runtimes (Charm++, Legion, HPX) that express dependencies explicitly rather than via fixed communication schedules.

## 14. Communication Patterns in Depth

### 14.1 Collective operations taxonomy

MPI collectives fall into four families by data movement:

- **Broadcast family**: `MPI_Bcast` (root→all), `MPI_Scatter` (root→each different chunk), `MPI_Gather` (each→root), `MPI_Allgather` (each→all).
- **Reduction family**: `MPI_Reduce` (all→root with op), `MPI_Allreduce` (all→all with op), `MPI_Reduce_scatter` (all→each with different result), `MPI_Alltoall` (each→each, full transpose).
- **Neighborhood collectives** (MPI-3): `MPI_Neighbor_alltoall` for Cartesian topologies — only nearest neighbors communicate, reducing cost on stencil codes.
- **Synchronization**: `MPI_Barrier`, `MPI_Wait` on requests.

The choice matters: `MPI_Allreduce` on a ring does $O(\log p)$ steps vs. `MPI_Reduce` + `MPI_Bcast`'s $O(p)$; implementations use tree or recursive-doubling algorithms automatically. For small messages, latency dominates and simpler collectives win; for large messages, bandwidth-optimal algorithms (e.g., reduce-scatter + allgather instead of allreduce) matter.

### 14.2 Non-blocking progress

MPI-3's **matched** and **unmatched** non-blocking semantics plus **progress guarantees** (MPI-3.1's `MPI_THREAD_MULTIPLE` and persistent requests) enable communication-computation overlap. A rank can post `MPI_Irecv` for next iteration's halo, compute current iteration, then `MPI_Wait` — hiding latency behind useful work. The catch: progress isn't guaranteed unless the implementation polls or has dedicated progress threads; `MPI_Test` in a compute loop or `MPI_Wait` with timeout are the practical patterns.

## 15. Task-Based and PGAS Models

### 15.1 Task-based runtimes

Beyond the four canonical models, a family of **task-based runtimes** expresses parallelism as dependencies rather than fixed communication schedules: Charm++ (parallel objects with migratable chares), Legion (logical regions + privileges), HPX (C++ standard-based tasking with futures), and PaRSEC (dataflow DAGs for dense linear algebra). These target exascale systems where bulk-synchronous MPI collectives underutilize resources — task runtimes overlap communication and computation dynamically, which is essential when per-node compute is fast relative to network latency.

### 15.2 PGAS languages

**Partitioned Global Address Space** languages (UPC, co-array Fortran, Chapel) present a single global address space logically partitioned across nodes. A reference like `A[i]` where `i` lives on another rank compiles to one-sided communication (put/get) under the hood. PGAS offers MPI's scalability with shared-memory programming ergonomics; the cost is weaker performance portability and a smaller ecosystem than MPI.

### 15.3 Single-source productivity layers

Kokkos, RAJA, SYCL, and OpenMP target/offload provide a single codebase compiling to multiple backends (OpenMP threads, CUDA, HIP, SYCL). They trade peak performance for portability — the abstraction can't always express vendor-specific optimizations (e.g., tensor-core fragment layouts, TMA descriptors on Hopper), which is why performance-critical kernels still fall back to native CUDA.

## 16. Performance Portability and the Software-Hardware Contract

### 16.1 The portability gap

A programming model defines a *contract* between software and hardware, but the contract's performance implications differ across implementations. OpenMP's `parallel for` on GCC/libgomp uses a centralized work queue; on LLVM/libomp it uses per-thread task scheduling; on Intel's compiler it may vectorize differently. The same source can thus produce 2–3× performance differences across compilers and hardware — a phenomenon called **performance non-portability**. CUDA's contract is tighter (explicit memory, explicit launch config) but still leaves occupancy, coalescing, and instruction scheduling to the programmer and the `ptxas` optimizer.

### 16.2 Roofline-guided model selection

A practical selection method: compute the kernel's arithmetic intensity and locate it on the target's roofline. If the kernel is memory-bound and latency-sensitive, prefer models with explicit memory control (CUDA/OpenCL) over directive models that may hide copy overhead. If the kernel is compute-bound and regular, OpenMP SIMD or a vectorized loop may suffice without GPU complexity. If the workload is communication-bound (sparse, graph), MPI's explicit messaging beats implicit shared-memory assumptions.

### 16.3 The role of libraries

In practice, most applications don't choose a model — they call libraries (cuBLAS, MKL, PETSc, FFTW, Kokkos kernels) that encapsulate the model choice. The application-level decision is which library and which backend: cuBLAS vs. rocBLAS vs. oneMKL. This is why the "programming model" question is increasingly a "library ecosystem" question — the model matters for the 10% of code that is the actual hot loop.

## 17. Case Studies: Model Choice in Production

### 17.1 Weather forecasting (MPI + OpenMP + CUDA)

Operational weather models (WRF, ICON) decompose the atmosphere into grid tiles. Each MPI rank owns a tile and exchanges halo boundaries with neighbors; OpenMP threads parallelize the physics parameterizations within a tile; GPU offload accelerates the dynamical core's stencil operators via CUDA or OpenMP target. The model choice is dictated by the memory hierarchy: MPI for inter-node (tiles exceed single-node RAM), OpenMP for intra-node (shared-memory threads over the tile), CUDA for the compute-dense stencil loops. This three-level hybrid is the standard pattern for scientific supercomputing.

### 17.2 Web serving (thread pools + async I/O)

High-performance web servers (nginx, Tokio-based Rust servers) don't use MPI or CUDA — they use event-driven task parallelism: a small number of OS threads, each running an event loop that multiplexes thousands of connections via non-blocking I/O (epoll/kqueue/IOCP). The "programming model" is effectively a user-space scheduler with work-stealing for CPU-bound handlers. This illustrates that the best model is workload-dependent: for I/O-bound concurrency, lightweight tasks beat heavyweight threads.

### 17.3 Database query execution (vectorized + morsel-driven)

Modern analytical databases (DuckDB, ClickHouse, MonetDB) parallelize queries via **morsel-driven parallelism**: the query plan is a DAG of operators; each operator processes data in small morsels (e.g., 100K rows) that are scheduled dynamically across threads — a task-parallel model with work-stealing. SIMD vectorization handles intra-morsel parallelism; NUMA-aware scheduling handles memory locality. No MPI or GPU — the parallelism is entirely within a single node's cores, exploiting columnar data layout for cache efficiency.

## 18. Exercises

1. **Model identification.** A climate model decomposes the globe into tiles, runs each tile on one GPU, exchanges boundary data between GPUs via MPI, and uses thousands of threads inside each kernel. Identify the models in use and sketch the per-timestep data flow.
2. **OpenMP clause design.** Write a `parallel for` clause set for a loop where each iteration reads a shared lookup table, accumulates a per-thread partial sum, and writes to a per-iteration output array. Specify `schedule`, `reduction`, and scoping clauses.
3. **MPI deadlock.** Two ranks execute `MPI_Send` then `MPI_Recv` in a ring. Explain why this deadlocks and fix it using non-blocking operations.
4. **Portability analysis.** A CUDA kernel achieves 90% of peak on an A100. Estimate its likely efficiency on an AMD MI250 after `hipify` translation, listing three hardware factors that could cause divergence.
5. **Hybrid overhead.** For an MPI+OpenMP job with $P$ ranks and $T$ threads per rank on a 5 µs-latency interconnect, derive when intra-node OpenMP parallelism beats adding more MPI ranks, given per-rank memory footprint constraints.

## 19. Conclusion

Parallel programming models provide abstractions for writing parallel programs. OpenMP is easy to use for shared memory; MPI is scalable for distributed memory; CUDA and OpenCL provide GPU computing. Understanding these models is essential for parallel programming. The treatises that follow examine task parallelism, scheduling, and performance in detail.
