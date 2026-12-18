import time
import serial
from so101_driver import *

ID = 5
with serial.Serial(PORT, BAUD, timeout=0.1) as s:
    pos = read_position(s, ID)
    try:
        write_reg(s, ID, 0x2E, [200, 0])                   # slow speed
        write_reg(s, ID, 0x2A, [pos & 0xFF, pos >> 8])     # goal = current
        write_reg(s, ID, 0x28, [1])                        # torque on
        print("torque on, holding", pos)
        time.sleep(3)
        print("state:", read_state(s, ID))
    finally:
        write_reg(s, ID, 0x28, [0])                        # torque off
        print("torque off")
