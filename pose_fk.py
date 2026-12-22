import time
import numpy as np
import serial
from so101_driver import *
from safety import load_calibration
from units import raw_to_rad
from fk import fk

cal = load_calibration()
with serial.Serial(PORT, BAUD, timeout=0.1) as s:
    for i in range(1, 7):
        write_reg(s, i, 0x28, [0])           # torque off
    print("Hold the arm with every joint at its calibrated center. 20 seconds.")
    t0 = time.time()
    while time.time() - t0 < 20:
        raws = [read_position(s, i) for i in range(1, 6)]
        q = [raw_to_rad(r, cal[i + 1]["center"]) for i, r in enumerate(raws)]
        deg = [round(float(np.degrees(v)), 1) for v in q]
        p = fk(q)[:3, 3] * 1000
        print("joint deg", deg, "gripper frame mm", np.round(p, 1))
        time.sleep(0.5)
