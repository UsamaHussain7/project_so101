import yaml
import serial
from so101_driver import *
from safety import offset_of

cal = yaml.safe_load(open("calibration.yaml"))
with serial.Serial(PORT, BAUD, timeout=0.1) as s:
    for i in range(1, 7):
        d = read_reg(s, i, 0x09, 4)
        mn, mx = d[0] + d[1] * 256, d[2] + d[3] * 256
        c = cal[str(i)]
        if (mn, mx) == (0, 4095):
            c.pop("hw_lo", None)
            c.pop("hw_hi", None)
        else:
            c["hw_lo"] = offset_of(mn, c["center"])
            c["hw_hi"] = offset_of(mx, c["center"])
        print(i, "ours", c["lo"], c["hi"], "servo", c.get("hw_lo"), c.get("hw_hi"))
yaml.safe_dump(cal, open("calibration.yaml", "w"), sort_keys=False)
