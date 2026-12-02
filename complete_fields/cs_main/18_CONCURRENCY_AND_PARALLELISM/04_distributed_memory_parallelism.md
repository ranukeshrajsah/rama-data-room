---
id: conc-004
title: Distributed Memory Parallelism
domain: concurrency_and_parallelism
subdomain: distributed_memory
abstract: Parallel programming on distributed-memory systems — message passing, MPI, process-based parallelism, communication patterns, and the challenges of distributed memory (latency, bandwidth, consistency).
keywords: [distributed memory, MPI, message passing, process, communication, latency, bandwidth, cluster, distributed computing]
agent: agent_systems
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["MPI standard", "Gropp, Lusk & Skjellum — Using MPI", "Herlihy & Shavit — The Art of Multiprocessor Programming"]
evidence_class: widely_accepted_practice
related: ["conc-001", "conc-003", "conc-009", "os-016"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/18_CONCURRENCY_AND_PARALLELISM/04_distributed_memory_parallelism.md
document_type: document
last_reviewed: 2026-11-25
---

# Distributed Memory Parallelism

## 1. Introduction

Distributed memory parallelism is the execution of multiple processes on separate machines (or separate address spaces) that communicate via message passing. Unlike shared memory parallelism, processes don't share memory; they communicate explicitly via messages. Distributed memory parallelism is essential for large-scale computing: clusters, supercomputers, and distributed systems.

This treatise covers distributed memory parallelism: message passing, MPI, process-based parallelism, communication patterns, and the challenges of distributed memory. It builds on the concurrency foundations treatise and complements the shared memory parallelism treatise.

## 2. Distributed Memory Model

### 2.1 What is distributed memory?

In distributed memory systems, each process has its own private memory. Processes communicate via messages sent over a network or interconnect. There's no shared memory; all data exchange is explicit.

### 2.2 Process-based parallelism

Each process runs on a separate machine or in a separate address space. Processes are created and managed by the OS or runtime. Communication is via message passing (MPI, sockets, pipes).

### 2.3 Advantages

- **Scalability**: scales to thousands of machines.
- **Fault tolerance**: failures can be isolated to individual processes.
- **Simplicity**: no shared memory means no race conditions (but communication is explicit).

### 2.4 Disadvantages

- **Communication overhead**: message passing is slower than shared memory access.
- **Complexity**: programs must explicitly manage communication.
- **Data locality**: data must be moved to where it's needed, which can be expensive.

## 3. Message Passing Interface (MPI)

### 3.1 What is MPI?

MPI (Message Passing Interface) is the standard for distributed memory parallelism. It provides a portable, efficient API for message passing between processes. MPI is used in HPC, scientific computing, and distributed systems.

### 3.2 MPI model

MPI uses a SPMD (Single Program, Multiple Data) model: all processes run the same program but with different data. Each process has a rank (unique ID) and can send/receive messages to/from other processes.

**Key functions**:
- `MPI_Init()`: initialize MPI.
- `MPI_Comm_rank()`: get process rank.
- `MPI_Comm_size()`: get number of processes.
- `MPI_Send()`: send a message.
- `MPI_Recv()`: receive a message.
- `MPI_Barrier()`: synchronize all processes.
- `MPI_Finalize()`: finalize MPI.

### 3.3 MPI communication patterns

**Point-to-point**: `MPI_Send()`/`MPI_Recv()` for direct communication between two processes.

**Collective**: `MPI_Bcast()` (broadcast), `MPI_Reduce()` (reduction), `MPI_Scatter()`/`MPI_Gather()` (scatter/gather), `MPI_Allreduce()` (all-reduce). Collective operations involve all processes.

**One-sided**: `MPI_Put()`/`MPI_Get()` for remote memory access without explicit send/receive.

## 4. Communication Patterns

### 4.1 Synchronous communication

Processes send and receive messages synchronously: send blocks until the message is received, receive blocks until a message is available. This is simple but can deadlock if not careful.

### 4.2 Asynchronous communication

Processes send and receive messages asynchronously: send returns immediately, receive can be non-blocking. This allows overlap of communication and computation but is more complex.

### 4.3 Non-blocking communication

MPI provides non-blocking operations: `MPI_Isend()`/`MPI_Irecv()` return immediately; the operation completes later. This allows computation to continue while communication is in progress.

## 5. Distributed Memory Challenges

### 5.1 Communication latency

Network latency is orders of magnitude higher than memory access: ~100 ns for shared memory vs. ~10–100 µs for network. This makes communication expensive and requires minimizing communication.

### 5.2 Bandwidth

Network bandwidth is limited: ~1–100 GB/s for interconnects vs. ~100 GB/s for memory. This limits data transfer rates.

### 5.3 Consistency

Distributed memory has no shared memory consistency model; processes see only their own memory plus messages. Consistency is managed explicitly via message ordering.

### 5.4 Load balancing

Work must be distributed evenly across processes. Static load balancing (equal partitioning) is simple but can be inefficient; dynamic load balancing (work stealing) is more complex but more efficient.

## 6. MPI Implementations

### 6.1 OpenMPI

OpenMPI is the most widely used open-source MPI implementation. It supports a wide range of platforms and interconnects.

### 6.2 MPICH

MPICH is another popular open-source MPI implementation. It's known for its portability and standards compliance.

### 6.3 MVAPICH

MVAPICH is optimized for InfiniBand and other high-performance interconnects. It's used in HPC environments.

### 6.4 Intel MPI

Intel MPI is optimized for Intel processors and interconnects. It's used in HPC environments.

## 7. Distributed Memory in Practice

### 7.1 Scientific computing

MPI is widely used in scientific computing: simulations, molecular dynamics, climate modeling. These applications have large datasets and require massive parallelism.

### 7.2 Data processing

MPI is used in data processing frameworks: Apache Spark (via MPI), Hadoop (via MPI), and custom MPI applications.

### 7.3 Machine learning

MPI is used in distributed machine learning: training neural networks on multiple machines. Frameworks like Horovod and DeepSpeed use MPI.

## 8. Conclusion

Distributed memory parallelism is essential for large-scale computing, enabling parallelism across thousands of machines. Understanding message passing, MPI, communication patterns, and the challenges of distributed memory is critical for HPC and distributed systems programming. The treatises that follow examine multithreading, synchronization primitives, and parallel algorithms in detail.

## 9. MPI in Practice: A Complete Example

The canonical MPI program is a parallel reduction — summing an array distributed across all ranks:

```c
#include <mpi.h>
int main(int argc, char** argv) {
    MPI_Init(&argc, &argv);
    int rank, size;
    MPI_Comm_rank(MPI_COMM_WORLD, &rank);
    MPI_Comm_size(MPI_COMM_WORLD, &size);

    int local = rank + 1;                 // each rank contributes rank+1
    int global;
    MPI_Reduce(&local, &global, 1, MPI_INT,
               MPI_SUM, 0, MPI_COMM_WORLD); // sum onto rank 0
    if (rank == 0)
        printf("sum of 1..%d = %d\n", size, global);

    MPI_Finalize();
    return 0;
}
```

Compile with `mpicc -O2 prog.c -o prog`; run with `mpirun -np 64 ./prog`. Key facts a beginner misses:

- `MPI_COMM_WORLD` is the default communicator containing all processes; `MPI_Comm_rank`/`size` identify position and count.
- **Collectives are ordering barriers within the communicator**: every process must call `MPI_Reduce` with matching arguments, or the program deadlocks. You cannot call it inside a conditional that only some ranks take.
- `MPI_Reduce` writes the result only to root (rank 0); use `MPI_Allreduce` if everyone needs it — internally it does reduce-then-broadcast.
- Process ranks are typically mapped to cores/NUMA nodes by the launcher (`--map-by core`, `--bind-to core`); binding matters for performance.

## 10. The Latency-Bandwidth Gap in Numbers

The fundamental constraint of distributed memory is the **latency gap** between on-node and off-node memory:

| Resource | Latency | Bandwidth |
|---|---|---|
| L1 cache | ~1 ns | ~1–2 TB/s per core |
| Main memory (local) | ~60–100 ns | ~50–100 GB/s per socket |
| InfiniBand HDR | ~1–2 µs (network) | ~25 GB/s per link |
| Ethernet 100 GbE | ~5–50 µs | ~12 GB/s |
| Cross-node MPI message | ~1–10 µs | link-limited |

Consequences:

- **Latency dominates small messages**: sending 8 bytes costs nearly the same as sending 8 KB at these scales — batch communication.
- **Bandwidth dominates large transfers**: at 25 GB/s, moving 1 GB takes ~40 ms; algorithms must minimize *bytes moved*, not just message count.
- **Computation must amortize communication**: the rule of thumb is that an algorithm is communication-efficient if its arithmetic intensity (FLOPs per byte moved) exceeds the machine's flop/byte ratio — exactly the roofline insight applied across nodes.

## 11. Collective Communication Algorithms

Underneath MPI's simple API, collectives implement sophisticated algorithms:

- **Broadcast**: binomial tree — root sends to 1 process, which forwards to 2, etc.; O(log p) steps, each message half the data going forward. Recursive doubling for small messages; scatter-based for large.
- **Reduce / Allreduce**: reduce-scatter followed by allgather (Rabenseifner's algorithm) minimizes bandwidth to ~2·(p−1)/p · data_size; ring algorithms give O(p) steps with O(data/p) per step.
- **Allgather / Alltoall**: used heavily in FFTs, transposes, and sparse-matrix setups.
- **Barrier**: often implemented as a dissemination or counter-based algorithm; `MPI_Barrier` is cheap (~microseconds) but should not be in inner loops — redesign to overlap computation with communication instead.

The practical guidance: prefer `MPI_Allreduce` over `MPI_Reduce`+`MPI_Bcast` (fewer collectives, better algorithms), and prefer neighborhood collectives (`MPI_Neighbor_alltoall`) on Cartesian topologies when communication is local.

## 12. MPI Communication Semantics

MPI's four communication modes matter for performance:

- **Standard (MPI_Send/MPI_Recv)**: may buffer or not; may block. The safe default.
- **Synchronous (MPI_Ssend/MPI_Rsend)**: send completes only when a matching receive is posted — no unexpected buffering; useful for flow control.
- **Buffered (MPI_Bsend)**: copies into user-provided buffer, completes immediately — trades memory for non-blocking.
- **Ready (MPI_Rsend)**: assumes receiver is already waiting — fastest when true, undefined/error otherwise.

Non-blocking variants (`MPI_Isend`, `MPI_Irecv`, `MPI_Test`, `MPI_Wait`, `MPI_Waitall`) enable **communication-computation overlap**: post receives, compute, then wait. The `MPI_Request` handle tracks completion. Request pooling (`MPI_Psend_init`, persistent requests) amortizes request-creation cost in tight loops — a standard optimization in stencil codes.

## 13. Partitioning and Data Locality

Distributed-memory performance lives or dies by data placement:

- **Block partitioning**: contiguous chunks per rank — good for stencil/regular grids where neighbors are adjacent ranks.
- **Cyclic/blocked-cyclic**: round-robin chunks — balances irregular work and improves all-to-all bandwidth on fat-tree networks.
- **Space-filling curves (Hilbert/Morton)**: map multidimensional locality to 1D rank order — used in partitioners like ParMETIS/Scotch for unstructured meshes.
- **Ghost zones**: stencil codes exchange boundary layers each timestep; the surface-to-volume ratio determines communication cost — refining the grid makes communication *relatively* cheaper (good scaling), while strong-scaling to many nodes makes it worse.

The canonical scaling analysis for stencils: computation per node ~ (n/p)³ for a 3D grid of n³ cells on p nodes; communication per node ~ 6·(n/p)² surface cells per timestep. The ratio of compute to communication grows with n/p — hence weak scaling (grow problem with nodes) is natural for PDE solvers.

## 14. Beyond MPI: Alternatives and Complements

- **PGAS languages** (UPC, Co-array Fortran, Chapel): give a global-address-space view with explicit locality — `coarray[idx]` reads remote memory directly; compilers lower to one-sided MPI. Simpler code, less control.
- **SHMEM/one-sided**: `MPI_Put`/`MPI_Get`/`MPI_Accumulate` implement active-message or remote-memory-access patterns without matching sends/receives.
- **Charm++/HPX/Legion**: task-based runtimes that migrate objects/tasks to data — address load imbalance automatically.
- **MapReduce/Spark**: higher-level data-parallel frameworks built on distributed storage; shuffle operations are essentially all-to-all collectives.

## 15. Fault Tolerance and Resilience

At scale, node failures are routine: a 100,000-node job has non-trivial failure probability per hour. MPI's default is fail-fast (the whole job aborts on error); resilience requires:

- **ULFM (User-Level Failure Mitigation)**: MPI-3.1 extension allowing communicators to shrink/rebuild around failed ranks.
- **Checkpoint/restart**: periodic consistent snapshots; cost depends on I/O bandwidth — a major time sink at exascale.
- **Algorithm-based fault tolerance**: encode redundancy in the algorithm (e.g., checksums, redundant computation) so failures are detected/corrected locally.
- **Task-based runtimes**: naturally tolerate node loss by rescheduling unfinished tasks.

## 16. Exercises

1. **MPI ping-pong.** Write MPI programs where rank 0 sends an 8-byte int and a 1 MB buffer alternately to rank 1 in a loop. Measure per-message latency for each size; explain the difference.

2. **Allreduce bandwidth.** Estimate the minimum time for `MPI_Allreduce` of 1 GB across 64 ranks on a network sustaining 20 GB/s per node. Which algorithm (ring vs. Rabenseifner) approaches this bound?

3. **Stencil scaling.** For a 3D stencil on a 1024³ grid, compute the compute-to-communication ratio per node at p = 64 and p = 4096. At what p does communication dominate?

4. **Collective deadlock.** The following code deadlocks. Explain why and fix it:
   ```c
   if (rank % 2 == 0) MPI_Send(&x, 1, MPI_INT, 1, 0, MPI_COMM_WORLD);
   else              MPI_Recv(&x, 1, MPI_INT, 0, 0, MPI_COMM_WORLD, &st);
   ```

5. **Non-blocking overlap.** Sketch (pseudocode) a Jacobi iteration where the boundary exchange for the *next* iteration is posted while computing the current one.

6. **Partitioning choice.** For a graph-partitioned unstructured mesh with highly irregular vertex degrees, argue for block-cyclic vs. space-filling-curve partitioning.

## 17. Further Reading

- Gropp, Lusk, Skjellum. *Using MPI: Portable Parallel Programming with the Message-Passing Interface*, 3rd ed.
- MPI Forum standard (MPI-4.0/4.1) — the authoritative API reference.
- Thakur, Rabenseifner, Gropp. "Optimization and Performance Modeling of Collective Communication Operations." *IJHPCA*, 2005.
- Karypis & Kumar. "A Fast and High Quality Multilevel Scheme for Partitioning Irregular Graphs." *SIAM J. Sci. Comput.*, 1998 (METIS).
- Snir et al. *MPI: The Complete Reference* — concise standards companion.

## Appendix A: MPI Advanced Topics

### A.1 Derived datatypes

Real data isn't always contiguous. MPI derived datatypes describe strided, indexed, and structured layouts so `MPI_Send`/`MPI_Recv` can transfer exactly the needed bytes without manual packing:

```c
MPI_Datatype row;                       // every 3rd double, strided
MPI_Type_vector(100, 1, 3, MPI_DOUBLE, &row);
MPI_Type_commit(&row);
MPI_Send(buf, 1, row, 1, 0, comm, &st); // sends 100 doubles, strided
```

`MPI_Type_create_subarray`, `MPI_Type_create_hindexed`, and `MPI_Type_create_struct` cover 2D/3D stencils and struct-of-arrays layouts. On the wire, MPI may pack/unpack — for performance-critical paths, manual buffering or persistent requests often beat derived types.

### A.2 Cartesian topologies

`MPI_Cart_create` builds a virtual process grid matching the physical communication pattern (e.g., 2D/3D stencil neighbors). Neighborhood collectives — `MPI_Neighbor_alltoall`, `MPI_Neighbor_alltoallv`, `MPI_Neighbor_allgather` — then exchange only with adjacent ranks, letting the implementation route over the fast torus/fat-tree paths. This is how stencil codes achieve near-peak interconnect utilization: communication stays local, global collectives are avoided.

### A.3 One-sided communication (RMA)

`MPI_Put`, `MPI_Get`, `MPI_Accumulate` access remote memory without matching send/receive — the receiver need not be in a matching call. Requires memory windows (`MPI_Win_create`) and epoch semantics (`MPI_Win_fence` for active-target, or `MPI_Win_lock`/`unlock` passive-target). Use cases: halo exchange in stencils (put boundary data into neighbors' ghost zones), shared counters via `MPI_Accumulate`. RMA is powerful but easy to misuse — ordering guarantees are weaker than message passing.

### A.4 Persistent requests and communication/computation overlap

In tight loops, request creation dominates. `MPI_Send_init`/`MPI_Recv_init` create persistent requests once; `MPI_Start`/`MPI_Startall` reuses them. Combined with `MPI_Test` (non-blocking check) instead of `MPI_Wait`, a stencil iteration can post next-step halo exchanges, compute the interior, then wait — the standard overlap pattern that hides latency behind computation.

### A.5 MPI-4 additions

MPI-4 (2021) added: **Sessions** (`MPI_Session_init` — decouple communication from `MPI_COMM_WORLD`, enabling multi-job and dynamic workflows), improved **fault tolerance** hooks building on ULFM, **partitioned communication** (`MPI_Partitioned_send` — send multiple independent buffers in one call, reducing progress-engine overhead), and tighter integration with tools (PRIVILEGED info, tool interfaces). Modern implementations (Open MPI 5, MPICH 4.x, MVAPICH 2.3+) track these closely.

### A.6 Worked example: ring allreduce cost

Ring allreduce on p ranks with message size m bytes: reduce-scatter does p−1 steps each sending m/p bytes; allgather does p−1 steps each sending m/p bytes. Total per-rank traffic ≈ 2m(p−1)/p bytes, steps ≈ 2(p−1). Time ≈ 2(p−1)·α + 2m(p−1)/p·β. For p=64, m=1 GB: ~2 GB moved per rank — at 20 GB/s that's ~100 ms plus ~126·α latency terms. This bandwidth-optimal algorithm is why `MPI_Allreduce` on large data beats tree algorithms: trees send O(m log p) total bytes.

## Appendix B: Communication-Avoiding Algorithms at Scale

As clusters grow, the gap between compute and communication widens: a modern node can do ~10¹³ FLOP/s but interconnects deliver ~10¹¹ bytes/s — roughly a 100:1 flop-per-byte imbalance at the machine level. Algorithms must therefore achieve **arithmetic intensity** ≥ ~100 FLOP/byte to be compute-bound rather than communication-bound.

### B.1 2.5D matrix multiplication

Standard 2D Cannon/SUMMA on a √p×√p grid: each step broadcasts an n/√p × n/√p block; total per-rank traffic ~ n²/√p words. A 3D process grid (p = c×c×c) replicates each block across the third dimension: each rank holds n/c-sized slabs, and a reduce-scatter/allgather pair replaces broadcasts. Total traffic drops asymptotically — practical sweet spots are 2.5D for medium clusters, 2D for very large ones where replication memory becomes prohibitive.

### B.2 Communication-avoiding QR/Cholesky

Tall-skinny and short-fat matrix operations (TSQR, CA-QR) reduce communication by first doing local QR factorizations on each node's panel, then combining the small R factors — communication becomes O(n²/√p) rather than O(n²). These underlie ScaLAPACK's blocked algorithms and are why dense linear algebra still scales to exascale.

### B.3 The latency-bandwidth product rule

When α (latency) dominates, batch messages; when β (per-byte cost) dominates, reduce bytes. The crossover: messages smaller than α/β bytes (~1–10 KB on modern interconnects) are latency-bound — don't send them one at a time. Messages larger than that are bandwidth-bound — algorithmic byte reduction is the only fix. This single heuristic resolves most "MPI is slow" mysteries.

## Appendix C: Debugging and Tooling Distributed Programs

Distributed-memory debugging is harder than shared-memory because there's no shared state to inspect and no single timeline. The toolkit:

- **Must-use tools**: `mpirun --tag-output` interleaves rank output; `-x` propagates environment; `--mca` runtime parameters tune coll/OB1/BTL for the interconnect.
- **Tracing**: **VampirTrace / Score-P** records every MPI call with timestamps per rank — the standard for performance analysis; **TAU** and **Score-P** both integrate with CMake builds.
- **Correctness checkers**: **Intel Trace Analyzer / MUST** (MPI correctness checking — detects deadlocks, datatype mismatches, non-MPI-standard usage); **MPE** (MPI extensions) for logging.
- **Debuggers**: `mpirun -xterm` launches one xterm per rank for `gdb` attach; **Padb** (parallel debugger) gives a unified view; **LLDB/TotalView** support multi-process attach.
- **Deterministic replay**: record MPI event order, replay to reproduce nondeterministic bugs.

A practical debugging heuristic: shrink the reproduction — run on 2 ranks instead of 64, reduce problem size, add `MPI_Barrier` to serialize suspect regions. Most distributed bugs are either deadlock (missing/mismatched collective), datatype mismatch (silent truncation), or rank-dependent logic errors (`if (rank == 0)` that forgets other ranks need to participate in a collective).

### C.1 Performance profiling workflow

1. Run with `mpirun -np N` at target scale; time the full run.
2. Profile with Score-P/TAU; look at the timeline for idle gaps (load imbalance, waiting at collectives).
3. Check per-rank compute vs. communication time — if communication >30%, optimize partitioning or overlap.
4. Microbenchmark suspect collectives in isolation (`MPI_Allreduce` ping-pong) to separate algorithmic cost from machine limits.
5. Verify binding (`--report-bindings`) — ranks on wrong cores/NUMA nodes silently halve bandwidth.

### C.2 When to choose distributed memory over shared memory

The boundary is roughly: shared memory wins below ~100–1000 cores (cache coherence limits and memory bandwidth saturation beyond that); distributed memory is required beyond a single node's coherence domain. Hybrid approaches — MPI between nodes, OpenMP/threads within a node — dominate modern HPC: each node is a shared-memory island, nodes communicate via MPI. The programming implication: write two levels — an outer MPI decomposition and an inner thread-parallel kernel — rather than choosing one.
