import numpy as np
from fk import *

near = lambda a, b: np.allclose(a, b, atol=1e-9)
assert near(origin_T((1, 2, 3), (0, 0, 0))[:3, 3], [1, 2, 3])        # translation only
assert near(rpy_to_R(0, 0, np.pi / 2) @ [1, 0, 0], [0, 1, 0])        # yaw 90: x becomes y
assert near(rpy_to_R(np.pi / 2, 0, 0) @ [0, 1, 0], [0, 0, 1])        # roll 90: y becomes z
assert near(rpy_to_R(0, np.pi / 2, 0) @ [0, 0, 1], [1, 0, 0])        # pitch 90: z becomes x
assert near(joint_T(np.pi) @ [1, 0, 0, 1], [-1, 0, 0, 1])            # half turn flips x
print("fk basics passed")
