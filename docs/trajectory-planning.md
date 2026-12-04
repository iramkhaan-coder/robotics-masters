# Trajectory Planning for a 2-Link Robotic Arm

## 1. Introduction

Trajectory Planning is the process of generating a smooth path for a robot to move from an initial configuration to a desired final configuration.

It determines how the robot's joints should move over time while maintaining smooth and controlled motion.

## 2. Objectives

- Generate smooth robotic motion.
- Define initial and final joint configurations.
- Control joint positions over time.
- Reduce sudden movements.
- Support accurate robotic manipulation.

## 3. Robot Configuration

| Parameter | Specification |
|---|---|
| Robot Type | 2-Link Planar Manipulator |
| Degrees of Freedom | 2 |
| Link 1 Length | 0.4 m |
| Link 2 Length | 0.3 m |
| Joint Configuration | Revolute |
| Programming Language | Python |
| Libraries | NumPy, Matplotlib |

## 4. Trajectory Planning Method

A trajectory defines the position of a robot joint as a function of time.

For smooth motion, polynomial interpolation can be used.

A cubic polynomial trajectory is expressed as:

q(t) = a0 + a1*t + a2*t^2 + a3*t^3

Where:

- q(t) = Joint position at time t
- a0, a1, a2, a3 = Polynomial coefficients
- t = Time

The coefficients are determined using the initial and final position and velocity constraints.

## 5. Joint-Space Trajectory Planning

Joint-space planning calculates the movement of each joint independently.

For a two-link robotic arm, trajectories are generated for:

- Joint 1 angle
- Joint 2 angle

The resulting joint trajectories define the robot's movement over time.

## 6. Cartesian-Space Trajectory Planning

Cartesian-space planning defines the movement of the end-effector through coordinates in the workspace.

The desired end-effector path is defined first, and inverse kinematics can then be used to calculate the corresponding joint angles.

## 7. Software and Libraries

- Python: Main programming language
- NumPy: Numerical calculations and trajectory generation
- Matplotlib: Plotting and visualisation

## 8. Applications

Trajectory planning is used in:

- Industrial robotic arms
- Pick-and-place operations
- Robotic assembly
- Automated manufacturing
- Object manipulation
- Robot motion control

## 9. Limitations

- Joint limits may restrict the available trajectory.
- Poor trajectory selection can cause sudden movements.
- Collision avoidance requires additional planning.
- Dynamic constraints must be considered for physically realistic motion.

## 10. Future Improvements

- Implement cubic and quintic polynomial trajectories.
- Add velocity and acceleration constraints.
- Compare joint-space and Cartesian-space planning.
- Integrate trajectory planning with PID control.
- Explore motion planning using ROS 2.

## 11. Conclusion

Trajectory planning is an essential part of robotics because it defines how a robot moves between configurations over time. Smooth trajectory generation helps achieve controlled, predictable and efficient robotic motion.
