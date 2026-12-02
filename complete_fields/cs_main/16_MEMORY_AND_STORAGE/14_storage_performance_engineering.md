---
id: memstor-014
title: Storage Performance Engineering
domain: memory_and_storage
subdomain: performance_engineering
abstract: Techniques for optimizing storage performance — I/O scheduling, queue depth, cache tuning, workload characterization, benchmarking ( fio, ioping), bottleneck analysis, and the interplay between storage, memory, and CPU in modern systems.
keywords: [storage performance, I/O scheduling, queue depth, fio, ioping, benchmarking, bottleneck, latency, throughput, IOPS]
agent: agent_systems
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Linux kernel documentation, block layer", "SNIA Performance Troubleshooting", "Google/Facebook storage performance papers", "Brendan Gregg, Systems Performance"]
evidence_class: widely_accepted_practice
related: ["memstor-001", "memstor-008", "memstor-011", "memstor-015"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/16_MEMORY_AND_STORAGE/14_storage_performance_engineering.md
document_type: document
last_reviewed: 2026-11-25
---

# Storage Performance Engineering


## 1. Introduction

Storage performance is the measure of how quickly and efficiently a storage system can read and write data. It's characterized by latency (time to complete an operation), throughput (data transferred per unit time), and IOPS (operations per second). Storage performance is a critical bottleneck for many workloads — databases, virtual machines, and data-intensive applications are often I/O-bound.

This treatise covers storage performance engineering: I/O scheduling, queue depth, cache tuning, workload characterization, benchmarking tools (fio, ioping), bottleneck analysis, and the interplay between storage, memory, and CPU. It builds on the storage technology and reliability treatises and complements the distributed storage treatise.

## 2. Performance Metrics

### 2.1 Latency

Latency is the time from issuing an I/O request to receiving the response. It's measured in microseconds (SSD) to milliseconds (HDD). Latency has several components:

- **Queueing delay**: time waiting in the I/O queue.
- **Service time**: time for the device to complete the operation.
- **Transfer time**: time to transfer the data.

### 2.2 Throughput

Throughput is the amount of data transferred per unit time (MB/s or GB/s). It's measured for sequential I/O (large blocks) and is the primary metric for streaming workloads.

### 2.3 IOPS

IOPS is the number of I/O operations per second. It's measured for random I/O (small blocks) and is the primary metric for transactional workloads (databases, VMs).

### 2.4 Relationships

IOPS = throughput / block size. For example, 1000 IOPS at 4 KB blocks = 4 MB/s throughput. For random I/O, IOPS is limited by device latency; for sequential I/O, throughput is limited by device bandwidth.

## 3. Workload Characterization

### 3.1 Random vs. sequential

**Sequential I/O**: accesses consecutive blocks. SSDs and HDDs perform well on sequential I/O (high throughput). Sequential I/O is typical for backups, media streaming, and large file copies.

**Random I/O**: accesses non-consecutive blocks. SSDs handle random I/O well (high IOPS); HDDs suffer (low IOPS due to seek time). Random I/O is typical for databases, VMs, and file systems.

### 3.2 Read vs. write

**Read-heavy**: more reads than writes. Caching and read-ahead help.

**Write-heavy**: more writes than reads. Write buffering, coalescing, and SSD endurance are critical.

**Mixed**: both reads and writes. Requires balancing read and write performance.

### 3.3 Block size

Small blocks (4 KB) maximize IOPS but reduce throughput; large blocks (1 MB) maximize throughput but reduce IOPS. The optimal block size depends on the workload and device.

## 4. I/O Scheduling and Queueing

### 4.1 I/O scheduler

The I/O scheduler orders pending I/O requests to optimize performance. Linux has several schedulers:

- **mq-deadline**: deadline-based, ensures fairness and prevents starvation.
- **kyber**: latency-oriented, targets specific latency goals.
- **bfq**: budget-based, for rotational devices.
- **none**: no scheduling (for fast devices like NVMe).

### 4.2 Queue depth

Queue depth is the number of pending I/O requests. Higher queue depth improves throughput (more parallelism) but increases latency (longer queues). The optimal queue depth depends on the device and workload.

### 4.3 I/O merging and coalescing

The I/O scheduler merges adjacent requests and coalesces small requests into larger ones. This reduces overhead and improves throughput.

## 5. Caching and Buffering

### 5.1 Page cache

The OS page cache caches file data in RAM, reducing disk I/O. For read-heavy workloads, a large page cache can eliminate most disk reads.

**Cache sizing**: the page cache uses available RAM automatically. For dedicated storage servers, you may want to reserve memory for cache (e.g., `vm.min_free_kbytes`).

### 5.2 Buffer cache

The buffer cache caches disk blocks (metadata and raw blocks). It's separate from the page cache but serves a similar purpose.

### 5.3 Application-level caching

Applications can implement their own caching (e.g., database buffer pools, CDN caches). This provides more control but requires application changes.

## 6. Benchmarking Tools

### 6.1 fio (Flexible I/O Tester)

fio is the standard tool for storage benchmarking. It can test random/sequential, read/write, block size, queue depth, and more.

**Example**: `fio --name=test --ioengine=libaio --iodepth=32 --rw=randread --bs=4k --size=1G --numjobs=4 --runtime=60`

### 6.2 ioping

ioping measures I/O latency by issuing single I/O requests and measuring response time. It's useful for quick latency tests.

### 6.3 Other tools

- **dd**: simple sequential I/O test.
- **hdparm**: disk performance test.
- **bonnie++**: filesystem benchmark.
- **iozone**: filesystem benchmark.

## 7. Bottleneck Analysis

### 7.1 Identifying bottlenecks

Use tools like `iostat`, `pidstat`, `blktrace`, and `perf` to identify bottlenecks:

- **CPU**: high CPU usage may indicate compression, encryption, or application overhead.
- **Memory**: insufficient memory may cause swapping or cache misses.
- **Storage**: high I/O wait time (`%iowait`) indicates storage bottleneck.
- **Network**: high network latency may indicate network storage bottleneck.

### 7.2 Common bottlenecks

**Random I/O on HDD**: seek time dominates. Solution: use SSD or RAID.

**Sequential I/O on SSD**: controller or interface limits throughput. Solution: use faster interface (NVMe) or more parallelism.

**Write-heavy workloads**: SSD wear, garbage collection, or write amplification. Solution: use enterprise SSD, over-provisioning, or different workload.

**Metadata-heavy workloads**: filesystem metadata operations dominate. Solution: use filesystem with efficient metadata (XFS, ZFS), or tune metadata caching.

## 8. Optimization Techniques

### 8.1 Workload tuning

**Align I/O**: align I/O requests to device boundaries (e.g., 4 KB for SSD, stripe size for RAID).

**Batch I/O**: use larger block sizes for sequential I/O, smaller for random.

**Async I/O**: use async I/O (libaio, io_uring) to overlap I/O with computation.

### 8.2 System tuning

**I/O scheduler**: choose appropriate scheduler (mq-deadline for mixed, none for NVMe).

**Queue depth**: tune queue depth for optimal throughput/latency trade-off.

**Cache tuning**: increase page cache size, use application-level caching.

**NUMA**: place data and processes on same NUMA node to reduce remote memory access.

## 9. Conclusion

Storage performance engineering requires understanding workload characteristics, device capabilities, and system architecture. The techniques described here — workload characterization, I/O scheduling, caching, benchmarking, and bottleneck analysis — provide the foundation for optimizing storage performance. As storage technologies evolve (NVMe, CXL, computational storage), performance engineering will remain a critical skill for systems designers and administrators.

## 10. A Queueing Model of Storage Latency

### 10.1 Little's Law

Queueing theory gives a precise vocabulary for the latency/throughput trade-off introduced in Section 2. **Little's Law** states that for any stable system, the average number of items in the system equals the arrival rate times the average time in the system:

$$L = \lambda W$$

where $L$ is the average number of requests in the system, $\lambda$ is the request arrival rate (requests per second), and $W$ is the average time a request spends in the system (latency). In the storage context, the "system" is the device plus its queues, so $W$ is end-to-end I/O latency and $\lambda$ is the achieved IOPS. Applying Little's Law to the device queue specifically:

$$N_{q} = \lambda \cdot W_{q}$$

where $N_q$ is the average queue depth (the number of requests waiting but not yet being served) and $W_q$ is the average queueing delay.

### 10.2 Why deeper queues raise latency

Suppose a device can serve $\mu$ requests per second at the device level and the system is saturated, so $\lambda \to \mu$. Every queued request adds one service time of delay to everything behind it. For a first-in-first-out (FIFO) device with service time $S = 1/\mu$ and queue depth $Q$, the last request in a full queue waits approximately

$$W_{q} \approx (Q-1)\,S$$

in the worst case, and $W_q \approx Q\,S/2$ on average under uniform arrival. This is why the same NVMe device can report 50 µs average latency at queue depth 1 but several hundred microseconds at queue depth 128: the device is the same, but the queue is longer. The total "latency budget" at full queue occupancy is $W = Q \cdot S + S$ — queueing delay dominates service time once $Q \gg 1$.

This has a direct practical consequence: **queue depth is a latency budget**, not a free performance knob. Depth exists to hide *service-time variance* (seek time on HDDs, GC pauses on SSDs, network jitter on remote storage). If the device's service time is already stable and short, the optimal depth is small — often 1 for latency-sensitive workloads, or exactly the number of hardware channels needed to keep all parallel units busy.

### 10.3 A worked example: queue depth and saturation

Consider an SSD with per-request service time $S = 100$ µs when accessed randomly with 4 KB blocks. Its maximum service rate is $\mu = 1/S = 10{,}000$ IOPS.

- At queue depth $Q = 1$: requests arrive, wait essentially zero time, and are served immediately. Achieved throughput $\approx 10{,}000$ IOPS; latency $\approx 100$ µs. The queue is never deeper than 1, so $W_q \approx 0$.
- At queue depth $Q = 32$: a benchmark like fio keeps 32 requests in flight, so the device queue typically holds ~31 waiting requests. Average queueing delay is roughly $W_q \approx 31 \times 100\,\text{µs}/2 \approx 1.55$ ms in a saturated FIFO system, plus the 100 µs service time — call it ~1.6 ms total latency — while throughput stays near 10,000 IOPS (the device cannot exceed $\mu$).
- The only way queue depth 32 produces *more* throughput than depth 1 is if the device has internal parallelism the single outstanding request cannot exploit: e.g., an SSD with 8 NAND channels needs roughly 8–16 outstanding requests to keep all channels busy, an HDD benefits from look-ahead across multiple pending sectors, and a remote/NFS client needs depth to cover network round-trip time. Beyond the parallelism saturation point, added depth buys throughput nothing and costs latency.

**Rule of thumb**: set queue depth to roughly the device's internal parallelism (SSD: a small multiple of channel count; HDD: a few dozen for elevator look-ahead; network storage: enough to cover RTT/service ratio), not to a maximum advertised by the benchmark.

### 10.4 Utilization and the knee of the curve

For an M/M/1-like approximation (arrivals Poisson, exponential service), average latency under utilization $\rho = \lambda/\mu$ is

$$W = \frac{S}{1 - \rho}$$

which explodes as $\rho \to 1$. Real devices are not exponential, but the qualitative lesson holds: latency degrades sharply as utilization approaches saturation. Operating a storage device above ~80–90% utilization produces disproportionate latency spikes, which is why capacity planning targets headroom rather than peak throughput. This is also why "the benchmark showed 500k IOPS" does not mean the production workload gets 500k IOPS: benchmarks run at 100% utilization by definition; production systems should run well below it.

## 11. Worked Examples of Metric Calculation

### 11.1 IOPS from throughput and block size

A database issues 8 KB random reads. A benchmark reports 2 GB/s aggregate throughput on random reads. Then

$$\text{IOPS} = \frac{\text{throughput}}{\text{block size}} = \frac{2 \times 2^{30}\ \text{B/s}}{8192\ \text{B}} \approx 262{,}144\ \text{IOPS}$$

The same device run with 4 KB blocks would show roughly half the IOPS if bandwidth-limited, or the same IOPS with half the throughput if latency-limited. Always record block size when quoting IOPS — an "IOPS" number without a block size is meaningless.

### 11.2 Converting device specs into a workload budget

A device datasheet advertises 1M random-read IOPS at QD32 and 3 GB/s sequential read. A workload mixes 70% 4 KB random reads and 30% 1 MB sequential writes. Rough service-time model:

- Random read: $S_{r} \approx QD / (\text{IOPS} \times \text{device count})$ per outstanding request — for a single device at QD32 and 1M IOPS, per-request service time is $32/10^6 = 32$ µs of queue-occupied time.
- Sequential write: $S_{s} \approx 1\,\text{MB} / 3\,\text{GB/s} \approx 333$ µs per request, but only if the write bandwidth budget is unconsumed by other traffic.

With a 60/40 read/write mix and write amplification of 2 (Section 9 of the SSD treatise), effective write bandwidth demand is doubled on the NAND side; the first thing to saturate is usually write bandwidth, not read IOPS, because writes also consume read-modify-write cycles.

### 11.3 fio output interpretation

A representative fio summary line for a 4 KB random read test on an NVMe SSD:

```
read: IOPS=812k, BW=3170MiB/s (3325MB/s)(60.1GiB/19356msec)
  lat (usec): min=2, max=412, avg=38.1, stdev=9.4
```

Interpretation checklist:

1. **Bandwidth vs. IOPS consistency**: $3170\ \text{MiB/s} / 4\ \text{KiB} \approx 810{,}000$ IOPS — consistent, so the run was bandwidth-limited at this block size. If the numbers don't multiply out, you likely mixed block sizes or hit a non-I/O bottleneck (e.g., CPU-bound generation).
2. **Latency vs. queue depth**: at $\text{iodepth}=32$ and 812k IOPS, average latency 38.1 µs implies roughly $L = \lambda W = 812{,}000 \times 38.1\,\mu\text{s} \approx 31$ requests in the system — exactly the queue depth. Little's Law confirmed: the device was saturated.
3. **Clamping (1% / 99% / max)**: fio reports `clat percentiles`. If p99 ≈ avg but max is 10×, look for GC pauses or thermal throttling; if p99 is already 5× avg, the device has high service-time variance and benefits from deeper queues.

## 12. Benchmark Design: Pseudocode and Common Pitfalls

### 12.1 A benchmark harness

A defensible storage benchmark follows this structure (pseudocode):

```
function benchmark(device, workload, duration):
    warmup(device, duration = min(10s, duration/10))   # populate caches, settle GC
    reset_counters(device)
    t0 = now()
    while now() - t0 < duration:
        issue workload according to its access pattern:
            for each request: pick offset (sequential | uniform-random |
                        zipf | gaussian around hot region)
            choose block size from workload distribution
            issue async I/O up to queue_depth
            collect completions, record (latency, bytes, op)
    stats = aggregate(completions)
    report: IOPS, bandwidth, avg/p50/p99/max latency,
            queue utilization, device utilization (from /sys or iostat)
```

Key details that separate a real benchmark from a toy one:

- **Working-set sizing**: the test file must exceed the device's internal cache and the host page cache, or you benchmark RAM, not storage. Rule of thumb: at least 2–4× the sum of (DRAM cacheable portion + device DRAM + over-provisioned area). fio's `--direct=1` bypasses the page cache; `--iodepth` and `--ioengine=io_uring`/`libaio` bypass the synchronous syscall path.
- **Steady state**: SSDs need time to reach steady-state performance after sustained writes (SLC cache fill, then TLC/QLC native speed, possibly worse). fio's `--ramp_time` or a separate preconditioning phase is essential; a 60-second test that ends while still in SLC-cache mode overstates sustained write performance by 3–10× on consumer drives.
- **Multiple jobs vs. single job**: `--numjobs=N` spawns N independent I/O threads. This models a multi-tenant or multi-process workload but can overstate performance if the test file is shared and requests collide; use separate files per job (`--filename_format`) for isolation.
- **Verify the path**: confirm you are benchmarking the intended device with `lsblk`, `/sys/block/<dev>/`, or fio's `--showcmd`; accidentally benchmarking the OS disk or a tmpfs mount invalidates everything downstream.

### 12.2 Pitfalls and counterexamples

- **Benchmarking with O_DIRECT but no fsync**: you measure the drive's volatile-write path, not durability. A write benchmark that never flushes can report numbers the device cannot sustain under `fdatasync` workloads.
- ** fio default iodepth=1**: without `--iodepth`, fio is a latency test, not a throughput test. Comparing a QD1 number to a vendor QD32 number is a category error.
- **ioping on a warm cache**: `ioping` uses buffered I/O by default on many versions; use `-direct` for raw device latency.
- **RAID controller cache effects**: benchmarking "through" a RAID controller measures the controller's DRAM cache until it fills. Precondition with writes larger than the cache, then measure.
- **Network filesystem variables**: NFS/SMB benchmarks conflate network, server, and client bottlenecks. Use `nfsiostat`/`mountstats` to separate client-side queueing from server service time.

## 13. Deep-Dive: I/O Submission Paths

### 13.1 The synchronous path

Traditional POSIX I/O (`read`/`write`/`pread`/`pwrite`) submits one request per syscall. Costs per request: syscall entry/exit (~0.5–2 µs), VFS/filesystem work, bio allocation, block-layer queueing. At QD1 this caps throughput near $1/S$ regardless of device speed — a 100 µs device tops out near 10k IOPS per thread. This is why single-threaded `dd` underreports NVMe capability.

### 13.2 libaio and io_uring

**libaio** (Linux native AIO) allows many outstanding requests per thread via `io_submit`/`io_getevents`. It removes the syscall-per-I/O bottleneck but still requires a syscall to harvest completions and has historically been limited to O_DIRECT file I/O.

**io_uring** (Linux 5.1+) is the modern path: a pair of shared-memory rings between user space and kernel. The submission queue (SQ) holds up to 4096 entries; the application writes SQEs and advances a tail pointer — often with **no syscall at all** for submission. The kernel's completion queue (CQ) delivers results via shared memory, and the application can sleep on a registered eventfd only when work is pending. Consequences for storage performance engineering:

- CPU cost per I/O drops roughly an order of magnitude versus libaio, so high-IOPS benchmarks become CPU-bound much later — useful when the device can do >1M IOPS.
- Fixed files/buffers can be registered once, eliminating per-I/O page pinning and copy overhead.
- Polling modes (`IORING_SETUP_IOPOLL`, SQPOLL) trade CPU for latency; IOPOLL busy-spins until a completion is ready, cutting tail latency at the cost of a core.
- io_uring is now the recommended engine for fio (`--ioengine=io_uring`), databases, and most high-performance storage clients.

### 13.3 NUMA and device locality

On multi-socket systems, an NVMe device is typically attached to one NUMA node. I/O submitted from a process on the *remote* node pays cross-socket latency on every queue and DMA path. Performance engineering practice:

1. Identify the device's NUMA node: `cat /sys/block/nvme0n1/device/numa_node`.
2. Pin the I/O-issuing threads to cores on that node (`numactl --cpunodebind`, `taskset`, or application CPU affinity).
3. Ensure the submitting process's memory (especially registered io_uring buffers) is allocated on the local node — use `numactl --membind` or hugepages allocated locally.
4. Measure the delta: remote-node submission typically costs tens of percent additional latency on queue-heavy workloads.

## 14. Scheduler Deep-Dive and Tuning Table

| Scheduler | Design goal | Best for | Notes |
|---|---|---|---|
| `none` | No reordering | Fast devices (NVMe), devices with own scheduling | Removes a layer of latency; default on modern kernels for NVMe |
| `mq-deadline` | Deadline fairness per direction | Rotational + mixed workloads | Two deadline queues (read/write); read expiry prioritized |
| `bfq` | Budget-fair, per-process | HDDs, desktop responsiveness | Divides device time into budgets; lowest throughput ceiling but best fairness/latency isolation |
| `kyber` | Latency-targeted | Latency-sensitive mixed I/O | Uses two latency thresholds to throttle queue depth dynamically |
| `mq-deadline` + tuned `read_expire`/`write_expire` | Tunable fairness | Databases wanting read priority | `/sys/block/*/queue/iosched/` exposes knobs |

Tuning levers worth knowing:

- `/sys/block/<dev>/queue/nr_requests`: maximum requests the block layer queues (default often 128–256). Raising it can help deep-queue devices; lowering it caps latency at the cost of throughput.
- `/sys/block/<dev>/queue/scheduler`: read/write scheduler names.
- `/sys/block/<dev>/queue/read_ahead_kb`: readahead size; increase for sequential workloads, decrease for random.
- `/sys/block/<dev>/queue/rotational`: must be set correctly — telling the kernel an SSD is rotational makes bfq/deadline behave as if seeks exist, degrading performance.
- NVMe-specific: `/sys/block/nvme*/queue/` exposes the same interface, plus `nvme` sysfs nodes for queue count and interrupt affinity.

### 14.1 Elevator seek simulation

The classic reason HDD schedulers exist is seek cost. A simplified cost model: each seek costs $t_{seek} \approx 5$–$12$ ms average, rotational latency adds up to one revolution (~4 ms at 7200 RPM → 8.3 ms average rotational wait), and transfer of a 4 KB block is negligible. Without reordering, 100 random requests cost $100 \times (t_{seek} + t_{rot}) \approx 1.2$ s. With an elevator that sorts requests by cylinder, consecutive requests on the same track cost only transfer time (~0.1 ms), so the same 100 requests might cost a handful of seeks plus transfers — an order-of-magnitude gain. This is also why `none` is fine for SSDs (no seek) but terrible for HDDs.

## 15. Exercises

1. **Little's Law check**: an fio run reports 400k IOPS at avg latency 50 µs with `iodepth=16`. What average number of requests should be in the system per Little's Law? Is the reported depth consistent?
2. **Queue depth trade-off**: you have a latency-sensitive key-value store (p99 target 500 µs) on an NVMe device with 20 µs service time. Estimate the largest queue depth that keeps average queueing delay under ~200 µs under FIFO assumptions.
3. **fio design**: write the fio command lines to (a) measure 4 KB random read IOPS at QD32 with io_uring, (b) measure 1 MB sequential write sustained throughput with direct I/O and a 120-second runtime after a 30-second ramp, bypassing page cache.
4. **Scheduler choice**: for each workload, pick a scheduler and justify: (a) single HDD running a database, (b) NVMe running a VM host with mixed read/write, (c) USB-attached HDD on a desktop.
5. **Counterexample**: explain why a benchmark reporting 800k IOPS on an SSD might still leave a production database slow. List at least three distinct causes.
6. **Derivation**: starting from $L = \lambda W$, derive the expression $W_q \approx Q S / 2$ for average queueing delay in a saturated FIFO queue and state the assumptions.
7. **NUMA**: given a 2-socket server where `nvme1n1` sits on node 1, describe the exact commands to pin a benchmark process and its memory to node 1, and explain what happens to DMA if you forget.

## 16. Further Reading

- Brendan Gregg, *Systems Performance: Enterprise and the Cloud* — the standard practical reference for the bottleneck-analysis workflow and USE Method.
- *Linux Kernel Documentation*, block layer and io_uring sections (`Documentation/block/`, `Documentation/io_uring.txt`) — authoritative scheduler and queue-depth details.
- SNIA Technical Work, *Solid State Storage Performance* tutorials and the *Storage Management Initiative* specifications — vendor-neutral performance terminology.
- Axboe, *Linux Block IO — Present and Future* and the io_uring documentation — for the submission-path internals summarized in Section 13.
- Kumar et al., papers on io_uring performance at high IOPS (e.g., FAST'19-era industry measurements) — for quantified syscall-overhead comparisons between libaio and io_uring.
- Menascé & Almeida, *Capacity Planning for Web Services* — queueing-theory treatment of utilization vs. latency applicable to storage tiers.
