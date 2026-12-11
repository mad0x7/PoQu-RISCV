# Project record and reading guide

The project moved from a RAM-loaded CPU, through a standalone transform accelerator, to a boot ROM that decides whether an external image can execute. A first-time reader can follow the [project overview](../README.md); the table below is the route from each design decision to its evidence.

| Milestone | Design and implementation | Evidence or deliverable |
| --- | --- | --- |
| Bring up RISC-V on FPGA | [Ibex hardware map](../hardware/ibex_setup/docs/HARDWARE.md), [custom bare-metal C](../hardware/ibex_setup/examples/uart_sum.c), [earlier board examples](../hardware/examples) | [First simple-system simulation](../fpga/evidence/ibex-simple-system.txt) and [Arty UART lab](../fpga/lab-bringup/README.md) |
| Establish the signature baseline | [ML-DSA library](../software/mldsa44_ibex/README.md) and [algorithm walkthrough](../software/mldsa44_ibex/docs/CODE_WALKTHROUGH.md) | [NIST cases, supported subset and limitations](../software/mldsa44_ibex/docs/VALIDATION.md) |
| Move polynomial transforms into RTL | [Standalone NTT architecture](standalone-ntt-flow.md), [MMIO](../hardware/ntt_accelerator/docs/MMIO.md) and [BRAM redesign](../hardware/ntt_accelerator/optimized/README.md) | [FPGA outputs and reports](../fpga/evidence/ntt), [NTT work report](../fpga/lab-bringup/NTT_ACCELERATOR_WORK_REPORT.md) |
| Connect Ibex and NTT | [Prototype implementation](../hardware/soc_prototype/docs/IMPLEMENTATION.md), [driver](../hardware/soc_prototype/sw/board_ntt.c) | [Matched CPU benchmark](../hardware/soc_prototype/docs/SIMULATION_RESULTS.md), [original target list](PROTOTYPE_TARGETS.md) |
| Authenticate firmware and storage | [Boot formats and trust model](architecture.md), [crypto modules](../software/crypto/README.md) and [algorithm reference](algorithm_reference.md) | [Component UART results](../fpga/evidence/crypto-selftest-uart.txt) and [integration log](../fpga/lab-integration/docs/2026-12-07-secure-boot-work-log.md) |
| Verify and deploy the full SoC | [RTL simulation](../simulation/README.md) and [Vivado route](../fpga/vivado/README.md) | [Physical accept/reject runs](../fpga/evidence/README.md), [routing reports](../fpga/evidence/implementation) and [all programming builds](../fpga/programming/INVENTORY.md) |

## Read further

- **Engineering guides:** [system walkthrough](project_guides/soc-working-guide.md), [Ibex](project_guides/ibex.md), [NTT](project_guides/ntt-architecture.md), [firmware](project_guides/firmware.md), [cryptography](project_guides/cryptographic-algorithms.md), [FPGA board](project_guides/fpga-board.md).
- **Team publications:** [technical report (PDF)](reports/project-report.pdf) and [team presentation (PDF)](reports/team-presentation.pdf). The presentation includes project objectives; use the board captures for final claims.
- **Origins and limits:** [contributions](contributions.md), [source and standards register](../fpga/lab-integration/docs/sources.md), [comparison with prior work and future experiments](project-comparison-and-future-scope.md).
- **Reproduce it:** [build and test instructions](reproduce.md) and [demo checklist](../fpga/lab-integration/docs/presentation_tests.md).

## What is archived separately?

The [publication inventory](record-inventory.md) maps each lab collection to its public counterpart, including the [original design notebook](design-notes/README.md). The public tree keeps buildable source, test vectors, implementation reports, finished publications, original board results and matched bitstreams. The lab archive also retains the proposal, fortnightly submissions, interim slides, editable report versions, handwritten notes, full-screen recordings, raw tool journals and tool-generated projects. These are not additional successful tests. Duplicate exports, machine caches, externally published reading packets and private signing keys are not public build inputs. The [November source handoff as originally published](https://github.com/mad0x7/PoQu-RISCV/tree/91bcb244b233c82274fd3ca697c617a1d8f99cf5/hardware/soc_prototype/releases/source-handoff-20261122T125908Z) remains in history rather than duplicating an entire source tree here.
