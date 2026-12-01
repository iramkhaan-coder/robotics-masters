
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

L1 = 4
L2 = 3

def inverse_kinematics(x, y):
    cos_theta2 = (x**2 + y**2 - L1**2 - L2**2) / (2 * L1 * L2)

    if not -1 <= cos_theta2 <= 1:
        raise ValueError("Target is unreachable")

    theta2 = np.arccos(cos_theta2)
    theta1 = np.arctan2(y, x) - np.arctan2(
        L2 * np.sin(theta2),
        L1 + L2 * np.cos(theta2)
    )

    return np.array([theta1, theta2])

def forward_kinematics(theta1, theta2):
    x1 = L1 * np.cos(theta1)
    y1 = L1 * np.sin(theta1)

    x2 = x1 + L2 * np.cos(theta1 + theta2)
    y2 = y1 + L2 * np.sin(theta1 + theta2)

    return x1, y1, x2, y2

# Starting and ending positions
start = np.array([4.0, 3.0])
end = np.array([2.0, 5.0])

# Convert positions into joint angles
start_angles = inverse_kinematics(*start)
end_angles = inverse_kinematics(*end)

# Generate time values
duration = 5
time = np.linspace(0, duration, 100)

# Cubic trajectory interpolation
u = time / duration
smooth = 3 * u**2 - 2 * u**3

joint_1 = start_angles[0] + smooth * (
    end_angles[0] - start_angles[0]
)

joint_2 = start_angles[1] + smooth * (
    end_angles[1] - start_angles[1]
)

# Create animation
fig, ax = plt.subplots(figsize=(8, 7))
ax.set_xlim(-8, 8)
ax.set_ylim(-8, 8)
ax.set_aspect("equal")
ax.grid(True)
ax.set_title("Joint-Space Trajectory Planning")
ax.set_xlabel("X Position")
ax.set_ylabel("Y Position")

arm, = ax.plot([], [], "o-", linewidth=5, markersize=10)
trace, = ax.plot([], [], "r--", label="End Effector Path")
ax.legend()

path_x = []
path_y = []

def update(frame):
    x1, y1, x2, y2 = forward_kinematics(
        joint_1[frame], joint_2[frame]
    )

    arm.set_data([0, x1, x2], [0, y1, y2])

    path_x.append(x2)
    path_y.append(y2)
    trace.set_data(path_x, path_y)

    ax.set_title(
        f"Joint-Space Trajectory | Time: {time[frame]:.2f}s"
    )

    return arm, trace

animation = FuncAnimation(
    fig,
    update,
    frames=len(time),
    interval=50,
    blit=False,
    repeat=False
)

plt.show()

# Plot joint angles over time
plt.figure(figsize=(9, 5))
plt.plot(time, np.degrees(joint_1), label="Joint 1")
plt.plot(time, np.degrees(joint_2), label="Joint 2")
plt.xlabel("Time (seconds)")
plt.ylabel("Joint Angle (degrees)")
plt.title("Joint Angles vs Time")
plt.grid(True)
plt.legend()
plt.show()
