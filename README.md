# SO-101 from scratch

Own serial driver for the SO-101 follower arm (Feetech STS3215 servos, 1 Mbps bus).
Goal: driver, calibration, FK/IK, ROS 2 bridge, MoveIt, trajectories, evals.

Layer 0 (driver v0): ping, read position/load/voltage/temperature, torque, move one joint.
