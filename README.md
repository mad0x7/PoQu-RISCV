# PoQu-RISCV · QuantaCrypt

**Hybrid secure boot on an Arty A7-100T FPGA.** Can a processor tell which program it is safe to run when its firmware lives in writable flash? QuantaCrypt answers that question with a 32-bit RISC-V processor, two independent signature checks and a hardware gate that keeps unverified RAM from executing.

[See the board results](fpga/evidence/README.md) · [Read the project report](docs/reports/project-report.pdf) · [Reproduce the tests](docs/reproduce.md) · [Meet the team](docs/contributions.md)

![Boot path: the Ibex boot ROM authenticates a flash image and storage record, uses the NTT for ML-DSA transforms, then commits only the verified RAM range for execution.](docs/images/boot-path.svg)

## What happens at reset?

1. **Copy, don't execute.** The Ibex RV32IMC core starts in trusted on-chip ROM. It reads the candidate image from SPI flash, checks its format and minimum version, and copies it into non-executable RAM.
2. **Require both signatures.** The ROM hashes the RAM copy with SHA-256 and verifies **ECDSA P-256 and ML-DSA-44** over the same manifest. A memory-mapped number-theoretic transform (NTT) accelerator handles the forward and inverse polynomial transforms; the signature decision stays in software.
3. **Check the data, then hand off.** The ROM authenticates a separate storage record with HMAC-SHA-256 before decrypting it with AES-128-CTR. Only after all checks pass does a one-shot hardware register make the verified image executable and write-protected until reset.

## What we measured

| Evidence | Result | Where to inspect it |
| --- | --- | --- |
| Physical Arty A7-100T | Valid firmware booted; a changed payload stopped at SHA-256; a correctly signed version 1 image stopped below the ROM's version floor of 2. | [Three UART captures](fpga/evidence/README.md) |
| Integrated RTL simulation | Two accepted boots and eleven expected rejections, including bad signatures and altered storage. The testbench also checks the execute gate and plaintext buffer. | [Testbench](simulation/README.md) · [case transcript](fpga/evidence/secure-boot-matrix.txt) |
| Routed implementation | At 25 MHz: +6.444 ns setup slack and +0.058 ns hold slack; 4,404 LUTs, 2,536 registers, 82 BRAM tiles and 5 DSPs. | [Vivado reports](fpga/evidence/implementation) |
| Matched Ibex benchmark | Forward NTT: 79,548 → 53,144 cycles (33.19% fewer). Full ML-DSA-44 verification: 5,158,599 → 4,834,935 cycles (6.27% fewer). **Simulated CPU cycles, not board boot time.** | [Measurement method and raw results](hardware/soc_prototype/docs/SIMULATION_RESULTS.md) |

## Repository guide

| Directory | What you'll find |
| --- | --- |
| [hardware/](hardware/README.md) | Ibex bring-up, the original and BRAM-backed NTT, the CPU-to-NTT bridge, flash controller and boot guard. |
| [software/](software/README.md) | Boot ROM, signed payload, C and Python crypto, ML-DSA-44 library and NIST test vectors. |
| [simulation/](simulation/README.md) | Verilator model of the complete SoC and SPI flash; standalone Icarus test for the boot guard. |
| [fpga/](fpga/README.md) | Arty build scripts, matched programming images, UART captures and implementation reports. |
| [tools/](tools) | Firmware and fixture builders, simulation runner, Vivado source export and UART capture tools. |
| [docs/](docs/QUANTACRYPT_PROJECT_MAP.md) | Project milestones, hardware/software contracts, deeper guides, contributions and design limits. |

## Try it without a board

On Linux with Python 3.11+, GCC, GNU Make, OpenSSL and Icarus Verilog (`iverilog` and `vvp`):

```sh
git clone https://github.com/mad0x7/PoQu-RISCV.git
cd PoQu-RISCV
make check
```

This runs the host crypto tests, supported ML-DSA vectors, BRAM NTT regression and boot-guard tests. For the **full boot** you also need a RISC-V cross-compiler, OpenSSL with ML-DSA support and Verilator: follow the [build and test guide](docs/reproduce.md). If you already have the board, start with the [matched demo images](fpga/programming/README.md).

**Scope:** This is a research prototype. It assumes a trusted FPGA configuration and ROM, uses public demo storage keys, and enforces a fixed minimum version rather than a persistent rollback counter. It does not claim production security, side-channel resistance or NIST certification. See the [trust boundary](docs/architecture.md#trust-boundary) and [next experiments](docs/project-comparison-and-future-scope.md).

**Team:** Shaunak Guchhait brought up Ibex on the Arty A7-100T and demonstrated custom C over UART. Madhav contributed the ML-DSA and NTT baseline; Chirag Khanna contributed the classical crypto implementations. The final secure-boot demonstration is a team result. [Original commits, lab evidence and shared work](docs/contributions.md) · [Licensing](LICENSE)
