# Run Shaunak's custom C program on Ibex

This is the **50 MHz, 64 KiB minimal Arty A7-100T SoC**, not the final 25 MHz secure-boot target. The default [RAM/GPIO program](../../hardware/ibex_setup/sw/main.c) remains untouched. The [alternative C program](../../hardware/ibex_setup/examples/uart_sum.c) prints a greeting, computes `12 + 30 = 42`, lights LED 0 and waits for reset.

With the prerequisites in the [minimal SoC guide](../../hardware/ibex_setup/README.md), run from the repository root:

```sh
make -C hardware/ibex_setup dependencies
IBEX_PROGRAM="$PWD/hardware/ibex_setup/examples/uart_sum.c" make -C hardware/ibex_setup firmware
IBEX_PROGRAM="$PWD/hardware/ibex_setup/examples/uart_sum.c" make -C hardware/ibex_setup bitstream
```

The builder prints the generated RAM-image or bitstream path. Select the matching **100T** FPGA in Vivado Hardware Manager; programming the SRAM bitstream replaces its current volatile configuration. Connect to the board's USB UART at 115200 8N1 and press reset to replay the message. Unset `IBEX_PROGRAM` for the original RAM/GPIO image. The standard `simulate` target always tests the original program.

![Original capture of the custom C result](../evidence/images/ibex-custom.png)

The [work record](WORK_RECORD_2026-11-16.md) distinguishes what was observed in the lab from the instructions above. The [saved bitstream](../programming/ibex-bringup.tar.xz) is available for comparison.
