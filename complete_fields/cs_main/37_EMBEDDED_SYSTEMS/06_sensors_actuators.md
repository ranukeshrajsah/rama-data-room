---
id: emb-006
title: "Sensor and Actuator Interfaces"
domain: "Embedded Systems"
subdomain: "Hardware Interfaces"
abstract: "The electrical and protocol-level interfaces that connect embedded systems to the physical world: analog sensors and ADCs, digital sensors, actuators and drivers, PWM motor control, signal conditioning, and the design of robust sensor-to-actuator pipelines."
keywords: ["sensor", "actuator", "ADC", "DAC", "PWM", "I2C", "SPI", "signal conditioning", "motor control", "analog interface"]
agent: "agent_emerging"
created: "2026-11-24"
updated: "2026-11-24"
version: "0.1"
sources:
  - "Analog Devices application notes on ADC and DAC interfacing."
  - "Texas Instruments motor control application reports."
  - "STMicroelectronics sensor interface documentation."
  - "Horowitz & Hill, 'The Art of Electronics' (reference for analog design)."
verification_status: "unverified_draft"
evidence_class: "widely_accepted_practice"
related: ["emb-002", "emb-005", "emb-007", "emb-008"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/37_EMBEDDED_SYSTEMS/06_sensors_actuators.md
document_type: document
last_reviewed: 2026-11-24
---

# Sensor and Actuator Interfaces

## 1. The Physical Interface Layer

Embedded systems exist to interact with the physical world. Sensors convert physical phenomena — temperature, pressure, light, motion, gas concentration — into electrical signals that the processor can interpret. Actuators convert electrical signals back into physical action — motor rotation, valve opening, light emission, sound production. The interface layer between these physical devices and the digital processor is where embedded engineering meets electrical engineering, and where many design challenges originate.

A robust sensor-to-actuator pipeline involves: physical transduction, signal conditioning, analog-to-digital or digital interface conversion, digital processing, and finally digital-to-physical actuation. Each stage introduces noise, error, delay, and power consumption that must be managed.

## 2. Analog Sensors and ADC Interfaces

### 2.1 Analog Sensor Types

Analog sensors output a continuous voltage or current proportional to the measured quantity. Common types include:

- **Resistive sensors**: Thermistors (temperature), strain gauges (force/pressure), potentiometers (position). Output resistance varies with the measured quantity.
- **Capacitive sensors**: Capacitive touch, proximity, humidity, pressure. Output capacitance varies with the measured quantity.
- **Inductive sensors**: LVDT (linear variable differential transformer), proximity sensors. Output voltage or frequency varies with position.
- **Piezoelectric sensors**: Accelerometers, pressure sensors, microphones. Output charge or voltage proportional to mechanical stress.
- **Optical sensors**: Photodiodes, phototransistors, LDRs. Output current or voltage proportional to light intensity.
- **Hall effect sensors**: Magnetic field sensing for position, current, and speed.

### 2.2 Signal Conditioning

Raw sensor signals are rarely suitable for direct ADC input. Signal conditioning circuits transform the sensor output into a clean, appropriately scaled voltage:

- **Amplification**: Op-amps boost small sensor signals to ADC-usable levels.
- **Filtering**: RC low-pass filters remove high-frequency noise; active filters provide steeper roll-off.
- **Level shifting**: Translate sensor output to the ADC's input voltage range (typically 0–3.3V or 0–5V).
- **Buffering**: High-impedance sensors need buffer amplifiers to prevent loading.
- **Isolation**: Galvanic isolation (opto-isolators, digital isolators) protects sensitive electronics from high voltages or ground loops.

### 2.3 ADC Fundamentals

Analog-to-digital converters sample the analog signal and convert it to a digital value. Key parameters:

- **Resolution**: Number of bits determines quantization levels. 12-bit ADC = 4096 levels; 16-bit = 65536 levels.
- **Sampling rate**: How often the ADC samples. Must be at least 2× the highest frequency of interest (Nyquist theorem), typically 10× for good accuracy.
- **Input range**: Typically 0–Vref or ±Vref. Vref can be internal or external.
- **Accuracy**: INL (integral nonlinearity), DNL (differential nonlinearity), offset, gain error.
- **Conversion time**: Time to complete one conversion. SAR ADCs are fast (microseconds); sigma-delta ADCs are slower but higher resolution.

### 2.4 ADC Architectures

- **SAR (Successive Approximation Register)**: Fast, medium resolution (8–16 bits), low power. Dominant for general-purpose embedded ADCs.
- **Sigma-delta (ΣΔ)**: High resolution (16–24 bits), low speed, excellent noise rejection. Used for precision measurements.
- **Pipeline**: High speed, medium resolution. Used in communications and high-frequency applications.
- **Flash**: Very high speed, low resolution. Used in oscilloscopes and communications.

## 3. Digital Sensors and Interfaces

Digital sensors communicate over standardized protocols, eliminating the need for ADC and signal conditioning at the MCU:

### 3.1 I2C Sensors

I2C is the most common sensor interface for low-speed, low-power applications. Sensors like temperature (TMP102, BME280), humidity, pressure (BMP280), accelerometers (MPU6050), and magnetometers communicate over I2C at 100 kHz (standard) or 400 kHz (fast) or 1 MHz (fast-plus).

Advantages: Simple two-wire interface, multi-drop capability, low power. Disadvantages: Limited speed, requires pull-up resistors, half-duplex.

### 3.2 SPI Sensors

SPI provides higher speed (10–50 MHz) for sensors requiring faster data rates: high-resolution ADCs, digital compasses, gyroscopes, and display drivers.

Advantages: Full-duplex, high speed, simple protocol. Disadvantages: Requires separate chip select per device, more wires than I2C.

### 3.3 UART Sensors

Some sensors output data over UART (GPS modules, cellular modems, some gas sensors). Simple asynchronous serial at 9600–115200 baud.

### 3.4 Digital Sensor Protocols

- **1-Wire**: Dallas Semiconductor protocol for temperature sensors (DS18B20) and EEPROM. Single wire, parasite-powered option.
- **Modbus**: Industrial protocol for sensors and actuators over RS-485 or TCP/IP. Widely used in building automation and industrial control.
- **CAN**: Automotive sensor networks use CAN bus for wheel speed, temperature, pressure, and other sensors.

## 4. Actuators and Drivers

### 4.1 Actuator Types

- **DC motors**: Continuous rotation, speed controlled by PWM duty cycle.
- **Servo motors**: Position-controlled DC motors with internal feedback. Controlled by PWM pulse width.
- **Step motors**: Precise position control in discrete steps. Require driver ICs.
- **Solenoids**: Linear or rotary actuators for valves, locks, relays.
- **Relays**: Electromechanical switches for high-power loads.
- **LEDs**: Light emission, brightness controlled by PWM.
- **Speakers/buzzers**: Sound production via PWM or DAC.
- **Displays**: OLED, LCD, e-ink, LED matrices.

### 4.2 Motor Control

Motor control is one of the most demanding embedded applications, requiring precise timing and often closed-loop feedback:

- **H-bridge drivers**: Control DC motor direction and speed via PWM. Driver ICs (DRV8833, TB6612, L298N) handle current amplification.
- **BLDC/PMSM control**: Brushless DC and permanent magnet synchronous motors require commutation, often sensorless (using back-EMF detection) or with Hall sensors/encoders. Dedicated motor control MCUs (STM32 G4, NXP S32K) have specialized peripherals.
- **Step motor drivers**: Microstepping drivers (A4988, DRV8825, TMC2209) provide smooth motion and high torque.
- **Servo control**: PWM pulse width determines position; feedback potentiometer closes the loop internally.

### 4.3 Power Stages

Actuators often require more current than MCU GPIO can provide (typically 20–40 mA per pin). Driver circuits bridge this gap:

- **Transistors**: NPN/PNP BJTs or N-channel/P-channel MOSFETs for switching.
- **Darlington arrays**: ULN2003 for driving multiple low-current loads.
- **Gate drivers**: For high-power MOSFETs/IGBTs in motor drives and power conversion.
- **H-bridges**: Integrated motor driver ICs with protection features (overcurrent, thermal shutdown).

## 5. PWM and Timing Interfaces

Pulse-width modulation is the primary method for controlling actuator intensity:

- **LED brightness**: PWM duty cycle controls average current.
- **Motor speed**: PWM duty cycle controls average voltage.
- **Servo position**: Pulse width (typically 1–2 ms within 20 ms period) determines angle.
- **Audio**: PWM can generate simple waveforms for audio output.

PWM peripherals on MCUs generate precisely timed pulses without CPU intervention. Key parameters: frequency, duty cycle, and resolution (bits). Higher resolution allows finer control but requires higher timer clock speeds.

## 6. Communication Between MCU and Peripherals

### 6.1 GPIO

General-purpose I/O pins connect to simple digital sensors and actuators. Configurable as input (with pull-up/down) or output (push-pull or open-drain). Some pins support alternate functions (PWM, ADC, UART).

### 6.2 Analog Interfaces

- **ADC channels**: Direct connection to analog sensors via signal conditioning.
- **DAC outputs**: Generate analog voltages for control or audio.
- **Comparator inputs**: Fast analog comparison for threshold detection.

### 6.3 Serial Interfaces

SPI, I2C, UART, and CAN are the workhorse protocols for sensor and actuator communication. Each has trade-offs in speed, wiring complexity, and power consumption.

## 7. Design Considerations

- **Noise immunity**: Sensor signals are susceptible to EMI, especially in industrial environments. Proper shielding, filtering, and differential signaling help.
- **Grounding**: Single-point ground, star grounding, and ground plane design are critical for analog accuracy.
- **Power supply**: Sensors and actuators may require different voltages than the MCU. Voltage regulators, level shifters, and isolated supplies are needed.
- **Latency**: Sensor sampling and actuator response times must meet system timing requirements.
- **Calibration**: Sensors drift over time and temperature. Calibration procedures (offset, gain, linearization) are essential for accuracy.
- **Fault detection**: Open-circuit, short-circuit, and out-of-range detection protect against sensor/actuator failures.

## 8. Emerging Trends

- **Digital sensor fusion**: Multi-sensor systems combine data from accelerometers, gyroscopes, magnetometers, and barometers for orientation and positioning.
- **MEMS sensors**: Micro-electro-mechanical systems integrate sensing elements on silicon, enabling tiny, low-power sensors for motion, pressure, and environmental monitoring.
- **Smart sensors**: Sensors with integrated processing and communication (e.g., IO-Link, WirelessHART) simplify system design.
- **Integrated motor drivers**: Single-chip solutions combine MCU, gate driver, and protection for BLDC/PMSM motors.
- **Energy harvesting**: Sensors powered by ambient energy (solar, vibration, thermal) eliminate batteries for remote monitoring.

## 9. Worked Example: Temperature Measurement Chain

Consider measuring ambient temperature with a 10 kΩ NTC thermistor in a voltage divider, read by a 12-bit SAR ADC referenced to 3.3 V. The design exercise exposes every stage of the pipeline.

The divider produces V_out = 3.3 × R_ntc/(R_fixed + R_ntc). Near 25 °C the NTC is ~10 kΩ; if R_fixed = 10 kΩ, V_out ≈ 1.65 V — mid-scale, which is optimal because ADC INL/DNL errors are smallest near mid-range and quantization is symmetric. ADC LSB = 3.3 V / 4096 ≈ 806 µV. If the thermistor sensitivity is ~4%/°C near 25 °C, the divider output changes by roughly 1.65 V × 4% ≈ 66 mV/°C, giving ~82 counts/°C — comfortable resolution for ±0.1 °C accuracy *if* the analog front end is clean. That "if" is where designs die: a 1 mV noise pickup on the ADC input is ~1.2 counts ≈ 0.015 °C, but a ground-loop-induced 20 mV ripple is ~0.3 °C of error — larger than the accuracy target.

Mitigations are standard but must be applied deliberately: a 100 nF ceramic + 1 µF electrolytic decoupling pair at the ADC VREF pin; an RC filter (e.g., 1 kΩ + 100 nF, fc ≈ 1.6 kHz) on the analog input to reject PWM and radio noise while passing the slowly varying temperature signal; firmware averaging of 16–64 samples to reduce uncorrelated noise by √N; and ratiometric referencing where the ADC VREF is derived from the same supply as the divider, canceling supply drift. The exercise generalizes: every analog channel deserves a written noise budget — sensor noise, amplifier noise, ADC quantization, and pickup — before layout begins.

## 10. I2C Transaction Anatomy

I2C deserves a protocol-level walkthrough because it is the most common digital sensor interface and the source of many integration bugs. A complete read of a BME280 temperature register (0xFA–0xFC) on a 7-bit address 0x76 bus proceeds:

1. **Start** condition (SDA falls while SCL high), then 7-bit address + R/W=0 (write) — BME280 ACKs.
2. **Register address** 0xFA transmitted, ACK.
3. **Repeated Start** (not Stop!) — a Stop would release the bus and a second master could interleave.
4. Address + R/W=1, ACK; then three data bytes clocked out, the master ACKing the first two and NACKing the last.
5. **Stop** condition.

Common failure modes map to protocol details: missing pull-ups (open-drain bus floats mid-transaction), wrong repeated-Start usage (peripheral NAKs or hangs), clock stretching exceeding the master's timeout (some sensors stretch SCL during ADC conversion — the BME280 datasheet specifies up to ~1 ms in high-precision mode, which a naive driver with a short timeout will misread as a bus fault), and 8-bit vs 7-bit address confusion. On the MCU side, DMA-driven I2C with circular buffers is preferred for high-rate sensors because interrupt-per-byte I2C at 400 kHz consumes measurable CPU and adds jitter.

## 11. PWM Motor Control: Timing Budget

A brushed DC motor driven through an H-bridge at 20 kHz PWM illustrates the actuator timing chain. At 168 MHz with a 16-bit timer, PWM resolution is 168 MHz/20 kHz ≈ 8400 counts — far finer than needed; designers typically prescale to ~10–12 bit effective resolution. Dead-time insertion between high-side and low-side gate signals (typically 100–500 ns) prevents shoot-through; on Cortex-M MCUs this is done in hardware timer "break" and "dead-time" units, not in software, because a 200 ns software dead-time at 168 MHz is only ~34 instructions and cannot tolerate interrupt jitter. Closed-loop speed control runs a PI controller at a lower rate (e.g., 1 kHz) reading an encoder or back-EMF, while the 20 kHz PWM is generated autonomously by the timer — separating fast actuation from slow control, a recurring architectural pattern in embedded systems.

## 12. Sensor Selection and Datasheet Literacy

Choosing a sensor is an exercise in reading datasheets adversarially. The parameters that matter in deployment differ from the headline specs: **noise density** (µV/√Hz or %RH/√Hz) determines resolution under averaging; **offset drift** over temperature (often specified as a ppm/°C or %/°C coefficient) determines calibration interval; **long-term stability/hysteresis** determines whether a one-time factory calibration survives years of cycling; and **self-heating** (power dissipation × thermal resistance) can swamp the measurand itself — a humidity sensor dissipating 200 µW in still air can read several percent high.

Interface-level details repay scrutiny too: I2C sensors may have multiple fixed addresses requiring an enable pin per device; SPI sensors sharing a bus need distinct CS lines (consuming GPIO); some sensors require a stabilization delay after power-up (the BME280 needs ~2 ms before first conversion); and "digital" sensors often still need external pull-ups, level shifting, or ESD protection that analog sensors get via conditioning. A practical selection rubric orders requirements: measurand range and accuracy first, then interface and power, then package/environmental rating (IP67, automotive AEC-Q100), and only then cost — because a $0.50 sensor that drifts 5%/year generates warranty costs exceeding the BOM saving within the first service interval.

## 13. Actuator Safety and Protection Circuits

Actuators are where embedded systems meet physics violently — motors stall, solenoids short, relays arc — and the interface layer must survive abuse that sensors never see. Protection is layered:

- **Current limiting**: motor drivers (DRV88xx, TB67xx) integrate overcurrent detection that shuts down the H-bridge in microseconds — faster than any software response — because a stalled motor can draw 10–50× rated current and destroy both driver and power supply.
- **Freewheeling/clamping**: inductive loads (relays, solenoids, motor windings) generate voltage spikes on turn-off that exceed supply rails; flyback diodes, TVS diodes, or active clamps absorb this energy. Missing clamping is the classic "works on the bench, dies in the field" actuator bug.
- **Thermal management**: driver ICs derate current with temperature; firmware should monitor driver thermal flags and reduce duty cycle or shut down before thermal shutdown triggers.
- **EMI containment**: motor switching generates broadband noise that couples into sensor inputs and communication lines; proper layout (short power loops, gate-driver proximity, snubbers), common-mode chokes, and filtered cable are the countermeasures — an actuator problem that manifests as a sensor-accuracy problem.

The design principle: actuators are treated as hostile loads until proven otherwise. Every actuator interface gets a written fault analysis — stall, short, open, reverse-polarity, ESD — with a specified protection for each, because the cost of a protection component is trivial compared to the field-failure analysis it prevents.

## 14. Exercises

1. **Noise budget.** Design the analog front end for a 0–5 V pressure sensor (0.5–4.5 V output) feeding a 12-bit ADC at 3.3 V. Specify the op-amp gain, output range, filter cutoff for a 100 Hz measurement bandwidth, and expected quantization-limited resolution in kPa. Identify the single largest error source.
2. **I2C timing.** A sensor stretches SCL for 900 µs during conversion. At 400 kHz with 2 bytes transferred, compute total transaction time and determine the minimum I2C timeout the driver must tolerate. Propose a driver state machine that polls the flag correctly.
3. **ADC sampling.** A vibration sensor has energy up to 5 kHz. Specify the minimum ADC sample rate and anti-alias filter order for 40 dB stopband attenuation, given a 12-bit ADC. What happens if the requirement is relaxed to 30 dB?
4. **PWM design.** Specify timer parameters for 25 kHz PWM with ≥10-bit resolution on a 168 MHz MCU, including prescaler and ARR values. Compute the dead-time range available if the timer clock is 84 MHz and the dead-time unit has 7-bit resolution at timer-clock granularity.
5. **Sensor fusion.** An IMU reports accelerometer at 1 kHz and gyroscope at 8 kHz over shared I2C at 400 kHz. Estimate bus utilization for 6 bytes per sample per axis-set and determine whether a single I2C bus suffices or a second bus/SPI migration is needed.

## 15. Calibration and Maintenance Lifecycle

Sensor accuracy degrades in deployment through mechanisms the datasheet rarely quantifies: offset drift with temperature cycling, contamination of exposed sensing elements, mechanical fatigue in MEMS structures, and reference drift in the ADC/voltage reference itself. Mature deployments therefore treat calibration as a lifecycle process, not a factory step:

- **Factory calibration**: per-unit offset/gain correction stored in flash at production test, against a traceable reference. The calibration coefficients are themselves data — they must be versioned and migrated if firmware updates change the measurement path.
- **In-field recalibration**: periodic recalibration against a reference stimulus (e.g., a precision temperature source, a known-weight calibration mass, or a co-located reference sensor) corrects slow drift. Automated recalibration routines run during scheduled maintenance windows.
- **Drift compensation**: for sensors with predictable drift laws (NTC thermistors, electrolytic-based humidity sensors), firmware applies compensation curves; the compensation parameters are part of the calibration data.
- **Health monitoring**: sensor plausibility checks (rate-of-change limits, cross-sensor consistency, residual-vs-model checks) detect degradation before it corrupts decisions — a stuck-at-value sensor that reports a plausible but frozen reading is more dangerous than an obviously failed one.

The economics are clear: a $200 precision sensor on a $5 BOM device is cheaper than the field-service visit it prevents, but only if the calibration data is treated with the same rigor as firmware — versioned, backed up, and recoverable after a board swap.

## 16. Summary

Sensor and actuator interfaces are the bridge between the digital and physical worlds. Analog sensors require careful signal conditioning and ADC interfacing, while digital sensors use standardized protocols like I2C and SPI. Actuators demand power amplification and often complex control algorithms, especially for motors. PWM provides precise control over actuator intensity, and robust communication protocols enable reliable data exchange. Effective interface design requires attention to noise, grounding, power, timing, calibration, and fault handling — the unglamorous but essential engineering that makes embedded systems work in the real world.
