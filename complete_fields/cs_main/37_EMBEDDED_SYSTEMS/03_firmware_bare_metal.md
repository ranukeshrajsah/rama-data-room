---
id: emb-003
title: "Firmware and Bare-Metal Programming"
domain: "Embedded Systems"
subdomain: "Firmware Engineering"
abstract: "The engineering discipline of firmware development: bare-metal programming, register-level hardware interaction, memory management without dynamic allocation, interrupt-driven architecture, linker scripts, startup code, and the toolchain ecosystem for cross-compilation and debugging."
keywords: ["firmware", "bare-metal", "registers", "linker script", "startup code", "cross-compilation", "memory-mapped I/O", "volatile", "embedded C"]
agent: "agent_emerging"
created: "2026-11-24"
updated: "2026-11-24"
version: "0.1"
sources:
  - "Barr, M. (2012). 'Programming Embedded Systems in C and C++'. O'Reilly."
  - "Valvano, J. (2016). 'Embedded Systems: Real-Time Interfacing to ARM Cortex-M Microcontrollers'. Cengage."
  - "ARM Cortex-M Generic User Guide (public)."
  - "GCC and LLVM documentation for embedded targets."
verification_status: "unverified_draft"
evidence_class: "widely_accepted_practice"
related: ["emb-001", "emb-002", "emb-004", "emb-005"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/37_EMBEDDED_SYSTEMS/03_firmware_bare_metal.md
document_type: document
last_reviewed: 2026-11-24
---

# Firmware and Bare-Metal Programming

## 1. What Firmware Is

Firmware is the software that runs directly on embedded hardware without an operating system. It occupies the lowest software layer: it configures hardware registers, manages memory, handles interrupts, and implements the core functionality of the device. Unlike application software, firmware is intimately coupled to specific hardware — it cannot be ported without modification, and it must account for timing, power, and resource constraints that general-purpose software can ignore.

The term "firmware" historically implied software stored in ROM or flash that was not meant to be modified, but modern firmware is typically stored in reprogrammable flash and updated regularly via bootloaders or over-the-air (OTA) mechanisms. The distinction between "firmware" and "embedded software" is increasingly blurred, but the core characteristics remain: direct hardware access, resource constraints, and deterministic behavior.

## 2. Bare-Metal Architecture

Bare-metal firmware runs without an RTOS or operating system. The program consists of an initialization sequence followed by a main loop, typically with interrupt handlers providing responsiveness. This is the simplest and most deterministic architecture, suitable for small systems or as the foundation for more complex designs.

A typical bare-metal structure:

```c
// Vector table (defined in startup code or linker script)
void Reset_Handler(void) {
    // 1. Copy .data from flash to RAM
    // 2. Zero .bss in RAM
    // 3. Initialize stack pointer
    // 4. Call SystemInit() - configure clocks, PLL, flash wait states
    // 5. Call main()
}

int main(void) {
    SystemInit();          // Clock and peripheral initialization
    Board_Init();          // GPIO, timers, communication
    __enable_irq();        // Enable global interrupts
    
    while (1) {
        // Main loop: polling, state machines, background tasks
        Process_Input();
        Update_State();
        // Possibly enter sleep mode if idle
    }
}
```

Interrupt handlers run asynchronously and handle time-critical events:

```c
void TIM2_IRQHandler(void) {
    // Clear interrupt flag
    TIM2->SR &= ~TIM_SR_UIF;
    
    // Time-critical work: update PWM, read sensor, toggle output
    Update_PWM();
    Read_ADC();
}
```

The main loop and interrupt handlers must cooperate through careful shared-data management. Variables accessed by both must be `volatile` or protected by critical sections (disabling interrupts or using atomic operations).

## 3. Memory-Mapped I/O and Registers

Embedded systems communicate with hardware through memory-mapped I/O: peripherals are controlled by reading and writing registers at fixed memory addresses. Each peripheral (GPIO, timer, UART, ADC) has a set of registers that configure its behavior and provide status information.

A register write might configure a timer's prescaler, enable an interrupt, or set a GPIO pin's mode. A register read might check whether data is available, read an ADC result, or determine which interrupt fired.

Example (Cortex-M style):

```c
// Configure GPIO pin as output
GPIOA->MODER |= (1 << 5);  // Set PA5 as output mode
GPIOA->ODR |= (1 << 5);    // Set PA5 high

// Configure UART baud rate
USART1->BRR = SystemCoreClock / 115200;

// Enable UART transmitter and receiver
USART1->CR1 |= USART_CR1_TE | USART_CR1_RE | USART_CR1_UE;
```

Register access requires understanding:
- **Bit fields**: Registers contain multiple fields packed into bits. Setting one field must not disturb others (use read-modify-write).
- **Write-1-to-clear semantics**: Some flags are cleared by writing 1, not 0.
- **Reserved bits**: Must be written as specified (usually 0) to avoid undefined behavior.
- **Endianness**: Little-endian is standard on ARM/RISC-V, but multi-byte data over serial protocols may be big-endian.

Modern microcontrollers provide header files with register definitions and bit masks, generated from hardware description files. These make register access more readable but still require understanding of the underlying hardware.

## 4. Memory Management Without Dynamic Allocation

Embedded systems typically avoid dynamic memory allocation (malloc/free) for several reasons:

- **Determinism**: Allocation time is unpredictable; fragmentation can cause failures after long uptime.
- **Memory constraints**: Heap overhead and fragmentation waste precious RAM.
- **Safety**: Memory leaks and use-after-free bugs are hard to detect and debug.
- **Certification**: Safety standards (DO-178C, IEC 61508) often restrict or prohibit dynamic allocation.

Instead, embedded firmware uses:

- **Static allocation**: Variables declared at file scope or with `static` keyword have fixed addresses and lifetimes.
- **Stack allocation**: Local variables are allocated on the stack, which is fast and automatically freed on return. Stack size must be bounded and verified.
- **Memory pools**: Fixed-size blocks allocated from pre-partitioned pools for variable-size needs.
- **Object pools**: Pre-allocated objects reused for common data structures.
- **Static queues and buffers**: Communication buffers sized for worst-case usage.

Stack sizing is critical: overflow corrupts adjacent memory silently. Techniques include stack canaries, stack usage analysis tools (e.g., `-fstack-usage` in GCC), and RTOS stack monitoring.

## 5. The Startup Sequence

Every embedded system begins with a startup sequence that initializes hardware before the application runs. This sequence is typically implemented in assembly or C and resides in the vector table / reset handler.

### 5.1 Reset and Vector Table

On power-on or reset, the CPU loads the stack pointer from the first word of the vector table, then jumps to the reset handler address stored in the second word. The vector table also contains addresses for exception handlers (NMI, hard fault, etc.) and interrupt handlers.

### 5.2 Clock Configuration

The system clock must be configured before peripherals can run at their specified speeds. This typically involves:

1. Selecting the clock source (internal RC oscillator, external crystal, PLL).
2. Configuring PLL multipliers and dividers to achieve the target frequency.
3. Enabling the PLL and waiting for lock.
4. Switching the system clock source to the PLL output.
5. Configuring flash wait states and prefetch for the new clock speed.

Incorrect clock configuration is a common source of bugs: peripherals run at wrong speeds, flash access fails, or the system hangs.

### 5.3 Memory Initialization

The startup code copies initialized data (.data section) from flash to RAM, zeros uninitialized data (.bss section), and sets up the heap (if used) and stack.

### 5.4 Peripheral Initialization

After clocks are stable, peripherals are configured: GPIO pins set to their functions, timers initialized, communication interfaces enabled, interrupts configured, and watchdog timers started.

### 5.5 Application Start

Finally, `main()` is called, which typically initializes application-specific state and enters the main loop.

## 6. Interrupts and Exceptions

Interrupts are the mechanism by which hardware events (timer expiration, data arrival, button press) preempt normal execution to handle time-critical tasks. The interrupt system is one of the most important aspects of embedded firmware design.

### 6.1 Interrupt Sources

- **External interrupts**: GPIO pins configured as interrupt sources.
- **Timer interrupts**: Periodic ticks for scheduling, PWM updates, or sampling.
- **Communication interrupts**: UART RX/TX complete, SPI transfer complete, I2C events.
- **ADC interrupts**: Conversion complete, analog watchdog.
- **System interrupts**: SysTick timer, memory management faults, hard faults.

### 6.2 Interrupt Handling

When an interrupt fires, the CPU:

1. Finishes the current instruction.
2. Saves context (registers, return address) on the stack.
3. Jumps to the interrupt handler (vector table entry).
4. Handler executes time-critical work.
5. Restores context and returns to interrupted code.

Interrupt handlers must be:
- **Fast**: Minimize execution time to reduce latency for other interrupts.
- **Deterministic**: No variable-time operations, no blocking calls.
- **Reentrant-safe**: Use only stack-local variables or protect shared data.

### 6.3 Critical Sections

When main-loop code and interrupt handlers share data, race conditions can occur. Critical sections protect shared data by temporarily disabling interrupts:

```c
// Enter critical section
taskENTER_CRITICAL();  // or __disable_irq()
shared_variable++;
// Exit critical section
taskEXIT_CRITICAL();   // or __enable_irq()
```

Critical sections must be short — disabling interrupts for too long increases interrupt latency and can cause missed deadlines.

### 6.4 Deferred Processing

Complex or time-consuming work should not be done in interrupt handlers. Instead, the handler sets a flag or posts a message, and the main loop processes it later. This pattern (ISR + deferred task) is standard in embedded systems.

## 7. Cross-Compilation and Toolchain

Embedded firmware is almost always developed on a host system (x86 PC or ARM Mac) and cross-compiled for the target architecture. The toolchain includes:

- **Compiler**: GCC (arm-none-eabi-gcc, riscv64-unknown-elf-gcc), LLVM/Clang, or IAR.
- **Assembler**: Converts assembly to object code.
- **Linker**: Combines object files and libraries into executable, placing code/data at correct addresses per linker script.
- **Standard library**: Newlib, picolibc, or custom minimal libraries for embedded targets.
- **Debugger**: GDB with JTAG/SWD interface, or vendor-specific tools (SEGGER J-Link, ST-Link).

Build systems: Make, CMake, or vendor IDEs (STM32CubeIDE, MPLAB X, ESP-IDF). Modern embedded development increasingly uses Docker containers for reproducible builds.

## 8. Debugging Techniques

Embedded debugging is more challenging than desktop debugging due to limited visibility and real-time constraints:

- **JTAG/SWD**: Hardware debug interface allowing breakpoints, single-stepping, register/memory inspection. SWD (Serial Wire Debug) is the modern 2-wire alternative to JTAG.
- **Printf debugging**: Redirecting printf output to UART or SWO (Serial Wire Output) for trace logging. Adds overhead but invaluable for understanding runtime behavior.
- **Logic analyzers**: Capture digital signals on multiple channels simultaneously, essential for debugging communication protocols and timing issues.
- **Oscilloscopes**: Measure analog signals, voltage levels, timing, and signal integrity.
- **RTOS-aware debugging**: Tools like FreeRTOS+Trace, SystemView (SEGGER), and Percepio Tracealyzer visualize task scheduling, stack usage, and timing.
- **Static analysis**: Tools like PC-lint, Coverity, and Polyspace detect bugs at compile time.
- **Unit testing**: Host-based testing with mocked hardware (e.g., using Renode emulator or custom test harnesses).

## 9. Firmware Update and Bootloaders

Many embedded systems support firmware updates to fix bugs, add features, or respond to security vulnerabilities. This requires a bootloader: a small program that runs before the main firmware and can program new firmware from a storage medium (UART, USB, network) or receive it over-the-air.

Bootloader considerations:
- **Size**: Must fit in reserved flash while leaving room for main firmware.
- **Security**: Must verify firmware authenticity (digital signatures) to prevent malicious updates.
- **Reliability**: Must handle power failure during update without bricking the device.
- **Rollback**: Ability to revert to previous firmware if update fails.

Over-the-air (OTA) updates add complexity: firmware is downloaded in chunks, verified, and atomically swapped. A/B partition schemes maintain two firmware images for safe updates.

## 10. Language Choices

- **C**: The dominant embedded language due to its efficiency, predictability, and decades of libraries. C99/C11/C17 are common; C23 is emerging.
- **C++**: Increasingly used for complex systems. Requires care to avoid exceptions, RTTI, and dynamic allocation that bloat code and complicate real-time behavior. Embedded C++ subsets (e.g., MISRA C++, AUTOSAR C++) define safe subsets.
- **Rust**: Growing adoption for memory safety without runtime overhead. Rust's ownership model prevents buffer overflows and use-after-free at compile time. Embedded Rust ecosystem is maturing (embedded-hal, embassy).
- **Assembly**: Still used for startup code, interrupt handlers, and performance-critical loops. Inline assembly in C/C++ for architecture-specific instructions.
- **Ada/SPARK**: Used in safety-critical avionics and defense due to strong typing and formal verification support.

## 11. A Complete Peripheral Driver: UART Transmit Path

Register-level code is best understood through a worked example. Consider implementing a blocking UART transmit on a Cortex-M4 at 115200 baud 8N1. The steps are mechanical but each encodes a hardware rule:

```c
#define USART1_BASE   0x40011000UL
#define USART_SR      (*(volatile uint32_t *)(USART1_BASE + 0x00))
#define USART_DR      (*(volatile uint32_t *)(USART1_BASE + 0x04))
#define USART_BRR     (*(volatile uint32_t *)(USART1_BASE + 0x0C))
#define USART_CR1     (*(volatile uint32_t *)(USART1_BASE + 0x0C + 0x08))
#define SR_TXE        (1u << 7)   /* transmit data register empty */
#define SR_TC         (1u << 6)   /* transmission complete */

void uart_putc(char c) {
    while (!(USART_SR & SR_TXE)) { /* wait for TXE */ }
    USART_DR = (uint32_t)c;
}
```

Three details repay scrutiny. First, `volatile` on the register pointers is mandatory: without it, the compiler may cache `USART_SR` in a register across loop iterations, producing an infinite loop. Second, the driver polls a *status* register — this is the simplest correct approach but burns CPU; production firmware typically uses the TXE interrupt to drain a ring buffer instead, trading code complexity for power and CPU availability. Third, the baud-rate divisor written to `USART_BRR` must match the *actual* USART kernel clock, which is derived from the system clock through the APB prescaler chain — a common bug is computing BRR from the CPU clock when the peripheral runs at a divided clock, yielding garbage baud rates.

## 12. Linker Scripts and Memory Layout

The linker script is the firmware's memory constitution: it decides where code, read-only data, initialized data, uninitialized data, heap, and stack reside. A minimal Cortex-M4 linker script excerpt:

```
MEMORY {
  FLASH (rx)  : ORIGIN = 0x08000000, LENGTH = 512K
  RAM   (rwx) : ORIGIN = 0x20000000, LENGTH = 128K
}
SECTIONS {
  .isr_vector : { KEEP(*(.isr_vector)) } > FLASH
  .text       : { *(.text*) *(.rodata*) } > FLASH
  .data       : {
    _sdata = .; *(.data*) . = ALIGN(4); _edata = .;
  } > RAM AT > FLASH
  .bss        : {
    _sbss = .; *(.bss*) *(COMMON) . = ALIGN(4); _ebss = .;
  } > RAM
  _estack = ORIGIN(RAM) + LENGTH(RAM);   /* stack at top of RAM */
}
```

The `AT > FLASH` clause on `.data` is what makes the startup code's copy loop possible: initialized variables physically live in flash (cheap, non-volatile) but must be copied to RAM at boot because flash is not writable at runtime on most MCUs. The linker exports `_sdata`, `_edata`, `_sbss`, `_ebss`, and `_estack` symbols that the startup assembly reads to size its copy and zero loops — this is why forgetting to keep these symbols aligned with the script produces subtle corruption rather than link errors.

## 13. Static Analysis, MISRA C, and Coding Standards

Bare-metal firmware is where coding standards pay the highest dividends, because the failure modes are invisible until field deployment. MISRA C (and its successor MISRA C:2023) codifies rules such as: no implicit conversions between signed and unsigned types (Rule 10.x), mandatory braces on all control structures, restrictions on recursion (which is unbounded on a fixed stack), and rules governing `volatile` access ordering. Tools such as Polyspace, Coverity, and even GCC's `-Wall -Wextra -Wconversion -Wshadow` catch large classes of defects statically.

Two MISRA-flavored practices deserve emphasis in bare-metal code. First, all hardware register access should go through a single hardware-abstraction header generated or audited once, rather than scattered `#define` literals — this concentrates the bit-fiddling where it can be reviewed against the reference manual. Second, every `while` loop that waits on a hardware flag should have a timeout or watchdog dependency, because a peripheral that fails to respond (broken trace, clock not enabled, silicon erratum) will otherwise hang the CPU silently.

## 14. Exercises

1. **UART timing.** At 115200 baud 8N1, one byte takes ~87 µs on the wire. If the firmware also spends 30 µs per byte in protocol handling, what is the maximum sustainable throughput of a polled implementation that must also run a 1 kHz control loop? Sketch a state machine that interleaves the two without overrunning the UART FIFO (if the part has a 16-byte FIFO).
2. **Linker script.** Given a part with 512 KB flash at 0x08000000 and 128 KB SRAM at 0x20000000, your build reports `.data` at flash offset 0x40000 and `.bss` end at RAM offset 0x1F000. Compute the stack space remaining if the stack pointer starts at the top of RAM and estimate whether a 4 KB stack budget is safe; state what measurement would confirm it.
3. **Register semantics.** A status register clears its `RXNE` flag by writing 0 to it. A developer writes `USART_SR = 0` to "clear everything." Explain the failure, and describe the correct read-modify-write sequence.
4. **MISRA review.** Find five violations of common MISRA rules in the UART driver code above (implicit conversions, missing braces, potential side effects in `while` conditions) and rewrite the function to comply.
5. **Bootloader sizing.** Your product has 512 KB flash; the application needs 380 KB, the bootloader is 24 KB, and you want A/B OTA partitions with 64 KB reserved for a filesystem. Determine the partition layout and identify the constraints that determine whether an A/B scheme is feasible.

## 15. Common Firmware Pathologies and Defensive Patterns

Field experience has catalogued recurring firmware failure modes worth naming explicitly, because each has a standard countermeasure:

- **The uninitialized-read bug**: a struct or buffer is read before first write because the programmer assumed zero-init; `.bss` zeroing covers only statics, not stack variables or heap-like pools. Countermeasure: explicit init functions, `-Wmaybe-uninitialized`, and static analysis.
- **The heisenbug under optimization**: code works at -O0, fails at -O2 because `volatile` was omitted on a hardware flag or shared variable. Countermeasure: `-Wstrict-aliasing`, code review checklists, MISRA volatile rules.
- **Stack overflow by ISR nesting**: worst-case nesting depth times ISR frame size exceeds budget. Countermeasure: measured stack high-water marks under stress, `uxTaskGetStackHighWaterMark`, MPU stack guards where available.
- **Flash wear-out**: logging to internal flash without wear leveling exhausts the ~10K–100K erase cycles in months. Countermeasure: external SPI flash with a filesystem (LittleFS, FATFS) implementing wear leveling and bad-block management.
- **The "works on my board" clock bug**: firmware assumes a crystal that a cost-reduced production board replaced with an RC oscillator. Countermeasure: clock-source detection at boot and graceful degradation paths.

Each pathology rewards the same meta-practice: treat firmware as a system with failure modes to be enumerated, not a program to be written. The teams that ship reliable embedded products maintain defect taxonomies and review checklists derived from them — the firmware equivalent of a pilot's checklist.

## 16. Summary

Firmware engineering is the craft of writing software that runs directly on hardware, managing memory, timing, and resources with precision that general-purpose software rarely requires. Bare-metal programming provides the simplest and most deterministic architecture, while interrupts enable responsiveness. Memory management without dynamic allocation, careful register manipulation, and robust startup sequences are the foundations. Cross-compilation toolchains, hardware debug interfaces, and structured coding practices enable development of reliable embedded firmware. As embedded systems grow more complex, firmware engineering continues to evolve with new languages (Rust), security requirements, and connectivity demands, but the core discipline — deterministic, resource-constrained, hardware-aware programming — remains unchanged.
