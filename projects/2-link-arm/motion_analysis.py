
import numpy as np
import matplotlib.pyplot as plt

# Robot link lengths
L1 = 4
L2 = 3

# Starting and ending joint angles
start_angles = np.radians([0, 90])
end_angles = np.radians([-20, 110])

# Time settings
duration = 5
time = np.linspace(0, duration, 100)

# Normalized time
u = time / duration

# Cubic trajectory
smooth = 3 * u**2 - 2 * u**3

# First derivative: velocity profile
velocity_profile = (6 * u - 6 * u**2) / duration

# Second derivative: acceleration profile
acceleration_profile = (6 - 12 * u) / duration**2

# Calculate joint positions
joint_positions = (
    start_angles[:, None]
    + (end_angles - start_angles)[:, None] * smooth
)

# Calculate joint velocities
joint_velocities = (
    (end_angles - start_angles)[:, None]
    * velocity_profile
)

# Calculate joint accelerations
joint_accelerations = (
    (end_angles - start_angles)[:, None]
    * acceleration_profile
)

# Plot results
fig, axes = plt.subplots(3, 1, figsize=(9, 10))

labels = ["Joint 1", "Joint 2"]

for i in range(2):
    axes[0].plot(time, np.degrees(joint_positions[i]), label=labels[i])
    axes[1].plot(time, np.degrees(joint_velocities[i]), label=labels[i])
    axes[2].plot(time, np.degrees(joint_accelerations[i]), label=labels[i])

axes[0].set_title("Joint Position vs Time")
axes[0].set_ylabel("Angle (degrees)")

axes[1].set_title("Joint Velocity vs Time")
axes[1].set_ylabel("Velocity (degrees/second)")

axes[2].set_title("Joint Acceleration vs Time")
axes[2].set_ylabel("Acceleration (degrees/second²)")
axes[2].set_xlabel("Time (seconds)")

for ax in axes:
    ax.grid(True)
    ax.legend()

plt.tight_layout()
plt.show()

print("Motion analysis completed successfully!")
