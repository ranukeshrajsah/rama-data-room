---
id: os-008
title: Inter-Process Communication (IPC)
domain: operating_systems
subdomain: ipc
abstract: The mechanisms for communication between processes — pipes, FIFOs, message queues, shared memory, sockets, signals, and memory-mapped files — their semantics, performance characteristics, and use cases.
keywords: [IPC, pipe, FIFO, message queue, shared memory, socket, signal, mmap, anonymous pipe, named pipe]
agent: agent_systems
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Silberschatz, Galvin & Gagne, Operating System Concepts", "POSIX IPC standard", "Linux kernel documentation, ipc"]
evidence_class: widely_accepted_practice
related: ["os-003", "os-006", "os-016"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/17_OPERATING_SYSTEMS/08_ipc.md
document_type: document
last_reviewed: 2026-11-25
---

# Inter-Process Communication (IPC)

## 1. Introduction

Inter-process communication (IPC) is the exchange of data between processes. Processes are isolated (separate address spaces), so they need mechanisms to communicate: pipes, message queues, shared memory, sockets, signals, and memory-mapped files. IPC is essential for building complex systems: client-server architectures, parallel computing, and distributed systems all rely on IPC.

This treatise covers the major IPC mechanisms: their semantics, performance characteristics, and use cases. It builds on the processes and threads treatise and complements the synchronization primitives treatise.

## 2. IPC Mechanisms

### 2.1 Pipes

Pipes are unidirectional byte streams between processes. There are two types:

**Anonymous pipes**: created by `pipe()` on Unix/Linux. One end is for reading, the other for writing. Used for parent-child communication (e.g., shell pipelines).

**Named pipes (FIFOs)**: created by `mkfifo()` on Unix/Linux. They have a filesystem name and can be opened by any process. Used for communication between unrelated processes.

**Semantics**: pipes are byte streams — data is written and read as a sequence of bytes. Writes up to `PIPE_BUF` (typically 4096 bytes) are atomic; larger writes may interleave.

**Performance**: pipes use kernel buffers (typically 64 KB). Writes block when the buffer is full; reads block when the buffer is empty.

### 2.2 Message Queues

Message queues are structured IPC: messages have a type and a body. Processes send messages to a queue and receive messages from it. Messages are received in FIFO order within each type.

**Operations**:
- `msgget()`: create or get a message queue.
- `msgsnd()`: send a message.
- `msgrcv()`: receive a message (can filter by type).

**Advantages**: structured messages, type-based filtering, persistent (survive process termination).
**Disadvantages**: limited message size, queue size limits, not suitable for high-throughput.

### 2.3 Shared Memory

Shared memory allows processes to share a region of memory. It's the fastest IPC mechanism: no data copying, direct memory access. But it requires synchronization (mutexes, semaphores) to avoid race conditions.

**Operations**:
- `shmget()`: create or get a shared memory segment.
- `shmat()`: attach the segment to the process's address space.
- `shmdt()`: detach the segment.
- `shmctl()`: control the segment (delete, get info).

**Use cases**: high-performance IPC (databases, scientific computing), shared data structures.

**Synchronization**: shared memory doesn't provide synchronization — processes must use mutexes, semaphores, or other primitives to coordinate access.

### 2.4 Sockets

Sockets are bidirectional communication endpoints. They can be used for local (Unix domain) or network (TCP/UDP) communication.

**Types**:
- **Unix domain sockets**: local IPC, faster than network sockets.
- **TCP sockets**: reliable, connection-oriented, stream-based.
- **UDP sockets**: unreliable, connectionless, datagram-based.

**Advantages**: standard API, works locally and remotely, supports multiple protocols.
**Disadvantages**: overhead for local communication (vs. shared memory).

### 2.5 Signals

Signals are asynchronous notifications sent to processes. They can be used for simple IPC (e.g., `SIGUSR1`, `SIGUSR2`) or for error handling (e.g., `SIGSEGV`, `SIGPIPE`).

**Limitations**: signals carry minimal information (just the signal number), can't queue (multiple signals of same type may be lost), and can't be used for bulk data transfer.

### 2.6 Memory-Mapped Files

Memory-mapped files allow processes to access file contents as if they were memory. The file is mapped into the process's address space; reads/writes to the mapped region are reflected in the file.

**Advantages**: efficient for large files, shared memory between processes, persistent data.
**Disadvantages**: requires file I/O for page faults, not suitable for ephemeral data.

## 3. IPC Performance

### 3.1 Performance comparison

| Mechanism | Latency | Throughput | Complexity |
|---|---|---|---|
| Pipes | ~1–10 µs | ~100 MB/s | Low |
| Message queues | ~1–10 µs | ~50 MB/s | Medium |
| Shared memory | ~0.1–1 µs | ~1 GB/s | High (needs sync) |
| Sockets (Unix) | ~1–5 µs | ~200 MB/s | Medium |
| Sockets (TCP) | ~10–100 µs | ~1 GB/s | Medium |
| Signals | ~1–10 µs | N/A (minimal data) | Low |
| mmap files | ~0.1–1 µs | ~500 MB/s | Medium |

### 3.2 Shared memory is fastest

Shared memory is the fastest IPC: no data copying, direct memory access. But it requires synchronization and careful memory management.

### 3.3 Pipes and sockets are simpler

Pipes and sockets are simpler to use but have higher overhead (data copying, kernel involvement). They're suitable for moderate-throughput communication.

## 4. IPC in Practice

### 4.1 Client-server

Client-server architectures use IPC for request-response communication. Sockets are common for network clients; pipes or shared memory for local clients.

### 4.2 Parallel computing

Parallel programs use shared memory for shared data and message passing for coordination. MPI (Message Passing Interface) is the standard for distributed memory parallelism.

### 4.3 Shell pipelines

Shell pipelines use pipes to connect commands: `ls | grep foo | wc -l`. Each command runs in a separate process, connected by pipes.

### 4.4 Database IPC

Databases use shared memory for shared buffer pools and message queues for inter-process communication.

## 5. IPC Security

### 5.1 Access control

IPC mechanisms have access control: pipes and FIFOs have filesystem permissions; message queues and shared memory have owner/group permissions; sockets have network permissions.

### 5.2 Sandboxing

Modern OSes sandbox processes to limit IPC access. For example, Android apps can't access other apps' shared memory or sockets without permission.

### 5.3 IPC vulnerabilities

IPC vulnerabilities include:
- **Race conditions**: unsynchronized access to shared memory.
- **Buffer overflows**: writing past the end of a shared buffer.
- **Privilege escalation**: exploiting IPC to gain elevated privileges.

## 6. Conclusion

IPC is essential for building complex systems: client-server architectures, parallel computing, and distributed systems all rely on IPC. Understanding the different IPC mechanisms, their performance characteristics, and their security implications is critical for systems programming and distributed systems design. The treatises that follow examine memory management, file systems, and other OS components in detail.

## 7. Pipes in Depth: Mechanics and Semantics

### 7.1 The pipe buffer

An anonymous pipe is a kernel object consisting of a circular buffer (default 64 KiB on Linux, tunable via `fcntl(F_SETPIPE_SZ)` up to `/proc/sys/fs/pipe-max-size`) and two file descriptors: a read end and a write end. Data written to the write end is appended to the buffer; `read` consumes from the head. The buffer decouples producer and consumer rates up to its capacity — a writer can run ahead by up to 64 KiB before blocking.

Semantics worth internalizing:

- **Byte stream, not messages**: there are no record boundaries. A writer's 10-byte write followed by a 5-byte write may be read as a single 15-byte read or two reads — the reader cannot tell. This is unlike message queues, which preserve message boundaries.
- **Atomicity threshold**: writes of up to `PIPE_BUF` (4 KiB on Linux, guaranteed by POSIX) are atomic — they will not interleave with other writers. Writes larger than `PIPE_BUF` may interleave with concurrent writers, so protocols built on pipes must either keep messages small or serialize writes with a lock.
- **Blocking behavior**: `write` blocks when the buffer is full; `read` blocks when empty. Both return 0/`EAGAIN` at EOF/`O_NONBLOCK`. `O_NONBLOCK` makes I/O non-blocking but can cause partial reads — readers must loop.
- **EOF propagation**: when all write ends are closed, `read` returns 0 (EOF). This is how pipelines terminate: `ls | grep foo` — when `ls` exits and closes its stdout, `grep` sees EOF and finishes.

### 7.2 Shell pipeline trace

For `ls -l | grep foo | wc -l`, the shell performs:

1. `pipe(p1)` → creates pipe 1; `pipe(p2)` → creates pipe 2.
2. `fork()` → child 1 (`ls`); `dup2(p1[1], 1)` redirects stdout to pipe 1's write end; `close` unused ends; `exec("ls")`.
3. `fork()` → child 2 (`grep`); `dup2(p1[0], 0)` stdin from pipe 1 read end; `dup2(p2[1], 1)` stdout to pipe 2 write end; `exec("grep")`.
4. `fork()` → child 3 (`wc`); `dup2(p2[0], 0)`; `exec("wc")`.
5. Shell closes its copies of all pipe ends and `waitpid`s the children.

Each stage runs concurrently, and the kernel buffers smooth out rate differences — `ls` can dump output faster than `wc` consumes, up to pipe capacity. If a middle stage dies (e.g., `grep` crashes), the next stage sees EOF and exits, and the previous stage gets `SIGPIPE` on its next write — the default action terminates it. This SIGPIPE propagation is why `yes | head -1` terminates cleanly rather than leaving `yes` running forever.

## 8. Shared Memory: A Complete Example

Shared memory is the fastest local IPC but requires explicit synchronization. Here is a minimal producer–consumer over POSIX shared memory:

```c
#include <sys/mman.h>
#include <sys/stat.h>
#include <fcntl.h>
#include <unistd.h>
#include <semaphore.h>
#include <string.h>
#include <stdio.h>

struct shmbuf {
    sem_t mutex, full, empty;
    char data[256];
};

int main() {
    int fd = shm_open("/demo", O_CREAT | O_RDWR, 0666);
    ftruncate(fd, sizeof(struct shmbuf));
    struct shmbuf *buf = mmap(NULL, sizeof(*buf),
                              PROT_READ | PROT_WRITE, MAP_SHARED, fd, 0);

    sem_init(&buf->mutex, 1, 1);   // pshared=1: works across processes
    sem_init(&buf->full, 1, 0);
    sem_init(&buf->empty, 1, 1);   // one slot

    if (fork() == 0) {             // child: consumer
        for (;;) {
            sem_wait(&buf->full);
            sem_wait(&buf->mutex);
            puts(buf->data);       // consume
            sem_post(&buf->mutex);
            sem_post(&buf->empty);
        }
    } else {                       // parent: producer
        for (int i = 0; i < 5; i++) {
            sem_wait(&buf->empty);
            sem_wait(&buf->mutex);
            snprintf(buf->data, sizeof buf->data, "msg %d", i);
            sem_post(&buf->mutex);
            sem_post(&buf->full);
        }
        sleep(1);
    }
    // cleanup: munmap, shm_unlink, sem_destroy
}
```

Two details are easy to miss: semaphores must be initialized with `pshared=1` to work across `fork`/`exec` boundaries (a process-shared semaphore lives in the shared memory itself, not in process-private state), and `shm_open` objects persist until `shm_unlink` — they survive process death, which is both a feature (persistent IPC) and a leak hazard (orphaned segments accumulate; `ipcs`/`ipcrm` manage them).

## 9. Sockets: Local and Network IPC

Unix-domain sockets (`AF_UNIX`) provide socket semantics without network overhead — the same `socket`/`bind`/`listen`/`accept`/`send`/`recv` API, but data stays in kernel buffers on the local machine. They are the standard mechanism for client–server IPC on Linux (e.g., systemd's private sockets, Docker's `/var/run/docker.sock`).

`socketpair()` creates a connected pair of Unix sockets — the socket equivalent of `pipe()`, but bidirectional:

```c
int sv[2];
socketpair(AF_UNIX, SOCK_STREAM, 0, sv);
// write(sv[0], ...); read(sv[1], ...) works both directions
```

Network sockets (TCP/UDP over `AF_INET`/`AF_INET6`) use the same API but traverse the full network stack — routing, checksums, possibly encryption (TLS). For local communication they are strictly worse than Unix sockets or shared memory; they exist for remote peers.

### 9.1 File-descriptor passing

Unix sockets support a unique capability: passing an open file descriptor from one process to another via `sendmsg`/`recvmsg` with `SCM_RIGHTS` ancillary data. The kernel doesn't copy the file's contents — it transfers a *reference* to the same open file description. This is how privileged daemons hand connections to unprivileged workers: systemd passes accepted sockets to service processes; container runtimes pass namespace FDs. It is also a security boundary — whoever receives the FD gets the same access rights the sender had, so FD passing must be treated as a capability grant.

## 10. Signals: The Minimal IPC

Signals carry almost no data — just a signal number (and sometimes a `siginfo_t` with sender PID and a user value via `sigqueue`). They are appropriate for:

- **Event notification**: `SIGCHLD` when a child exits; `SIGURG` for out-of-band socket data.
- **Control**: `SIGTERM`/`SIGKILL` for termination; `SIGSTOP`/`SIGCONT` for job control.
- **User-defined events**: `SIGUSR1`/`SIGUSR2` as application-specific interrupts.

They are inappropriate for data transfer because (a) standard signals don't queue — multiple pending instances of the same signal collapse into one; (b) delivery timing is asynchronous and can interrupt any code; (c) only `sig_atomic_t` operations are safe in handlers. Real-time signals (`SIGRTMIN`–`SIGRTMAX`) queue properly and carry a `sigval`, making them suitable for lightweight notification — but still not bulk data.

## 11. Memory-Mapped Files in Depth

`mmap` maps a file (or anonymous region) into the process's address space. Page faults drive the actual I/O: reading a mapped page that isn't resident triggers a fault, the kernel reads the file block into the page cache, and the access completes transparently. This gives several IPC-relevant properties:

- **Shared mapping** (`MAP_SHARED`): writes are visible to other processes mapping the same file and are (eventually) written back to the file. Two processes can share a data structure through a file-backed mapping with no copy.
- **Private mapping** (`MAP_PRIVATE`): copy-on-write — writes are private to the process.
- **Anonymous mapping** (`MAP_ANONYMOUS`): shared memory without a filesystem object — the basis of `shm_open`-free shared memory (`memfd_create` on Linux).

The trade-off versus pipes/sockets: mmap gives zero-copy access but requires page-fault handling for cold pages (a major fault costs a disk read) and demands explicit synchronization just like shared memory. It excels for large, structured, randomly-accessed data — databases, graphics buffers, shared-memory databases — and poorly for small, sequential, message-oriented traffic.

## 12. Choosing an IPC Mechanism

| Requirement | Best mechanism | Why |
|---|---|---|
| Parent→child byte stream, simple | Pipe | Minimal API, shell-native |
| Bidirectional local request/response | Unix socket | Stream semantics, FD passing, auth via peer credentials |
| Maximum throughput, shared data | Shared memory / mmap | Zero-copy, but needs explicit sync |
| Structured messages with types | Message queue | Type filtering, persistence |
| Cross-machine | TCP/UDP socket | Only option for remote peers |
| One-way async notification | Signal (or eventfd on Linux) | Minimal overhead, no data |
| Large file as shared state | mmap | Page-cache-backed, persistent |

A frequent design error is using sockets where shared memory suffices (paying copy overhead for data that could be shared), or using shared memory where sockets suffice (paying synchronization complexity for data that could be copied cheaply). The rule of thumb: if the data is large and accessed frequently by both parties, share it; if it's small and passed once, send it.

## 13. IPC Security and the Confused-Deputy Problem

IPC endpoints are security boundaries. Relevant concerns:

- **Authentication**: Unix sockets can query peer credentials (`SO_PEERCRED` / `getpeereid`) to learn the peer's PID and UID — the basis of daemon access control.
- **Authorization**: filesystem permissions on FIFOs, `shm_open` modes, and socket file permissions all gate access.
- **Confused deputy**: a privileged process that performs IPC on behalf of unprivileged clients can be tricked into acting on attacker-controlled requests. Mitigations: check peer credentials, validate all inputs, and avoid passing capabilities (like FD rights) to untrusted peers.
- **Side channels**: shared memory timing, pipe buffer occupancy, and signal delivery latency can leak information across security boundaries — relevant in multi-tenant systems.

## 14. Performance Measurement Methodology

Comparing IPC mechanisms fairly requires care:

- **Latency**: measure round-trip time for a fixed-size message (e.g., 64 bytes) over many iterations; report median and tail (p99), not just mean — scheduling jitter dominates the tail.
- **Throughput**: stream messages as fast as possible for a fixed duration; measure bytes/sec. For shared memory, the bottleneck shifts to synchronization cost, not copying.
- **Control for page faults**: warm up the buffers first — cold shared-memory pages fault on first touch, which can dominate short benchmarks.
- **Control for scheduling**: pin producer and consumer to the same CPU (or different CPUs) deliberately; results differ by an order of magnitude.

Typical findings on modern hardware: shared memory + a well-designed semaphore or atomic flag achieves sub-microsecond latency; pipes and Unix sockets land in the low-microsecond range; message queues are slower due to kernel-side message copying; TCP loopback is the slowest local option because it traverses the full network stack. These numbers are workload- and kernel-dependent — measure on your target, not from a table.

### 14.1 A Worked Sizing Example

Suppose a logging pipeline uses a pipe between producer and consumer on the same machine. The producer emits 10,000 log lines/sec averaging 200 bytes each (2 MB/s). The pipe buffer is 64 KiB. If the consumer stalls for 50 ms (e.g., a disk flush), the producer can buffer 64 KiB = ~320 lines before blocking — roughly 32 ms of production at the given rate. Beyond that, the producer blocks, applying backpressure. If the design instead used an unbounded queue in shared memory, memory usage would grow without bound during consumer stalls — demonstrating why bounded IPC channels are a feature: they make overload visible and controllable rather than silently accumulating.

### 14.2 IPC and the File Descriptor Table

Every IPC mechanism ultimately rides on file descriptors or equivalent kernel handles. `pipe()` returns two FDs; `socket()` returns one; `shm_open` returns an FD that backs the mapping; message queues use IPC identifiers rather than FDs but occupy the same kernel namespace. This has two practical consequences. First, `fork`/`exec` semantics apply uniformly: FDs without `FD_CLOEXEC` survive `exec`, which is how daemons pass sockets to children — and also how accidental FD leaks propagate (a server that doesn't close its listen socket in a `fork`ed child accumulates phantom listeners). Second, `select`/`poll`/`epoll` treat all these FDs uniformly, which is why event loops can multiplex pipes, sockets, and mmap-backed FDs in one `epoll` set.

## 15. Exercises

1. **Trace.** Write the shell commands and `strace` output you would expect for `echo hi | tr a-z A-Z`. Identify every `pipe`, `fork`, `dup2`, and `execve`.

2. **Implement.** Extend the shared-memory example to a bounded buffer of 8 slots with proper producer/consumer synchronization. Verify it under `stress`.

3. **Analyze.** Why does `yes | head -1` terminate? Trace the SIGPIPE propagation step by step.

4. **Design.** A daemon must accept connections and hand them to worker processes. Compare FD passing via Unix sockets vs. having workers accept directly. What are the security implications of each?

5. **Measure.** Benchmark round-trip latency for pipe, Unix socket, and shared-memory+semaphore IPC on your machine. Plot or tabulate the results and explain the differences.

## 16. Further Reading

- Silberschatz, Galvin & Gagne, *Operating System Concepts*, IPC chapter.
- Stevens, *Advanced Programming in the UNIX Environment*, IPC chapters — the definitive reference.
- POSIX.1-2017: `shm_open`, `mq_open`, `pthread` IPC sections.
- Linux `ipc(7)`, `pipe(7)`, `unix(7)`, `socket(7)` man pages.
- `memfd_create(2)` for anonymous shared memory without filesystem objects.
