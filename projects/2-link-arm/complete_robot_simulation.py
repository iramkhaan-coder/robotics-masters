
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# =====================================
# 1. ROBOT CONFIGURATION
# =====================================

L1 = 0.4  # First link length (metres)
L2 = 0.3  # Second link length (metres)

dt = 0.01
duration = 6
time = np.arange(0, duration, dt)
steps = len(time)

# Simplified motor properties
inertia = np.array([0.08, 0.05])
damping = np.array([0.12, 0.08])

# PID gains
Kp = np.array([18.0, 18.0])
Ki = np.array([1.0, 1.0])
Kd = np.array([2.5, 2.5])

# =====================================
# 2. FORWARD KINEMATICS
# =====================================

def forward_kinematics(q):
    q1, q2 = q

    x1 = L1 * np.cos(q1)
    y1 = L1 * np.sin(q1)

    x2 = x1 + L2 * np.cos(q1 + q2)
    y2 = y1 + L2 * np.sin(q1 + q2)

    return x1, y1, x2, y2


# =====================================
# 3. INVERSE KINEMATICS
# =====================================

def inverse_kinematics(x, y):

    cos_q2 = (
        x**2 + y**2 - L1**2 - L2**2
    ) / (2 * L1 * L2)

    if cos_q2 < -1 or cos_q2 > 1:
        raise ValueError("Target is outside the reachable area!")

    q2 = np.arccos(cos_q2)

    q1 = (
        np.arctan2(y, x)
        - np.arctan2(
            L2 * np.sin(q2),
            L1 + L2 * np.cos(q2)
        )
    )

    return np.array([q1, q2])


# =====================================
# 4. SELECT TARGET
# =====================================

target_x = 0.35
target_y = 0.25

target_angles = inverse_kinematics(target_x, target_y)

# Starting joint angles
initial_angles = np.radians([0, 90])

print("TARGET POSITION")
print("X:", target_x, "metres")
print("Y:", target_y, "metres")

print("\nDESIRED JOINT ANGLES")
print(np.degrees(target_angles))


# =====================================
# 5. TRAJECTORY PLANNING
# =====================================

desired = np.zeros((steps, 2))

for i, t in enumerate(time):

    if t < 1:
        smooth = 0

    elif t <= 4:
        u = (t - 1) / 3
        smooth = 3*u**2 - 2*u**3

    else:
        smooth = 1

    desired[i] = (
        initial_angles
        + smooth * (target_angles - initial_angles)
    )


# =====================================
# 6. PID CONTROL SIMULATION
# =====================================

actual = np.zeros((steps, 2))
velocity = np.zeros((steps, 2))
torque = np.zeros((steps, 2))

actual[0] = initial_angles

integral_error = np.zeros(2)

for i in range(1, steps):

    error = desired[i] - actual[i-1]

    integral_error += error * dt

    # PID control
    control_torque = (
        Kp * error
        + Ki * integral_error
        - Kd * velocity[i-1]
    )

    # Simplified independent-joint motor model
    acceleration = (
        control_torque - damping * velocity[i-1]
    ) / inertia

    velocity[i] = (
        velocity[i-1] + acceleration * dt
    )

    actual[i] = (
        actual[i-1] + velocity[i] * dt
    )

    torque[i] = control_torque


# =====================================
# 7. FORWARD KINEMATICS FOR ANIMATION
# =====================================

positions = np.array([
    forward_kinematics(q) for q in actual
])

actual_degrees = np.degrees(actual)
desired_degrees = np.degrees(desired)
error_degrees = desired_degrees - actual_degrees


# =====================================
# 8. CREATE ANIMATED DASHBOARD
# =====================================

fig, axes = plt.subplots(2, 2, figsize=(12, 9))

ax_robot = axes[0, 0]
ax_position = axes[0, 1]
ax_error = axes[1, 0]
ax_torque = axes[1, 1]

fig.suptitle(
    "Complete 2-Link Robotic Arm Simulation",
    fontsize=16
)

# Robot display
ax_robot.set_title("Live Robotic Arm")
ax_robot.set_xlim(-0.75, 0.75)
ax_robot.set_ylim(-0.75, 0.75)
ax_robot.set_aspect("equal")
ax_robot.grid(True)
ax_robot.set_xlabel("X (metres)")
ax_robot.set_ylabel("Y (metres)")

arm_line, = ax_robot.plot(
    [], [], "o-", linewidth=5, markersize=9
)

target_marker, = ax_robot.plot(
    [target_x], [target_y],
    "rx", markersize=12, markeredgewidth=3
)

trace_line, = ax_robot.plot([], [], "--", alpha=0.6)

status_text = ax_robot.text(
    0.03, 0.95, "",
    transform=ax_robot.transAxes,
    verticalalignment="top"
)

# Position graph
ax_position.set_title("Desired vs Actual Joint Angles")
ax_position.set_xlabel("Time (seconds)")
ax_position.set_ylabel("Angle (degrees)")
ax_position.grid(True)

for j, name in enumerate(["Joint 1", "Joint 2"]):
    ax_position.plot(
        time, desired_degrees[:, j],
        "--", label=name + " Desired"
    )
    ax_position.plot(
        time, actual_degrees[:, j],
        label=name + " Actual"
    )

ax_position.legend(fontsize=8)

# Error graph
ax_error.set_title("PID Tracking Error")
ax_error.set_xlabel("Time (seconds)")
ax_error.set_ylabel("Error (degrees)")
ax_error.grid(True)

for j, name in enumerate(["Joint 1", "Joint 2"]):
    ax_error.plot(
        time, error_degrees[:, j],
        label=name
    )

ax_error.legend()

# Torque graph
ax_torque.set_title("Motor Control Torque")
ax_torque.set_xlabel("Time (seconds)")
ax_torque.set_ylabel("Torque (Nm)")
ax_torque.grid(True)

for j, name in enumerate(["Joint 1", "Joint 2"]):
    ax_torque.plot(
        time, torque[:, j],
        label=name
    )

ax_torque.legend()

plt.tight_layout()


# =====================================
# 9. ANIMATION UPDATE
# =====================================

def update(frame):

    x1, y1, x2, y2 = positions[frame]

    arm_line.set_data(
        [0, x1, x2],
        [0, y1, y2]
    )

    trace_line.set_data(
        positions[:frame+1, 2],
        positions[:frame+1, 3]
    )

    status_text.set_text(
        f"Time: {time[frame]:.2f} s\n"
        f"Joint 1: {actual_degrees[frame, 0]:.1f} deg\n"
        f"Joint 2: {actual_degrees[frame, 1]:.1f} deg"
    )

    return arm_line, trace_line, status_text


animation = FuncAnimation(
    fig,
    update,
    frames=range(0, steps, 3),
    interval=30,
    blit=False,
    repeat=False
)

plt.show()


# =====================================
# 10. FINAL RESULTS
# =====================================

final_x = positions[-1, 2]
final_y = positions[-1, 3]

print("\nFINAL ROBOT POSITION")
print("X:", round(final_x, 4), "metres")
print("Y:", round(final_y, 4), "metres")

print("\nTARGET POSITION")
print("X:", target_x, "metres")
print("Y:", target_y, "metres")

print("\nSIMULATION COMPLETED!")
