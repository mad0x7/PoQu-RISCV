# FPGA build inventory

Device and timestamps come from the bitstream headers. Each archive in the [programming guide](README.md) includes a `SHA256SUMS` covering all its members. Ordinary source builds do not need these archives.

| Archive | Build | Device | Built | SHA-256 of `.bit` |
| --- | --- | --- | --- | --- |
| [secure-boot-trace](https://raw.githubusercontent.com/mad0x7/PoQu-RISCV/10da713fa6ce82e9028b29c1d9865ce280f09a62/fpga/programming/secure-boot-trace.tar.xz) | `01_Secure_Boot/01_Final_UART_Trace/secure_arty_top.bit` | `7a100tcsg324` | 2026-12-08 16:44:42 | `bd05f97f8f0477a966703d16c4ace49021a54009cd7d37870bd0279a79083b2e` |
| [secure-boot-earlier](https://raw.githubusercontent.com/mad0x7/PoQu-RISCV/10da713fa6ce82e9028b29c1d9865ce280f09a62/fpga/programming/secure-boot-earlier.tar.xz) | `01_Secure_Boot/02_Earlier_UART/secure_arty_top.bit` | `7a100tcsg324` | 2026-12-08 13:37:52 | `590e94ee8ae8aa97095dfe903d87849b27ef5523bb66c8fd485fcf0fccd6eecf` |
| [secure-boot-earlier](https://raw.githubusercontent.com/mad0x7/PoQu-RISCV/10da713fa6ce82e9028b29c1d9865ce280f09a62/fpga/programming/secure-boot-earlier.tar.xz) | `01_Secure_Boot/03_Pre_UART_Demo/secure_arty_top.bit` | `7a100tcsg324` | 2026-12-08 12:29:13 | `ee2adb956990346c4a5d53fe42ea216575512f4f0bd4bb7019bd12e5d975702b` |
| [standalone-ntt](standalone-ntt.tar.xz) | `02_NTT/01_Optimized_SoC_Tree/ntt_fpga_top.bit` | `7a100tcsg324` | 2026-12-08 14:02:02 | `1c0fd32a9a9c0a3edb3449b4b42429ec5468c72dde89adf795d7b5edbbd2e94f` |
| [standalone-ntt](standalone-ntt.tar.xz) | `02_NTT/02_Optimized_Desktop_GUI/ntt_fpga_top.bit` | `7a100tcsg324` | 2026-12-08 15:49:20 | `d4fbb6dd7b51f05ba40d12c39187d5deec9e368f389696ac1aec96bb87c8af15` |
| [standalone-ntt](standalone-ntt.tar.xz) | `02_NTT/03_Optimized_Preparation/ntt_fpga_top.bit` | `7a100tcsg324` | 2026-12-07 01:45:54 | `ceaf6878ec6ca7c68aa91bee1dd7aa6aeb1788331caf58c8cc7c677ca3bfd43e` |
| [standalone-ntt](standalone-ntt.tar.xz) | `02_NTT/04_Original_Arty_Lab/ntt_fpga_top.bit` | `7a100tcsg324` | 2026-11-16 18:26:41 | `bde9b155b104b4118d5d539a94ad214580c245bd37bd3d5b9a3ec44c5ae94210` |
| [standalone-crypto](standalone-crypto.tar.xz) | `03_Crypto/01_Four_Algorithm_Selftest/crypto_selftest.bit` | `7a100tcsg324` | 2026-12-08 13:12:59 | `553d439815eeda100385b22323fb4512b7e302cf09ec2e40713fc04bc1b47a88` |
| [standalone-crypto](standalone-crypto.tar.xz) | `03_Crypto/02_Four_Algorithm_Benchmark/crypto_bench.bit` | `7a100tcsg324` | 2026-12-08 13:25:15 | `b72adde443cd49b4d6e96741d2477ab178a20d5b4a70489ea4fd69860d586c5e` |
| [ibex-bringup](ibex-bringup.tar.xz) | `04_Ibex/01_Original_UART/ibex_arty_a7_100t_uart.bit` | `7a100tcsg324` | 2026-11-15 17:22:07 | `0b37344b5122c2bd333830415c4660bfda030a50c08e84c11111875fedc6ab75` |
| [ibex-bringup](ibex-bringup.tar.xz) | `04_Ibex/02_Custom_C/arty_top.bit` | `7a100tcsg324` | 2026-11-16 16:55:30 | `e737b20b278fb7c2ebf92a13fd5348d467e5f97b74c0384acd8ccb77496a0d6c` |
| [ibex-bringup](ibex-bringup.tar.xz) | `04_Ibex/03_Standalone_Bringup/arty_top.bit` | `7a100tcsg324` | 2026-11-14 10:45:31 | `9d2b211776c1c33d88f74daa7acf75818b18487f531a06b72678baca14e88bf6` |
| [ibex-bringup](ibex-bringup.tar.xz) | `04_Ibex/04_35T_ONLY_Early_Implementation/ibex_imp1.bit` | `7a35ticsg324` | 2026-11-07 16:14:59 | `72b4bb7ee294fc53c652fb1029c69771f42d2492903031a0dac64285df7d048e` |

## Flash pairs

Each `.mcs` includes the FPGA configuration at offset `0` and a signed data slot at `0x800000`. The recorded hash identifies the original programming image, not a newly signed equivalent. Only workstation prefixes in the companion text maps were removed.

| Image inside archive | SHA-256 of `.mcs` | Firmware bytes |
| --- | --- | ---: |
| `01_Secure_Boot/01_Final_UART_Trace/poqu_riscv_bad_digest_trace.mcs` | `335cf14942f74cd775cfef0f3a7b95f25da02dd2dfaa3b3b2940527d5e2af125` | 131172 |
| `01_Secure_Boot/01_Final_UART_Trace/poqu_riscv_flash_trace.mcs` | `b587747b3371e44d779c63f61d0adf1a37839d480fe1b2c87cb84c359a3da6eb` | 131172 |
| `01_Secure_Boot/01_Final_UART_Trace/poqu_riscv_rollback_trace.mcs` | `8a881deb2d3176fc154b96cccc63cd9fe7dbfb27d42ef33dc62fa3dd972ef82b` | 131172 |
| `01_Secure_Boot/02_Earlier_UART/poqu_riscv_bad_digest_uart.mcs` | `d0016bbc48c0da7c6af3a831a0501ab877b89bc150899c226ab8dc1fbe816dcd` | 131172 |
| `01_Secure_Boot/02_Earlier_UART/poqu_riscv_flash_uart.mcs` | `56042072b7d7e585e78d383fb6b337020cbd2000518bf2047717e3bd411fe1d8` | 131172 |
| `01_Secure_Boot/02_Earlier_UART/poqu_riscv_rollback_uart.mcs` | `720d4c254e0ac07c6f98e91884204e20b3f6a8fb3c740ccccbe9d2bd7b38cb4b` | 131172 |
| `01_Secure_Boot/03_Pre_UART_Demo/poqu_riscv_bad_digest.mcs` | `608fbc8c9f1f576a9aa5f86703712702d218d12070f7aa231a0971d179f99e55` | 131172 |
| `01_Secure_Boot/03_Pre_UART_Demo/poqu_riscv_flash.mcs` | `f7ee844e1208b9707ee7172d068fc318988f1b80d29d03fcb7761c928da84a51` | 131172 |
