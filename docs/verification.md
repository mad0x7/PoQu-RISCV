# Verification index

- [What was run and what each result establishes](../fpga/lab-integration/docs/verification.md)
- [Reproduce the software, RTL, and source-export checks](reproduce.md)
- [Physical board captures and implementation reports](../fpga/evidence/README.md)

## Repository replay · 11 December 2026

The reorganized source passed `make check`, the complete 13-case secure-boot simulation, the original two-boot Ibex/NTT comparison, the minimal-Ibex two-boot regression, the UART/clock-reset wrapper regressions, and the standalone crypto benchmark simulations. The standalone ML-DSA image also cross-compiled and passed the ELF/stack checks. A clean export without previous build files rebuilt both firmware images, reran the component tests and the valid/digest/rollback RTL cases, and exported 132 RTL sources and two base XDCs for Vivado. The documentation and programming archives have independent link and checksum checks.

This replay did not reroute or reprogram an FPGA. Timing, utilization and physical UART observations refer to the dated lab reports, not to this source-package check.
