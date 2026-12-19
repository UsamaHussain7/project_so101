import math
from safety import offset_of, raw_of

TICK = 2 * math.pi / 4096    # radians per tick, about 0.00153

def raw_to_rad(raw, center):
    return offset_of(raw, center) * TICK

def rad_to_raw(rad, center):
    return raw_of(round(rad / TICK), center)
