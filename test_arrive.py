import time
import serial
from so101_driver import *
from safety import *

cal = load_calibration()
ID = 6

def wait_arrive(s, goal, timeout=25):
    t0 = time.time()
    last = None
    while time.time() - t0 < timeout:
        pos, load, volts, temp = read_state(s, ID)
        print(f"{time.time() - t0:4.1f}s pos {pos} load {load}")
        if abs(pos - goal) <= 10:
            return "arrived"
        if last is not None and abs(pos - last) <= 1 and time.time() - t0 > 2:
            return "stopped"
        last = pos
        time.sleep(0.5)
    return "timeout"

with serial.Serial(PORT, BAUD, timeout=0.1) as s:
    start = read_position(s, ID)
    try:
        torque_on_hold(s, ID)
        goal = move_safe(s, cal, ID, raw_of(1500, cal[ID]["center"]), speed=5000)
        print("goal", goal, wait_arrive(s, goal))
        move_safe(s, cal, ID, start)
        print("back", wait_arrive(s, start))
    finally:
        write_reg(s, ID, 0x28, [0])
        print("torque off")
