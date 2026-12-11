# QuantaCrypt-RISC-V project map

Group G6 · Documentation and evidence reviewed 8 December 2026

The project started with a proposal for post-quantum-ready secure boot on an FPGA. The team brought up Ibex, ran a standalone number-theoretic transform (NTT) accelerator on the Arty A7-100T, integrated it with ML-DSA-44 in RTL simulation, then reused that integration in a hybrid secure-boot and protected-storage demonstrator. The team has since flashed the FPGA and confirmed that **valid firmware passed on the board**. Tampered firmware and a signed below-floor image have simulation evidence and still need board results. [December FPGA work report](fpga_run2/QuantaCrypt-SoC-Work-Report-2026-12-07.docx) · [Board validation](#board-validation)

[Technical guides](#technical-guides) · [Reading order](#reading-order) · [Board validation](#board-validation) · [Progressive model comparison](#progressive-model-comparison) · [Material for the final report](#material-for-the-final-report) · [Source register](#source-register)

## Technical guides

1. Start with the current hardware diagram and follow one boot from reset to the application’s verdict. [Full SoC working guide](project_guides/soc-working-guide.md)
2. Trace how the board was built, programmed and observed at each milestone. [FPGA board guide](project_guides/fpga-board.md)
3. Follow an Ibex instruction fetch, a UART write and a CPU-to-NTT transaction. [Ibex guide](project_guides/ibex.md)
4. Study the butterfly, the two-share design, the BRAM change and the standalone/whole-SoC images. [NTT architecture guide](project_guides/ntt-architecture.md)
5. Follow the SHA-256, ECDSA P-256, HMAC and AES checks and the data each covers. [Cryptography guide](project_guides/cryptographic-algorithms.md)
6. Trace the two firmware programs, ROM/BRAM/flash layout, verification and security assumptions. [Firmware guide](project_guides/firmware.md)

## Reading order

**Project goals → Ibex → ML-DSA-44 software → standalone NTT → CPU-controlled NTT → secure boot and storage → FPGA evidence**

| Step | What to trace | Start here |
| --- | --- | --- |
| 1. Recover the original goal | Identify the firmware authenticity, protected storage and evaluation goals. Note the move from the Zynq equipment proposal to the Arty A7-100T target. Midterm slides 6–10 show the planned flow, Ibex simulation and crypto progress at that stage. | [Synopsis, pp. 1–3](synopsis_final.pdf) · [Midterm evaluation, slides 6–10](G6%20Minor%20Project%20-%20Mid%20term%20eval.pdf) |
| 2. Follow one program on Ibex | Trace C and startup assembly → ELF → RAM initialization file → Vivado bitstream → reset → UART. Use the original PASS transcript in the work record to connect the source to a physical observation. | [Ibex hardware map](ibex_setup/docs/HARDWARE.md) · [November Ibex work record, EXP-006](fpga_run1/WORK_RECORD_2026-11-16.md) · [C programming guide](fpga_run1/RUN_YOUR_OWN_C_PROGRAM.md) |
| 3. Follow ML-DSA-44 in software | Sketch key generation, signing and verification. In verification, identify the signed message, public key, polynomial products and the point where forward and inverse transforms enter. | [ML-DSA demo guide](mldsa44_ibex/mldsa44_ibex/docs/DEMO_GUIDE.md) · [ML-DSA code walkthrough](mldsa44_ibex/mldsa44_ibex/docs/CODE_WALKTHROUGH.md) |
| 4. Trace the standalone accelerator | Draw one butterfly and the data path from the PC to the MMIO wrapper and two coefficient banks. Follow load, start, poll, drain and scrub for one polynomial. Compare the cycle count with the time the host reported. | [Standalone NTT flow](presentation_architecture/standalone-ntt-flow.md) · [NTT code walkthrough](ntt_accelerator/docs/CODE_WALKTHROUGH.md) · [November NTT work report, §§6–8](fpga_run1/NTT_ACCELERATOR_WORK_REPORT.md) |
| 5. Replace the PC with Ibex as the caller | Trace an Ibex load/store through the bridge and identify the C code that converts coefficients at the hardware boundary. Compare the original coefficient storage with the synchronous BRAM variant and the software-only, forward-only and forward-plus-inverse runs. | [Prototype implementation, T2 and T4–T8](soc_prototype/docs/IMPLEMENTATION.md) · [BRAM variant](ntt_accelerator/optimized/README.md) · [Measured simulation results](soc_prototype/docs/SIMULATION_RESULTS.md) |
| 6. Trace one accepted boot and two rejections | Follow the signed image and encrypted record from flash through the loader. Explain when RAM becomes executable. Trace a failed digest and a failed storage tag back to the same locked hardware state. | [Secure architecture and formats](fpga_run2/docs/architecture.md) · [Secure-boot work log, §§5–9](fpga_run2/docs/2026-12-07-secure-boot-work-log.md) · [Three-case simulation screenshot](fpga_run2/imgs/WhatsApp%20Image%202026-12-07%20at%2011.53.36%20AM.jpeg) |
| 7. Read the FPGA and board results | Identify what synthesis, routing, timing, DRC and bitstream generation each established. Follow the BRAM reset issue to the design change and its regression test. Use the Word report’s §§8–11 for the FPGA build and the board update for the later lab result. | [December FPGA work report](fpga_run2/QuantaCrypt-SoC-Work-Report-2026-12-07.docx) · [Final routed timing screenshot](fpga_run2/imgs/WhatsApp%20Image%202026-12-07%20at%202.22.20%20PM.jpeg) · [Board validation](#board-validation) |

For a team walkthrough, sketch the path from memory to execution in steps 2 and 6 side by side, then explain which parts of steps 3–5 are reused when the final loader verifies the post-quantum signature. Finish by matching the two November board demonstrations, the simulation results, the December Vivado results and the later secure-boot board test to the designs below.

## How the designs evolved

| Design | What actually ran | What carried forward |
| --- | --- | --- |
| Minimal Ibex, `arty_top` | The original RAM-loaded firmware printed `Ibex minimal SoC alive`, `RAM and GPIO test: PASS` and repeated `tick` on the Arty A7-100T. This build used 64 KiB initialized RAM and a 50 MHz SoC clock. The work record lists the new C example and visible LED evidence as pending. | RV32IMC core, startup and memory-mapped UART/GPIO conventions. [Work record](fpga_run1/WORK_RECORD_2026-11-16.md) · [Bring-up hardware](ibex_setup/docs/HARDWARE.md) |
| Standalone NTT, `ntt_fpga_top` | The host exercised eight forward/inverse transforms over USB-UART on the 25 MHz board build and checked 4,096 returned share coefficients. | NTT datapath, controller, share interface and MMIO. The high LUT use of the original memories motivated the BRAM redesign. [NTT work report, §§7–8](fpga_run1/NTT_ACCELERATOR_WORK_REPORT.md) |
| Ibex + BRAM NTT, `prototype_arty_top` | The 25 MHz, 256 KiB RAM-loaded prototype ran CPU-driven NTT cases and a three-mode ML-DSA-44 comparison in full-system RTL simulation. The 22 November source handoff packages the firmware and simulation evidence. | CPU-to-NTT bridge, C driver, 256 KiB memory design and forward/inverse offload. [Prototype verification](soc_prototype/docs/VERIFICATION.md) · [Source handoff](soc_prototype/releases/source-handoff-20261122T125908Z/fpga_preparation.zip) |
| Hybrid secure SoC, `secure_arty_top` | The integrated target executes a trusted ROM loader, reads external flash, authenticates the candidate and record, and enables the verified RAM image. The revised build passed the full simulation matrix, produced a routed Vivado bitstream and subsequently passed the valid-firmware board test. | Reuses the earlier CPU and NTT work and adds the boot ROM, read-only flash interface, execution/write guard, integrated C crypto and separate demo payload. The earlier RAM bring-up remains available in the secure source tree as `SECURE_BOOT=0`. [Secure architecture](fpga_run2/docs/architecture.md) · [December work report](fpga_run2/QuantaCrypt-SoC-Work-Report-2026-12-07.docx) · [Board validation](#board-validation) |

### Software and accelerator boundary

- **ML-DSA-44 in C.** The initial package covers pure key generation, signing and verification. Its native ACVP run passed 115 supported NIST cases and skipped 90 outside its API, covering prehash and external-µ cases. The initial ELF was built for Ibex Simple System. The integrated prototype supplied its own linker/startup and UART map, then exercised actual Ibex RTL. [Initial software validation](mldsa44_ibex/mldsa44_ibex/docs/VALIDATION.md) · [Prototype implementation](soc_prototype/docs/IMPLEMENTATION.md)
- **Two transform callers.** The standalone host uses UART packets to drive MMIO. In the SoC, Ibex’s data port drives the bridge and NTT MMIO directly. Both paths load 256 pairs of coefficients, start the transform and drain the paired result. The two lanes compute on additive shares modulo `q = 8,380,417`, with a shared public twiddle table. [Standalone flow](presentation_architecture/standalone-ntt-flow.md) · [MMIO contract](ntt_accelerator/docs/MMIO.md) · [Local bridge and decode](soc_prototype/rtl/ibex_ntt_soc.sv)
- **Software adapts the representation.** The RTL uses canonical residues and returns a normalized inverse. The driver and dispatch account for Dilithium’s Montgomery scaling contract at the boundary. Pointwise products, SHAKE, signature parsing and the verification decision run on Ibex. The secure verify demo exercises forward and inverse offload. Separate arithmetic shares describe the RTL datapath, and the public verification driver uses a zero second share. Physical leakage and fault resistance remain unverified. [C board driver](soc_prototype/sw/board_ntt.c) · [Dispatch](soc_prototype/sw/ntt_dispatch.c) · [Security scope](ntt_accelerator/docs/SECURITY.md) · [Secure architecture](fpga_run2/docs/architecture.md)

## Secure boot walkthrough

```mermaid
flowchart TD
    reset["Reset into trusted boot ROM<br/>RAM execution locked, record buffer cleared"] --> manifest["Read QCB1 manifest from external flash<br/>Check bounds, hybrid profile and version floor"]
    manifest -->|"Policy and format accepted"| stage["Stage candidate in locked RAM<br/>Compare SHA-256 with the manifest digest"]
    stage -->|"Digest matches"| signatures["Verify the same manifest twice<br/>ECDSA P-256 and ML-DSA-44"]
    signatures -.->|"ML-DSA transforms over MMIO"| ntt["BRAM NTT accelerator"]
    signatures -->|"Both signatures valid"| record["Read QCR1 storage record<br/>Verify HMAC over header and ciphertext"]
    record -->|"Tag valid"| decrypt["AES-128-CTR decrypts<br/>Publish record length last"]
    decrypt -->|"Record ready"| handoff["Commit verified RAM range, fence and jump<br/>Payload checks record and reports PASS"]
    manifest -->|"Read, format or policy failure"| reject["Reject, keep execution locked<br/>UART reason, LEDs 1111"]
    stage -->|"Copy or digest failure"| reject
    signatures -->|"Either signature invalid"| reject
    record -->|"Record format or tag invalid"| reject
    decrypt -->|"Decryption fails"| reject
```

Ibex starts at `0x80` in 64 KiB boot ROM. The read-only single-lane SPI peripheral reaches the external QSPI flash. The manifest is at flash offset `0x800000`, and the record is at `0x820000`. The candidate starts at RAM address `0x20000000` in the first 64 KiB of 256 KiB RAM. The guard permits writes while staging and blocks instruction fetches. After approval it permits execution and blocks writes to the exact committed byte range until reset. [Secure architecture and address map](fpga_run2/docs/architecture.md) · [Boot work log, §§3 and 5–7](fpga_run2/docs/2026-12-07-secure-boot-work-log.md)

| Operation | Input and role in the demo | Where it runs |
| --- | --- | --- |
| SHA-256 | Hashes the padded RAM copy and compares it with the digest in the manifest. SHA-256 also supplies the ECDSA prehash and the HMAC primitive. | C on Ibex |
| ECDSA P-256 | Verifies the classical signature on the SHA-256 digest of the 56-byte manifest, using the ROM public key. | C on Ibex through the pinned `p256-m` backend |
| ML-DSA-44 | Verifies a pure detached signature over those same 56 manifest bytes with an empty context and the ROM’s post-quantum public key. | C on Ibex, with forward and inverse polynomial transforms routed to the NTT hardware |
| HMAC-SHA-256 | Authenticates the bounded record’s header and ciphertext with a separate MAC key. The header includes the record ID, sequence, length and AES counter. | C on Ibex |
| AES-128-CTR | Decrypts the authenticated ciphertext into the handoff buffer at `0x20010000`. The launched payload checks the recovered length and bytes. | C on Ibex |

The host builds and signs the package, and the ROM checks it with preinstalled public keys. Integration added a shared C API, a wipe helper and the pinned P-256 backend to the teammate’s four C implementations. The teammate’s work report records the component tests that preceded the secure SoC runs. [Classical crypto work report](fpga_run2/docs/teammate_work_report.md) · [Algorithm reference](fpga_run2/docs/algorithm_reference.md) · [Integration provenance](fpga_run2/docs/sources.md)

The ROM requires hybrid profile `3`, a firmware version of at least `2` and one authenticated record. The original synopsis proposed selectable classical, post-quantum and hybrid profiles. Persistent rollback/replay state, production key provisioning and FPGA configuration authentication are follow-on work. The prototype assumes trusted FPGA configuration and ROM, uses demo storage keys, and launches verified firmware in machine mode. [Synopsis](synopsis_final.pdf) · [Secure architecture, trust boundary](fpga_run2/docs/architecture.md)

### Where to read the implementation

- **Local core and prototype.** Compare the two core implementations, then trace an Ibex request from the C driver through the SoC decode and bridge to the NTT MMIO wrapper. [Original NTT core](ntt_accelerator/rtl/ntt_accelerator.sv) · [Local BRAM core](ntt_accelerator/optimized/rtl/ntt_accelerator.sv) · [Board driver](soc_prototype/sw/board_ntt.c) · [Local SoC](soc_prototype/rtl/ibex_ntt_soc.sv) · [NTT MMIO wrapper](ntt_accelerator/rtl/ntt_mmio.sv)
- **Secure target on the teammate’s laptop.** In the `minorproj_soc` tree named in the handoff, trace `tools/build_secure.py` → `software/boot/format.h` and `software/boot/main.c` → `soc_prototype/rtl/boot_guard.sv` and `spi_flash_read.sv` → `software/payload/main.c`. Read `secure_soc.core` for the simulation build, `simulation/sim_main.cpp` for what the harness observes, and `vivado/secure_arty_top.sv` for the FPGA top. The shared `fpga_run2` is the documentation export. [Work log, §12](fpga_run2/docs/2026-12-07-secure-boot-work-log.md) · [Secure project layout](fpga_run2/README.md)

## Verification and measurements

### Functional evidence

| Layer | Recorded result | Read with it |
| --- | --- | --- |
| Classical crypto workstream, 6 December | Host vectors/oracles passed for SHA-256, P-256, AES-CTR and HMAC. Its bare-metal self-test passed on Ibex RTL, including storage tamper rejection. | [Teammate work report, §3](fpga_run2/docs/teammate_work_report.md) |
| CPU-controlled prototype | The CPU NTT image passed 24 independent cases, including a cancellation and recovery check in the same firmware. The comparison passed all three ML-DSA modes across two retained-RAM boots, and accelerated NIST key-generation case 1 matched its expected keys in Ibex RTL. | [Prototype verification](soc_prototype/docs/VERIFICATION.md) · [Comparison UART log](soc_prototype/build/compare-final/sim.log) |
| Secure SoC, revised RTL | Four host crypto test groups passed. The boot guard passed commit, access-boundary and reset checks. After the BRAM reset fix, the NTT checked 33 transforms and 19,130 MMIO responses, and the Ibex bridge checked 11,638 responses. | [Secure verification, BRAM reset follow-up](fpga_run2/docs/verification.md) · [December work report, §§3 and 6](fpga_run2/QuantaCrypt-SoC-Work-Report-2026-12-07.docx) |
| Full secure boot, revised RTL | 13 expected outcomes passed on the SoC with a pin-level SPI flash model. The two accepted boots checked the recovered record. The 11 negative cases covered modified payload, invalid format and image length, each bad signature, a signed below-floor version, disallowed profile, and altered ciphertext, counter, tag or record length. Each rejection kept execution locked and the complete 260-byte handoff buffer cleared. A valid boot reported 9 forward and 4 inverse NTT calls. | [Secure-boot work log, §9](fpga_run2/docs/2026-12-07-secure-boot-work-log.md) · [Updated verification](fpga_run2/docs/verification.md) |

Read the three-case transcript in order. `PAYLOAD PASS` is emitted by the successfully launched program. `REJECT STORAGE` follows valid firmware authentication, while `REJECT DIGEST` stops at the staged image check. The harness prints `PASS` when the observed outcome matches the expectation. The screenshot documents that shorter run, and §9 lists the full matrix. [Simulation screenshot](fpga_run2/imgs/WhatsApp%20Image%202026-12-07%20at%2011.53.36%20AM.jpeg) · [Work log, §9](fpga_run2/docs/2026-12-07-secure-boot-work-log.md)

### Latency

| Measurement boundary | Forward NTT | Inverse NTT | Evidence |
| --- | ---: | ---: | --- |
| Original core, accepted START to first valid output | 6,144 clocks | 7,680 clocks | RTL schedule. The standalone board host took about 16.5 s per transform including UART and host overhead. [November NTT report, §8.3](fpga_run1/NTT_ACCELERATOR_WORK_REPORT.md) |
| Local BRAM core, same core interval | 7,170 clocks | 8,962 clocks | Synchronous BRAM plus output buffering changes the schedule. [BRAM variant](ntt_accelerator/optimized/README.md) |
| Ibex prototype, full offload measured by caller | 53,144 vs. 79,548 software cycles, **1.497×** | 65,432 vs. 86,152 software cycles, **1.317×** | Matched RTL simulation. The offload interval includes conversion, MMIO, polling, transform and cleanup, with UART outside the timed interval. [Simulation measurements](soc_prototype/docs/SIMULATION_RESULTS.md) · [Benchmark data](soc_prototype/build/compare-final/benchmark.json) |
| December secure revision, core START-to-DONE after reset fix | 8,195 clocks | 10,243 clocks | Added clocked BRAM command stage and read waits. [December work report, §6](fpga_run2/QuantaCrypt-SoC-Work-Report-2026-12-07.docx) |

The secure-boot screenshot’s simulated clock counts include boot, SPI and UART. Use the matched prototype benchmark for complete ML-DSA-44 operation times. [Secure work log, §9](fpga_run2/docs/2026-12-07-secure-boot-work-log.md) · [Progressive model comparison](#progressive-model-comparison)

### FPGA implementation

| Stage or issue | What the records show | Source |
| --- | --- | --- |
| November standalone resource pressure | Initial synthesis used 69,819 LUTs against 63,400 available. Medium synthesis used 58,648 (92.50%) and final placement used 58,469 (92.22%), with zero BRAM. The 25 MHz routed design reported setup/hold margins of +9.954/+0.060 ns. Resettable coefficient arrays and selection logic were the reason to change storage. | [NTT work report, §§7 and 10](fpga_run1/NTT_ACCELERATOR_WORK_REPORT.md) · [22 November synthesis utilization](fpga_run1/utilization_report2211%281%29.txt) · [NTT report review](soc_prototype/docs/FPGA_REPORT_REVIEW.md) |
| December constraints and BRAM reset | The team corrected SPI path constraints and narrowed the reset exceptions to the synchronizer. A separate data path fix registered the BRAM commands on the clock, then scrubbed both banks before accepting new input. Targeted `REQP-1839` violations cleared. Default routed DRC warnings dropped from 42 to 21 remaining DSP pipelining recommendations. | [December work report, §§5–7](fpga_run2/QuantaCrypt-SoC-Work-Report-2026-12-07.docx) · [Reset regression summary](fpga_run2/docs/verification.md#bram-reset-follow-up) |
| December utilization | The Word report identifies **4,404 LUTs and 2,536 registers** in the placed secure design, and **4,429 LUTs and 2,523 registers** at synthesis. Figure 3 is a separate summary view with 4,510 LUTs and 2,503 FFs. All three show **82/135 BRAM tiles**, allocated as 64 system RAM, 16 boot ROM and two NTT banks. Figure 3 shows five DSPs. | [December work report, §8](fpga_run2/QuantaCrypt-SoC-Work-Report-2026-12-07.docx) · [Utilization screenshot](fpga_run2/imgs/WhatsApp%20Image%202026-12-07%20at%2012.55.44%20PM.jpeg) |
| December routed timing | At 25 MHz, setup **+6.444 ns**, hold **+0.058 ns** and pulse width **+3.000 ns**, with zero failing endpoints in the summary. Overall setup slack belongs to the constrained SPI chip-select path. The report records internal clock-group slack of +19.588 ns. | [Final timing screenshot](fpga_run2/imgs/WhatsApp%20Image%202026-12-07%20at%202.22.20%20PM.jpeg) · [December work report, §9](fpga_run2/QuantaCrypt-SoC-Work-Report-2026-12-07.docx) |
| December bitstream | Vivado 2026.1 GUI generated `secure_arty_top.bit` for `xc7a100tcsg324-1` on **7 December at 14:24 IST**. The report gives the artifact’s identity and matching firmware inputs. | [December work report, §§10–11](fpga_run2/QuantaCrypt-SoC-Work-Report-2026-12-07.docx) |

Use the November standalone and December secure counts to describe two named configurations. The latter includes the CPU, ROM, system RAM and peripherals. A matched standalone run would isolate the BRAM redesign’s resource savings. Routed timing characterizes the named constraints, which include internal SPI budgets. [Standalone report](fpga_run1/NTT_ACCELERATOR_WORK_REPORT.md) · [December work report, §§8–9](fpga_run2/QuantaCrypt-SoC-Work-Report-2026-12-07.docx)

### Board validation

| Check | Secure RTL result | Physical FPGA result |
| --- | --- | --- |
| Flashing and boot with valid firmware | Two valid boots reached `PAYLOAD PASS` and the launched program checked the plaintext record. | **Passed**, per the team update after the December Word report. |
| Firmware tampering | Changed payload gave `REJECT DIGEST`. Independent altered-signature fixtures gave `REJECT ECDSA` and `REJECT MLDSA`. | **Pending** in the shared evidence. A changed-payload result demonstrates integrity checking. Each signature fixture checks its own verifier. |
| Firmware version rollback | A test image signed by the trusted signers with a version below the ROM floor of `2` gave `REJECT ROLLBACK`. | **Pending** in the shared evidence. Use the distinct below-floor fixture to demonstrate the version check. |

The negative suite also exercised format, length, hybrid policy and record faults in simulation. On the board, name the exact case and capture its UART verdict. A malformed image, a tampered image and an authentic below-floor image test different failure paths. The version result covers a fixed minimum in ROM. [Secure work log, §9](fpga_run2/docs/2026-12-07-secure-boot-work-log.md#9-read-every-result-from-the-integrated-run) · [Board guide](project_guides/fpga-board.md#what-a-secure-board-test-should-show)

### Progressive model comparison

The original targets call the CPU-controlled transform test **P1**, full ML-DSA with forward offload **P2**, and ML-DSA with both directions offloaded **P3**. The P1 RTL run checked the transform path. The prepared `compare-final` benchmark compares P2 and P3 against the software-only baseline with the same ML-DSA workloads and build settings on actual **Ibex RTL in simulation**. Timing uses processor cycles and excludes the UART printing after each operation. The signing samples repeat the same fixed input. [Prototype definitions](PROTOTYPE_TARGETS.md#what-counts-as-a-prototype) · [Design progression](#how-the-designs-evolved) · [Matched benchmark](soc_prototype/build/compare-final/benchmark.json) · [Measurement method](soc_prototype/docs/SIMULATION_RESULTS.md)

| ML-DSA-44 operation | Software cycles | Forward-offload cycles | Both-directions cycles | Both vs. software |
| --- | ---: | ---: | ---: | ---: |
| Key generation | 4,848,676 | 4,742,312 | 4,658,400 | 1.041× |
| Signing | 13,007,059 | 12,288,523 | 11,617,215 | 1.120× |
| Verification | 5,158,599 | 4,918,917 | 4,834,935 | 1.067× |

The simulation comparison is ready for use with its measurement scope. A **matched on-board benchmark** is still outstanding if the intended result is a physical speedup. Use the same routed configuration, clock, software build, inputs and timer boundaries across modes. The secure board boot and the standalone UART test time address different questions and use different workloads. [Prototype benchmark procedure](soc_prototype/docs/FPGA_RUN_GUIDE.md) · [Board verification guide](project_guides/fpga-board.md)

## Evidence for the next phase

1. **Use each work record at its own checkpoint.** The December Markdown work log covers source, firmware and functional simulation. The secure verification page adds scratch routing and stops before bitstream generation. The December Word report records the later GUI build. The target architecture illustration in `presentation_architecture` predates secure integration, so use it for design history and the December architecture document for the implemented flow. [Functional work log](fpga_run2/docs/2026-12-07-secure-boot-work-log.md) · [Scratch verification](fpga_run2/docs/verification.md#bram-reset-follow-up) · [GUI work report](fpga_run2/QuantaCrypt-SoC-Work-Report-2026-12-07.docx) · [Implemented architecture](fpga_run2/docs/architecture.md)
2. **Retain one matched release set.** The Word report identifies the 3,825,995-byte `secure_arty_top.bit` (SHA-256 `6e77d903a276efa496a06d394df0f00dedf30237b21315a285beb744aec95a70`), `build/firmware/boot.mem` and `build/firmware/flash-slot.bin`. Keep the files from the same source build with its reports. The ROM embeds build-specific verification material, so a differently generated flash slot may fail verification. The shared workspace contains the documentation and screenshots. The raw bitstream, matching flash slot and December logs are listed in the Linux project’s evidence index. [Artifact identities and evidence index, §§10–11](fpga_run2/QuantaCrypt-SoC-Work-Report-2026-12-07.docx)
3. **Keep the board case results identifiable.** Save the valid result and the distinct tampering and rollback verdicts with the tested image identity and UART capture. The rejection case should show the appropriate reason, no handoff and the failure LEDs. [Board procedure](project_guides/fpga-board.md#what-a-secure-board-test-should-show) · [Board validation notes, §11](fpga_run2/QuantaCrypt-SoC-Work-Report-2026-12-07.docx)

### Material for the final report

Use this checklist to collect figures, citations and evidence for the department’s five chapters. The guidelines call for labeled figures and tables with units, genuine simulation or experimental results and IEEE references. Keep the original figures and source records with each measurement. [PEC ECE report guidelines](../../Downloads/MINOR%20PROJECT%20REPORT%20GUIDELINES.pdf)

| Future section | Material to collect now |
| --- | --- |
| Introduction | Approved problem statement, scope, objectives and applications from the synopsis and midterm. Note the target board change and which of the proposed policy features the team implemented. [Synopsis](synopsis_final.pdf) · [Midterm evaluation](G6%20Minor%20Project%20-%20Mid%20term%20eval.pdf) · [Implemented policy](fpga_run2/docs/architecture.md) |
| Literature review | Verify the cited paper details from the synopsis bibliography and midterm references. Retrieve the original papers for comparing prior secure boot, post-quantum co-processors and limitations. Retain the standard, vendor and upstream versions used in the design. [Synopsis bibliography](synopsis_final.pdf) · [Standards and source pins](fpga_run2/docs/sources.md) |
| System design and methodology | Use the as-built block diagram, boot flow, CPU map, flash formats and rationale for the NTT and memory choices. Keep the early diagrams identified by their original scope. [Current SoC diagram](project_guides/soc-working-guide.md#current-hardware-map) · [NTT design and images](project_guides/ntt-architecture.md) · [Formats and memory](project_guides/firmware.md) |
| Implementation and results | Gather named build/firmware artifacts and simulation logs, resource/timing evidence at the stated stage, board photo and UART verdicts, and the matched-mode performance table. Label the clocks, units and measurement boundary. [Board and comparison evidence](#board-validation) · [December artifact and report identities](fpga_run2/QuantaCrypt-SoC-Work-Report-2026-12-07.docx) |
| Conclusion and future scope | Keep scope and completed objectives alongside documented limits, such as fixed version floor, demo keys, configuration trust and evidence for functional versus physical security. [Trust boundary and limitations](project_guides/firmware.md#security-assumptions-and-possible-weaknesses) |
| Appendices and handoff | Keep selected code extracts, circuit and memory mappings, board/device datasheets, relevant photos, reference vector provenance and original reports. The guidelines give the eventual formatting and submission requirements. [Board references and evidence manifest](fpga_run2/docs/sources.md) · [Source register](#source-register) |

## Source register

The register covers the material shared in this workspace, including the imported Git snapshot, component ZIP archives, and the two runs’ illustrations and screenshots. The separately shared reading collection preserves a snapshot of those materials. Some reports point to logs, source files and binaries on the teammate’s Linux machine. Use the evidence indexes in the work reports to locate those. [Reading collection](reading%20material/) · [Reading archive](reading%20material.rar) · [November NTT evidence index, §9.1](fpga_run1/NTT_ACCELERATOR_WORK_REPORT.md) · [December evidence index, §11](fpga_run2/QuantaCrypt-SoC-Work-Report-2026-12-07.docx)

### Scope and learning notes

| What to look up | Sources |
| --- | --- |
| Original objectives, methodology, schedule and references | [Submitted synopsis](synopsis_final.pdf) |
| October progress, original diagrams, Ibex Simple System simulation and early AES/HMAC demonstration | [Midterm evaluation](G6%20Minor%20Project%20-%20Mid%20term%20eval.pdf) |
| Early work division, NTT implementation phases, interface sketches and intended verification | [Project context in Markdown](Minor_Project_Context_Ibex_NTT_Accelerator.md) · [Project context in Word](Minor_Project_Context_Ibex_NTT_Accelerator.docx) |
| Early architecture discussion and NTT design alternatives | [20 October NTT design roadmap](%C2%B7%20Design%20NTT%20Accelerator%20Roadmap%20-%202026-10-20_20-37.md) · [Ibex architecture notes](ibex%20architecture.md) |
| Algorithm study and reference implementation exploration | [ML-DSA and NTT derivation notes](mldsa%26ntt.txt) · [NTT learning script](ntt_learning.py) · [Dilithium reference discussion](ChatGPT%20-%20pq-crystalsdilithium%20-%202026-10-20_20-43.md) |
| FPGA terminology, memory design, benchmarking and the original T0–T10 milestone checklist | [Project learning gaps](PROJECT_LEARNING_GAPS.md) · [Prototype targets](PROTOTYPE_TARGETS.md) |

### Ibex, ML-DSA-44 and NTT component documentation

| What to look up | Sources |
| --- | --- |
| Ibex standalone setup, hardware addresses, bring-up checks and upstream pin | [Ibex setup](ibex_setup/README.md) · [Hardware interface](ibex_setup/docs/HARDWARE.md) · [Verification record](ibex_setup/docs/VERIFICATION.md) · [Upstream dependencies](ibex_setup/third_party/README.md) |
| ML-DSA APIs, expected demo transcript, source walkthrough and ACVP results | [ML-DSA-44 package](mldsa44_ibex/mldsa44_ibex/README.md) · [Demo guide](mldsa44_ibex/mldsa44_ibex/docs/DEMO_GUIDE.md) · [Code walkthrough](mldsa44_ibex/mldsa44_ibex/docs/CODE_WALKTHROUGH.md) · [Validation](mldsa44_ibex/mldsa44_ibex/docs/VALIDATION.md) |
| NTT directory layout, suggested learning path, scope and RTL details | [Accelerator README](ntt_accelerator/README.md) · [Start here](ntt_accelerator/docs/START_HERE.md) · [Project overview](ntt_accelerator/docs/PROJECT_OVERVIEW.md) · [Code walkthrough](ntt_accelerator/docs/CODE_WALKTHROUGH.md) · [Generated implementation walkthrough](ntt_accelerator/build/implementation_walkthrough.txt) |
| Register and USB-UART contracts, testing and share-boundary assumptions | [MMIO](ntt_accelerator/docs/MMIO.md) · [UART protocol](ntt_accelerator/docs/FPGA_UART_PROTOCOL.md) · [Verification](ntt_accelerator/docs/VERIFICATION.md) · [Security scope](ntt_accelerator/docs/SECURITY.md) |
| Standalone FPGA learning, setup, readiness, pin provenance and wrapper structure | [FPGA learning guide](ntt_accelerator/docs/FPGA_LEARNING_GUIDE.md) · [Quickstart](ntt_accelerator/docs/FPGA_QUICKSTART.md) · [Readiness notes](ntt_accelerator/docs/FPGA_READINESS.md) · [Build notes](ntt_accelerator/fpga/BUILD_NOTES.md) · [FPGA RTL notes](ntt_accelerator/fpga/RTL_NOTES.md) · [Constraint sources](ntt_accelerator/fpga/constraints/SOURCES.md) |
| Local synchronous-memory implementation, timing contract and evidence | [BRAM variant](ntt_accelerator/optimized/README.md) · [Core/MMIO regression](ntt_accelerator/optimized/build/verification_report.json) · [FPGA wrapper regression](ntt_accelerator/optimized/build/fpga_tests/report.json) |
| Tool dependencies for setup and host-side tests | [Ibex](ibex_setup/requirements.txt) · [NTT UART host](ntt_accelerator/fpga/host/requirements.txt) · [SoC prototype](soc_prototype/requirements.txt) |

### November board work and integrated prototype

| What to look up | Sources |
| --- | --- |
| Standalone Ibex board identification, first UART transcript, serial-session diagnosis and the hand-written C example | [16 November Ibex work record](fpga_run1/WORK_RECORD_2026-11-16.md) · [Run your own C program](fpga_run1/RUN_YOUR_OWN_C_PROGRAM.md) · [Ibex screenshots](fpga_run1/ibex/) |
| Original standalone NTT bring-up, overutilization, timing, physical tests and BRAM optimization plan | [NTT work report](fpga_run1/NTT_ACCELERATOR_WORK_REPORT.md) · [Synthesis utilization](fpga_run1/utilization_report2211%281%29.txt) · [Standalone Vivado schematic](fpga_run1/schematic.pdf) · [NTT screenshots](fpga_run1/ntt/) · [Optimization discussion images](fpga_run1/WhatsApp%20Image%202026-11-16%20at%207.52.12%20PM.jpeg) and [continuation](fpga_run1/WhatsApp%20Image%202026-11-16%20at%207.52.21%20PM.jpeg) |
| Integrated RAM-loaded platform, bridge, firmware adaptation and original report review | [Prototype README](soc_prototype/README.md) · [Implementation](soc_prototype/docs/IMPLEMENTATION.md) · [FPGA report review](soc_prototype/docs/FPGA_REPORT_REVIEW.md) |
| Actual Ibex RTL and benchmark evidence, then prototype board acceptance instructions | [Verification](soc_prototype/docs/VERIFICATION.md) · [Simulation results](soc_prototype/docs/SIMULATION_RESULTS.md) · [FPGA run guide](soc_prototype/docs/FPGA_RUN_GUIDE.md) · [Simulation report](soc_prototype/build/compare-final/sim_report.json) · [Build and firmware identity](soc_prototype/build/compare-final/build_report.json) |
| Architecture drawings for the standalone accelerator and early secure-boot proposal | [Standalone NTT walkthrough](presentation_architecture/standalone-ntt-flow.md) · [Standalone PNG](presentation_architecture/standalone-ntt-architecture.png) · [Standalone SVG](presentation_architecture/standalone-ntt-architecture.svg) · [Early secure-boot walkthrough](presentation_architecture/secure-boot-soc-flow.md) · [Secure proposal PNG](presentation_architecture/secure-boot-soc-architecture.png) · [Secure proposal SVG](presentation_architecture/secure-boot-soc-architecture.svg) |

### December integration and FPGA handoff

| What to look up | Sources |
| --- | --- |
| Secure project layout, expected outputs and initial simulation status | [Secure README](fpga_run2/README.md) |
| Algorithms, educational Python references, C ports and the component team’s verification | [Classical crypto work report, 6 December](fpga_run2/docs/teammate_work_report.md) · [Detailed algorithm reference](fpga_run2/docs/algorithm_reference.md) |
| Final hardware contracts, signed-image and storage formats, policy, upstream pins and standards | [Architecture and integration contracts](fpga_run2/docs/architecture.md) · [Source provenance and standards](fpga_run2/docs/sources.md) |
| Source merge, ROM and payload, functional test matrix and scratch implementation follow-up | [Secure-boot work log](fpga_run2/docs/2026-12-07-secure-boot-work-log.md) · [Verification report](fpga_run2/docs/verification.md) · [Simulation demonstration test notes](fpga_run2/docs/presentation_tests.md) |
| Constraint repairs, BRAM reset root cause, final resource and timing reports, bitstream identity and board checklist | [QuantaCrypt RISC-V — From Prototype to Bitstream](fpga_run2/QuantaCrypt-SoC-Work-Report-2026-12-07.docx) · [Secure Vivado schematic](fpga_run2/schematic.pdf) |
| Simulation images and the notes captured with them | [Three-case terminal](fpga_run2/imgs/WhatsApp%20Image%202026-12-07%20at%2011.53.36%20AM.jpeg) · [Transcript explanation](fpga_run2/imgs/WhatsApp%20Image%202026-12-07%20at%2011.54.03%20AM.jpeg) · [Early progress snapshot](fpga_run2/imgs/WhatsApp%20Image%202026-12-07%20at%2011.56.15%20AM.jpeg) |
| Vivado images for interpreting the implementation | [Synthesis and implementation note](fpga_run2/imgs/WhatsApp%20Image%202026-12-07%20at%201.04.16%20PM.jpeg) · [NTT hierarchy](fpga_run2/imgs/WhatsApp%20Image%202026-12-07%20at%201.30.36%20PM.jpeg) · [Device view](fpga_run2/imgs/WhatsApp%20Image%202026-12-07%20at%2012.54.56%20PM.jpeg) · [Tool power estimate](fpga_run2/imgs/WhatsApp%20Image%202026-12-07%20at%2012.55.17%20PM.jpeg) · [Utilization](fpga_run2/imgs/WhatsApp%20Image%202026-12-07%20at%2012.55.44%20PM.jpeg) and [second copy](fpga_run2/imgs/WhatsApp%20Image%202026-12-07%20at%2012.55.44%20PM%281%29.jpeg) · [Final routed timing](fpga_run2/imgs/WhatsApp%20Image%202026-12-07%20at%202.22.20%20PM.jpeg) |

### Archived versions

- The local Git history has the original NTT README, MMIO, security and verification documents at `2e5b108`. The imported snapshot at `aa52118` adds the early team overview; its NTT and ML-DSA READMEs are earlier versions of the local component READMEs. [Imported team overview](.work/quantacrypt-import/README.md) · [Imported Ibex setup](.work/quantacrypt-import/ibex%20setup/README.md) · [Imported NTT README](.work/quantacrypt-import/ntt_accelerator/README.md) · [Imported ML-DSA README](.work/quantacrypt-import/mldsa44_ibex/README.md)
- The original ML-DSA package contains its README, validation and code walkthrough. The lab ZIP contains the original NTT documentation and board preparation. The 22 November source handoff contains the component documentation, the prepared comparison, and `HANDOFF_README.md` with instructions for the receiving machine. [ML-DSA archive](mldsa44_ibex.zip) · [Standalone NTT lab archive](ntt_accelerator/build/fpga/ntt_arty_a7_100t_lab.zip) · [22 November source handoff](soc_prototype/releases/source-handoff-20261122T125908Z/fpga_preparation.zip) · [Handoff manifest](soc_prototype/releases/source-handoff-20261122T125908Z/handoff_manifest.json)
- The December provenance page records the later team repository revision used for the Python references and the algorithm reference. [Pinned team algorithm references](https://github.com/mad0x7/quantacrypt-riscv/tree/f1886781b98ef2cc62dfa3193139a621d54cb161/algorithms) · [December provenance](fpga_run2/docs/sources.md)
