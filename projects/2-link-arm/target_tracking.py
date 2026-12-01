
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider

# Robot link lengths
L1 = 4
L2 = 3

# Initial target
target_x = 4
target_y = 3


def inverse_kinematics(x, y):

    distance_squared = x**2 + y**2

    cos_theta2 = (
        distance_squared - L1**2 - L2**2
    ) / (2 * L1 * L2)

    if cos_theta2 < -1 or cos_theta2 > 1:
        return None

    theta2 = np.arccos(cos_theta2)

    theta1 = (
        np.arctan2(y, x)
        - np.arctan2(
            L2 * np.sin(theta2),
            L1 + L2 * np.cos(theta2)
        )
    )

    return np.degrees(theta1), np.degrees(theta2)


def forward_kinematics(theta1, theta2):

    t1 = np.radians(theta1)
    t2 = np.radians(theta2)

    x1 = L1 * np.cos(t1)
    y1 = L1 * np.sin(t1)

    x2 = x1 + L2 * np.cos(t1 + t2)
    y2 = y1 + L2 * np.sin(t1 + t2)

    return x1, y1, x2, y2


# Create simulation window
fig, ax = plt.subplots(figsize=(8, 7))
plt.subplots_adjust(bottom=0.32)

ax.set_xlim(-8, 8)
ax.set_ylim(-8, 8)
ax.set_aspect("equal")
ax.grid(True)

ax.set_xlabel("X Position")
ax.set_ylabel("Y Position")
ax.set_title("Interactive Robotic Arm Target Tracking")

# Calculate initial arm position
angles = inverse_kinematics(target_x, target_y)

x1, y1, x2, y2 = forward_kinematics(*angles)

# Draw robotic arm
arm, = ax.plot(
    [0, x1, x2],
    [0, y1, y2],
    "o-",
    linewidth=5,
    markersize=10,
    label="Robotic Arm"
)

# Draw target
target, = ax.plot(
    target_x,
    target_y,
    "rx",
    markersize=14,
    markeredgewidth=3,
    label="Target"
)

status = ax.text(
    0.02, 0.96, "",
    transform=ax.transAxes,
    verticalalignment="top"
)

ax.legend()

# Target X slider
ax_x = plt.axes([0.20, 0.18, 0.65, 0.03])
slider_x = Slider(
    ax_x, "Target X",
    -7, 7,
    valinit=target_x,
    valstep=0.1
)

# Target Y slider
ax_y = plt.axes([0.20, 0.10, 0.65, 0.03])
slider_y = Slider(
    ax_y, "Target Y",
    -7, 7,
    valinit=target_y,
    valstep=0.1
)


def update(value):

    x = slider_x.val
    y = slider_y.val

    result = inverse_kinematics(x, y)

    # Update target position
    target.set_data([x], [y])

    if result is None:

        status.set_text("Target unreachable!")

        fig.canvas.draw_idle()
        return

    theta1, theta2 = result

    x1, y1, x2, y2 = forward_kinematics(
        theta1, theta2
    )

    # Update robotic arm
    arm.set_data(
        [0, x1, x2],
        [0, y1, y2]
    )

    status.set_text(
        f"Joint 1: {theta1:.1f} degrees\n"
        f"Joint 2: {theta2:.1f} degrees"
    )

    fig.canvas.draw_idle()


slider_x.on_changed(update)
slider_y.on_changed(update)

update(None)

plt.show()
