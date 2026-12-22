import numpy as np

def rot_x(a):
    c, s = np.cos(a), np.sin(a)
    return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])

def rot_y(a):
    c, s = np.cos(a), np.sin(a)
    return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])

def rot_z(a):
    c, s = np.cos(a), np.sin(a)
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])

def rpy_to_R(roll, pitch, yaw):
    return rot_z(yaw) @ rot_y(pitch) @ rot_x(roll)   # URDF order

def origin_T(xyz, rpy):
    T = np.eye(4)
    T[:3, :3] = rpy_to_R(*rpy)
    T[:3, 3] = xyz
    return T

def joint_T(angle):
    T = np.eye(4)
    T[:3, :3] = rot_z(angle)       # every SO-101 joint turns about its local z
    return T

import os
import xml.etree.ElementTree as ET

URDF = os.path.expanduser("~/so_arm100_ref/Simulation/SO101/so101_new_calib.urdf")
CHAIN = ["shoulder_pan", "shoulder_lift", "elbow_flex", "wrist_flex", "wrist_roll", "gripper_frame_joint"]

def load_chain(path=URDF):
    root = ET.parse(path).getroot()
    joints = {j.get("name"): j for j in root.findall("joint")}
    out = []
    for name in CHAIN:
        o = joints[name].find("origin")
        out.append(origin_T([float(v) for v in o.get("xyz").split()],
                            [float(v) for v in o.get("rpy").split()]))
    return out

CHAIN_T = load_chain()

def fk(q):
    T = np.eye(4)
    for i, O in enumerate(CHAIN_T):
        T = T @ O
        if i < 5:
            T = T @ joint_T(q[i])
    return T
