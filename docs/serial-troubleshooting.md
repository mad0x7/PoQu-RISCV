# Reading a board UART

Open the actual Arty USB serial port at 115200 baud, 8 data bits, no parity, one stop bit and no flow control. Open the terminal **before** reset or reboot from flash: this output is not retained. A blank terminal is not a boot verdict. Make sure another process does not own the same serial port.

In the early bring-up a trailing backslash on the shell command selected the continuation prompt rather than starting `screen`. Cancel the incomplete command and retry without the backslash. A serial session terminating immediately is a host-side symptom, not proof of a failed program. The standalone NTT uses a **binary protocol**; use its [host client](../hardware/ntt_accelerator/fpga/host/ntt_fpga.py) instead of interpreting it as text.
