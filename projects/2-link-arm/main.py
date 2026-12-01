
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider

# Robotic arm link lengths
L1 = 4
L2 = 3

# Calculate robotic arm positions
def forward_kinematics(theta1, theta2):

    t1 = np.radians(theta1)
    t2 = np.radians(theta2)

    x1 = L1 * np.cos(t1)
    y1 = L1 * np.sin(t1)

    x2 = x1 + L2 * np.cos(t1 + t2)
    y2 = y1 + L2 * np.sin(t1 + t2)

    return x1, y1, x2, y2

# Initial joint angles
theta1 = 90
theta2 = 45

# Create simulation window
fig, ax = plt.subplots()
plt.subplots_adjust(bottom=0.30)

ax.set_xlim(-8, 8)
ax.set_ylim(-8, 8)
ax.set_aspect("equal")
ax.grid(True)

ax.set_title("2-Link Robotic Arm")
ax.set_xlabel("X Position")
ax.set_ylabel("Y Position")

# Draw the robotic arm
x1, y1, x2, y2 = forward_kinematics(theta1, theta2)

arm, = ax.plot(
    [0, x1, x2],
    [0, y1, y2],
    "o-",
    linewidth=5,
    markersize=10
)

# Create joint angle sliders
ax1 = plt.axes([0.20, 0.16, 0.65, 0.03])
ax2 = plt.axes([0.20, 0.09, 0.65, 0.03])

slider1 = Slider(ax1, "Joint 1", -180, 180, valinit=theta1)
slider2 = Slider(ax2, "Joint 2", -180, 180, valinit=theta2)


# Update robotic arm movement
def update(value):

    x1, y1, x2, y2 = forward_kinematics(
        slider1.val,
        slider2.val
    )

    arm.set_data([0, x1, x2], [0, y1, y2])

    fig.canvas.draw_idle()


slider1.on_changed(update)
slider2.on_changed(update)

plt.show()



import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider

# ==================================
# 2-LINK ROBOTIC ARM SIMULATION
# ==================================

# Link lengths
L1 = 4
L2 = 3

# Initial joint angles
theta1 = 90
theta2 = 45


# Forward Kinematics
def forward_kinematics(theta1, theta2):

    t1 = np.radians(theta1)
    t2 = np.radians(theta2)

    x1 = L1 * np.cos(t1)
    y1 = L1 * np.sin(t1)

    x2 = x1 + L2 * np.cos(t1 + t2)
    y2 = y1 + L2 * np.sin(t1 + t2)

    return x1, y1, x2, y2


# Create simulation
fig, ax = plt.subplots(figsize=(8, 7))
plt.subplots_adjust(bottom=0.30)

ax.set_xlim(-8, 8)
ax.set_ylim(-8, 8)
ax.set_aspect("equal")
ax.grid(True)

ax.set_title("2-Link Robotic Arm Simulation")
ax.set_xlabel("X Position")
ax.set_ylabel("Y Position")

# Draw robotic arm
x1, y1, x2, y2 = forward_kinematics(theta1, theta2)

arm, = ax.plot(
    [0, x1, x2],
    [0, y1, y2],
    "o-",
    linewidth=5,
    markersize=10
)

# Joint 1 slider
ax1 = plt.axes([0.20, 0.16, 0.65, 0.03])
slider1 = Slider(
    ax1, "Joint 1",
    -180, 180,
    valinit=theta1,
    valstep=1
)

# Joint 2 slider
ax2 = plt.axes([0.20, 0.09, 0.65, 0.03])
slider2 = Slider(
    ax2, "Joint 2",
    -180, 180,
    valinit=theta2,
    valstep=1
)


# Update arm when sliders move
def update(value):

    x1, y1, x2, y2 = forward_kinematics(
        slider1.val,
        slider2.val
    )

    arm.set_data(
        [0, x1, x2],
        [0, y1, y2]
    )

    ax.set_title(
        f"2-Link Robotic Arm | "
        f"Joint 1: {slider1.val:.0f}° | "
        f"Joint 2: {slider2.val:.0f}°"
    )

    fig.canvas.draw_idle()


slider1.on_changed(update)
slider2.on_changed(update)

plt.show()


import numpy as np
import matplotlib.pyplot as plt

# Link lengths
L1 = 4
L2 = 3

# Target position
target_x = 4
target_y = 3


def inverse_kinematics(x, y):

    # Calculate cosine of second joint angle
    cos_theta2 = (
        x**2 + y**2 - L1**2 - L2**2
    ) / (2 * L1 * L2)

    # Check whether target is reachable
    if cos_theta2 < -1 or cos_theta2 > 1:
        print("Target is outside the robot's reachable area.")
        return None

    # Calculate joint angles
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


# Calculate inverse kinematics
result = inverse_kinematics(target_x, target_y)

if result is not None:

    theta1, theta2 = result

    print("\nROBOTIC ARM INVERSE KINEMATICS")
    print("--------------------------------")
    print(f"Target X: {target_x}")
    print(f"Target Y: {target_y}")
    print(f"Joint 1 angle: {theta1:.2f} degrees")
    print(f"Joint 2 angle: {theta2:.2f} degrees")

    # Verify using forward kinematics
    x1, y1, x2, y2 = forward_kinematics(
        theta1, theta2
    )

    print("\nVERIFICATION")
    print("--------------------------------")
    print(f"Calculated X: {x2:.2f}")
    print(f"Calculated Y: {y2:.2f}")

    # Visualize robotic arm
    fig, ax = plt.subplots(figsize=(8, 7))

    ax.plot(
        [0, x1, x2],
        [0, y1, y2],
        "o-",
        linewidth=5,
        markersize=10,
        label="Robotic Arm"
    )

    ax.scatter(
        target_x,
        target_y,
        color="red",
        marker="x",
        s=150,
        label="Target Position"
    )

    ax.set_xlim(-8, 8)
    ax.set_ylim(-8, 8)
    ax.set_aspect("equal")
    ax.grid(True)

    ax.set_title("2-Link Robotic Arm - Inverse Kinematics")
    ax.set_xlabel("X Position")
    ax.set_ylabel("Y Position")
    ax.legend()

    plt.show()
