
import numpy as np
import matplotlib.pyplot as plt

# Simulation settings
dt = 0.01
duration = 6
time = np.arange(0, duration, dt)
steps = len(time)

# Joint properties (simplified motor model)
inertia = np.array([0.08, 0.05])
damping = np.array([0.12, 0.08])

# PID controller gains
Kp = np.array([18.0, 18.0])
Ki = np.array([1.0, 1.0])
Kd = np.array([2.5, 2.5])

# Initial joint angles (radians)
initial_angles = np.radians([0, 90])

# Desired joint angles (radians)
target_angles = np.radians([-20, 110])

# Store simulation results
actual = np.zeros((steps, 2))
desired = np.zeros((steps, 2))
velocity = np.zeros((steps, 2))
torque = np.zeros((steps, 2))
error_history = np.zeros((steps, 2))

# Initial conditions
actual[0] = initial_angles

integral_error = np.zeros(2)

# PID simulation
for i in range(1, steps):

    t = time[i]

    # Smooth target movement from 1 to 4 seconds
    if t < 1:
        desired[i] = initial_angles

    elif t <= 4:
        u = (t - 1) / 3
        smooth = 3*u**2 - 2*u**3

        desired[i] = (
            initial_angles
            + smooth * (target_angles - initial_angles)
        )

    else:
        desired[i] = target_angles

    # Position error
    error = desired[i] - actual[i-1]

    # Integral of error
    integral_error += error * dt

    # Derivative of actual position
    measured_velocity = velocity[i-1]

    # PID controller
    control_torque = (
        Kp * error
        + Ki * integral_error
        - Kd * measured_velocity
    )

    # Simplified joint motor dynamics
    acceleration = (
        control_torque - damping * velocity[i-1]
    ) / inertia

    # Update velocity
    velocity[i] = velocity[i-1] + acceleration * dt

    # Update joint position
    actual[i] = actual[i-1] + velocity[i] * dt

    # Store results
    torque[i] = control_torque
    error_history[i] = error

# Convert radians to degrees for plotting
actual_degrees = np.degrees(actual)
desired_degrees = np.degrees(desired)
error_degrees = np.degrees(error_history)

# Plot joint tracking
fig, axes = plt.subplots(3, 1, figsize=(10, 11))

joint_names = ["Joint 1", "Joint 2"]

for j in range(2):
    axes[0].plot(
        time, desired_degrees[:, j],
        "--", label=f"{joint_names[j]} Desired"
    )

    axes[0].plot(
        time, actual_degrees[:, j],
        label=f"{joint_names[j]} Actual"
    )

    axes[1].plot(
        time, error_degrees[:, j],
        label=joint_names[j]
    )

    axes[2].plot(
        time, torque[:, j],
        label=joint_names[j]
    )

axes[0].set_title("PID Controller: Desired vs Actual Position")
axes[0].set_ylabel("Angle (degrees)")

axes[1].set_title("Position Tracking Error")
axes[1].set_ylabel("Error (degrees)")

axes[2].set_title("PID Motor Control Torque")
axes[2].set_ylabel("Torque (Nm)")
axes[2].set_xlabel("Time (seconds)")

for ax in axes:
    ax.grid(True)
    ax.legend()

plt.tight_layout()
plt.show()

# Final results
print("PID CONTROL SIMULATION RESULTS")
print("--------------------------------")

for j in range(2):
    print(f"\n{joint_names[j]}")
    print(f"Desired angle: {desired_degrees[-1, j]:.2f} degrees")
    print(f"Actual angle:  {actual_degrees[-1, j]:.2f} degrees")
    print(f"Final error:   {error_degrees[-1, j]:.4f} degrees")

print("\nPID simulation completed successfully!")
