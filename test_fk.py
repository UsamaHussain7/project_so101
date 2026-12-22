import numpy as np
from fk import *

PAN_X = 0.0388353          # pan axis x from the URDF
T0 = fk([0, 0, 0, 0, 0])
T1 = fk([1.0, 0, 0, 0, 0])
p0, p1 = T0[:3, 3], T1[:3, 3]

assert abs(np.hypot(p0[0] - PAN_X, p0[1]) - np.hypot(p1[0] - PAN_X, p1[1])) < 1e-5   # same distance from pan axis
assert abs(p0[2] - p1[2]) < 1e-5                                                    # same height
R = T1[:3, :3]
assert np.allclose(R @ R.T, np.eye(3), atol=1e-9)                                   # still a proper rotation
print("fk tests passed")
print("gripper frame at all-zero joints (mm):", np.round(p0 * 1000, 1))
print("gripper frame at pan = 1.0 rad (mm):  ", np.round(p1 * 1000, 1))
