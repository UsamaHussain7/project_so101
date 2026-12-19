# SO-101 from scratch

Own serial driver for the SO-101 follower arm (Feetech STS3215 servos, 1 Mbps bus).
Goal: driver, calibration, FK/IK, ROS 2 bridge, MoveIt, trajectories, evals.

Layer 0 (driver v0): ping, read position/load/voltage/temperature, torque, move one joint.

## Safety layers
1. Servo's own saved angle limits (hardware, read only from our code)
2. Calibrated joint limits with a 50-tick margin (wrap-safe clamp)
3. Speed cap on every command
4. Safe start: goal set to the current position before torque on
5. Torque off in `finally`, plus `estop.py` (torque off on all servos with read-back)

Known gaps: code can bypass `move_safe` by calling `write_reg`; the e-stop depends on the USB link (the power switch is the real stop); no load or temperature cutoff; no watchdog.
