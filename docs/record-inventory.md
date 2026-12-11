# Project material and publication scope

| Lab collection | Public record |
| --- | --- |
| Proposal, milestone reviews and presentation | The [team report](reports/project-report.pdf) traces the implemented work and its limits. The [presentation](reports/team-presentation.pdf) includes both objectives and results. Early proposals mentioned Zynq and configurable profiles; the demonstrated target is Arty A7-100T with a fixed dual-signature policy. |
| Design reading and handwritten reasoning | [Original notebook](design-notes/README.md), [six engineering guides](QUANTACRYPT_PROJECT_MAP.md#read-further) and [standards register](../fpga/lab-integration/docs/sources.md). Third-party reading packets are not redistributed. |
| Separate CPU/NTT workspaces and the optimized Vivado project | [Hardware index](../hardware/README.md), [first experiments](../fpga/lab-bringup/README.md), [standalone NTT timing and UART results](../fpga/evidence/ntt), and [integrated design inputs](../secure_soc.core). Source and Tcl replace copies of generated project directories. |
| Classical algorithms and software-only ML-DSA | [C/Python software](../software/README.md), [benchmark firmware](../software/crypto/selftest/main.c), [ML-DSA test corpus](../software/mldsa44_ibex/tests/vectors) and [team credit](contributions.md). |
| Secure SoC and board test sessions | [Architecture](architecture.md), [13-case regression](../simulation/README.md), [physical verdicts](../fpga/evidence/README.md) and [reproduction procedure](reproduce.md). The three board captures are serial evidence; the wider rejection matrix is simulation. |
| Bitstreams and flash maps | [All 13 byte-distinct builds and 8 paired flash images](../fpga/programming/INVENTORY.md), including earlier UART, standalone crypto, standalone NTT and the separate 35T experiment. |
| Screenshots, photographs, screen recordings and lab journals | Readable board crops, a photograph, reports and transcripts are in [FPGA evidence](../fpga/evidence/README.md). Personal desktop footage, redundant frames and academic submission copies stay in the lab archive. |

The original academic submission files and their editable sources are retained by the team. The report here replaces the submission cover and omits a device inventory identifier; its technical chapters and results are preserved. No signing keys, toolchain installations, generated build caches or personal workstation archives are required to reproduce the published tests.
