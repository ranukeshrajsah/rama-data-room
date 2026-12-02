---
id: os-001
title: Operating System Foundations
domain: operating_systems
subdomain: os_foundations
abstract: The fundamental concepts of operating systems — the OS as resource manager and extended machine, processes and threads, memory management, file systems, device drivers, security, and the evolution from batch systems to modern general-purpose and specialized OSes.
keywords: [operating system, kernel, process, thread, memory management, file system, driver, resource management, batch system, time-sharing]
agent: agent_systems
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Silberschatz, Galvin & Gagne, Operating System Concepts", "Tanenbaum, Modern Operating Systems", "Rosenblum & Ousterhout — The Design and Implementation of a Log-Structured File System"]
evidence_class: widely_accepted_practice
related: ["os-002", "os-003", "os-009", "os-010", "os-013"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/17_OPERATING_SYSTEMS/01_os_foundations.md
document_type: document
last_reviewed: 2026-11-25
---

# Operating System Foundations

## 1. Introduction

An operating system (OS) is the software layer that manages computer hardware and provides services to applications. It sits between the hardware and the software, abstracting hardware complexity and providing a consistent, secure, and efficient environment for programs to run. Every modern computer — from smartphones to supercomputers — runs an operating system.

This treatise covers the fundamental concepts of operating systems: their role as resource managers and extended machines, the core abstractions they provide (processes, memory, files, devices), and the evolution from early batch systems to modern general-purpose and specialized OSes. It builds on the memory hierarchy and storage treatises and sets the stage for the detailed treatises on processes, scheduling, synchronization, and other OS topics.

## 2. What is an Operating System?

### 2.1 The resource manager view

From one perspective, an OS is a *resource manager*: it allocates CPU time, memory, storage, and I/O devices among competing processes. It must decide who gets what, when, and for how long, balancing efficiency (maximize utilization) with fairness (prevent starvation) and responsiveness (minimize latency).

### 2.2 The extended machine view

From another perspective, an OS is an *extended machine*: it provides a virtual machine abstraction that hides hardware complexity. Programs see a simple, consistent interface (system calls) rather than raw hardware. This abstraction makes programming easier and more portable.

### 2.3 The kernel

The *kernel* is the core of the OS — the part that runs in privileged mode and has direct access to hardware. It provides the fundamental services: process management, memory management, I/O management, and inter-process communication. Everything else (shells, GUIs, system utilities) runs as applications on top of the kernel.

## 3. Core Abstractions

### 3.1 Processes and threads

A *process* is an instance of a running program: it has its own address space, resources, and state. A *thread* is a lightweight unit of execution within a process; threads share the process's address space but have their own stack and registers. Processes provide isolation; threads provide concurrency.

### 3.2 Memory

The OS manages memory through *virtual memory*: each process gets a private, contiguous address space, and the OS maps virtual addresses to physical memory. This provides isolation, protection, and the ability to run programs larger than physical memory.

### 3.3 Files

The OS provides a *file system* abstraction: files are sequences of bytes with names, stored on storage devices. The file system provides a hierarchical namespace, access control, and operations (create, read, write, delete, rename). Files can represent anything: documents, devices, pipes, sockets.

### 3.4 Devices

The OS manages hardware devices through *device drivers*: software that translates OS requests into device-specific commands. Drivers handle interrupts, DMA, and device-specific protocols. The OS provides a uniform interface (read, write, ioctl) regardless of the underlying device.

## 4. OS Services

### 4.1 Process management

The OS creates, schedules, and terminates processes. It provides synchronization primitives (mutexes, semaphores) for coordinating concurrent processes and IPC mechanisms (pipes, sockets, shared memory) for communication.

### 4.2 Memory management

The OS allocates memory to processes, manages virtual memory, handles page faults, and reclaims memory. It provides memory protection (preventing one process from accessing another's memory) and shared memory (allowing processes to share data).

### 4.3 File system

The OS provides file operations (open, read, write, close, delete), directory operations (mkdir, rmdir, readdir), and permission management. It caches file data in memory for performance and ensures data integrity through journaling or other mechanisms.

### 4.4 I/O management

The OS manages I/O through device drivers and interrupt handlers. It provides buffering (caching I/O data), scheduling (ordering I/O requests), and error handling.

### 4.5 Security

The OS provides authentication (verifying user identity), authorization (controlling access to resources), and auditing (logging security-relevant events). It enforces separation between user and kernel mode and protects against malicious software.

## 5. OS Evolution

### 5.1 Batch systems (1950s–1960s)

Early systems ran jobs in batch: programs were submitted, queued, and executed one at a time. No interaction during execution. Inefficient (CPU idle during I/O) but simple.

### 5.2 Time-sharing systems (1960s–1970s)

Time-sharing allowed multiple users to interact with the system simultaneously by switching between processes rapidly. This required multiprogramming (multiple processes in memory) and scheduling (deciding which process runs when). CTSS (Compatible Time-Sharing System) and Multics were early examples.

### 5.3 Personal computers (1980s)

Personal computers brought computing to individuals. MS-DOS, Mac OS, and early Windows were single-user, single-tasking OSes. They were simpler than time-sharing systems but lacked multitasking and memory protection.

### 5.4 Modern OSes (1990s–present)

Modern OSes (Windows NT, Linux, macOS) are multitasking, multi-user, and networked. They provide virtual memory, preemptive scheduling, protected memory, and a rich set of services. They're designed for general-purpose computing, servers, and embedded systems.

### 5.5 Specialized OSes

Specialized OSes are optimized for specific domains:

- **Real-time OSes (RTOS)**: for embedded systems requiring deterministic timing (VxWorks, QNX, FreeRTOS).
- **Mobile OSes**: for smartphones and tablets (Android, iOS).
- **Distributed OSes**: for clusters and grids (Amoeba, Plan 9, Sprite).
- **Research OSes**: for exploring new ideas (exokernel, microkernel, unikernel).

## 6. OS Architecture

### 6.1 Monolithic kernel

The kernel is a single large program containing all OS services. Examples: Linux, FreeBSD, Windows NT. Advantages: simple, fast (no IPC overhead). Disadvantages: large, hard to maintain, single point of failure.

### 6.2 Microkernel

The kernel contains only essential services (scheduling, IPC, memory management); other services run as user-space processes. Examples: Mach, L4, seL4. Advantages: small, modular, fault-tolerant. Disadvantages: IPC overhead, complexity.

### 6.3 Hybrid kernel

Combines monolithic and microkernel approaches. Examples: Windows NT (monolithic with some microkernel features), XNU (macOS/iOS). Balances performance and modularity.

### 6.4 Exokernel

The kernel provides only minimal abstractions (resource allocation); applications implement their own abstractions. Example: MIT Exokernel. Advantages: flexibility, performance. Disadvantages: complexity, security.

## 7. Key Concepts

### 7.1 User mode vs. kernel mode

The CPU has privilege levels: user mode (restricted, can't access hardware directly) and kernel mode (privileged, can access all hardware). System calls transition from user to kernel mode; interrupts and exceptions can also transition.

### 7.2 System calls

System calls are the interface between user programs and the kernel. They provide access to OS services (read, write, open, close, fork, exec, etc.). They're implemented as software interrupts or special instructions.

### 7.3 Interrupts

Interrupts are signals from hardware (devices, timers) or software that pause the current execution and transfer control to the OS. They allow the OS to respond to events (I/O completion, timer tick) without polling.

### 7.4 Context switching

Context switching saves the state of the current process (registers, program counter, stack pointer) and restores the state of the next process. It allows the OS to switch between processes, giving the illusion of concurrent execution.

## 8. Conclusion

Operating systems are the foundation of modern computing, providing the abstractions and services that make programming possible. Understanding OS fundamentals — processes, memory, files, devices, security — is essential for systems programming, performance tuning, and security analysis. The treatises that follow examine each component in detail: processes and threads, scheduling, synchronization, memory management, file systems, drivers, I/O, interrupts, system calls, protection, virtualization, containers, RTOS, distributed OS, and OS families.

## 9. The Program–Process–Processor Pipeline

It is worth being precise about three terms that are often conflated: a *program* is a passive artifact (an executable file on disk), a *process* is a dynamic instance of that program in execution, and the *processor* is the hardware that executes instructions. The OS mediates the transition from program to process.

### 9.1 From file to process

When a user (or another process) asks the OS to run a program, the OS performs a sequence of steps:

1. **Locate and validate** the executable file: check that it exists, has execute permission, and has a recognized format (ELF on Linux, Mach-O on macOS, PE on Windows).
2. **Create a process**: allocate a process control block (PCB), assign a process ID, and set up initial scheduling metadata (priority, owner, resource limits).
3. **Build the address space**: map the program's code and data segments, set up the stack, and establish the virtual memory layout (heap, libraries, stack, guard pages).
4. **Initialize state**: load the dynamic linker, populate registers with initial values (typically the entry point address), and set the program counter to the entry point.
5. **Schedule**: place the new process on the ready queue; when the scheduler selects it, it begins execution in user mode.

On Unix-like systems this sequence is exposed to programmers as two separate operations: `fork()` duplicates the calling process, and `exec()` replaces the child's address space with a new program image. The shell uses this pair constantly: for every external command it `fork()`s a child and the child immediately calls `execve("/bin/ls", ...)`. The two-step design is historical — early systems lacked `exec` — but it remains powerful because it lets the parent prepare the child (redirecting file descriptors, setting environment variables, arranging pipes) before the program image is loaded.

### 9.2 Why the distinction matters

A single program file can correspond to many concurrent processes. `ls` running in one terminal and `ls` running in another are two processes sharing one program image — though the OS typically shares the read-only code pages between them via the page cache, each process gets its own writable data, stack, and heap. This is why two `vim` processes editing the same file do not corrupt each other, and why killing one process does not affect the other.

## 10. The Layered View of a System

A useful mental model stacks the software in layers:

```
┌─────────────────────────────────────────┐
│  Applications (browser, shell, games)   │
├─────────────────────────────────────────┤
│  Libraries (libc, OpenSSL, Qt)          │
├─────────────────────────────────────────┤
│  System call interface (POSIX, Win32)   │
├─────────────────────────────────────────┤
│  Kernel (scheduler, MM, FS, drivers)    │
├─────────────────────────────────────────┤
│  Firmware / bootloader                  │
├─────────────────────────────────────────┤
│  Hardware (CPU, memory, devices)        │
└─────────────────────────────────────────┘
```

Each layer may only depend on the layer below it. This discipline is what makes the system debuggable: a bug in a library cannot corrupt kernel state, because the library can only influence the kernel through well-defined system calls, and the kernel validates every call. The boundary between user mode and kernel mode is the enforcement mechanism — a library bug that writes through a wild pointer crashes the library's process, not the machine, because user-mode memory accesses are bounds-checked by the hardware's paging unit.

### 10.1 The bootstrap problem

Every OS faces a chicken-and-egg problem: the OS needs the CPU, memory, and storage to run, but the CPU needs software loaded before it can do anything useful. The resolution is a chain of increasingly capable loaders:

- **Firmware** (UEFI or legacy BIOS) performs power-on self-test, discovers hardware, and loads a bootloader from a known location.
- **The bootloader** (GRUB, Windows Boot Manager, iBoot) locates the kernel image, loads it into memory, sets up minimal page tables, and jumps to the kernel's entry point.
- **The kernel** initializes its subsystems (interrupt controllers, memory manager, scheduler, drivers), mounts the root filesystem, and launches the first user-space process — traditionally `init` (PID 1) on Unix or the Session Manager on Windows.
- **The init process** brings up services according to a configuration (systemd units, launchd plists, Windows services), eventually presenting a login prompt or graphical shell.

This chain is worth understanding because many "the OS won't boot" failures are actually failures in one specific link — a corrupted bootloader, a missing kernel module for the root filesystem, or a bad init configuration.

## 11. Formalizing the Resource Manager View

The resource-manager perspective can be made precise. Let $R = \{r_1, \dots, r_m\}$ be the set of resource types (CPU cores, memory pages, disk blocks, device handles), where each $r_i$ has capacity $C_i$. A set of $n$ processes $P = \{p_1, \dots, p_n\}$ each has a demand vector $D_j = (d_{j1}, \dots, d_{jm})$ describing how much of each resource it needs, and a current allocation vector $A_j$. The OS must produce an allocation over time such that:

- **Safety**: allocations never exceed capacities ($\sum_j a_{ji} \le C_i$ for all $i$).
- **Liveness**: every process eventually completes (no starvation).
- **Efficiency**: utilization is high — resources are rarely idle when work is pending.

The tension among these objectives is the whole subject of OS design. Maximizing utilization pushes toward long time slices and batching; minimizing response time pushes toward frequent preemption and prioritization of interactive work. No single policy is optimal for all workloads, which is why real systems expose tunables (scheduler classes, nice values, cgroup CPU shares) and why different OS families make different trade-offs.

A useful exercise in reasoning about this model is to consider a single CPU and two processes, each wanting 100% of the CPU. Any fair scheduler must divide time between them, so each observes roughly 50% utilization and a response latency equal to the other's time slice. Adding a second CPU changes the geometry: with two cores, each process can run at 100% simultaneously, provided memory bandwidth and cache contention do not become the new bottleneck — an example of Amdahl's law in action.

## 12. Privilege, Protection, and the Secure-Computing Base

The OS's authority derives entirely from the hardware privilege mechanism. In a typical design there are (at least) two privilege levels: a restricted *user mode* in which applications run, and a privileged *kernel mode* in which the OS runs with unrestricted access to memory-mapped I/O, control registers, and all physical memory. Transitions from user to kernel happen only through well-defined gates: system calls (deliberate requests for service), interrupts (asynchronous device events), and exceptions (synchronous faults such as division by zero or an illegal instruction).

The set of code that executes in kernel mode constitutes the *trusted computing base* (TCB) in the classic sense: a vulnerability anywhere in the TCB can compromise the entire machine. This is why modern OSes work to shrink the kernel's attack surface — moving drivers and services into user space where possible (a microkernel strategy), validating all inputs at the system-call boundary, and applying techniques like kernel address-space layout randomization, control-flow integrity, and supervisor-mode access prevention. The formal verification of a microkernel like seL4 represents the extreme of this philosophy: the kernel's C implementation was proved to refine a high-level specification, giving a machine-checked argument that the TCB behaves exactly as intended.

### 12.1 Least privilege in practice

Modern systems apply least privilege at several granularities:

- **Process level**: each process runs under a user identity; file and device permissions restrict what it can touch.
- **System-call level**: a process can request specific operations but cannot bypass the kernel's checks.
- **Driver level**: even kernel-mode drivers may be restricted by IOMMU configurations that limit which physical memory and devices they can reach.
- **Container level**: OS-level virtualization (namespaces, cgroups) restricts what a containerized workload can see and use.

## 13. Performance: Where OS Overhead Comes From

Every abstraction the OS provides has a cost, and understanding the cost model is essential for performance engineering:

- **System calls** cost roughly hundreds of nanoseconds to a few microseconds, dominated by the privilege transition (which flushes or tags pipeline state) and the kernel's argument validation and dispatch.
- **Context switches** cost microseconds, dominated by TLB effects and cache pollution (see the context-switching treatise).
- **Page faults** cost microseconds to milliseconds: a minor fault (mapping an already-present page) is cheap, while a major fault (reading from disk) costs a storage round-trip.
- **Interrupt handling** adds latency to whatever was running; high-frequency interrupts (e.g., network cards at line rate) can consume significant CPU.
- **Lock contention** in kernel subsystems can serialize otherwise parallel work.

A classic result worth internalizing: doubling a workload's system-call rate can halve its effective throughput if the kernel becomes the bottleneck. This is why high-performance applications batch I/O (read large buffers rather than many small reads), use memory-mapped files or shared memory to avoid copying, and prefer asynchronous I/O interfaces (io_uring on Linux, I/O completion ports on Windows) over blocking calls.

## 14. Exercises

1. **Conceptual.** Explain, in your own words, the difference between the "resource manager" and "extended machine" views of an OS. Give one concrete example where each view leads to a different design decision.

2. **Trace the pipeline.** Write pseudocode for what happens between typing `ls -l` at a shell prompt and seeing output. Identify every process created and every system call of note.

3. **Quantitative.** Suppose a system spends 2 µs per context switch, 3 µs per system call, and a process performs 10,000 system calls per second of user work. Estimate the fraction of CPU time consumed by OS overhead and discuss how the estimate changes if the process blocks on I/O frequently.

4. **Design.** A startup wants to run untrusted third-party plugins inside its application process. Using the layered model, argue whether plugins should run in-process, in separate processes, or in separate address spaces, and justify your answer in terms of the TCB.

5. **History.** Compare batch, time-sharing, and personal-computer OS designs along the dimensions of scheduling policy, memory protection, and user interaction model. Which assumptions of each era are violated by a modern smartphone OS?

## 15. Further Reading

- Silberschatz, Galvin, and Gagne, *Operating System Concepts* — the standard textbook treatment of all topics in this treatise.
- Tanenbaum and Bos, *Modern Operating Systems* — strong coverage of architecture trade-offs and history.
- Arpaci-Dusseau and Arpaci-Dusseau, *Operating Systems: Three Easy Pieces* — an accessible, mechanism-first treatment ideal for self-study.
- Brinch Hansen, *Operating System Principles* — a classic concise treatment from one of the field's founders.
- The Linux kernel documentation (`Documentation/`) and the `man 2` system call manual pages for authoritative interface details.
