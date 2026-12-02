
import numpy as np
import matplotlib.pyplot as plt

# Robot dimensions (metres)
L1 = 0.4
L2 = 0.3

# Link masses (kg)
m1 = 2.0
m2 = 1.5

# Gravity (m/s^2)
g = 9.81

# Centre of mass of uniform links
r1 = L1 / 2
r2 = L2 / 2

# Moment of inertia about each link's centre of mass
I1 = (1 / 12) * m1 * L1**2
I2 = (1 / 12) * m2 * L2**2


def calculate_dynamics(q, dq, ddq):

    q1, q2 = q
    dq1, dq2 = dq
    ddq1, ddq2 = ddq

    # Inertia matrix
    M11 = (
        I1 + I2 + m1*r1**2
        + m2*(L1**2 + r2**2 + 2*L1*r2*np.cos(q2))
    )

    M12 = I2 + m2*(r2**2 + L1*r2*np.cos(q2))
    M21 = M12
    M22 = I2 + m2*r2**2

    M = np.array([
        [M11, M12],
        [M21, M22]
    ])

    # Coriolis and centrifugal effects
    h = -m2 * L1 * r2 * np.sin(q2)

    C = np.array([
        h * (2*dq1*dq2 + dq2**2),
        -h * dq1**2
    ])

    # Gravity torque
    G = np.array([
        (m1*r1 + m2*L1)*g*np.cos(q1)
        + m2*r2*g*np.cos(q1 + q2),

        m2*r2*g*np.cos(q1 + q2)
    ])

    # Total joint torque
    acceleration_torque = M @ np.array([ddq1, ddq2])

    torque = acceleration_torque + C + G

    return M, C, G, torque


# Simulation settings
duration = 5
time = np.linspace(0, duration, 100)

# Joint movement from starting to ending angles
start_angles = np.radians([0, 90])
end_angles = np.radians([-20, 110])

u = time / duration
smooth = 3*u**2 - 2*u**3

velocity_profile = (6*u - 6*u**2) / duration
acceleration_profile = (6 - 12*u) / duration**2

joint_angles = (
    start_angles[:, None]
    + (end_angles - start_angles)[:, None] * smooth
)

joint_velocities = (
    (end_angles - start_angles)[:, None]
    * velocity_profile
)

joint_accelerations = (
    (end_angles - start_angles)[:, None]
    * acceleration_profile
)

# Calculate torque at every time step
torques = []

for i in range(len(time)):

    q = joint_angles[:, i]
    dq = joint_velocities[:, i]
    ddq = joint_accelerations[:, i]

    M, C, G, torque = calculate_dynamics(q, dq, ddq)

    torques.append(torque)

torques = np.array(torques)

# Display example results at the beginning
M, C, G, torque = calculate_dynamics(
    joint_angles[:, 0],
    joint_velocities[:, 0],
    joint_accelerations[:, 0]
)

print("FULL ROBOT DYNAMICS")
print("-------------------")
print("Inertia Matrix:")
print(M)

print("\nCoriolis and Centrifugal Effects:")
print(C)

print("\nGravity Torque:")
print(G)

print("\nTotal Joint Torque:")
print(torque)

# Plot torque against time
plt.figure(figsize=(10, 5))

plt.plot(time, torques[:, 0], label="Joint 1 Torque")
plt.plot(time, torques[:, 1], label="Joint 2 Torque")

plt.xlabel("Time (seconds)")
plt.ylabel("Torque (Nm)")
plt.title("Full Robot Dynamics - Joint Torque")

plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()

print("\nRobot dynamics simulation completed!")
