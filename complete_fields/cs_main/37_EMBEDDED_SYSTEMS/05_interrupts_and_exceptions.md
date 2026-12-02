---
id: emb-005
title: "Interrupts, Exceptions, and Event-Driven Architecture"
domain: "Embedded Systems"
subdomain: "Firmware Architecture"
abstract: "A deep dive into interrupt mechanisms in embedded systems: interrupt controllers, nested vectored interrupts, exception handling, deferred processing patterns, interrupt latency optimization, and the design of event-driven firmware architectures."
keywords: ["interrupt", "exception", "NVIC", "interrupt latency", "ISR", "deferred processing", "event-driven", "critical section", "interrupt priority", "nested interrupt"]
agent: "agent_emerging"
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources:
  - "ARM Cortex-M Generic User Guide (public)."
  - "STMicroelectronics STM32 Reference Manuals (public)."
  - "Barr, M. (2012). 'Programming Embedded Systems in C and C++'. O'Reilly."
  - "Valvano, J. (2016). 'Embedded Systems: Real-Time Interfacing to ARM Cortex-M Microcontrollers'. Cengage."
verification_status: "unverified_draft"
evidence_class: "widely_accepted_practice"
related: ["emb-003", "emb-004", "emb-006", "emb-011"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/37_EMBEDDED_SYSTEMS/05_interrupts_and_exceptions.md
document_type: document
last_reviewed: 2026-11-25
---

# Interrupts, Exceptions, and Event-Driven Architecture

## 1. The Interrupt Mechanism

Interrupts are the mechanism by which hardware events preempt normal program execution to handle time-critical tasks. When a peripheral generates an interrupt — a timer expires, data arrives on a UART, an ADC conversion completes — the CPU pauses its current execution, saves its state, and jumps to an interrupt service routine (ISR) that handles the event. After the ISR completes, the CPU restores its state and resumes the interrupted code.

Interrupts are essential for real-time embedded systems because they allow the system to respond to external events with microsecond latency without polling, which would waste CPU cycles and introduce variable response times.

## 2. Interrupt Controllers and Priorities

### 2.1 Nested Vectored Interrupt Controller (NVIC)

ARM Cortex-M processors use the NVIC, a hardware interrupt controller that supports:

- **Nested interrupts**: Higher-priority interrupts can preempt lower-priority ones.
- **Configurable priorities**: Each interrupt source has a priority level (0 = highest, typically 0–15 or 0–255 depending on implementation).
- **Interrupt enable/disable**: Individual interrupts can be masked.
- **Interrupt pending**: Flags indicate which interrupts are waiting.

The NVIC manages interrupt state automatically: when an interrupt fires, the CPU saves context, vectors to the handler, and the NVIC tracks which interrupts are active and pending.

### 2.2 Interrupt Priority Assignment

Interrupt priorities determine which ISR runs when multiple interrupts are pending. Priority assignment is critical for real-time performance:

- **High-priority interrupts**: Time-critical events that must be serviced immediately (e.g., motor control PWM, emergency stop, watchdog).
- **Low-priority interrupts**: Less critical events that can tolerate some latency (e.g., logging, non-critical I/O).
- **Priority grouping**: Some architectures support priority grouping, dividing priorities into preempt priority (for preemption) and sub-priority (for ordering within same preempt priority).

Priority assignment must consider:
- **WCET of higher-priority ISRs**: A low-priority ISR may be starved if higher-priority ISRs consume too much CPU time.
- **Interrupt rates**: High-rate interrupts (e.g., 10 kHz timer) should have lower priority than low-rate critical interrupts.
- **Blocking time**: ISRs that disable interrupts or take locks can block other interrupts.

### 2.3 Interrupt Latency

Interrupt latency is the time from interrupt assertion to the first instruction of the ISR executing. On Cortex-M, this is typically 12–16 clock cycles with zero-latency interrupt (tail-chaining), plus any time spent finishing the current instruction.

Factors affecting latency:
- **Interrupt priority**: Higher-priority interrupts have lower latency.
- **Interrupt nesting**: If a higher-priority interrupt is already running, latency increases.
- **Bus contention**: Memory access conflicts with DMA or other masters.
- **Interrupt enable state**: If interrupts are globally disabled, latency includes the time to re-enable.

## 3. Exception Handling

Exceptions are synchronous events triggered by software errors or system conditions:

- **Hard fault**: Unrecoverable error (invalid instruction, bus fault, usage fault). Triggers the HardFault handler, which typically logs diagnostics and resets the system.
- **Memory management fault**: MPU violation or invalid memory access.
- **Bus fault**: Invalid memory access at bus level.
- **Usage fault**: Undefined instruction, division by zero, stack overflow (if enabled).
- **SVCall**: Software-triggered system call for RTOS or privileged operations.
- **PendSV**: Pendable system call for context switching in RTOSes.
- **SysTick**: System timer for RTOS tick or timekeeping.

Exception handlers should:
- **Log diagnostics**: Capture fault status registers, stack contents, and system state.
- **Attempt recovery**: If possible, fix the condition and resume.
- **Fail safely**: If unrecoverable, enter a safe state or reset.

## 4. ISR Design Patterns

### 4.1 Minimal ISR Pattern

The best practice is to keep ISRs as short as possible:

```c
void UART_IRQHandler(void) {
    // Clear interrupt flag
    USART1->SR &= ~USART_SR_RXNE;
    
    // Read data register (clears interrupt)
    uint8_t data = USART1->DR;
    
    // Post to queue for deferred processing
    xQueueSendFromISR(uart_queue, &data, NULL);
}
```

The main loop then processes the queue:

```c
void Process_UART(void) {
    uint8_t data;
    while (xQueueReceive(uart_queue, &data, 0) == pdTRUE) {
        Handle_Byte(data);
    }
}
```

### 4.2 Deferred Processing

Complex work should never be done in an ISR. Instead, the ISR sets a flag, posts a message, or increments a counter, and the main loop or a dedicated task processes it later. This pattern:

- **Minimizes interrupt latency**: Short ISRs return quickly.
- **Improves determinism**: Main loop processing is schedulable.
- **Simplifies debugging**: Errors in main loop are easier to diagnose than in ISR context.

### 4.3 Shared Data Protection

When ISRs and main code share data, race conditions must be prevented:

- **Volatile**: Variables modified in ISR must be declared `volatile` to prevent compiler optimization.
- **Critical sections**: Disable interrupts when accessing shared data.
- **Atomic operations**: Use hardware atomic instructions or RTOS primitives.
- **Lock-free structures**: For high-performance scenarios, use carefully designed lock-free algorithms.

## 5. Nested Interrupts

Nested interrupts occur when a higher-priority interrupt preempts a lower-priority ISR. This is supported by Cortex-M's NVIC and is essential for handling multiple time-critical events.

Considerations:
- **Stack depth**: Nested ISRs consume additional stack. Stack size must account for worst-case nesting depth.
- **Priority assignment**: Higher-priority ISRs should be shorter and less frequent to minimize nesting impact.
- **Reentrancy**: ISRs must be reentrant-safe — they cannot rely on shared state that could be corrupted by nesting.

## 6. Interrupt-Driven Architecture

Many embedded systems use an interrupt-driven architecture where all I/O is handled by interrupts, and the main loop only processes deferred work. This maximizes responsiveness and CPU efficiency.

Example architecture:
- **Timer interrupt**: Periodic tick for scheduling and timekeeping.
- **Communication interrupts**: UART, SPI, I2C, CAN handle data reception/transmission.
- **ADC interrupts**: Conversion complete triggers sampling or control update.
- **GPIO interrupts**: External events (buttons, sensors) trigger handlers.
- **Main loop**: Processes deferred tasks, updates state machines, handles non-time-critical work.

## 7. Zero-Latency Interrupts and Tail-Chaining

Cortex-M processors support zero-latency interrupts (ZLI), which reduces interrupt latency by speculatively prefetching the interrupt handler while the current instruction completes. This can reduce latency to as few as 12 clock cycles.

**Tail-chaining** occurs when one interrupt handler returns and another interrupt is immediately pending — the CPU chains directly to the next handler without restoring context in between. This reduces overhead when multiple interrupts are pending.

## 8. Interrupt Safety and Robustness

### 8.1 Watchdog Integration

Watchdog timers should be kicked periodically, typically in a low-priority task or timer interrupt. If the system hangs or an ISR takes too long, the watchdog triggers a reset.

### 8.2 Fault Handling

Interrupt-related faults (e.g., interrupt firing when disabled, stack overflow in ISR) should trigger fault handlers that log diagnostics and recover or reset safely.

### 8.3 Testing

Interrupt handling is difficult to test because it depends on precise timing. Techniques include:
- **Interrupt injection**: Software-triggered interrupts for testing handlers.
- **Stress testing**: High interrupt rates to verify worst-case behavior.
- **Logic analyzer verification**: Confirm interrupt timing and priority.

## 9. Performance Optimization

- **Minimize ISR execution time**: Profile ISRs and move non-critical work to deferred processing.
- **Optimize priority assignment**: Use schedulability analysis to assign priorities that meet all deadlines.
- **Reduce interrupt rates**: Where possible, batch data or use DMA to reduce interrupt frequency.
- **Use DMA**: Direct Memory Access transfers data without CPU intervention, reducing interrupt overhead for large transfers.
- **Tail-chain optimization**: Ensure ISRs are ordered to maximize tail-chaining benefit.

## 10. NVIC Configuration: A Register-Level Example

Interrupt priorities on Cortex-M are set through the NVIC's `IPR` (Interrupt Priority Register) array. Each implemented priority bit occupies the top bits of a byte; the number of implemented bits is set by `AIRCR.PRIGROUP` (or the `PRIO_BITS` implementation-defined field). A concrete sequence for STM32 (8 priority bits, 4 bits implemented by default via `NVIC_PRIORITYGROUP_4`):

```c
// USART1_IRQn = 37 on STM32F4; TIM2_IRQn = 28
NVIC_SetPriority(USART1_IRQn, 5);  /* mid priority */
NVIC_SetPriority(TIM2_IRQn,   2);  /* high priority: motor control tick */
NVIC_EnableIRQ(USART1_IRQn);
NVIC_EnableIRQ(TIM2_IRQn);
```

`NVIC_SetPriority` computes the byte offset (`IRQn >> 2`) and shifts the priority into the correct nibble. Two subtleties matter. First, lower numeric values are *higher* priority — a common beginner inversion. Second, priorities that differ only in sub-priority bits cannot preempt each other; `PRIGROUP` must be chosen so that preemption bits align with the RTOS's priority model (FreeRTOS maps task priorities onto NVIC priorities via `configMAX_SYSCALL_INTERRUPT_PRIORITY`, and ISRs that call `xQueueSendFromISR` must be at or below that threshold — "from ISR" API calls above it are a classic source of corrupted kernel state).

## 11. Quantifying Interrupt Load

Whether an interrupt-driven design is viable is an arithmetic question. Suppose a UART receives 115200 baud 8N1 traffic — roughly 11,520 bytes per second worst case. An ISR-per-byte design fires 11,520 times per second; each firing costs ~200 ns entry/exit plus handler work, consuming ~5–10% of a 168 MHz CPU. A 1 kHz control timer adds 1,000 firings/sec. A DMA-driven design instead fires once per buffer (e.g., 64 bytes → 180 interrupts/sec), an order-of-magnitude reduction. The rule of thumb: interrupt rate × ISR WCET must remain well under 100% CPU, with margin for worst-case nesting — a task set analysis applied to interrupts, where each ISR is a highest-priority "task" with its own period and execution time.

## 12. Race Conditions: A Concrete Failure

Consider a 32-bit counter `volatile uint32_t ticks` incremented in a timer ISR and read by main-loop code on a 32-bit Cortex-M. Single-writer/single-reader 32-bit accesses are atomic on ARM, so `ticks++` in the ISR and `uint32_t t = ticks` in the loop are each safe. The classic bug appears when the main loop does a read-modify-write, e.g., `ticks += 1000` — the ISR can fire between the load and store, losing an increment. The fix is a critical section (`__disable_irq()`/`__enable_irq()` or `taskENTER_CRITICAL`), which is safe here because the Cortex-M critical-section primitives only mask faults-exceptions-group interrupts, not all — precision matters.

A subtler variant involves flag clearing: an ISR that clears a peripheral flag *before* reading the data register can lose an edge if the hardware sets the flag again in between. The robust pattern is read-data-then-clear, or rely on the hardware's atomic flag semantics documented in the reference manual. These are exactly the bugs that survive months of bench testing and appear only under field interrupt rates.

## 13. Exercises

1. **Priority assignment.** Assign NVIC priorities for: emergency-stop GPIO (must preempt everything), 10 kHz motor PWM update (WCET 4 µs), 1 kHz sensor sampler (WCET 20 µs), and UART RX (WCET 2 µs at up to 1 Mbaud bursty). Compute worst-case blocking for each and verify no ISR WCET sum exceeds its period budget.
2. **Latency budget.** On a 168 MHz Cortex-M4, measure (or estimate) the path: interrupt assert → NVIC → ISR first instruction (≈12 cycles) → handler prologue → first useful work. Compare with and without one level of nested preemption. Express the result in microseconds and discuss which firmware choices most affect it.
3. **Race condition hunt.** Given `volatile bool flag` set in an ISR and polled in a loop, then cleared in the loop after processing: show how an event occurring between "process" and "clear" is lost, and rewrite using a counter or critical section that cannot lose events.
4. **DMA sizing.** A system must stream 44.1 kHz stereo 16-bit audio continuously. Compare ISR-per-sample, per-32-sample-block with DMA double-buffering, and per-256-sample-block approaches on interrupt rate, worst-case latency, and RAM cost.
5. **Nesting depth.** If five interrupt sources can nest arbitrarily and each ISR uses a 128-byte stack frame, compute worst-case stack consumption and explain how `configMAX_SYSCALL_INTERRUPT_PRIORITY` and priority grouping bound it in practice.

## 14. System-Level Interrupt Architecture Patterns

At system level, interrupt design converges on a small set of proven patterns worth naming explicitly:

- **ISR-does-minimum**: the handler clears the source, captures essential data to a lock-free buffer or queue, and defers everything else. The UART example in Section 4.1 is canonical; the same pattern applies to DMA-complete, ADC-conversion, and communication ISRs.
- **One owner per peripheral**: exactly one ISR (or DMA channel) owns each interrupt source; sharing an IRQ line between subsystems requires a demultiplexing scheme and is a common source of priority bugs.
- **Rate-monotonic ISR priorities**: assign NVIC priorities by deadline criticality, verified by schedulability analysis treating each ISR as a task with period = minimum interrupt interval and WCET = measured handler time. Starvation is rare but real when a high-rate ISR at high priority consumes the CPU.
- **Tail-chaining awareness**: order ISRs so that returning from one naturally chains into the next pending handler — Cortex-M hardware does this with zero context-restore overhead, effectively amortizing interrupt entry cost across back-to-back events.
- **Exception-to-ISR separation**: faults (HardFault, MemManage, BusFault) go to dedicated handlers that log to retained RAM or flash before reset — the difference between a debuggable field failure and a silent reboot loop. Retained-RAM crash dumps survive watchdog resets on most MCUs and are the single highest-value debugging investment in deployed firmware.

## 15. Vector Table Mechanics and Handler Implementation

The vector table deserves explicit treatment because it is the contract between hardware and firmware. On Cortex-M, the table begins at the vector base (set by `VTOR`, allowing runtime relocation for bootloaders or multi-image systems) and contains 16 core exception vectors followed by device-specific IRQ vectors. Each entry is a 32-bit address of the handler's first instruction — the hardware fetches it directly, with no indirection or runtime lookup.

Two implementation realities matter. First, unused interrupt vectors should point to a defined "unexpected interrupt" handler rather than the default infinite loop, because a spurious or misconfigured interrupt that silently hangs is far harder to diagnose than one that faults and dumps state. Second, handler names are link-time symbols: `void USART1_IRQHandler(void)` must match the vector name exactly or the linker script/startup assembly resolves the vector to a default stub — a mismatch produces a device that boots fine but silently drops the peripheral's interrupts. Modern vendor SDKs (STM32 HAL, ESP-IDF, Zephyr's devicetree) generate these bindings automatically, which is why register-level projects that hand-roll the vector table gain flexibility at the cost of this entire class of integration bugs.

## 16. Event-Driven Architecture at System Level

The interrupt primitives of Sections 1–9 compose into a system-level pattern that deserves explicit articulation: the **event loop with deferred work queue**. In this architecture, ISRs are pure producers — they capture minimal data and post events to a queue; a single consumer loop dispatches events to handlers. This inverts control flow: instead of tasks polling or blocking, the system is a queue of timestamped events processed in priority order.

The benefits are structural: timing analysis reduces to queue-depth bounds and per-event WCET; tasks never need to know which peripheral produced an event; and adding a new device means adding a new event type rather than restructuring the main loop. The costs are equally real: queue overflow under interrupt bursts requires explicit drop policies (which events may be lost?); event ordering across sources must be defined; and the consumer loop itself becomes a schedulability problem — it must drain events fast enough that latency stays bounded, which is a queueing-theory calculation (arrival rate × service time < 1 with margin).

This pattern underlies most bare-metal and RTOS firmware: FreeRTOS queues, Zephyr's message queues, and event-driven kernels like protothreads/coupled coroutines are all implementations of the same idea — separate the "when" (interrupt-driven, immediate) from the "what" (deferred, schedulable).

## 17. Summary

Interrupts are the lifeblood of real-time embedded systems, providing the mechanism for hardware events to preempt normal execution with microsecond latency. The NVIC on ARM Cortex-M processors provides sophisticated nested interrupt support with configurable priorities. Effective ISR design requires minimal execution time, deferred processing for complex work, and careful shared-data protection. Interrupt-driven architectures maximize responsiveness and efficiency, while priority assignment and WCET analysis ensure that all deadlines are met. As embedded systems grow more complex, interrupt management remains a critical skill for firmware engineers.

## 18. Worked Example: Building an End-to-End Latency Budget

A concrete example makes the abstract numbers tangible. Consider an industrial controller on a Cortex-M4F running at 168 MHz that must respond to a motor-overcurrent fault within 10 µs. The fault arrives as an external interrupt line (EXTI) from a comparator.

The end-to-end latency chain has five components:

1. **Interrupt propagation**: the comparator output must be synchronized to the MCU clock domain (typically 2–4 synchronizer-flop cycles, ~12–24 ns at 168 MHz) plus comparator and optocoupler delay (~1 µs budgeted).
2. **Interrupt entry**: the NVIC latches the pending bit, arbitrates priority, and pushes context. On Cortex-M this is a fixed 12-cycle sequence (push 8 registers + vector fetch), roughly 71 ns at 168 MHz.
3. **ISR execution**: read the ADC result register, compare against threshold, set the brake GPIO, log the event index. Say 80 instructions averaging ~1.5 cycles each with wait states — budget 150 cycles ≈ 0.9 µs.
4. **Memory stalls**: flash wait states or bus contention can stretch each instruction; add 50% margin ≈ 0.45 µs.
5. **Deferred work scheduling**: the heavy logging and telemetry work goes to the event queue, which the main loop drains at its next iteration — this adds up to one main-loop period of latency for *non-safety* effects, which is acceptable because the brake was already applied in the ISR.

Summing: 1.0 + 0.07 + 0.9 + 0.45 ≈ 2.4 µs worst case against the 10 µs deadline — comfortable margin. The exercise demonstrates the standard method: decompose the latency chain, assign a budget to each stage, verify each stage's measured WCET against its allocation, and add margin only where the analysis cannot prove the bound.

The same budget exercise applied poorly — by measuring only the ISR body in a test harness — would have missed the synchronizer delay and flash-stall components entirely, which is precisely how "it passed in the lab" failures happen in the field.

## 19. Exercises

1. On a Cortex-M, why does lowering a *higher-numbered* NVIC priority preempt a lower-numbered one? Draw the priority-group register fields for a system needing four preemption levels and two sub-priority levels.
2. An ISR reads a 16-bit ADC result while the main loop also reads it. Show two correct synchronization patterns (volatile + critical section vs. read-modify-write-free snapshot) and explain why a plain `volatile` read of two 8-bit halves can tear.
3. A UART ISR fires every 87 µs and takes 12 µs worst case. What is the maximum sustainable interrupt load? If a second device adds a periodic interrupt at the same rate, does the system remain schedulable? Justify with utilization arithmetic.
4. Design a deferred-processing queue with overflow policy: which events may be dropped, which must never be dropped, and how does the consumer detect and report drops?

## 20. Further Reading

- ARM, *Cortex-M4 Devices Generic User Guide* — NVIC architecture, exception model, and instruction timings.
- Buttazzo, G.C. (2011). *Hard Real-Time Computing Systems* — schedulability theory and response-time analysis underpinning interrupt-driven designs.
- Barr, M. (2012). *Programming Embedded Systems in C and C++* — practical ISR design patterns and shared-data rules.
- Kirsch & Wolff van Galen, "Understanding the New ARM Cortex-M Processors" — concise treatment of NVIC priority grouping and tail-chaining.
