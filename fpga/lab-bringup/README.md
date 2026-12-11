# First lab run · Ibex and standalone NTT

These November experiments established two independent working systems before they were connected: Ibex running custom C from initialized RAM and a standalone NTT controlled by the host over UART.

![Custom Ibex program printing 12 plus 30 equals 42 on the physical board](../evidence/images/ibex-custom.png)

- [Recorded Ibex bring-up](WORK_RECORD_2026-11-16.md) and [how to run the example](RUN_YOUR_OWN_C_PROGRAM.md).
- [NTT experiment report](NTT_ACCELERATOR_WORK_REPORT.md), [physical UART self-test](../evidence/ntt/hardware_test_report.json) and [original schematic](schematic.pdf).
- [Standalone NTT sources](../../hardware/ntt_accelerator/README.md) and [bitstream inventory](../programming/INVENTORY.md).

![Physical standalone NTT self-test: forward and inverse checks on impulse, shared ramp and random inputs](../evidence/images/ntt-self-test.png)

[Historical source variants](variants/README.md) record the original Linux NTT width changes and the early Ibex toolchain wrappers without adding second copies to the build.
