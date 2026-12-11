PYTHON ?= python3
HOST_CC ?= gcc
IVERILOG ?= iverilog
VVP ?= vvp
FUSESOC ?= fusesoc
export FUSESOC

CRYPTO := software/crypto
ALG_C := $(wildcard $(CRYPTO)/c_code/*.c) $(CRYPTO)/vendor/p256-m/p256-m.c
FW_SRC := $(ALG_C) $(wildcard $(CRYPTO)/include/*.h $(CRYPTO)/vendor/p256-m/*.h) $(wildcard software/boot/* software/payload/*) \
          hardware/ntt_accelerator/sw/ntt_accelerator.h $(wildcard hardware/soc_prototype/sw/* hardware/soc_prototype/tools/common.py) \
          $(shell find software/mldsa44_ibex -type f \( -name '*.c' -o -name '*.h' \))

.PHONY: setup build sim test test-crypto test-ntt test-guard test-baseline vivado-files vivado-project bitstream
.PHONY: crypto-firmware crypto-sim crypto-bitstream crypto-board

help:
	@printf '%s\n' 'make check         Host crypto, ML-DSA vectors, NTT and boot guard; no FPGA needed' 'make setup         Install Python simulation tools in .venv' 'make dependencies  Fetch the pinned Ibex revision' 'make build         Build matched ROM, payload and flash fixtures' 'make sim           Run the full secure-boot RTL matrix' 'make vivado-files  Export the board design for Vivado' 'make board-archives  Collect and verify the original FPGA demo files'

.PHONY: help dependencies check test-mldsa test-docs board-archives
board-archives:
	$(PYTHON) tools/verify_fpga_archives.py

dependencies:
	$(MAKE) -C hardware/ibex_setup dependencies PYTHON="$(PYTHON)"

check: test-crypto test-mldsa test-guard test-ntt

test-docs:
	$(PYTHON) tools/check_docs.py

test-mldsa:
	$(MAKE) -C software/mldsa44_ibex test acvp PYTHON="$(PYTHON)"

setup:
	$(PYTHON) -m venv .venv
	.venv/bin/python -m pip install -r requirements.txt

build: build/firmware/.stamp

build/firmware/.stamp: tools/build_secure.py $(FW_SRC)
	mkdir -p build/firmware
	bash -o pipefail -c '$(PYTHON) tools/build_secure.py 2>&1 | tee build/firmware/build.log'
	touch $@

sim: build dependencies
	$(PYTHON) tools/build_rtl.py sim

test: check test-baseline sim

test-crypto:
	mkdir -p build/host
	$(HOST_CC) -std=c11 -O2 -Wall -Wextra -Werror -ffunction-sections -fdata-sections -fPIC -shared -Wl,--gc-sections,--version-script=$(CRYPTO)/tests/api.map -I$(CRYPTO)/include -I$(CRYPTO)/vendor/p256-m $(ALG_C) -o build/host/crypto.so
	PYTHONPATH=$(CRYPTO)/python $(PYTHON) $(CRYPTO)/tests/test_crypto.py

crypto-firmware:
	$(PYTHON) tools/build_crypto_selftest.py firmware

crypto-sim: crypto-firmware dependencies
	$(PYTHON) tools/build_crypto_selftest.py sim

crypto-bitstream: crypto-firmware dependencies
	$(PYTHON) tools/build_crypto_selftest.py bitstream

crypto-board:
	$(PYTHON) tools/verify_crypto_uart.py "$(PORT)" --program "$(CABLE)"

test-ntt:
	$(PYTHON) hardware/ntt_accelerator/optimized/tools/run_tests.py --iverilog "$(IVERILOG)" --vvp "$(VVP)"

test-guard:
	mkdir -p build/guard
	$(IVERILOG) -g2012 -s tb_boot_guard -o build/guard/tb hardware/soc_prototype/rtl/boot_guard.sv simulation/tb_boot_guard.sv
	$(VVP) build/guard/tb

test-baseline: dependencies
	$(PYTHON) hardware/soc_prototype/tools/test_bridge.py
	$(PYTHON) hardware/soc_prototype/tools/build_firmware.py compare
	$(PYTHON) hardware/soc_prototype/tools/build_soc.py sim compare

vivado-files: build dependencies
	$(PYTHON) tools/build_rtl.py vivado

vivado-project: vivado-files
	cd build/vivado && vivado -mode batch -source ../../fpga/vivado/create_project.tcl

bitstream: vivado-project
	cd build/vivado && vivado -mode batch -source ../../fpga/vivado/build.tcl
