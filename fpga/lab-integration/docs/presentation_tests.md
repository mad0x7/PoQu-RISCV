# Demonstration checklist

1. Identify the target: Arty A7-100T, `secure_arty_top`, 25 MHz. The standalone NTT and minimal Ibex builds do not run the boot policy.
2. Select the [final matched flash images](../../programming/README.md), verify their checksums, and open the serial terminal at 115200 8N1 before booting.
3. Boot the valid, modified and below-floor images individually. Compare the last line and the presence or absence of `HANDOFF` with the [three original UART captures](../../evidence/README.md). Restore the valid image after the tests.
4. If a board is unavailable, run `CASES='valid digest rollback' make sim` after [setup](../../../docs/reproduce.md). Introduce this explicitly as an RTL simulation, not a new physical run.
5. Report NTT and ML-DSA speedups as [simulated matched-workload results](../../../hardware/soc_prototype/docs/SIMULATION_RESULTS.md), not measured full-board boot latency. Explain the [trust assumptions](../../../docs/architecture.md#trust-boundary).
