from safety import *

cal = load_calibration()
assert clamp_raw(cal, 1, 2080) == 2080    # center stays
assert clamp_raw(cal, 1, 4000) == 3327    # too high, pulled back
assert clamp_raw(cal, 1, 100) == 833      # too low, pulled up
assert clamp_raw(cal, 5, 3072) == 3072    # wrist roll center stays
assert clamp_raw(cal, 5, 1000) == 824     # inside the dead gap, pulled to the edge
print("clamp tests passed")
