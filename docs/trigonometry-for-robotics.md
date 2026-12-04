# Trigonometry for Robotics

## 1. Introduction

Trigonometry is a branch of mathematics that studies the relationship between angles and the sides of triangles.

In robotics, trigonometry is used to calculate joint angles, link orientations and end-effector positions.

## 2. Important Trigonometric Functions

The three fundamental trigonometric functions are:

### Sine

sin(theta) = Opposite / Hypotenuse

### Cosine

cos(theta) = Adjacent / Hypotenuse

### Tangent

tan(theta) = Opposite / Adjacent

These functions are widely used in robotic position calculations.

## 3. Degrees and Radians

Angles can be represented in degrees or radians.

Important conversions:

180 degrees = pi radians

Radians = Degrees * pi / 180

Degrees = Radians * 180 / pi

Python's NumPy library provides functions to convert between degrees and radians.

## 4. Trigonometry in Forward Kinematics

For a 2-link planar robotic arm, the end-effector coordinates are calculated using:

x = L1 * cos(theta1) + L2 * cos(theta1 + theta2)

y = L1 * sin(theta1) + L2 * sin(theta1 + theta2)

Where:

- L1 = Length of the first link
- L2 = Length of the second link
- theta1 = First joint angle
- theta2 = Second joint angle
- x, y = End-effector coordinates

## 5. Example Calculation

Consider a robotic arm with:

- L1 = 0.4 m
- L2 = 0.3 m
- theta1 = 0 degrees
- theta2 = 90 degrees

Using forward kinematics:

x = 0.4 * cos(0) + 0.3 * cos(90)

y = 0.4 * sin(0) + 0.3 * sin(90)

Therefore:

x = 0.4 m

y = 0.3 m

The end-effector position is (0.4, 0.3) metres.

## 6. Python Implementation

NumPy provides trigonometric functions such as:

- np.sin()
- np.cos()
- np.tan()
- np.radians()
- np.degrees()
- np.arctan2()

These functions are useful for robotic calculations.

## 7. Applications in Robotics

- Forward kinematics
- Inverse kinematics
- Robot arm positioning
- Joint angle calculations
- Coordinate transformations
- Motion planning

## 8. Conclusion

Trigonometry is one of the fundamental mathematical tools used in robotics. It provides the foundation for calculating joint angles, link orientations and end-effector positions.
