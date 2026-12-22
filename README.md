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

## FK validation (Layer 2)
Own FK from the official URDF offsets, compared with the real arm at three poses (ruler, about +/-1 cm). Calibrated joint centers act as the URDF zero.

| Pose | Tests | FK predicted | Ruler |
|---|---|---|---|
| 1 | elbow, wrist flex | 25.5 cm above shoulder lift axis, 3.9 cm out | 25 cm, 3 cm |
| 2 | shoulder lift | 10.5 cm below, 21.8 cm out | 10 cm below, 22 cm |
| 3 | base pan direction | 14.7 cm to the right | about 15 cm, right |
