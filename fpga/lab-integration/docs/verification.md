# Verification record: simulation, routing and hardware

These checks answer different questions. On December 7 the team tested the integrated design in RTL, then repeated the tests after making NTT BRAM port controls stable across asynchronous reset. On December 8 the final UART-trace design ran on the physical board. A routed design, a successful flash write and a boot verdict are three distinct pieces of evidence.

| Layer | Recorded outcome | Evidence |
| --- | --- | --- |
| Native software | Four classical crypto families compared against test vectors and independent oracles. The separate ML-DSA package checks 115 supported NIST cases. | [Crypto tests](../../../software/crypto/tests/test_crypto.py) · [ML-DSA validation](../../../software/mldsa44_ibex/docs/VALIDATION.md) |
| Guard, bridge, NTT | Reset closes the execute range; writes cannot change the committed range. The BRAM follow-up passed 33 full transforms and 19,130 MMIO responses. | [RTL excerpts](../../evidence/bram-reset-tests.txt) · [guard bench](../../../simulation/tb_boot_guard.sv) |
| Integrated secure RTL | Two valid boots and eleven expected rejections, checking UART, LEDs, the commit bit and zero plaintext on rejections. The December 8 trace subset adds human-readable progress reporting. | [13-case transcript](../../evidence/secure-boot-matrix.txt) · [trace transcript](../../evidence/uart-trace-sim.txt) |
| Place and route | The final integrated build met the 25 MHz constraints. The post-route reports preserve warnings and coverage details as well as positive slack. | [Timing, utilization, DRC and routing](../../evidence/implementation) |
| FPGA | Valid version 2 booted; changed firmware failed at SHA-256; signed version 1 failed at the version policy. There is no physical-test claim for every simulated negative case. | [Three UART captures](../../evidence/README.md) · [matched images](../../programming/README.md) |

Use the [reproduction guide](../../../docs/reproduce.md) for fresh tests. Component-level latency and whole-SoC boot time are not interchangeable; see the [benchmark](../../../hardware/soc_prototype/docs/SIMULATION_RESULTS.md).
