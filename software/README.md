# Firmware and cryptography

| Component | Role |
| --- | --- |
| [Boot ROM](boot/main.c) · [wire format](boot/format.h) | Runs from reset, bounds-checks the flash image, verifies the digest, both signatures and the storage record, then commits the executable range. |
| [Payload](payload/main.c) | Separately linked RV32 program. Checks the recovered record and prints the final success line. |
| [Classical crypto](crypto/README.md) | Shared bare-metal C API, independent Python examples, host tests and a standalone board benchmark. |
| [ML-DSA-44](mldsa44_ibex/README.md) | Library, vendor notices, host and RV32 examples, and FIPS 204 test vectors. The boot ROM uses verification; the signing key stays on the build host. |
| [NTT dispatch](../hardware/soc_prototype/sw/ntt_dispatch.c) · [hardware driver](../hardware/soc_prototype/sw/board_ntt.c) | The same application can use software, forward-only offload, or both transform directions. |
| [NTT learning model](ntt_learning.py) | Standalone educational model, not used by the firmware or for hardware timing. |

The [image builder](../tools/build_secure.py) creates disposable signing keys and demo fixtures. The [format and trust boundary](../docs/architecture.md) distinguish CPU addresses from flash offsets.
