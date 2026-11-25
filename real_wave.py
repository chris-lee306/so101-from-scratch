import time

import numpy as np
from lerobot.robots.so_follower import SO101Follower, SO101FollowerConfig

PORT = "COM4"          # change to your follower's port (find it with: lerobot-find-port)
AMPLITUDE = 15         # how far to swing either side (start small!)
PERIOD = 4.0           # seconds per full swing
DURATION = 20          # seconds to run

config = SO101FollowerConfig(port=PORT, id="my_follower")  # same id you calibrated with
robot = SO101Follower(config)
robot.connect()

try:
    # Read where every joint is now, so we only move the base
    obs = robot.get_observation()
    start = {k: v for k, v in obs.items() if k.endswith(".pos")}
    print("Start position:", start)

    t0 = time.time()
    while time.time() - t0 < DURATION:
        t = time.time() - t0
        action = dict(start)   # hold all other joints still
        action["shoulder_pan.pos"] = start["shoulder_pan.pos"] + AMPLITUDE * np.sin(2 * np.pi * t / PERIOD)
        robot.send_action(action)
        time.sleep(0.02)       # about 50 commands per second

    robot.send_action(start)   # go back to where it started
    time.sleep(1)
finally:
    robot.disconnect()         # always release the port, even if it crashes