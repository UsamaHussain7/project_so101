import time
import serial
from so101_driver import *
from safety import *

cal = load_calibration()
ID = 6
with serial.Serial(PORT, BAUD, timeout=0.1) as s:
    start = read_position(s, ID)
    try:
        torque_on_hold(s, ID)
        asked = raw_of(1500, cal[ID]["center"])      # far beyond the limit
        sent = move_safe(s, cal, ID, asked, speed=5000)   # absurd speed, gets capped
        print("asked", asked, "sent", sent, "speed cap", MAX_SPEED)
        time.sleep(4)
        print("actual", read_position(s, ID))
        move_safe(s, cal, ID, start)
        time.sleep(4)
        print("back", read_position(s, ID), "start was", start)
    finally:
        write_reg(s, ID, 0x28, [0])
        print("torque off")
