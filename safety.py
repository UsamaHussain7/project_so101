import json

MARGIN = 50   # ticks kept inside the measured limits (about 4.4 degrees)

def load_calibration(path="calibration.json"):
    with open(path) as f:
        return {int(k): v for k, v in json.load(f).items()}

def offset_of(raw, center):
    # signed distance from the center, safe across the 4095/0 wrap
    return (raw - center + 2048) % 4096 - 2048

def raw_of(offset, center):
    return (center + offset) % 4096

def clamp_raw(cal, servo_id, raw_target, margin=MARGIN):
    c = cal[servo_id]
    off = offset_of(raw_target, c["center"])
    off = max(c["lo"] + margin, min(c["hi"] - margin, off))
    return raw_of(off, c["center"])
