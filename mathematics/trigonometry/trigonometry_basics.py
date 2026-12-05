import numpy as np
import matplotlib.pyplot as plt

# 1. Degree to Radian Conversion
angle_degrees = 90
angle_radians = np.radians(angle_degrees)

print("TRIGONOMETRY BASICS")
print("-------------------")
print(f"Angle in degrees: {angle_degrees}")
print(f"Angle in radians: {angle_radians:.4f}")

# 2. Trigonometric Calculations
print("\nTRIGONOMETRIC VALUES")
print("--------------------")
print(f"Sine: {np.sin(angle_radians):.4f}")
print(f"Cosine: {np.cos(angle_radians):.4f}")
print(f"Tangent: {np.tan(angle_radians):.4f}")

# 3. Two-Link Robotic Arm
L1 = 0.4
L2 = 0.3

theta1 = np.radians(0)
theta2 = np.radians(90)

x1 = L1 * np.cos(theta1)
y1 = L1 * np.sin(theta1)

x2 = x1 + L2 * np.cos(theta1 + theta2)
y2 = y1 + L2 * np.sin(theta1 + theta2)

print("\nROBOTIC ARM POSITION")
print("--------------------")
print(f"End-effector X: {x2:.2f} m")
print(f"End-effector Y: {y2:.2f} m")

# 4. Visualisation
plt.figure(figsize=(7, 6))

plt.plot([0, x1, x2], [0, y1, y2],
         marker="o", linewidth=4)

plt.scatter(x2, y2, color="red", label="End Effector")

plt.title("2-Link Robotic Arm - Trigonometry")
plt.xlabel("X Position (m)")
plt.ylabel("Y Position (m)")

plt.axis("equal")
plt.grid(True)
plt.legend()

# Save graph and display it
plt.savefig(
    "mathematics/trigonometry/trigonometry-results.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
