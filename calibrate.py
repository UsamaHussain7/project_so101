import yaml
import time
import serial
from so101_driver import *

IDS = range(1, 7)
SECONDS = 60

base, prev = {}, {}
cum = {i: 0 for i in IDS}
umin = {i: 0 for i in IDS}
umax = {i: 0 for i in IDS}

with serial.Serial(PORT, BAUD, timeout=0.1) as s:
    for i in IDS:
        write_reg(s, i, 0x28, [0])          # torque off
    print(f"Sweep every joint slowly from stop to stop. {SECONDS} seconds, go.")
    t0 = time.time()
    while time.time() - t0 < SECONDS:
        for i in IDS:
            p = read_position(s, i)
            if i not in prev:
                base[i] = p
            else:
                d = p - prev[i]
                if d > 2048: d -= 4096
                elif d < -2048: d += 4096
                cum[i] += d
                umin[i] = min(umin[i], cum[i])
                umax[i] = max(umax[i], cum[i])
            prev[i] = p

cal = {}
print("id center   lo    hi  span  deg")
for i in IDS:
    mid = (umin[i] + umax[i]) // 2
    center = (base[i] + mid) % 4096
    lo, hi = umin[i] - mid, umax[i] - mid
    cal[str(i)] = {"center": center, "lo": lo, "hi": hi}
    span = hi - lo
    print(i, center, lo, hi, span, round(span * 360 / 4096), "CHECK" if span > 4000 else "")
yaml.safe_dump(cal, open("calibration.yaml", "w"), sort_keys=False)
print("saved calibration.json")
