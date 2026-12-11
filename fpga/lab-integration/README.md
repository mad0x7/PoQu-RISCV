# Second lab run · integrated secure boot

The December 7 integration combined the Ibex/NTT prototype with a real flash reader, trusted boot firmware and a one-shot execution guard. On December 8 the team observed a valid boot and two different rejections on the physical Arty A7-100T.

- **See the results:** [three board captures](../evidence/README.md), [13-case RTL matrix](../evidence/secure-boot-matrix.txt), [routed reports](../evidence/implementation) and [matched programming images](../programming/README.md).
- **Follow the design:** [architecture](../../docs/architecture.md), [source provenance](../../docs/contributions.md), [crypto work report](../../software/crypto/docs/WORK-REPORT.md) and [schematic](schematic.pdf).
- **Trace the iteration:** [December 7 engineering log](docs/2026-12-07-secure-boot-work-log.md), [dated verification record](docs/verification.md), and [presentation checklist](docs/presentation_tests.md). The earlier log records what was known then, not the final board status.

The [three-case simulator capture](imgs/rtl-boot-output.jpg) is cropped to omit the workstation command above the results. The printed verdicts are unchanged. For the hardware runs, use the separate board captures.
