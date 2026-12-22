import time
import numpy as np
import serial
from so101_driver import *
from safety import load_calibration
from units import raw_to_rad
from fk import *

cal = load_calibration()
with serial.Serial(PORT, BAUD, timeout=0.1) as s:
    for i in range(1, 7):
        write_reg(s, i, 0x28, [0])
    print("Put the arm in the pose now. Reading in 8 seconds.")
    time.sleep(8)
    raws = [read_position(s, i) for i in range(1, 6)]
q = [raw_to_rad(r, cal[i + 1]["center"]) for i, r in enumerate(raws)]
g = fk(q)
sl = CHAIN_T[0] @ joint_T(q[0]) @ CHAIN_T[1]
dx, dy = g[0, 3] - 0.0388353, g[1, 3]
print("joint deg", [round(float(np.degrees(v)), 1) for v in q])
print("tip above shoulder lift axis (cm):", round((g[2, 3] - sl[2, 3]) * 100, 1))
print("tip distance from pan axis (cm):", round(float(np.hypot(dx, dy)) * 100, 1))
print("sideways (cm, + left, - right, seen from behind the arm):", round(float(dy) * 100, 1))
