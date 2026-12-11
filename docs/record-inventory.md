# Project material and publication scope

| Lab collection | Public record |
| --- | --- |
| Proposal, milestone reviews and presentation | The [team report](reports/project-report.pdf) traces the implemented work and its limits. The [presentation](reports/team-presentation.pdf) includes both objectives and results. Early proposals mentioned Zynq and configurable profiles; the demonstrated target is Arty A7-100T with a fixed dual-signature policy. |
| Design reading and handwritten reasoning | [Original notebook](design-notes/README.md), [six engineering guides](project-map.md#read-further) and [standards register](../fpga/lab-integration/docs/sources.md). Third-party reading packets are not redistributed. |
| Separate CPU/NTT workspaces and the optimized Vivado project | [Hardware index](../hardware/README.md), [first experiments](../fpga/lab-bringup/README.md), [standalone NTT timing and UART results](../fpga/evidence/ntt), and [integrated design inputs](../secure_soc.core). Source and Tcl replace copies of generated project directories. |
| Classical algorithms and software-only ML-DSA | [C/Python software](../software/README.md), [benchmark firmware](../software/crypto/selftest/main.c), [ML-DSA test corpus](../software/mldsa44_ibex/tests/vectors) and [team credit](contributions.md). |
| Secure SoC and board test sessions | [Architecture](architecture.md), [13-case regression](../simulation/README.md), [physical verdicts](../fpga/evidence/README.md) and [reproduction procedure](reproduce.md). The three board captures are serial evidence; the wider rejection matrix is simulation. |
| Bitstreams and flash maps | [All 13 byte-distinct builds and 8 paired flash images](../fpga/programming/INVENTORY.md), including earlier UART, standalone crypto, standalone NTT and the separate 35T experiment. |
| Screenshots, photographs, screen recordings and lab journals | Readable board crops, a photograph, reports and transcripts are in [FPGA evidence](../fpga/evidence/README.md). Personal desktop footage, redundant frames and academic submission copies stay in the lab archive. |

The team retains the original academic submissions and editable sources. The public report, presentation and work log use the current project name. The report also replaces the submission cover and omits a device inventory identifier; its technical chapters and results are preserved. The FPGA programming inventory can be checked by content hash independently of filename. No signing keys, toolchain installations, generated build caches or personal workstation archives are required to reproduce the published tests.

## What was checked against the lab collection?

All 13 `.bit` files and eight `.mcs` files match the lab collection byte for byte. The eight `.prm` maps agree on addresses, timestamps and input filenames after workstation paths are removed. The two signed demo bundles remain available from this repository at the [recorded revision](../fpga/programming/RECORDED_REVISION); see the [download and offline replay instructions](../fpga/programming/README.md). From a full clone, `make board-archives` verifies the five archive checksums and every member without needing the laptop originals or an FPGA.
