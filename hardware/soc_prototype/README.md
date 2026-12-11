# Ibex + BRAM NTT prototype

This is the implementation package for the local portions of T1–T8. Start with
[the FPGA run guide](docs/FPGA_RUN_GUIDE.md); [changes and contracts](docs/IMPLEMENTATION.md)
explain the design. [Verification](docs/VERIFICATION.md) records what was actually run.
[Review of the supplied report](docs/FPGA_REPORT_REVIEW.md) explains the resource diagnosis.
[Measured simulation results](docs/SIMULATION_RESULTS.md) show 1.497× total forward
NTT speedup and 1.120× complete signing speedup with both directions offloaded.
These still require confirmation on a timing-passing FPGA build.

The working original NTT remains in `ntt_accelerator/rtl`. The new implementation
is `ntt_accelerator/optimized/rtl/ntt_accelerator.sv`. They have the same module name:
select **one** in each build. The supplied standalone design remains usable.

Ibex came from the requested QuantaCrypt repository, revision
`aa52118f32ba2d64b7b2bc6d5079a82a63bb9e43`. Its setup pins upstream lowRISC Ibex at
`af456e25575013668ab56725268126f6b0feca35`. The imported bring-up package is in
`ibex_setup`; the integrated design is separate here.

The prototype implements pure **ML-DSA-44** keygen/sign/verify. Pointwise products
and SHAKE remain software. The [final secure SoC](../../docs/architecture.md) builds on this prototype; the benchmark itself does not exercise secure boot or protected storage.

## Commands

Run from the workspace root. On a Linux/WSL machine with RISC-V GCC, native GCC,
C++/Make, Icarus, Verilator (5.032 or newer), and Python:

```sh
python3 -m pip install -r hardware/soc_prototype/requirements.txt
python3 hardware/ibex_setup/tools/fetch_ibex.py
python3 hardware/ntt_accelerator/optimized/tools/run_tests.py
python3 hardware/soc_prototype/tools/test_host.py
python3 hardware/soc_prototype/tools/test_bridge.py
python3 hardware/soc_prototype/tools/build_firmware.py ntt
python3 hardware/soc_prototype/tools/build_firmware.py compare
python3 hardware/soc_prototype/tools/build_soc.py sim compare
```

Once a full model passes, `tools/run_sim_image.py <firmware> --model-from ntt`
can run additional images using a verified model, provided the RTL/harness and
pinned Ibex checkout remain unchanged. It checks identity before reuse.

Separate firmware builds are `baseline`, `forward`, and `both`. `compare` runs
all three paths with identical compiler settings and fixed inputs in one image.
Every mode checks key/signature bytes against native software fixtures.
The [preserved benchmark](../../fpga/evidence/benchmark/benchmark.json) identifies the original comparison. Use `build_firmware.py compare --label compare-final` to rebuild the image locally.

The temporary simulator directory avoids Verilator's explicit prohibition on
spaces in build paths; output is copied back into the workspace. `.work/tools`
contains this session's private WSL tool bootstrap. A standard installed toolchain
is the portable route; the project's source does not depend on those private paths.

All physical milestones remain open until your FPGA results satisfy the pass criteria.

`python3 soc_prototype/tools/package_handoff.py` creates a portable source/firmware
preparation ZIP after the local checks. It excludes the private tool bootstrap and
requires fetching the pinned Ibex Git dependency on the receiving machine.
`package_prototype.py` is the later T10 tool for archiving actual FPGA evidence
with a demonstrated bitstream.
