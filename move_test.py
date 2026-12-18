import time
import serial
from so101_driver import *

ID = 5
STEP = 60   # about 5 degrees

def go(s, target):
    write_reg(s, ID, 0x2A, [target & 0xFF, target >> 8])
    time.sleep(2)
    print("goal", target, "actual", read_position(s, ID))

with serial.Serial(PORT, BAUD, timeout=0.1) as s:
    start = read_position(s, ID)
    try:
        write_reg(s, ID, 0x2E, [200, 0])                   # slow speed
        write_reg(s, ID, 0x2A, [start & 0xFF, start >> 8]) # goal = current
        write_reg(s, ID, 0x28, [1])                        # torque on
        go(s, start + STEP)
        go(s, start)
    finally:
        write_reg(s, ID, 0x28, [0])                        # torque off
        print("torque off")
