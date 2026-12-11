# Replay the FPGA demo

For the **Arty A7-100T** demonstration, [download the final UART trace bundle][trace]. It contains the recorded `secure_arty_top.bit`, three `.mcs` flash images and their `.prm` address maps. The bitstreams and flash images match the lab originals byte for byte. Public filenames are normalized, and the address maps omit workstation paths. No signing keys are included.

The two secure-boot bundles are frozen at a [specific revision of this same repository](RECORDED_REVISION): editing the signed program would invalidate the original evidence. The [catalog](INVENTORY.md) accounts for **13 distinct bitstreams and eight matched flash images**. A full clone contains all five bundles, even without internet access. From the repository root:

```sh
make board-archives
cd build/board-archives
mkdir -p /tmp/poqu-demo && tar -xJf secure-boot-trace.tar.xz -C /tmp/poqu-demo
(cd /tmp/poqu-demo && sha256sum -c SHA256SUMS)
```

`make board-archives` verifies both the bundles and their contents before copying them into the build folder. If you downloaded a source ZIP or shallow clone, save the [final][trace] and [earlier][earlier] bundles in `fpga/programming/` first.

| Final `.mcs` inside `01_Secure_Boot/01_Final_UART_Trace/` | Expected physical UART result |
| --- | --- |
| `poqu_riscv_flash_trace.mcs` | `HANDOFF`, then `CORRECT FIRMWARE Booted` |
| `poqu_riscv_bad_digest_trace.mcs` | `SHA-256 mismatch`, then `Manipulated firmware rejected` |
| `poqu_riscv_rollback_trace.mcs` | `ROLLBACK detected. Firmware rejected` |

Programming replaces existing flash contents. Check the FPGA model and the flash part fitted to **your** board. In Vivado Hardware Manager select the correct configuration memory, open the USB UART at **115200 8N1** before boot, program and verify one `.mcs`, then boot the FPGA from configuration memory. A `.bit` alone does not replace the firmware slot. Restore the valid image at the end. Compare what you see with the [original captures](../evidence/README.md).

Other bundles: [earlier secure boot][earlier] · [standalone NTT](standalone-ntt.tar.xz) · [classical crypto](standalone-crypto.tar.xz) · [Ibex bring-up](ibex-bringup.tar.xz). The last bundle also contains one **35T-only** historical build; do not load it on the 100T. Build files are preserved once per distinct bitstream; regenerated Vivado projects and raw configuration duplicates are unnecessary for replay.

[trace]: https://raw.githubusercontent.com/mad0x7/PoQu-RISCV/10da713fa6ce82e9028b29c1d9865ce280f09a62/fpga/programming/secure-boot-trace.tar.xz
[earlier]: https://raw.githubusercontent.com/mad0x7/PoQu-RISCV/10da713fa6ce82e9028b29c1d9865ce280f09a62/fpga/programming/secure-boot-earlier.tar.xz
