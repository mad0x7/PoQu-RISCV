# Replay the FPGA demo

For the **Arty A7-100T** demonstration, use [the final UART trace bundle](secure-boot-trace.tar.xz). It contains the recorded `secure_arty_top.bit`, three complete `.mcs` flash images and their `.prm` address maps. The `.bit` and `.mcs` contents match the lab originals byte for byte; only their public filenames are normalized. No signing keys are included. The project archives together preserve **13 distinct bitstreams and eight matched flash images**; consult the [build-by-build catalog](INVENTORY.md) before selecting an image.

```sh
cd fpga/programming
sha256sum -c SHA256SUMS
mkdir -p /tmp/poqu-demo && tar -xJf secure-boot-trace.tar.xz -C /tmp/poqu-demo
(cd /tmp/poqu-demo && sha256sum -c SHA256SUMS)
```

| Final `.mcs` inside `01_Secure_Boot/01_Final_UART_Trace/` | Expected physical UART result |
| --- | --- |
| `poqu_riscv_flash_trace.mcs` | `HANDOFF`, then `CORRECT FIRMWARE Booted` |
| `poqu_riscv_bad_digest_trace.mcs` | `SHA-256 mismatch`, then `Manipulated firmware rejected` |
| `poqu_riscv_rollback_trace.mcs` | `ROLLBACK detected. Firmware rejected` |

Programming replaces existing flash contents. Check the FPGA model and the flash part fitted to **your** board. In Vivado Hardware Manager select the correct configuration memory, open the USB UART at **115200 8N1** before boot, program and verify one `.mcs`, then boot the FPGA from configuration memory. A `.bit` alone does not replace the firmware slot. Restore the valid image at the end. Compare what you see with the [original captures](../evidence/README.md).

Other bundles: [earlier secure boot](secure-boot-earlier.tar.xz) · [standalone NTT](standalone-ntt.tar.xz) · [classical crypto](standalone-crypto.tar.xz) · [Ibex bring-up](ibex-bringup.tar.xz). The last bundle also contains one **35T-only** historical build; do not load it on the 100T. Build files are preserved once per distinct bitstream; regenerated Vivado projects and raw configuration duplicates are unnecessary for replay.
