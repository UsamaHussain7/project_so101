import yaml

MARGIN = 50   # ticks kept inside the measured limits (about 4.4 degrees)

def load_calibration(path="calibration.yaml"):
    with open(path) as f:
        return {int(k): v for k, v in yaml.safe_load(f).items()}

def offset_of(raw, center):
    # signed distance from the center, safe across the 4095/0 wrap
    return (raw - center + 2048) % 4096 - 2048

def raw_of(offset, center):
    return (center + offset) % 4096

def clamp_raw(cal, servo_id, raw_target, margin=MARGIN):
    c = cal[servo_id]
    off = offset_of(raw_target, c["center"])
    lo = max(c["lo"], c.get("hw_lo", c["lo"]))   # tighter of ours and the servo
    hi = min(c["hi"], c.get("hw_hi", c["hi"]))
    off = max(lo + margin, min(hi - margin, off))
    return raw_of(off, c["center"])

from so101_driver import write_reg, read_position

MAX_SPEED = 300   # servo speed units; hard cap for every command

def move_safe(s, cal, servo_id, raw_target, speed=200):
    speed = max(1, min(MAX_SPEED, int(speed)))
    goal = clamp_raw(cal, servo_id, raw_target)
    write_reg(s, servo_id, 0x2E, [speed & 0xFF, speed >> 8])
    write_reg(s, servo_id, 0x2A, [goal & 0xFF, goal >> 8])
    return goal

def torque_on_hold(s, servo_id):
    pos = read_position(s, servo_id)
    write_reg(s, servo_id, 0x2E, [100, 0])
    write_reg(s, servo_id, 0x2A, [pos & 0xFF, pos >> 8])
    write_reg(s, servo_id, 0x28, [1])
