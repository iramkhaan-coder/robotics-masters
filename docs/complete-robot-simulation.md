# Complete 2-Link Robotic Arm Simulation

## 1. Introduction

This project combines several fundamental robotics concepts into an integrated simulation of a 2-link planar robotic arm.

The simulation demonstrates robotic arm movement, joint control, trajectory tracking and performance visualisation using Python.

## 2. Project Objectives

- Simulate a two-link robotic manipulator.
- Visualise robotic arm movement.
- Generate desired joint trajectories.
- Implement PID-based joint tracking.
- Monitor joint tracking error.
- Visualise simulated motor control torque.

## 3. System Configuration

| Parameter | Specification |
|---|---|
| Robot Type | 2-Link Planar Manipulator |
| Degrees of Freedom | 2 |
| Joint Configuration | Revolute |
| Link 1 Length | 0.4 m |
| Link 2 Length | 0.3 m |
| Target X Coordinate | 0.35 m |
| Target Y Coordinate | 0.25 m |
| Programming Language | Python |
| Libraries | NumPy, Matplotlib |

## 4. Integrated System Components

### 4.1 Robotic Arm Visualisation

The simulation displays the two-link robotic arm and its movement within a two-dimensional workspace.

### 4.2 Joint Trajectory Generation

Desired joint positions are generated over time to define the intended movement of the robotic arm.

### 4.3 PID-Based Joint Tracking

A PID controller calculates control signals based on the difference between desired and actual joint positions.

### 4.4 Tracking Error Analysis

The simulation displays the difference between desired and actual joint angles over time.

### 4.5 Motor Torque Visualisation

The simulated motor model calculates control torque for the two joints.

## 5. Simulation Dashboard

The integrated dashboard contains four visualisation panels:

1. Robotic arm movement.
2. Desired versus actual joint angles.
3. Joint tracking error.
4. Simulated motor control torque.

## 6. Software and Libraries

- Python: Main programming language.
- NumPy: Numerical calculations.
- Matplotlib: Simulation and visualisation.

## 7. Simulation Workflow

1. Initialise the robotic arm parameters.
2. Define the target configuration.
3. Generate desired joint trajectories.
4. Calculate tracking errors.
5. Apply PID control signals to the simplified motor model.
6. Update the simulated joint positions.
7. Visualise the arm movement and performance data.

## 8. Limitations

- The simulation is software-based and does not control physical hardware.
- The integrated controller uses a simplified independent-joint motor model.
- The integrated simulation does not implement a complete coupled robot dynamics controller.
- Sensor noise, real actuator constraints and external disturbances are not fully modelled.
- Simulation results have not been experimentally validated on a physical robot.

## 9. Future Improvements

- Integrate the complete robot dynamics model with feedback control.
- Add obstacle avoidance.
- Implement more advanced trajectory generation.
- Explore ROS 2 integration.
- Test the controller using a physical robotic manipulator.

## 10. Conclusion

The integrated simulation demonstrates how robotic kinematics, trajectory generation and feedback control can work together in a single software-based robotic system.

It provides a foundation for further study in robot modelling, motion planning, dynamics and control systems.
