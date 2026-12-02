---
id: ch-005
title: "Operating Systems: From Batch Processing to Modern OSes"
domain: computing_history
subdomain: os_history
abstract: "Operating systems manage hardware resources and provide services to applications. This treatise covers the history of operating systems: early batch systems, time-sharing, the development of Unix, the rise of personal computer OSes (MS-DOS, Windows, macOS), open source OSes (Linux), mobile OSes, and modern OS architectures."
keywords: [operating systems, Unix, Linux, Windows, macOS, batch processing, time-sharing, personal computer OS, mobile OS]
agent: agent_society_history
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Silberschatz, Galvin & Gagne, 'Operating System Concepts'", "McKusick et al., 'The Design and Implementation of the FreeBSD Operating System'", "Torvalds & Diamond, 'Just for Fun' (2001)", "Pike & Kernighan, 'The UNIX Time-Sharing System' (1978)"]
evidence_class: historically_documented
related: [ch-004, ch-006]
status: DRAFT COMPLETE
corpus_id: computer_science
corpus_path: complete_fields/cs_main/46_COMPUTING_HISTORY/ch-005_os_history.md
document_type: document
last_reviewed: 2026-11-25
---

# Operating Systems: From Batch Processing to Modern OSes

Operating systems manage hardware resources and provide services to applications. They have evolved from simple batch processors to sophisticated, secure, multi-tasking systems. This treatise covers the history of operating systems, from early batch systems to modern OSes like Linux, Windows, and macOS.

## Early operating systems (1950s–1960s)

### Batch processing

Early computers had no operating systems—programs were loaded manually. Batch processing systems automated job submission: users submitted jobs to an operator, who loaded them into the computer sequentially. This was inefficient but better than manual operation.

### First operating systems

- **GM-NAA I/O** (1956): one of the first OSes, for IBM 704.
- **OS/360** (1964): IBM's mainframe OS; introduced the concept of a general-purpose OS.
- **CTSS** (Compatible Time-Sharing System, 1961): MIT's experimental time-sharing system.

### Time-sharing

Time-sharing allowed multiple users to share a computer simultaneously. CTSS and later MULTICS (Multiplexed Information and Computing Service) pioneered time-sharing. Time-sharing required:

- **Multiprogramming**: multiple programs in memory simultaneously.
- **Scheduling**: allocating CPU time to processes.
- **Memory management**: protecting processes from each other.
- **I/O management**: handling multiple I/O requests.

Time-sharing made computing interactive and accessible, transforming computers from batch processors to interactive tools.

## Unix (1969–)

### The Unix philosophy

Ken Thompson and Dennis Ritchie developed Unix at Bell Labs (1969–1971). Unix was designed for simplicity, portability, and composability:

- **Everything is a file**: devices, processes, and data are all files.
- **Small tools**: simple programs that do one thing well, composable via pipes.
- **Text streams**: data as text streams, not binary structures.
- **Portability**: written in C (developed by Ritchie), making it portable across hardware.

### Unix variants

- **BSD (Berkeley Software Distribution)**: academic Unix, added virtual memory, TCP/IP.
- **System V**: AT&T's commercial Unix.
- **Solaris**: Sun's Unix.
- **AIX**: IBM's Unix.
- **HP-UX**: Hewlett-Packard's Unix.

### Unix influence

Unix influenced virtually all modern OSes: Linux, macOS, and even Windows (via POSIX compatibility). The Unix philosophy of small, composable tools remains influential.

## Personal computer OSes (1970s–1980s)

### MS-DOS

Microsoft's MS-DOS (1981) was the dominant PC OS:

- **Command-line interface**: text-based commands.
- **Single-tasking**: one program at a time.
- **File system**: FAT file system.
- **Compatibility**: ran on IBM PC clones.

MS-DOS was simple and cheap, making it ideal for early PCs. It was later replaced by Windows.

### Apple DOS and Mac OS

Apple's early OSes:

- **Apple DOS** (1978): disk operating system for Apple II.
- **ProDOS** (1983): hierarchical file system.
- **Mac OS** (1984): graphical user interface, Finder, System 7.

Mac OS introduced the GUI to mainstream computing and established Apple as a design-focused company.

### AmigaOS and Atari TOS

- **AmigaOS** (1985): advanced OS with preemptive multitasking, GUI, and multimedia support.
- **Atari TOS** (1985): OS for Atari ST, integrated GUI.

These OSes were technically advanced but lost to MS-DOS/Windows due to market dynamics.

## Windows

### Windows 1.0–3.1 (1985–1994)

Microsoft Windows added a GUI on top of MS-DOS:

- **Windows 1.0** (1985): tiled windows, not overlapping.
- **Windows 2.0** (1987): overlapping windows.
- **Windows 3.0** (1990): protected mode, better memory management.
- **Windows 3.1** (1992): dominant GUI OS.

### Windows 95–XP (1995–2001)

- **Windows 95** (1995): 32-bit, Plug and Play, Start menu.
- **Windows 98** (1998): USB support, Internet Explorer integration.
- **Windows XP** (2001): NT kernel, user-friendly, dominant for a decade.

### Windows NT and modern Windows

- **Windows NT** (1993): 32-bit, preemptive multitasking, security.
- **Windows 2000/XP**: NT-based, dominant enterprise OS.
- **Windows Vista/7/8/10/11**: NT-based, continuous evolution.

Windows NT introduced a modern kernel architecture with security, stability, and scalability.

## Linux (1991–)

### Linus Torvalds' creation

Linus Torvalds created Linux in 1991 as a Unix-like kernel for personal computers. Combined with GNU utilities (Richard Stallman's GNU project), Linux became a complete OS.

### Linux philosophy

- **Open source**: source code freely available.
- **Modular**: kernel with loadable modules.
- **POSIX compliant**: Unix-compatible.
- **Multi-user, multi-tasking**: concurrent users and processes.

### Linux distributions

- **Debian** (1993): community-driven, stability-focused.
- **Red Hat** (1994): commercial Linux, enterprise focus.
- **SUSE** (1992): European Linux.
- **Ubuntu** (2004): Debian-based, user-friendly.
- **Fedora** (2003): Red Hat community edition.
- **Arch Linux** (2002): rolling release, simplicity.

### Linux in servers and embedded

Linux dominates servers (90%+ of cloud servers), supercomputers (100% of TOP500), and embedded systems (Android, routers, IoT).

## macOS

### Mac OS X (2001)

Apple's Mac OS X combined:

- **Mach kernel**: microkernel-based.
- **BSD Unix**: POSIX compliance.
- **Cocoa/Carbon**: application frameworks.
- **Aqua**: modern GUI.

Mac OS X was based on NeXTSTEP (acquired by Apple in 1997) and brought Unix stability to the Mac.

### macOS evolution

- **Mac OS X 10.0–10.15**: continuous evolution.
- **macOS 11+**: unified naming, Apple Silicon support.
- **Apple Silicon**: ARM-based Macs with macOS.

## Mobile operating systems

### Palm OS (1996)

Palm OS was the first successful mobile OS, designed for PDAs with Graffiti handwriting recognition.

### Windows Mobile/CE

Microsoft's mobile OSes for smartphones and PDAs, based on Windows CE.

### iOS (2007)

Apple's iOS revolutionized mobile computing:

- **Touch interface**: multi-touch, gestures.
- **App Store**: curated app ecosystem.
- **Security**: sandboxed apps, secure boot.
- **Integration**: tight hardware-software integration.

iOS demonstrated that mobile devices could be powerful computing platforms.

### Android (2008)

Google's Android is based on Linux and dominates mobile:

- **Open source**: Android Open Source Project (AOSP).
- **App ecosystem**: Google Play Store.
- **Fragmentation**: many device variants and versions.
- **Customization**: OEMs can customize Android.

Android's openness enabled innovation but created fragmentation and security challenges.

## Modern OS architectures

### Microkernels vs. monolithic kernels

- **Microkernels**: minimal kernel, services in user space (Mach, seL4, Fuchsia's Zircon).
- **Monolithic kernels**: all services in kernel space (Linux, Windows NT).
- **Hybrid kernels**: combination (macOS XNU, Windows NT).

### Security architectures

- **SELinux**: Linux mandatory access control.
- **App Sandbox**: macOS/iOS app isolation.
- **Windows Defender**: integrated security.
- **Verified Boot**: ensuring boot integrity (Android, ChromeOS).

### Containerization and virtualization

- **Containers**: lightweight process isolation (Docker, Kubernetes).
- **Virtual machines**: full OS emulation (VMware, VirtualBox, Hyper-V).

## Assessment

Operating systems have evolved from simple batch processors to sophisticated, secure, multi-tasking systems. Unix established the philosophy of simplicity and composability; Windows brought GUI computing to the masses; Linux proved that open source could dominate servers and embedded systems; mobile OSes created new paradigms for computing. The OS remains the foundation of all computing, mediating between hardware and applications.

---

## Deep dive: OS fundamentals

### What an OS does

An operating system is a layer of software between hardware and applications that provides:

- **Process management**: creating, scheduling, and terminating processes.
- **Memory management**: allocating memory, protecting processes, virtual memory.
- **File systems**: organizing and storing data.
- **I/O management**: handling devices and peripherals.
- **Security**: access control, authentication, isolation.
- **Abstraction**: hiding hardware complexity behind uniform interfaces.

The OS is the most privileged software on the system—it runs in **kernel mode** with direct hardware access, while applications run in **user mode** with restricted access. This separation is fundamental to security and stability.

### The process abstraction

A **process** is a running program with its own:

- **Address space**: isolated memory (code, data, stack, heap).
- **CPU state**: registers, program counter.
- **Open files**: file descriptors.
- **Resources**: memory, CPU time, I/O devices.

The OS schedules processes onto CPUs, switches between them (context switch), and manages their resources. **Threads** are lighter-weight execution units within a process, sharing the address space but having separate stacks and registers.

### Virtual memory

**Virtual memory** gives each process a private, contiguous address space, decoupled from physical memory:

- **Paging**: memory divided into fixed-size pages (typically 4 KB); virtual pages mapped to physical frames via page tables.
- **Demand paging**: pages loaded from disk only when accessed.
- **Swapping**: infrequently used pages moved to disk.
- **Protection**: each process sees only its own address space.

Virtual memory enables **multitasking** (many processes share limited RAM), **protection** (processes can't access each other's memory), and **abstraction** (programs see a simple contiguous address space regardless of physical layout).

## Deep dive: Unix internals

### The Unix kernel

Early Unix (V1–V7, 1971–1979) was a **monolithic kernel**: all OS services (process management, file systems, device drivers, networking) ran in kernel space. This was simple and fast but meant a bug in any driver could crash the whole system.

Key Unix innovations:

- **Everything is a file**: devices, pipes, sockets, and data are all accessed via file descriptors. `read()`, `write()`, `open()`, `close()` work uniformly on all I/O.
- **Processes and files**: processes are created by `fork()` (copy parent) and `exec()` (load new program). This separation enabled powerful shell scripting.
- **Pipes**: `cmd1 | cmd2` connects stdout of cmd1 to stdin of cmd2 via a kernel buffer—enabling composition of small tools.
- **Signals**: asynchronous notifications to processes (SIGINT for Ctrl-C, SIGTERM for termination).

### The C programming language

Dennis Ritchie's **C** (1972) was created to rewrite Unix in a portable language. This was revolutionary: Unix could run on any machine with a C compiler, rather than being tied to specific hardware. C's influence on modern languages is enormous—C++, Java, JavaScript, C#, Go, Rust all descend from C.

### BSD and POSIX

Berkeley Unix (BSD, 1977+) added:

- **Virtual memory** (3BSD, 1979).
- **TCP/IP** networking (4.2BSD, 1983).
- **Job control** and improved shells.

POSIX (Portable Operating System Interface) standardized Unix APIs, enabling portability across Unix variants. POSIX compliance became a requirement for "Unix-like" systems.

## Deep dive: Windows NT architecture

### The NT kernel

Windows NT (1993) was Microsoft's ground-up rewrite, designed for:

- **Security**: object-based access control, mandatory integrity levels.
- **Reliability**: protected memory, kernel-mode drivers.
- **Portability**: HAL (Hardware Abstraction Layer) separates kernel from hardware.
- **Multiprocessing**: symmetric multiprocessing (SMP) support.

NT's kernel is **hybrid**: not a pure microkernel (services run in kernel space) but with modular design and some user-space services. NT became the foundation of Windows 2000, XP, Vista, 7, 8, 10, and 11.

### Windows vs. Unix design philosophy

| Aspect | Windows NT | Unix |
|---|---|---|
| Kernel type | Hybrid | Monolithic (Linux) / Microkernel (macOS) |
| API style | Win32 API | POSIX |
| File system | NTFS | ext4, APFS, UFS |
| Security model | ACLs, tokens | Permissions, capabilities |
| Source model | Proprietary | Open source (Linux) |

Windows optimized for **ease of use** and **GUI integration**; Unix optimized for **simplicity**, **composability**, and **power-user flexibility**. Both have evolved to incorporate the other's strengths.

## Deep dive: Linux kernel

### Kernel architecture

The Linux kernel is **monolithic** but modular:

- **Core kernel**: process management, memory management, IPC.
- **Loadable modules**: device drivers, file systems, network protocols can be loaded/unloaded at runtime.
- **System calls**: uniform interface between user space and kernel.

Linux's **GPL license** requires derivative works to be open source—this "copyleft" model enabled massive community contribution while ensuring code stays open. Linus Torvalds' management style (meritocratic, technical, occasionally abrasive) created a unique development culture.

### Linux distributions

A Linux **distribution** (distro) bundles the kernel with:

- **GNU tools**: shell, coreutils, compilers (from Richard Stallman's GNU project).
- **Package manager**: apt, yum, pacman, etc.
- **Desktop environment**: GNOME, KDE, etc.
- **Application ecosystem**: repositories of software.

Major distros:

- **Debian** (1993): community-driven, stability-focused, pure free software.
- **Red Hat** (1994): commercial enterprise Linux, Fedora community edition.
- **Ubuntu** (2004): Debian-based, user-friendly, Canonical-backed.
- **Arch Linux** (2002): rolling release, simplicity, user control.
- **Alpine**: minimal, container-focused.

### Linux dominance

Linux runs:

- **~90% of cloud servers** (AWS, Azure, GCP).
- **100% of TOP500 supercomputers**.
- **Android** (Linux kernel + Android framework).
- **Embedded systems**: routers, IoT devices, automotive.
- **Most of the internet's infrastructure**.

Linux's dominance in servers and embedded systems is due to its **open source model** (anyone can audit, modify, and distribute), **portability** (runs on everything from supercomputers to microcontrollers), and **customizability** (can be stripped down to minimal embedded systems or scaled up to enterprise servers).

## Deep dive: macOS and mobile OSes

### macOS XNU kernel

Mac OS X (2001) combined:

- **Mach microkernel**: core OS services (tasks, threads, IPC).
- **BSD Unix**: POSIX compliance, file systems, networking.
- **IOKit**: driver framework.
- **Cocoa/Carbon**: application frameworks.

XNU is a **hybrid microkernel**: Mach provides the microkernel foundation, BSD provides Unix services, and IOKit provides drivers. This design balanced microkernel purity with practical performance.

### iOS security model

iOS (2007) introduced mobile security paradigms:

- **Sandboxing**: apps run in isolated containers with restricted access.
- **App Store review**: Apple vets all apps before distribution.
- **Secure boot**: boot chain verified cryptographically.
- **Hardware encryption**: dedicated crypto engine (Secure Enclave).
- **Touch ID/Face ID**: biometric authentication.

iOS's security model was designed for **untrusted apps** on **personal devices**—a fundamentally different threat model than desktop OSes.

### Android architecture

Android (2008) is based on Linux but adds:

- **Dalvik/ART runtime**: Java/Kotlin bytecode execution.
- **App sandboxing**: each app runs as a separate Linux user.
- **Google Play Services**: proprietary layer providing APIs.
- **Fragmentation**: many device variants, delayed updates.

Android's openness enabled innovation but created security and fragmentation challenges. Google's Play Protect and Project Mainline attempt to mitigate these.

## Modern OS trends

### Containers and microservices

**Containers** (Docker, 2013; Kubernetes, 2014) provide lightweight process isolation using Linux namespaces and cgroups. They share the host kernel but isolate processes—enabling microservices architectures and cloud-native deployment.

Containers vs. virtual machines:

| Aspect | Containers | Virtual Machines |
|---|---|---|
| Isolation | Process-level | Hardware-level |
| Overhead | Low (MBs) | High (GBs) |
| Startup | Seconds | Minutes |
| Kernel | Shared | Separate |
| Use case | Microservices, dev | Legacy, strong isolation |

### WebAssembly and edge computing

**WebAssembly (Wasm)** provides a portable binary format for running code in browsers and other sandboxes. **Edge computing** moves computation closer to users (CDN edge nodes, IoT gateways), reducing latency and bandwidth.

### Serverless and FaaS

**Serverless** (Function-as-a-Service) abstracts away servers entirely—developers deploy functions, and the cloud provider manages scaling, patching, and billing. AWS Lambda (2014) pioneered this model.

## Exercises and discussion questions

1. **Virtual memory**: A process accesses address 0x1000. The page table maps this to physical frame 0x5000, offset 0. Where in physical memory is the data? What happens on a page fault?
2. **Unix philosophy**: Why did "everything is a file" and "small tools composed by pipes" prove so influential? What are the limitations?
3. **Linux vs. Windows**: Compare the development models (open source community vs. proprietary company). What are the trade-offs in quality, security, and innovation?
4. **Mobile security**: Why did iOS and Android adopt sandboxing while desktop OSes didn't? What threat models drove this difference?
5. **Container security**: Containers share the host kernel. What security risks does this create? How do tools like gVisor and Kata Containers mitigate them?

## Worked example: a context switch step by step

When the OS switches from process A to process B on the same CPU:

1. **Save state**: A's registers (general-purpose, program counter, stack pointer, flags) are pushed onto A's kernel stack or saved in its process control block (PCB).
2. **Update PCB**: A's state is marked "ready" (or "blocked" if it was waiting for I/O); its scheduling priority may be updated.
3. **Select next process**: the scheduler picks B (e.g., highest priority ready process).
4. **Restore state**: B's registers are loaded from its PCB.
5. **Memory switch**: the MMU's page table base register is updated to B's page table, so B sees its own address space. The TLB (translation lookaside buffer) is flushed or tagged to avoid stale translations.
6. **Resume**: execution continues at B's saved program counter.

A context switch costs ~1–10 microseconds on modern hardware (thousands of cycles)—dominated by cache/TLB flushes. This is why threads (sharing an address space, avoiding page-table switches) and fibers/green threads (user-space scheduling) exist: they reduce switching overhead.

## Case study: the UNIX pipe and composition

`grep "error" /var/log/syslog | wc -l` works because of three design decisions:

1. **Everything is a file**: both programs read stdin and write stdout via file descriptors—no special inter-process API needed.
2. **Pipes**: the shell connects process 1's stdout to process 2's stdin through a kernel buffer.
3. **Small tools**: grep does one thing (pattern matching); wc does one thing (counting). Composition creates complex behavior.

This is the **Unix philosophy**: "Write programs that do one thing and do it well." It contrasts with monolithic applications that bundle everything. The philosophy enabled an ecosystem of thousands of small tools that compose into powerful workflows—a pattern echoed in modern microservices and functional programming's combinators.

## Exercise set: OS numerics and concepts

1. A system has 4 GB RAM and runs 10 processes each requesting 1 GB virtual memory. With demand paging and 512 MB physical per process on average, how much swapping occurs? What thrashing threshold does this illustrate?
2. Compare fork()+exec() vs. spawn/posix_spawn. Why did Unix separate process creation from program loading? What modern use cases benefit from this separation?
3. Linux uses the Completely Fair Scheduler (CFS). Explain in your own words how CFS approximates "fair" CPU allocation using red-black trees of runnable tasks keyed by virtual runtime.

## Further reading

- Silberschatz, Galvin & Gagne. *Operating System Concepts* — standard textbook.
- McKusick et al. *The Design and Implementation of the FreeBSD Operating System* — kernel internals.
- Torvalds & Diamond. *Just for Fun* (2001) — Linux creation story.
- Love, R. *Linux Kernel Development* — kernel internals.
- Arpaci-Dusseau & Arpaci-Dusseau. *Operating Systems: Three Easy Pieces* — free online textbook.
