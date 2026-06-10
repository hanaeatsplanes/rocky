import mujoco
import mujoco.viewer
import numpy as np

model = mujoco.MjModel.from_xml_path("simple_robot.xml")
data = mujoco.MjData(model)

with mujoco.viewer.launch_passive(model, data) as viewer:

    t = 0

    while viewer.is_running():
        t += 0.01

        # simple alternating gait
        left = 0.5 * np.sin(t * 3)
        right = 0.5 * np.sin(t * 3 + np.pi)

        data.ctrl[0] = left      # left hip
        data.ctrl[1] = -left     # left knee
        data.ctrl[2] = right     # right hip
        data.ctrl[3] = -right    # right knee

        mujoco.mj_step(model, data)
        viewer.sync()
