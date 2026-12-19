import serial
from so101_driver import *

with serial.Serial(PORT, BAUD, timeout=0.1) as s:
    for i in range(1, 7):
        try:
            write_reg(s, i, 0x28, [0])
            print(i, "torque off, reads back", read_reg(s, i, 0x28, 1)[0])
        except IOError as e:
            print(i, "FAILED:", e)
