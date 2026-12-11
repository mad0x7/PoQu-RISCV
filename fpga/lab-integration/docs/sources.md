# Sources and standards

The [contribution record](../../../docs/contributions.md) links original commits and licenses. The public build fetches the exact lowRISC Ibex revision in [dependencies.json](../../../hardware/ibex_setup/dependencies.json). The ML-DSA source and vector provenance are in [the library](../../../software/mldsa44_ibex/README.md). The classical C modules share [qc_crypto.h](../../../software/crypto/include/qc_crypto.h) and the P-256 verifier links the [p256-m backend](../../../software/crypto/vendor/p256-m).

| Standard or reference | Project use |
| --- | --- |
| [FIPS 204](https://doi.org/10.6028/NIST.FIPS.204) and [ACVP vectors](../../../software/mldsa44_ibex/tests/vectors/SOURCES.json) | ML-DSA-44 signatures, supported pure-mode tests |
| [FIPS 180-4](https://doi.org/10.6028/NIST.FIPS.180-4) and [FIPS 186-5](https://doi.org/10.6028/NIST.FIPS.186-5) | SHA-256 and ECDSA; [RFC 6979](https://www.rfc-editor.org/rfc/rfc6979) supplies a P-256 verification test vector |
| [FIPS 197](https://doi.org/10.6028/NIST.FIPS.197-upd1), [SP 800-38A](https://doi.org/10.6028/NIST.SP.800-38A) and [RFC 4231](https://www.rfc-editor.org/rfc/rfc4231) | AES, counter mode and HMAC test vectors |
| [Digilent Arty A7 manual](https://digilent.com/reference/programmable-logic/arty-a7/reference-manual) and [AMD UG470](https://docs.amd.com/v/u/en-US/ug470_7Series_Config) | Board interfaces and 7-series configuration |

These are specifications and test references, not certifications. See the [project comparison](../../../docs/project-comparison-and-future-scope.md) for related systems and proposed follow-up experiments.
