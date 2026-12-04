# Robotics Master's Portfolio

**Robotics Engineering | Simulation | Kinematics | Dynamics | Control Systems**

Welcome to my Robotics Master's learning and engineering portfolio. This repository documents my journey of developing practical robotics knowledge through programming, mathematical modelling, simulation and engineering projects.

My primary project is a **2-Link Planar Robotic Arm Simulation**, developed using Python, NumPy and Matplotlib.

---

## Project Overview

The project explores the mathematical modelling, motion planning and control of a two-link planar robotic manipulator.

The robotic arm consists of two links connected by revolute joints, allowing movement in a two-dimensional plane.

## Project Specifications

| Parameter | Specification |
|---|---|
| Robot Type | Planar Robotic Manipulator |
| Number of Links | 2 |
| Degrees of Freedom | 2 |
| Joint Type | Revolute |
| Link 1 Length | 0.4 m |
| Link 2 Length | 0.3 m |
| Programming Language | Python |
| Libraries | NumPy, Matplotlib |

## Implemented Features

1. Forward Kinematics
2. Inverse Kinematics
3. Interactive Target Tracking
4. Trajectory Planning
5. Joint-Space Trajectory Planning
6. Motion Analysis
7. Gravity Torque Calculation
8. Robot Dynamics Modelling
9. PID Position Control
10. Integrated Robotic Arm Simulation

## Technologies Used

- Python 3
- NumPy
- Matplotlib
- Git and GitHub

## Repository Structure

```text
robotics-masters/
├── projects/
│   └── 2-link-arm/
│       ├── main.py
│       ├── inverse_kinematics.py
│       ├── target_tracking.py
│       ├── trajectory_planning.py
│       ├── joint_space_trajectory.py
│       ├── motion_analysis.py
│       ├── robot_dynamics.py
│       ├── full_robot_dynamics.py
│       ├── pid_controller.py
│       └── complete_robot_simulation.py
├── notes/
├── research/
├── resources/
├── semester-1/
├── semester-2/
├── semester-3/
└── README.md
```

## Mathematical Concepts

### Forward Kinematics

Calculates the end-effector position from the joint angles.

### Inverse Kinematics

Calculates the required joint angles to reach a desired target position.

### Robot Dynamics

Studies the relationship between joint motion, forces and torques.

### PID Control

Uses proportional, integral and derivative control to reduce joint position error.

## How to Run the Project

Install the required libraries:

```bash
py -m pip install numpy matplotlib
```

Navigate to the project folder:

```bash
cd projects/2-link-arm
```

Run the integrated simulation:

```bash
py complete_robot_simulation.py
```

## Project Limitations

- This is a software-based educational simulation.
- It does not currently control physical robotic hardware.
- The integrated simulation uses a simplified independent-joint motor model.
- The full dynamics model and PID controller are currently explored separately.

## Future Improvements

- Integrate coupled robot dynamics with feedback control.
- Explore advanced control algorithms.
- Implement collision detection.
- Explore ROS 2 and robotic hardware integration.

---

**Author:** Iram Khan

**Field of Interest:** Robotics Engineering, Artificial Intelligence and Autonomous Systems 



---

## Simulation Preview

The following dashboard shows the integrated 2-link robotic arm simulation, including live arm movement, joint angle tracking, PID tracking error and motor control torque.

![Complete 2-Link Robotic Arm Simulation](screenshots/complete-robot-simulation.png)
