
import numpy as np
import matplotlib.pyplot as plt

# Robot link properties
L1 = 4.0
L2 = 3.0

m1 = 2.0
m2 = 1.5

g = 9.81

# Centre of mass of each uniform link
r1 = L1 / 2
r2 = L2 / 2

# Joint angles
theta1 = np.radians(45)
theta2 = np.radians(45)

def calculate_gravity_torque(theta1, theta2):

    # Torque at Joint 1
    torque1 = (
        m1 * g * r1 * np.cos(theta1)
        + m2 * g * (
            L1 * np.cos(theta1)
            + r2 * np.cos(theta1 + theta2)
        )
    )

    # Torque at Joint 2
    torque2 = (
        m2 * g * r2 * np.cos(theta1 + theta2)
    )

    return torque1, torque2

# Calculate torque
torque1, torque2 = calculate_gravity_torque(
    theta1, theta2
)

print("ROBOT DYNAMICS RESULTS")
print("----------------------")
print(f"Joint 1 Torque: {torque1:.2f} Nm")
print(f"Joint 2 Torque: {torque2:.2f} Nm")

# Analyze torque as Joint 1 changes
angles = np.linspace(0, 180, 100)

joint1_torques = []
joint2_torques = []

for angle in angles:

    t1, t2 = calculate_gravity_torque(
        np.radians(angle),
        theta2
    )

    joint1_torques.append(t1)
    joint2_torques.append(t2)

# Plot torque
plt.figure(figsize=(9, 5))

plt.plot(
    angles,
    joint1_torques,
    label="Joint 1 Torque"
)

plt.plot(
    angles,
    joint2_torques,
    label="Joint 2 Torque"
)

plt.xlabel("Joint 1 Angle (degrees)")
plt.ylabel("Gravity Torque (Nm)")
plt.title("Robotic Arm Gravity Torque Analysis")

plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
