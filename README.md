# PoQu RISC-V

**How does a device know which software to trust when it powers on?** The program that runs a device is called *firmware*. It often lives in flash memory, where it can be replaced. We built a small RISC-V computer on a programmable chip (an FPGA) that checks its firmware before allowing even its first instruction to run.

On a physical **Digilent Arty A7-100T**, we tried three programs against the same startup checks. The approved program ran. A modified copy did not. An older copy with valid signatures did not run either: its version was below the allowed minimum. [See what the board printed in all three cases.](fpga/evidence/README.md)

The **post-quantum** part is a digital signature designed to resist attacks by future quantum computers. It runs on ordinary digital hardware. This is **not quantum cryptography**: the project uses neither a quantum computer nor a quantum communication channel.

[Project report (PDF)](docs/reports/project-report.pdf) · [Team presentation (PDF)](docs/reports/team-presentation.pdf) · [Project map](docs/project-map.md) · [Reproduce the results](docs/reproduce.md)

[<img src="fpga/evidence/images/arty-a7-100t.jpg" alt="Our Digilent Arty A7 board, with the Artix-7 100T FPGA at its center" width="350">](fpga/evidence/images/arty-a7-100t.jpg)

*The chip at the center of our Arty A7 board holds the processor, accelerator and boot guard described below.*

## What we built

| Perspective | The engineering work |
| --- | --- |
| **Electronics and communication engineering (ECE)** | We brought up the 32-bit Ibex RISC-V processor on the FPGA, ran bare-metal C and read its output over a serial port (UART). We then connected the processor, on-chip memory, an external flash reader and a custom arithmetic accelerator into one system-on-chip (SoC). We verified the logic in simulation and checked timing and resource use after routing the design in Vivado. [Hardware milestones](docs/project-map.md) · [Routed design reports](fpga/evidence/implementation) |
| **Cybersecurity** | The startup program requires two signatures on the same firmware description: **ECDSA P-256** (classical) and **ML-DSA-44** (post-quantum). It also checks the firmware version and authenticates a separate encrypted data record. Hardware enforces the result: unchecked memory cannot execute, and verified code cannot be overwritten until reset. [Boot policy and threat model](docs/architecture.md) |

![Boot path from external flash through the trusted Ibex boot ROM to guarded RAM, with a hardware accelerator for the post-quantum signature math.](docs/images/boot-path.svg)

### From power-on to the first instruction

1. **Read, but don't run.** A trusted startup program in read-only memory checks the image format and version. It copies the candidate firmware from flash to RAM, where execution is still blocked.
2. **Verify the copy.** The program hashes the RAM copy with SHA-256 and checks both signatures on the description containing that hash. A number-theoretic transform (NTT) accelerator handles repeated polynomial arithmetic for ML-DSA; software still makes the signature decision.
3. **Unlock only the checked bytes.** The startup program checks the separate record with HMAC-SHA-256 before decrypting it with AES-128-CTR. If every check passes, it tells the hardware guard exactly which bytes may execute. Otherwise it stops without handing control to the firmware.

## Evidence and limits

| Where the result came from | What it shows |
| --- | --- |
| [Physical FPGA: three serial captures](fpga/evidence/README.md) | Version 2 booted; a changed payload stopped at the hash check; signed version 1 stopped at the version check. These are board observations, not simulator output. |
| [Full-system simulation: 13 cases](fpga/evidence/secure-boot-matrix.txt) | Two accepted boots and eleven expected rejections. The [testbench](simulation/README.md) also checks the execution guard and that rejected storage leaves no plaintext for the application. |
| [FPGA implementation](fpga/evidence/implementation) | The routed design met its 25 MHz target: +6.444 ns setup slack, +0.058 ns hold slack; 4,404 lookup tables, 2,536 registers, 82 block RAM tiles and 5 DSP blocks. |
| [Accelerator benchmark on simulated Ibex](hardware/soc_prototype/docs/SIMULATION_RESULTS.md) | Offloading the forward transform reduced cycles from 79,548 to 53,144 (33.19%). A complete ML-DSA-44 verification fell from 5,158,599 to 4,834,935 cycles (6.27%). These are CPU cycles, **not** a measured reduction in board boot time. |

![Serial output from the physical board: the version passed, the SHA-256 hash did not match, and the firmware was rejected.](fpga/evidence/images/digest.png)

<details>
<summary>Compare the other two serial captures from the same FPGA</summary>

**Approved firmware — the application itself prints the final line.**

![Physical board accepts version 2, hands off control and prints CORRECT FIRMWARE Booted.](fpga/evidence/images/valid.png)

**Older signed firmware — the version check stops it before hashing.**

![Physical board rejects version 1 because the minimum allowed version is 2.](fpga/evidence/images/rollback.png)

</details>

**What secure boot does not promise:** it checks that firmware is authorized and unchanged, not that it is bug-free. This research prototype trusts the FPGA configuration and boot ROM, uses public demo storage keys, and enforces a fixed version floor, not a persistent rollback counter. It is not a certified security product; physical attacks and side-channel resistance were not evaluated. [Trust boundary](docs/architecture.md#trust-boundary) · [Future work](docs/project-comparison-and-future-scope.md)

## Explore the repository

| Directory | Start here for… |
| --- | --- |
| [hardware/](hardware/README.md) | The processor bring-up, NTT peripheral, bus interface, flash reader and execution guard. |
| [software/](software/README.md) | Boot ROM, example firmware, C and Python cryptography, ML-DSA implementation and test vectors. |
| [simulation/](simulation/README.md) | The simulated board, boot scenarios and standalone guard tests. |
| [fpga/](fpga/README.md) | Vivado scripts, [13 FPGA builds and eight matched flash images](fpga/programming/INVENTORY.md), board captures and reports. |
| [tools/](tools) | Firmware and test-image builders, simulation runner and serial capture tools. |
| [docs/](docs/project-map.md) | The design story, engineering guides, reports and [inventory of public versus lab-only material](docs/record-inventory.md). |

## Try it without a board

On Linux with Python 3.11+, GCC, GNU Make, OpenSSL and Icarus Verilog (`iverilog` and `vvp`):

```sh
git clone https://github.com/mad0x7/PoQu-RISCV.git
cd PoQu-RISCV
make check
```

This checks the classical crypto, 115 supported ML-DSA test vectors, the NTT and the boot guard. To see the whole boot in simulation, follow the [toolchain and simulation guide](docs/reproduce.md). To replay the recorded demo on an Arty A7-100T, use the [matched board images](fpga/programming/README.md).

**Team:** Shaunak Guchhait brought up Ibex on the Arty A7-100T and [ran custom C over UART](fpga/evidence/images/ibex-custom.png). Madhav contributed the ML-DSA and NTT baseline; Chirag Khanna contributed the classical cryptography implementations. The integrated secure-boot demonstration is a team result. [Original contributions and evidence](docs/contributions.md) · [Licensing](LICENSE)
