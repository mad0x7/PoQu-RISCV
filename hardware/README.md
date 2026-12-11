# Hardware: from first UART to guarded execution

| Design | Entry point | What it establishes |
| --- | --- | --- |
| Ibex bring-up | [Minimal SoC](ibex_setup/README.md) · [custom firmware](ibex_setup/examples/uart_sum.c) | A 50 MHz Arty A7-100T design runs a program from initialized RAM and prints over UART. It is not secure boot. |
| Standalone NTT | [Reference RTL and binary UART protocol](ntt_accelerator/README.md) · [BRAM variant](ntt_accelerator/optimized/README.md) | Implements forward/inverse transforms of 256 coefficients, with a software oracle, component tests and a PC-driven board interface. |
| Ibex + NTT | [Benchmark prototype](soc_prototype/README.md) · [measured comparison](soc_prototype/docs/SIMULATION_RESULTS.md) | Ibex drives the accelerator over MMIO; the CPU executes the remainder of ML-DSA-44. |
| Integrated boot | [SoC](soc_prototype/rtl/ibex_ntt_soc.sv) · [execute/write guard](soc_prototype/rtl/boot_guard.sv) · [SPI reader](soc_prototype/rtl/spi_flash_read.sv) | The final secure mode adds trusted ROM, a locked RAM fetch boundary and read-only access to external flash. The [board top](../fpga/vivado/secure_arty_top.sv) selects this design. |

![Original Ibex UART output showing the RAM and GPIO test passed on hardware](../fpga/evidence/images/ibex-original.png)

The early [LED counter](examples/counter) and [Arty 35T Ibex experiment](examples/arty35t) are historical bring-up sources, **not** inputs to the 100T secure build. See the [memory map](../docs/architecture.md) before using firmware from another target.
