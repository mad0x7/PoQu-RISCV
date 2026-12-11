# Classical cryptography and protected storage

Four C modules share [one freestanding interface](include/qc_crypto.h). Separate [Python implementations](python) explain and test the algorithms; they are not synthesized or run on Ibex. The signature and storage checks are complementary, not interchangeable.

| Algorithm | Boot use | Code and explanation |
| --- | --- | --- |
| SHA-256 | Hash the staged image and prehash the signed manifest. A matching hash alone does not authorize boot. | [C](c_code/sha256.c) · [notes](docs/SHA-256.md) |
| ECDSA P-256 | Require a classical signature in addition to ML-DSA-44. | [C](c_code/ecdsa_p256.c) · [p256-m backend](vendor/p256-m) · [notes](docs/ECDSA-P256.md) |
| HMAC-SHA-256 | Authenticate metadata, counter and ciphertext with a separate MAC key. | [C](c_code/hmac_sha256.c) · [notes](docs/HMAC-SHA-256.md) |
| AES-128-CTR | Decrypt the bounded record **after** the MAC passes. CTR alone provides no integrity. | [C](c_code/aes128_ctr.c) · [notes](docs/AES-128-CTR.md) |

![How AES-CTR, HMAC-SHA-256, ECDSA and SHA-256 process their inputs](../../docs/images/crypto-flows.png)

Run `make test-crypto` at the repository root for host tests, or `make crypto-sim` for the [standalone Ibex benchmark](selftest/main.c). The [recorded board self-test](../../fpga/evidence/crypto-selftest-uart.txt) belongs to this standalone design, not the integrated boot performance measurement. See [algorithm reference](../../docs/algorithm_reference.md) and [contributor provenance](../../docs/contributions.md).

The [early Python storage experiment](examples/early_storage_demo.py) is retained for historical comparison. It uses the optional `cryptography` package and fixed example keys/counters; use the authenticated-record path in the boot ROM for the actual project design.
