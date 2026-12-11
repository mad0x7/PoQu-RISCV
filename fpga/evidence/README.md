# Three boots on the same FPGA

On **8 December 2026**, the team programmed three matched images on the Arty A7-100T. These are crops of the physical board's serial terminal at **115200 baud, 8N1**, not rendered examples or simulator output. A successful flash write alone is not evidence of a successful boot.

### 1 · Valid version 2 — handoff

The 216-byte image met the version floor of 2; SHA-256 and both signatures passed. Nine forward and four inverse NTT calls were reported. After authenticating and decrypting the record, the ROM handed off and the payload printed its own verdict.

![Physical UART: SHA256 OK, ECDSA OK, MLDSA OK, HMAC AND AES OK, HANDOFF and CORRECT FIRMWARE Booted](images/valid.png)

### 2 · Changed payload — no handoff

The version still passed, but the digest of the staged bytes no longer matched. The ROM stopped before signature verification or execution.

![Physical UART: version check passed, SHA-256 mismatch, manipulated firmware rejected](images/digest.png)

### 3 · Signed version 1 — no handoff

This image was signed with the demo keys. The version check rejected it **before** hashing the payload. This is a fixed minimum, not a persistent rollback counter.

![Physical UART: version 1 is below minimum 2; rollback detected and firmware rejected](images/rollback.png)

## Inspect the evidence

- **Same board run:** [matched images and SHA-256 inventory](../programming/INVENTORY.md), [programming log excerpts](programming-record.md), [timing](implementation/timing_summary_routed.rpt), [utilization](implementation/utilization_placed.rpt), [routing](implementation/route_status.rpt), [DRC](implementation/drc_routed.rpt). Timing closure applies to the constrained design; DSP methodology warnings are not a security evaluation.
- **Simulation:** [original 13-case matrix after the BRAM reset change](secure-boot-matrix.txt), [later UART-trace subset](uart-trace-sim.txt), [reproduction](../../simulation/README.md). Cases beyond the three above are not claimed as board runs.
- **Independent component work:** [NTT physical self-test](ntt/hardware_test_report.json), [custom forward](ntt/ramp_forward_report.json) and [inverse](ntt/ramp_inverse_report.json) transforms, [classical crypto UART](crypto-selftest-uart.txt), [benchmark UART](crypto-aes-uart.txt), and [Ibex custom C output](images/ibex-custom.png).
- **Standalone BRAM NTT:** the December 8 accelerator-only build has its own [timing and area reports](ntt-bram). It used two BRAM tiles; the 82-tile figure is for the complete secure SoC, including system RAM and boot ROM.
