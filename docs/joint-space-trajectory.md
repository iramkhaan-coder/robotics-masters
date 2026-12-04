# Joint-Space Trajectory Planning for a 2-Link Robotic Arm

## 1. Introduction

Joint-Space Trajectory Planning is the process of generating smooth motion profiles for a robot's joints over time.

Instead of directly planning the end-effector path, this method defines how each joint angle changes from its initial value to its target value.

## 2. Objectives

- Generate smooth joint movements.
- Define initial and final joint positions.
- Control joint motion over time.
- Calculate joint position, velocity and acceleration.
- Support coordinated robotic movement.

## 3. Robot Configuration

| Parameter | Specification |
|---|---|
| Robot Type | 2-Link Planar Manipulator |
| Degrees of Freedom | 2 |
| Link 1 Length | 0.4 m |
| Link 2 Length | 0.3 m |
| Joint Type | Revolute |
| Programming Language | Python |
| Libraries | NumPy, Matplotlib |

## 4. Mathematical Model

A cubic polynomial can be used to generate a smooth joint trajectory.

q(t) = a0 + a1*t + a2*t^2 + a3*t^3

Where:

- q(t) = Joint position at time t
- t = Time
- a0, a1, a2, a3 = Polynomial coefficients

The coefficients are calculated using boundary conditions such as initial and final joint positions and velocities.

## 5. Joint Position, Velocity and Acceleration

A joint trajectory describes three important motion quantities.

### Position

The angular position of a joint at a given time.

### Velocity

The rate of change of joint position over time.

### Acceleration

The rate of change of joint velocity over time.

These quantities help describe and analyse the robot's motion.

## 6. Two-Joint Coordination

For a 2-link robotic arm, trajectories are generated for both joints:

- Joint 1: Controls the rotation of the first link.
- Joint 2: Controls the rotation of the second link relative to the first link.

Both trajectories are evaluated over the same time interval to coordinate the movement of the robotic arm.

## 7. Software and Libraries

- Python: Main programming language
- NumPy: Numerical calculations
- Matplotlib: Trajectory plotting and visualisation

## 8. Applications

- Industrial robotic manipulation
- Pick-and-place operations
- Automated assembly
- Robotic motion control
- Manufacturing automation

## 9. Limitations

- Joint limits must be considered.
- Smooth position profiles do not automatically guarantee dynamic feasibility.
- Velocity and acceleration constraints may restrict motion.
- Collision avoidance requires additional planning.

## 10. Future Improvements

- Implement quintic polynomial trajectories.
- Add joint velocity and acceleration limits.
- Compare different interpolation methods.
- Integrate with inverse kinematics.
- Explore trajectory execution using ROS 2.

## 11. Conclusion

Joint-Space Trajectory Planning provides a structured way to control the movement of individual robot joints over time. It is an important foundation for smooth, coordinated and controlled robotic motion.
