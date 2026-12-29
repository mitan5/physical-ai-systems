import math
import numpy as np
import rerun as rr

# 1. Start the Rerun viewer window automatically
rr.init("day1_robot_sensor_demo", spawn=True)

# 2. Simulate 100 frames (timestamps) of robot operation
for step in range(100):
    # Tell Rerun what time step we are on
    rr.set_time("step", sequence=step)

    # --- SENSOR A: Time-Series (e.g., Robot Arm Joint Angle) ---
    joint_angle = math.sin(step * 0.1)
    rr.log("robot/arm/joint_1_angle", rr.Scalars(joint_angle))

    # --- SENSOR B: 3D Point Cloud (e.g., Depth Sensor / LiDAR) ---
    # Create 500 random 3D points (x, y, z) that gently rotate
    t = step * 0.05
    angles = np.linspace(0, 2 * np.pi, 500)
    radii = np.linspace(0.5, 3.0, 500)
    x = radii * np.cos(angles + t)
    y = radii * np.sin(angles + t)
    z = np.sin(radii * 2 - t) * 0.5
    points = np.column_stack((x, y, z))

    # Color the points based on their height (z)
    colors = np.zeros((500, 3), dtype=np.uint8)
    colors[:, 0] = 100  # Red channel
    colors[:, 1] = ((z + 0.5) * 255).astype(np.uint8)  # Green channel
    colors[:, 2] = 220  # Blue channel

    rr.log("world/lidar_points", rr.Points3D(points, colors=colors, radii=0.04))

    # --- SENSOR C: 2D RGB Camera Feed ---
    # Create a 64x64 synthetic color image that shifts over time
    img = np.zeros((64, 64, 3), dtype=np.uint8)
    img[:, :, 0] = (step * 2) % 255  # Shifting red gradient
    img[:, :, 1] = np.linspace(0, 255, 64, dtype=np.uint8)[:, None]
    img[:, :, 2] = 150

    rr.log("robot/camera/rgb", rr.Image(img))

print("Done! Explore the 3D scene in the Rerun window.")
