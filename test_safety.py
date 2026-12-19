from safety import *

cal = load_calibration()
assert clamp_raw(cal, 1, 2080) == 2080                 # center stays
assert clamp_raw(cal, 1, 4000) == 3313                 # servo hi is tighter
assert clamp_raw(cal, 1, 100) == 931                   # servo lo is tighter
assert clamp_raw(cal, 5, 3072) == 3072                 # wrist roll center stays
assert clamp_raw(cal, 5, 1000) == 824                  # dead gap pulled to the edge
assert clamp_raw(cal, 6, raw_of(1500, 2205)) == 2521   # gripper stops 50 short of servo max
print("clamp tests passed")
