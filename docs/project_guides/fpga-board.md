# Using the Arty A7-100T for QuantaCrypt

The Digilent Arty A7-100T is the physical board on which we ran the Ibex bring-up, the standalone NTT and the three secure-boot cases. The FPGA part is `xc7a100tcsg324-1`. An older Desktop bitstream inspected during bring-up targeted the 35T variant, which is why the design top name alone cannot identify the right file. The submitted synopsis had listed Zynq as the proposed platform. [Ibex work record, EXP-001 and EXP-002](../../fpga/lab-bringup/WORK_RECORD_2026-11-16.md) · [project goals and publication scope](../record-inventory.md)

[Project map](../QUANTACRYPT_PROJECT_MAP.md) · [Full SoC walkthrough](soc-working-guide.md) · [Firmware and memory](firmware.md)

## What the board provides

| Board or FPGA resource | What we used it for |
| --- | --- |
| Artix-7 FPGA fabric | Implements the Ibex core, bus, memory interfaces, boot guard, NTT datapath and peripherals for the secure build. Synthesis maps this logic to LUTs, registers, DSPs and on-chip block RAM (BRAM). |
| 100 MHz oscillator and reset button | Feed the clock/reset logic. The MMCM generates 50 MHz for the minimal Ibex design and 25 MHz for the standalone NTT, integrated prototype and secure SoC. In the secure build, reset release also waits for FPGA startup and clock lock. |
| Shared USB connection | Exposes a JTAG interface for Vivado and a serial interface for observing output. Those are separate functions even though they share the USB cable. |
| Four LEDs | Give a quick status signal from GPIO. For secure boot, the documented success and failure patterns are `0010` and `1111`. Use the UART transcript for the specific verdict. |
| External QSPI flash | Holds nonvolatile data. The secure design reads it in single-lane SPI mode at 6.25 MHz, using the dedicated configuration clock path through `STARTUPE2`. It can read the signed program and protected record through that port. |

[Arty A7 reference manual](https://digilent.com/reference/programmable-logic/arty-a7/reference-manual) · [Ibex board pins](../../hardware/ibex_setup/docs/HARDWARE.md#board-pins) · [NTT wrapper notes](../../hardware/ntt_accelerator/fpga/RTL_NOTES.md) · [Secure address map](../architecture.md#hardware-and-address-map)

## How we used the board at each stage

| Design | What the PC sends or receives | What ran and what we observed |
| --- | --- | --- |
| Minimal Ibex, `arty_top` | Loads a 100T bitstream over JTAG. A serial terminal receives text at **115200 baud, 8N1, no flow control**. | The bitstream initializes the 64 KiB system RAM with a bare-metal program. The original hardware console showed `Ibex minimal SoC alive`, `RAM and GPIO test: PASS` and repeated `tick`. The work record ties that result to the original firmware. [Bring-up work record, EXP-006](../../fpga/lab-bringup/WORK_RECORD_2026-11-16.md) |
| Original standalone NTT, `ntt_fpga_top` | Loads the dedicated NTT bitstream. A Python client sends binary NTT1 packets over USB-UART and compares the returned coefficients with a reference. | Eight transforms passed on the physical FPGA, with 4,096 returned share coefficients checked. The USB host controls the accelerator through the UART-to-register wrapper. [Standalone report, §§6–8](../../fpga/lab-bringup/NTT_ACCELERATOR_WORK_REPORT.md) |
| Ibex + BRAM NTT, `prototype_arty_top` | The prepared flow builds firmware and a target around it. The PC observes printable UART from Ibex. | Ibex drives the accelerator through memory-mapped loads and stores. The supplied three-mode performance comparison and CPU NTT tests are from RTL simulation. [Prototype run guide](../../hardware/soc_prototype/docs/FPGA_RUN_GUIDE.md) · [Simulation results](../../hardware/soc_prototype/docs/SIMULATION_RESULTS.md) |
| Hybrid secure SoC, `secure_arty_top` | The secure build has a configuration bitstream and matching external flash data. A serial terminal can show the boot verdict after reset. | Vivado routed the secure design and generated its bitstream. In the later session the team successfully flashed the FPGA and recorded valid boot, digest rejection and rollback rejection. [December work report, §§8–11](../../fpga/lab-integration/QuantaCrypt-SoC-Work-Report-2026-12-07.docx) · [Board status](../../fpga/evidence/README.md) |

## From source to a board run

1. **Select the intended design and input files.** Match the device, top module, source revision, constraints (XDC) and firmware initialization. For the CPU-only and prototype images, the program memory image supplies the code that runs after reset. The secure design initializes its trusted ROM from `boot.mem` and keeps the signed application in external flash. Keep the secure `.bit`, `boot.mem` and `flash-slot.bin` from the same build because the loader verifies with the public keys embedded in that ROM. [Ibex build instructions](../../hardware/ibex_setup/README.md#build-and-program-the-fpga) · [Secure build record, §10](../../fpga/lab-integration/QuantaCrypt-SoC-Work-Report-2026-12-07.docx)
2. **Read the Vivado stages in order.** Elaborating shows the hierarchy and connections. Synthesis maps to device primitives. Implementation places those primitives and routes their signals. Review the implemented clock, utilization, timing and design rule checks (DRC) before generating the bitstream. The December secure design mapped two NTT banks to block RAM and met the user-specified 25 MHz constraints with setup slack **+6.444 ns** and hold slack **+0.058 ns**. Those values describe the routed design and its selected constraints. [Build phases](../../hardware/ntt_accelerator/fpga/BUILD_NOTES.md#what-each-phase-does) · [Routed timing](../../fpga/lab-integration/imgs/timing-summary.jpg)
3. **Use the programming path for that design.** In Vivado Hardware Manager, identify the connected 100T device. Loading a `.bit` over JTAG configures the FPGA fabric for the current powered session. For the secure flash-boot procedure, the published lab plan combines the configuration at flash offset `0x000000` with the matching signed data slot at `0x800000`, then uses the correct flash part in Hardware Manager to program and verify the configuration memory. The storage record belongs at flash offset `0x820000` within that slot. The later board pass is team-reported. The shared December report gives the planned combined-image procedure and the build identities. [JTAG procedure](../../hardware/ntt_accelerator/fpga/BUILD_NOTES.md#program-through-the-shared-usb-jtaguart-port) · [Secure flash procedure, §§10–11](../../fpga/lab-integration/QuantaCrypt-SoC-Work-Report-2026-12-07.docx)
4. **Observe the right interface before reset.** For CPU designs, open the detected USB serial port with the settings above and then reset to see the first line. For standalone NTT, let the Python client own the port and read its reference comparison output. If the port is busy, check for another client or an existing terminal session. If output is missing or garbled, check the selected port, clock-dependent baud configuration, programmed image, and reset before interpreting it as a firmware failure. [Serial bring-up and troubleshooting](../serial-troubleshooting.md) · [Standalone client and hardware checks](../../hardware/ntt_accelerator/docs/FPGA_QUICKSTART.md#6-run-a-real-hardware-correctness-test)

## What a secure board test should show

| Case | Expected board observation | Status from the shared evidence |
| --- | --- | --- |
| Valid version 2 | A verified, authenticated image hands off to the payload. | The physical UART ended with `CORRECT FIRMWARE Booted`. |
| Payload integrity or signature tampering | Altered payload bytes fail SHA-256; separately altered signatures fail their own checks in RTL. | The board showed `SHA-256 mismatch` and `Manipulated firmware rejected`. The separate signature failures are simulation results. |
| Rollback below the ROM floor | The signed version-1 test image is below minimum 2. | The board showed `ROLLBACK detected. Firmware rejected` before payload hashing. |

[Board validation status](../../fpga/evidence/README.md) · [Expected boot output and test fixtures, §§7 and 9](../../fpga/lab-integration/docs/2026-12-07-secure-boot-work-log.md)

For each board capture, keep the case name, board part, programmed build and flash-image identifiers, programming/verification result, and full UART after reset. Add an LED photo if the report uses the LED outcome. The UART and LEDs tell you the visible verdict. The RTL harness supplies the internal assertions about the closed gate and zeroed handoff buffer. [Verification report](../../fpga/lab-integration/docs/verification.md) · [Board checklist, §11](../../fpga/lab-integration/QuantaCrypt-SoC-Work-Report-2026-12-07.docx)
