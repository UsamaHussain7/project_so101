import math
from units import *
from safety import load_calibration

cal = load_calibration()
for i, c in cal.items():
    ctr = c["center"]
    assert raw_to_rad(ctr, ctr) == 0
    assert math.isclose(raw_to_rad(ctr + 1024, ctr), math.pi / 2)
    for raw in range(4096):
        assert rad_to_raw(raw_to_rad(raw, ctr), ctr) == raw, (i, raw)
print("units tests passed")
