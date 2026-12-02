---
id: "52-index"
title: "Hardware Database Index"
domain: "Hardware"
subdomain: "Database"
abstract: "Index for the hardware database. The primary data is in hardware_db.json (51 entries); this index categorizes entries for navigation and maps them to related corpus treatises in 13_COMPUTER_ARCHITECTURE, 14_DIGITAL_LOGIC, and 15_HARDWARE_DESIGN."
keywords: ["hardware database", "index", "CPU", "GPU", "FPGA", "memory", "storage", "interconnect"]
agent: "agent_hardware"
created: "2026-11-24"
updated: "2026-11-24"
version: "0.1"
sources:
  - "hardware_db.json (same directory)"
evidence_class: "officially_specified"
related: ["13-16", "15-01"]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/52_HARDWARE_DATABASE/INDEX.md
document_type: index
last_reviewed: 2026-11-24
---

# Hardware Database Index

Primary data file: [`hardware_db.json`](hardware_db.json) — 51 entries.
Each entry has: purpose, architecture, interfaces, performance class,
power/thermal notes, limitations, standards, doc sources, verification date.



## Categories

### ISA / CPU families (general-purpose)
| ID | Name | Segment |
|---|---|---|
| hw-x86-64 | x86-64 (Intel/AMD) | Desktop/server/workstation |
| hw-armv8-a | Armv8-A / Armv9-A | Mobile/embedded/server |
| hw-riscv | RISC-V | Embedded/research/emerging |
| hw-apple-silicon | Apple Silicon (M-series) | Client (Mac/iOS) |

### GPU / AI accelerator families
| ID | Name | Notes |
|---|---|---|
| hw-nvidia-gpu | NVIDIA Ampere/Ada/Hopper/Blackwell | CUDA ecosystem leader |
| hw-amd-gpu | AMD RDNA/CDNA | ROCm, MI300X class |
| hw-google-tpu | Google TPU | Cloud-only ML accelerator |
| hw-intel-gaudi | Intel Gaudi/Gaudi3 | NVIDIA alternative |
| hw-asic-illustrative | Custom ASIC/SoC | Representative entry |

### FPGA families
| ID | Name |
|---|---|
| hw-xilinx-fpga | AMD/Xilinx 7-Series, UltraScale+, Versal |
| hw-intel-fpga | Intel Cyclone/Arria/Stratix/Agilex |

### Microcontrollers / SoCs
| ID | Name | Notes |
|---|---|---|
| hw-arm-cortex-m | ARM Cortex-M | MCU family |
| hw-arm-cortex-a | ARM Cortex-A | Application cores (IP) |
| hw-cortex-x | Cortex-X / Neoverse V | High-performance core IP |
| hw-riscv-mcu | RISC-V MCU cores | PULP, SweRV, CV32/64 |
| hw-esp32 | ESP32 / ESP32-S3 | Wi-Fi/BLE IoT SoC |
| hw-stm32 | STM32 | Arm Cortex-M MCUs |
| hw-nordic-nrf | nRF52/53/91 | BLE/cellular IoT |

### DSP
| ID | Name |
|---|---|
| hw-ti-dsp | TI C6000 DSP family |

### Memory standards
| ID | Name | Notes |
|---|---|---|
| hw-ddr5 | DDR5 SDRAM | New client/server standard |
| hw-ddr4 | DDR4 SDRAM | Still widely deployed |
| hw-lpddr5 | LPDDR5/LPDDR5X | Mobile low-power |
| hw-hbm3 | HBM3/HBM3E | GPU/AI stacked memory |

### Storage devices
| ID | Name |
|---|---|
| hw-nvme | NVMe SSD | PCIe-attached flash |
| hw-sata-ssd | SATA SSD | Budget/legacy |
| hw-hdd | HDD | High-capacity bulk |

### Interconnect standards
| ID | Name |
|---|---|
| hw-pcie | PCI Express | Dominant I/O fabric |
| hw-cxl | CXL | Coherent memory/device attach |
| hw-usb4 | USB4 / Thunderbolt | Unified I/O |
| hw-infiniband | InfiniBand / RoCE | HPC/AI fabric |
| hw-ethernet-800g | 400/800GbE | Datacenter Ethernet |

### Server CPU families
| ID | Name |
|---|---|
| hw-intel-xeon | Intel Xeon Scalable | x86 datacenter |
| hw-amd-epyc | AMD EPYC | x86 datacenter |
| hw-aws-graviton | AWS Graviton | Arm server |

## Related corpus treatises

- ISA concepts: `13_COMPUTER_ARCHITECTURE/03_instruction_set_architecture.md`,
  `13-04` (RISC vs CISC), `13-16` (ISA family notes)
- GPU architecture: `13-12`, `13-11` (SIMD/vector)
- Memory hierarchy/caches: `13-09`, `13-10` (coherence)
- DRAM/controllers: `15-02`; storage: `15-03`; interconnects: `15-04`
- Semiconductor/lithography: `14-10`, `15-06`; packaging: `15-05`
- Processor families: `15-01`
- HDL/FPGA/ASIC design: `14-06`..`14-13`

## New entries (v0.2, 2026-12-01)

Added: Arm big.LITTLE/DynamIQ, Apple M4 family, AMD Zen client, Intel
Core P/E-core, NVIDIA H100/B200 class, Google TPU v5/v6, AWS
Trainium/Inferentia, Cerebras/Groq, VisionFive 2, SiFive HiFive,
RP2040/RP2350, Raspberry Pi CM4/CM5, Snapdragon X/mobile, GDDR6X/GDDR7,
NAND flash types, UALink, optical interconnects (CPO/silicon photonics).
Specs are class-level and vendor-reported where noted; verification_date
2026-12-01.

## Maintenance notes

- Performance numbers are order-of-magnitude/class-level; verify against
  vendor spec sheets before citing precisely.
- `verification_date` should be bumped when an entry is re-checked.
- New entries: append to `entries[]` in `hardware_db.json` with the full
  field set; update this index's category tables.
