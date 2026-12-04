# PID Controller for a 2-Link Planar Robotic Arm

## 1. Introduction

A Proportional-Integral-Derivative (PID) controller is a feedback control system used to reduce the difference between a desired value and an actual measured value.

In robotics, PID controllers are commonly used to control joint positions, motor speed and movement.

## 2. Objectives

- Control robotic joint positions.
- Reduce tracking error.
- Improve motion accuracy.
- Generate control signals.
- Track desired joint trajectories.

## 3. PID Control Equation

The PID controller calculates the control signal using three components:

u(t) = Kp * e(t) + Ki * integral(e(t)) + Kd * de(t)/dt

Where:

- u(t) = Control signal
- e(t) = Difference between desired and actual position
- Kp = Proportional gain
- Ki = Integral gain
- Kd = Derivative gain

## 4. Three PID Components

### 4.1 Proportional Control (P)

The proportional component responds to the current tracking error.

A larger proportional gain generally produces a stronger response to the current error.

### 4.2 Integral Control (I)

The integral component considers accumulated error over time.

It can help reduce persistent steady-state error.

### 4.3 Derivative Control (D)

The derivative component responds to how quickly the error changes.

It can help reduce overshoot and improve damping.

## 5. Robot Configuration

| Parameter | Specification |
|---|---|
| Robot Type | 2-Link Planar Manipulator |
| Degrees of Freedom | 2 |
| Joint Type | Revolute |
| Controller | PID |
| Programming Language | Python |
| Libraries | NumPy, Matplotlib |

## 6. Feedback Control Process

The controller follows a feedback loop:

1. Generate the desired joint position.
2. Measure or estimate the actual joint position.
3. Calculate the tracking error.
4. Calculate the PID control signal.
5. Apply the control signal to the simulated motor model.
6. Repeat the process over time.

## 7. Simulation Parameters

The educational simulation uses an independent-joint motor model with:

- Proportional gain (Kp): 18
- Integral gain (Ki): 1
- Derivative gain (Kd): 2.5
- Simulation time step: 0.01 seconds
- Simulation duration: 6 seconds

These are simulation parameters, not experimentally tuned values for a physical robot.

## 8. Performance Analysis

The simulation visualises:

- Desired versus actual joint angles.
- Joint tracking error.
- Control torque over time.

These plots help evaluate how the controller responds to the desired trajectory.

## 9. Limitations

- The simulation uses a simplified independent-joint motor model.
- The controller does not represent a complete coupled robot dynamics controller.
- PID gains have not been experimentally validated.
- Real hardware requires actuator limits, sensor feedback and safety mechanisms.

## 10. Future Improvements

- Tune PID gains systematically.
- Add torque saturation and anti-windup.
- Include friction and actuator dynamics.
- Integrate the controller with the full robot dynamics model.
- Explore advanced control methods.

## 11. Conclusion

PID control is a fundamental feedback control technique in robotics. It helps reduce tracking error and enables a robotic system to follow desired joint trajectories through continuous feedback.
