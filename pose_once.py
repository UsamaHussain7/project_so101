import numpy as np
import serial
from so101_driver import *
from safety import load_calibration
from units import raw_to_rad
from fk import fk

cal = load_calibration()
with serial.Serial(PORT, BAUD, timeout=0.1) as s:
    for i in range(1, 7):
        write_reg(s, i, 0x28, [0])
    raws = [read_position(s, i) for i in range(1, 6)]
q = [raw_to_rad(r, cal[i + 1]["center"]) for i, r in enumerate(raws)]
p = fk(q)[:3, 3] * 1000
print("joint deg", [round(float(np.degrees(v)), 1) for v in q])
print("predicted height above table (mm):", round(p[2], 1))
print("predicted horizontal distance from pan axis (mm):", round(float(np.hypot(p[0] - 38.8353, p[1])), 1))
