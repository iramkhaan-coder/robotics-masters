# Robot Dynamics of a 2-Link Planar Robotic Arm

## 1. Introduction

Robot Dynamics studies the forces and torques required to produce or control the motion of a robotic system.

Unlike Kinematics, which focuses on position, velocity and acceleration, Dynamics considers the physical forces responsible for robot movement.

## 2. Objectives

- Understand the relationship between motion and torque.
- Study the mass and inertia of robot links.
- Analyse gravitational effects.
- Understand Coriolis and centrifugal effects.
- Calculate the joint torques required for movement.

## 3. Robot Configuration

| Parameter | Specification |
|---|---|
| Robot Type | 2-Link Planar Manipulator |
| Degrees of Freedom | 2 |
| Link 1 Length | 0.4 m |
| Link 2 Length | 0.3 m |
| Link 1 Mass | 2 kg |
| Link 2 Mass | 1.5 kg |
| Joint Type | Revolute |
| Programming Language | Python |
| Libraries | NumPy, Matplotlib |

The model assumes uniform rigid links and uses their corresponding moments of inertia.

## 4. Equation of Robot Dynamics

The general equation of motion for the two-link robotic arm is:

M(q)q_ddot + C(q,q_dot) + G(q) = tau

Where:

- M(q) = Mass or inertia matrix
- q = Joint position vector
- q_dot = Joint velocity vector
- q_ddot = Joint acceleration vector
- C(q,q_dot) = Coriolis and centrifugal effects
- G(q) = Gravitational torque vector
- tau = Applied joint torque vector

## 5. Important Dynamic Components

### 5.1 Mass and Inertia Matrix

The mass matrix represents the distribution of mass and rotational inertia in the robotic system.

It describes how the robot's configuration affects the torque required to produce joint acceleration.

### 5.2 Coriolis and Centrifugal Effects

These effects arise from the movement of the robot's joints.

They influence the torque required when the robotic arm moves with non-zero joint velocities.

### 5.3 Gravity

Gravity produces torque on the robot links depending on their masses, positions and orientations.

The required compensation changes with the robot's joint configuration.

### 5.4 Joint Torque

Joint torque is the rotational effort required to produce or maintain the desired robotic motion.

It is an important quantity in robot motor selection and control.

## 6. Python Implementation

The dynamics model is implemented using Python and NumPy.

The implementation calculates:

- Mass matrix
- Coriolis and centrifugal terms
- Gravitational torque
- Total joint torque

Matplotlib is used to visualise torque variation over time.

## 7. Applications

Robot dynamics is important in:

- Industrial robotic arms
- Motor and actuator selection
- Robotic manipulation
- Motion control
- Mechanical system design
- Robot simulation

## 8. Limitations

- The simulation uses an idealised rigid-link model.
- Real motor characteristics and actuator limitations are not fully represented.
- Friction and external disturbances may require additional modelling.
- Results depend on the accuracy of the physical parameters.

## 9. Future Improvements

- Include joint friction.
- Study actuator and motor dynamics.
- Compare simulated and measured torque.
- Integrate dynamics with feedback control.
- Explore dynamics modelling in ROS 2.

## 10. Conclusion

Robot Dynamics provides the mathematical foundation for understanding the forces and torques required to move a robotic system. It is essential for designing, simulating and controlling robotic manipulators.
