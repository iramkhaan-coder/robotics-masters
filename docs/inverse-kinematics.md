# Inverse Kinematics of a 2-Link Planar Robotic Arm

## 1. Introduction

Inverse Kinematics (IK) is the process of calculating the joint angles required to position a robot's end-effector at a desired target location.

Unlike Forward Kinematics, which calculates the end-effector position from known joint angles, Inverse Kinematics determines the joint angles from a known target position.

## 2. Robot Configuration

The robot consists of two links connected by two revolute joints.

| Parameter | Value |
|---|---|
| Robot Type | 2-Link Planar Manipulator |
| Degrees of Freedom | 2 |
| Link 1 Length | 0.4 m |
| Link 2 Length | 0.3 m |
| Joint Type | Revolute |
| Programming Language | Python |
| Libraries | NumPy, Matplotlib |

## 3. Mathematical Model

Let:

- L1 = Length of the first link
- L2 = Length of the second link
- theta1 = First joint angle
- theta2 = Second joint angle
- x, y = Desired end-effector coordinates

The inverse kinematics equations are:

### Step 1: Calculate the second joint angle

cos(theta2) = (x^2 + y^2 - L1^2 - L2^2) / (2 * L1 * L2)

theta2 = atan2(±sqrt(1 - cos(theta2)^2), cos(theta2))

### Step 2: Calculate the first joint angle

theta1 = atan2(y, x) - atan2(L2 * sin(theta2), L1 + L2 * cos(theta2))

The positive and negative solutions represent two possible configurations of the robotic arm, commonly called elbow-up and elbow-down.

## 4. Workspace and Reachability

Before calculating joint angles, the target position must be within the robot's reachable workspace.

The reachability condition is:

|L1 - L2| <= sqrt(x^2 + y^2) <= L1 + L2

If the target is outside this range, the robot cannot reach it with the given link lengths.

## 5. Python Implementation

The implementation uses NumPy to calculate the joint angles using trigonometric functions.

The calculated angles can then be used to determine the robotic arm configuration.

## 6. Applications

Inverse Kinematics is widely used in:

- Robotic arm positioning
- Pick-and-place operations
- Industrial automation
- Object manipulation
- Motion planning
- Robotic assembly

## 7. Limitations

- A target may have multiple valid joint configurations.
- Some target positions may be unreachable.
- Joint limits can restrict the available configurations.
- Numerical precision can affect calculations near workspace boundaries.

## 8. Future Improvements

- Implement joint limit constraints.
- Compare elbow-up and elbow-down configurations.
- Add obstacle avoidance.
- Integrate inverse kinematics with trajectory planning.
- Explore inverse kinematics using ROS 2.

## 9. Conclusion

Inverse Kinematics enables a robotic manipulator to calculate the joint angles required to reach a desired position. It is an essential concept in robotic manipulation, automation and motion planning.
