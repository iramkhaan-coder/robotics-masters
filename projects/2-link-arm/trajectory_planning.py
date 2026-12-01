
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

L1 = 4
L2 = 3

def inverse_kinematics(x, y):
    cos_theta2 = (x**2 + y**2 - L1**2 - L2**2) / (2 * L1 * L2)

    if not -1 <= cos_theta2 <= 1:
        return None

    theta2 = np.arccos(cos_theta2)
    theta1 = np.arctan2(y, x) - np.arctan2(
        L2 * np.sin(theta2),
        L1 + L2 * np.cos(theta2)
    )

    return theta1, theta2

def forward_kinematics(theta1, theta2):
    x1 = L1 * np.cos(theta1)
    y1 = L1 * np.sin(theta1)

    x2 = x1 + L2 * np.cos(theta1 + theta2)
    y2 = y1 + L2 * np.sin(theta1 + theta2)

    return x1, y1, x2, y2

# Define start and end positions
start = np.array([4.0, 3.0])
end = np.array([2.0, 5.0])

# Generate 100 points along a straight-line trajectory
trajectory = np.linspace(start, end, 100)

# Calculate joint angles for every point
joint_angles = []

for point in trajectory:
    angles = inverse_kinematics(point[0], point[1])

    if angles is None:
        raise ValueError("Trajectory contains an unreachable point.")

    joint_angles.append(angles)

# Set up animation
fig, ax = plt.subplots(figsize=(8, 7))
ax.set_xlim(-8, 8)
ax.set_ylim(-8, 8)
ax.set_aspect("equal")
ax.grid(True)
ax.set_title("2-Link Robotic Arm - Trajectory Planning")
ax.set_xlabel("X Position")
ax.set_ylabel("Y Position")

arm, = ax.plot([], [], "o-", linewidth=5, markersize=9)
path, = ax.plot(trajectory[:, 0], trajectory[:, 1], "r--", label="Planned Path")
ax.plot(start[0], start[1], "go", label="Start")
ax.plot(end[0], end[1], "ro", label="End")
ax.legend()

def update(frame):
    theta1, theta2 = joint_angles[frame]
    x1, y1, x2, y2 = forward_kinematics(theta1, theta2)

    arm.set_data([0, x1, x2], [0, y1, y2])
    return arm,

animation = FuncAnimation(
    fig,
    update,
    frames=len(trajectory),
    interval=50,
    blit=True
)

plt.show()
