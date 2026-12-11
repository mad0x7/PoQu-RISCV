# Secure boot: from untrusted flash to verified RAM

![Boot sequence and accelerator boundary](images/boot-path.svg)

The final FPGA build implements one **fixed hybrid profile**: a correctly signed classic-only or PQ-only release is not an alternative boot path. The implementation uses a C boot ROM on Ibex, not dedicated signature-verification RTL. The accelerator is responsible only for the polynomial transforms.

1. On reset only ROM is executable. Its read-only SPI path reads the manifest, checks the format, profile, length and version floor, then copies the payload to RAM.
2. The ROM checks the copied bytes against the SHA-256 digest and verifies ECDSA P-256 and ML-DSA-44 over the manifest. ML-DSA sends transforms to the BRAM NTT via MMIO.
3. A distinct flash record is authenticated with HMAC before AES-CTR decryption. The ROM commits the accepted payload length to the guard and jumps into that exact RAM range, which is then write-locked until reset.

Compare the [RTL and CPU memory map](architecture.md), [boot firmware](../software/boot/main.c), [three physical verdicts](../fpga/evidence/README.md) and [threat model](architecture.md#trust-boundary). The [original concept diagram](secure-boot-soc-architecture.png) records the earlier proposal, not a second implementation or evidence of additional supported profiles.
