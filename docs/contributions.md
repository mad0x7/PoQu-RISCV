# People and provenance

The public project grew out of an earlier [team repository](https://api.github.com/repositories/1442875932). The original commits identify individual work; the integrated SoC, lab runs and project results are credited to the team rather than inferred from whoever last copied a file.

| Contributor | Work you can inspect |
| --- | --- |
| **Shaunak Guchhait** | Arty A7-100T Ibex bring-up: the minimal SoC, startup/linker, RAM/GPIO tests, UART and pinned build flow. See the [original contribution](https://api.github.com/repositories/1442875932/commits/aa52118f32ba2d64b7b2bc6d5079a82a63bb9e43), [hardware interface](../hardware/ibex_setup/docs/HARDWARE.md), [custom C example](../hardware/ibex_setup/examples/uart_sum.c) and [actual UART output](../fpga/evidence/images/ibex-custom.png). The lab records from his workspace also preserve the [standalone NTT board checks](../fpga/evidence/ntt), [matched FPGA images](../fpga/programming/INVENTORY.md) and [integrated board evidence](../fpga/evidence/README.md). |
| **Madhav** | ML-DSA-44 software baseline and NTT accelerator: [software history](https://api.github.com/repositories/1442875932/commits/d5e1b3d368c30d3670103b5799681ca205ab8713), [accelerator contribution](https://api.github.com/repositories/1442875932/commits/6063d520b0b1151ed4cba43a9e2c4cbb3e525b4d), [RTL and reference tests](../hardware/ntt_accelerator/README.md). Established the [PoQu RISC-V base repository](https://github.com/mad0x7/PoQu-RISCV/commit/91bcb244b233c82274fd3ca697c617a1d8f99cf5). |
| **Chirag Khanna** | SHA-256, ECDSA P-256, AES-128-CTR and HMAC-SHA-256: [original algorithm contribution](https://api.github.com/repositories/1442875932/commits/b8a4930d26decabecaed912020f0b5da2500e9cd), [C and Python implementations](../software/crypto/README.md), [component work report](../software/crypto/docs/WORK-REPORT.md). |

**Shared integration:** the CPU-to-NTT bridge, hybrid boot policy, protected storage read, reset/commit guard, verification matrix, Vivado implementation and physical board demonstration. The team's contribution is their integration and measurement, not inventing Ibex or the cryptographic algorithms.

## Upstream building blocks

Group G6 submitted this project to Prof. Deepak Bagai and Dr. Himanshu, Department of Electronics & Communication Engineering, Punjab Engineering College (Deemed to Be University), Chandigarh.

- [lowRISC Ibex](https://github.com/lowRISC/ibex/tree/af456e25575013668ab56725268126f6b0feca35) is fetched at the [pinned revision](../hardware/ibex_setup/dependencies.json); it is not a second copy of the team's hardware.
- The ML-DSA package includes [Dilithium attribution](../software/mldsa44_ibex/vendor/dilithium/UPSTREAM.json) and [NIST ACVP vector provenance](../software/mldsa44_ibex/tests/vectors/SOURCES.json).
- The C ECDSA verifier uses [p256-m at e1666b8](https://github.com/mpg/p256-m/tree/e1666b82853b24c221e1e24fc125fc84b1e5a989). The educational Python implementation is not the firmware backend.
- [Component licensing](../LICENSE) and [board-constraint sources](../hardware/ntt_accelerator/fpga/constraints/SOURCES.md) remain separate from project credit.
