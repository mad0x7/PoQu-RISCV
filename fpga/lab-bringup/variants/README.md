# Historical source variants

The maintained sources are in [hardware](../../../hardware/README.md). These small differences preserve the earlier lab variants without reintroducing duplicate module definitions into the live build. They are not required for any current test.

| Variant | Base | What differs |
| --- | --- | --- |
| [November NTT width cleanup](standalone-ntt-widths.patch) | The original (non-BRAM) `hardware/ntt_accelerator/rtl` in this repository | The Linux standalone experiment narrowed an intermediate modular subtraction and a butterfly index. This is not the BRAM redesign. |
| [Early Ibex lab build wrappers](early-ibex-build.patch) | The [original Ibex commit](https://api.github.com/repositories/1442875932/commits/aa52118f32ba2d64b7b2bc6d5079a82a63bb9e43) in the earlier team repo | The independent lab used the same RTL, constraints, firmware and two-boot harness. Its Makefile and two tool-discovery scripts differed from the portable export. |

To inspect a variant, use `git apply --stat` on the patch. To check applicability use `git apply --check` in a disposable checkout of the specified base. Do not apply historical changes to the active secure-boot build.
