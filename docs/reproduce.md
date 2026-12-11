# Reproduce the project

Start from the repository root on Linux, in a path without spaces for Verilator. The three levels below are independent: you do not need Vivado or an FPGA to test the software and RTL. Build outputs stay local; none of these commands programs a device.

## 1 · Component tests

Install Python 3.11+, GNU Make, a native C compiler, OpenSSL and Icarus Verilog (`iverilog`, `vvp`). Run `make check`. It builds the C crypto library, compares four C/Python algorithm families against independent oracles, runs the ML-DSA API and vector tests, exercises the boot guard and runs the optimized NTT/MMIO bench. The 115 supported ML-DSA vector cases do **not** include the 90 prehash/external-mu cases outside this API.

## 2 · Boot real firmware in RTL

Also install Git, a C++ compiler, Verilator (tested with 5.032), and a bare-metal GNU RISC-V toolchain with RV32IMC/ILP32 multilib. The integrated firmware builder expects `riscv64-unknown-elf-gcc`, `objcopy` and `size` by default; set `RISCV_PREFIX` for another compatible prefix. Use OpenSSL 3.5+ with `ML-DSA-44` listed by `openssl list -signature-algorithms`. The first setup needs network access for the pinned tool packages and Ibex source.

```sh
make setup
. .venv/bin/activate
make build
make sim
```

`make build` generates local demo signing keys, an on-chip ROM image and signed flash fixtures. `make sim` fetches/checks the pinned Ibex dependency, builds a Verilator model and runs the [default 13-case matrix](../simulation/README.md). A valid boot ends with `HANDOFF` then `CORRECT FIRMWARE Booted`; each case must end in the testbench's `PASS after … clocks`, including expected rejections. For a short smoke test use `CASES='valid digest rollback' make sim`.

| Question | Command from the repository root |
| --- | --- |
| Can the original CPU + NTT comparison still boot twice? | `make test-baseline` |
| Can the classical crypto benchmark run on the 50 MHz minimal Ibex model? | `make crypto-sim` |
| Can I rerun every main regression? | `make test` |
| Where do I find the matched ROM and flash slot? | `build/firmware/boot.mem` and `build/firmware/flash-slot.bin` |

The Python environment must be active for `make sim`, `make test-baseline` and source export. The source build uses its own demo signing keys and storage fixture. Do not mix its ROM, payload or storage record with the archived board images; replay those as a matched set. Do not publish `build/firmware/demo-keys/`. An independently signed rebuild will not be byte-identical to the original lab images.

## 3 · Build or replay on the board

For a new build, install Vivado with Artix-7 device support. `make vivado-files` resolves the actual RTL and constraints; `make bitstream` synthesizes, places and routes the design. Inspect the reports before programming. See [Vivado steps](../fpga/vivado/README.md) or use the [saved, matched Arty demo](../fpga/programming/README.md). Programming flash is a separate operator action and overwrites existing board contents.
