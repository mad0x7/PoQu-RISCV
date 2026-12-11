<h1 align="center">PoQu RISC-V</h1>
<p align="center"><strong>Classical and post-quantum secure boot on an Arty A7-100T FPGA</strong></p>
<img width="4800" height="2700" alt="Secure-Boot SoC Diagram" src="https://github.com/user-attachments/assets/98c6c68d-b5b3-4a84-a897-00bad34fc04d" />
<p align="center">
  <a href="#three-boots-on-one-board">Board demonstration</a> ·
  <a href="docs/reports/project-report.pdf">Project report (PDF)</a> ·
  <a href="docs/reports/team-presentation.pdf">Slides (PDF)</a> ·
  <a href="docs/reproduce.md">Reproduce the results</a>
</p>

A device can read its firmware from flash memory as soon as it powers on. But how does it know that the program it found is the one it should run? We built **PoQu RISC-V**, a small RISC-V computer on a programmable chip (an FPGA), to answer that question. Its startup software checks the firmware. A guard in the hardware prevents the processor from executing the application until those checks pass.

The most revealing test was a **correctly signed but outdated program**. Our board refused to run it. A modified copy of the current program also stopped, but for a different reason: its contents had changed. Only the approved current version ran and printed its own success message.

<p align="center">
  <a href="fpga/evidence/images/full/arty-a7-100t-labeled.jpg"><img src="fpga/evidence/images/full/arty-a7-100t-labeled.jpg" width="600" alt="Full photograph of the Digilent Arty A7-100T: marker 1 points to the micro-USB connection and marker 2 to the Artix-7 FPGA."></a><br>
  <strong>The board on our bench.</strong> ① Micro-USB connection for serial output. ② Artix-7 100T FPGA running our design.
</p>

## What we built

**Electronics and communication engineering.** We brought up the 32-bit Ibex RISC-V processor on the FPGA and ran a bare-metal C program that printed over the serial port (UART). We then connected Ibex to on-chip memory, a flash reader, a custom arithmetic accelerator and the execution guard. Together these form a system-on-chip (SoC). [Hardware milestones](docs/project-map.md) · [Vivado implementation reports](fpga/evidence/implementation)

**Cybersecurity.** The startup software requires two digital signatures on the same firmware description: **ECDSA P-256** (classical) and **ML-DSA-44** (post-quantum). “Post-quantum” means the signature is designed to resist attacks by future quantum computers. It runs on ordinary digital hardware; this is not quantum cryptography and uses no quantum communication channel. [Boot policy and trust model](docs/architecture.md)

### From power-on to the first application instruction

<p align="center">
  <a href="docs/images/boot-path.svg"><img src="docs/images/boot-path.svg" width="840" alt="Flash is read as data. The trusted boot ROM checks the image and record, using the NTT accelerator for signature math. Only the verified RAM region becomes executable."></a><br>
  <strong>The boot path.</strong> Read left to right: external flash → trusted startup code → guarded application memory.
</p>

1. **Read, but don't run.** The processor starts in trusted read-only memory (ROM), checks the image format and minimum version, and copies the candidate firmware from flash into RAM. Execution from RAM is still blocked.
2. **Verify the copy.** The ROM hashes those RAM bytes with SHA-256 and checks both signatures on the description containing that hash. A number-theoretic transform (NTT) accelerator handles polynomial arithmetic for ML-DSA; software still decides whether the signature is valid.
3. **Unlock only what passed.** The ROM authenticates a separate data record with HMAC-SHA-256 before decrypting it with AES-128-CTR. Only then does the guard let the processor execute the verified bytes and prevent further writes to them until reset.

## Three boots on one board

On 8 December 2026, we tested three flash images against the **same boot ROM**. Each capture below is the full serial terminal image from the physical Arty board, not a simulation. Select an image to read it at its original resolution.

<p align="center">
  <a href="fpga/evidence/images/full/valid.png"><img src="fpga/evidence/images/full/valid.png" width="820" alt="Physical board accepts version 2, verifies both signatures and the data record, hands off, and prints CORRECT FIRMWARE Booted."></a><br>
  <strong>1 · Approved firmware runs.</strong> The ROM prints <code>HANDOFF</code>. The next line, <code>CORRECT FIRMWARE Booted</code>, comes from the application itself.
</p>

<details>
<summary><strong>Compare the two rejections: changed contents versus an old version</strong></summary>

<p align="center">
  <a href="fpga/evidence/images/full/digest.png"><img src="fpga/evidence/images/full/digest.png" width="820" alt="Physical board accepts the version, then reports SHA-256 mismatch and rejects the modified firmware."></a><br>
  <strong>2 · Modified firmware stops at the hash check.</strong> The version passes, but <code>SHA-256 mismatch</code> shows the bytes no longer match the signed description.
</p>

<p align="center">
  <a href="fpga/evidence/images/full/rollback.png"><img src="fpga/evidence/images/full/rollback.png" width="820" alt="Physical board reports image version 1 below the minimum of 2, then prints ROLLBACK detected. Firmware rejected."></a><br>
  <strong>3 · Older signed firmware stops at the version check.</strong> Version 1 is below the minimum of 2. The ROM rejects it before hashing or verifying signatures.
</p>

</details>

[Board evidence and programming records](fpga/evidence/README.md) · [Matched images for replay](fpga/programming/README.md)

## Evidence and limits

| Engineering question | Measured result |
| --- | --- |
| **Does the policy hold beyond the three board runs?** | The [full-system simulation](fpga/evidence/secure-boot-matrix.txt) exercised 13 cases: two accepted boots and eleven expected rejections. The [testbench](simulation/README.md) also checked the execution guard and that a rejected record left no plaintext for the application. |
| **Did the design meet its FPGA timing target?** | At **25 MHz**, the [routed design](fpga/evidence/implementation) had +6.444 ns setup slack and +0.058 ns hold slack. It used 4,404 lookup tables, 2,536 registers, 82 block RAM tiles and 5 DSP blocks. |
| **How much work did the accelerator save?** | In a [matched Ibex simulation](hardware/soc_prototype/docs/SIMULATION_RESULTS.md), forward NTT fell from 79,548 to 53,144 cycles (**33.19% fewer**). A complete ML-DSA-44 verification fell from 5,158,599 to 4,834,935 cycles (**6.27% fewer**). These are simulated CPU cycles, not measured board boot times. |

Secure boot checks authorization and integrity, **not whether the approved program is bug-free**. This research prototype trusts its FPGA configuration and boot ROM, uses public demo storage keys, and enforces a fixed minimum version rather than a persistent rollback counter. Physical attacks and side-channel resistance were not evaluated. [Trust boundary](docs/architecture.md#trust-boundary) · [Future work](docs/project-comparison-and-future-scope.md)

## Explore the repository

| Directory | What to look for |
| --- | --- |
| [hardware/](hardware/README.md) | Ibex bring-up, NTT accelerator, bus interface, flash reader and execution guard. |
| [software/](software/README.md) | Boot ROM, example firmware, C and Python cryptography, ML-DSA library and test vectors. |
| [simulation/](simulation/README.md) | Full-system boot scenarios and standalone guard tests. |
| [fpga/](fpga/README.md) | Vivado scripts, board captures, routed reports and the [catalog of 13 FPGA builds and eight flash images](fpga/programming/INVENTORY.md). |
| [tools/](tools) | Firmware and test-image builders, simulation runner and serial capture tools. |
| [docs/](docs/project-map.md) | Project milestones, engineering guides, reports and [what is public versus lab-only](docs/record-inventory.md). |

## Try it without a board

On Linux with Python 3.11+, GCC, GNU Make, OpenSSL and Icarus Verilog (`iverilog` and `vvp`):

```sh
git clone https://github.com/mad0x7/PoQu-RISCV.git
cd PoQu-RISCV
make check
```

This checks the classical cryptography, 115 supported ML-DSA test vectors, the NTT and the boot guard. To run the whole boot sequence in simulation, follow the [build and test guide](docs/reproduce.md).

**Team:** Shaunak Guchhait brought up Ibex on the Arty A7-100T and [ran custom C over UART](fpga/evidence/images/ibex-custom.png). Madhav contributed the ML-DSA and NTT baseline; Chirag Khanna contributed the classical cryptography implementations. The integrated secure-boot demonstration is a team result. [Contributions and evidence](docs/contributions.md) · [Licensing](LICENSE)
