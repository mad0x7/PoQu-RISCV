# Build for the Arty A7-100T

Use a Vivado installation with Artix-7 support. The integrated top is [secure_arty_top.sv](secure_arty_top.sv), targeting `xc7a100tcsg324-1`. The design instantiates the clock and configuration primitives directly; a block-design export or an older `.xpr` is not required.

1. Complete the [firmware and simulator setup](../../docs/reproduce.md). From the repository root, run `make vivado-files`. It generates `build/vivado/sources.tcl` referencing the ROM and the ordered design sources. The final lab design resolved 132 RTL files and two base XDCs; [reset_impl.xdc](reset_impl.xdc) is applied separately during implementation.
2. For a GUI project run `make vivado-project`, then open `build/vivado/project/minorproj_soc.xpr`. Alternatively, run `make bitstream` for the batch route and timing checks. Inspect `build/vivado/reports/`; the successful batch bitstream is `secure_arty_top.bit` in that directory.
3. To create one valid flash image from the batch outputs, run this in the repository root:

   ```sh
   vivado -mode batch -source fpga/vivado/make_flash_image.tcl -tclargs build/vivado/reports/secure_arty_top.bit build/firmware/flash-slot.bin
   ```

## Refresh the flash images after changing firmware

In a **GUI** project, rebuild the ROM/fixtures (`make build`), then rerun synthesis, implementation and Generate Bitstream so the implementation run contains the new `secure_arty_top.bit`. From its Tcl console, source [make_uart_test_images.tcl](make_uart_test_images.tcl) by its actual path. It packages that bitstream with the valid, digest and rollback slots for the trace demo. Do not use timestamps alone to mix outputs from different checkouts; the embedded verification keys must match the signed slots.

FPGA configuration starts at flash `0x000000`; the firmware slot starts at `0x800000` and the record is at `0x820000`. These are flash offsets, not CPU execution addresses. For programming precautions, the original images, and expected UART verdicts see the [board replay guide](../programming/README.md).
