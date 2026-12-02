\# Robotics Master's Portfolio



\*\*Robotics Engineering | Simulation | Kinematics | Dynamics | Control Systems\*\*



Welcome to my Robotics Master's learning and engineering portfolio. This repository documents my journey of developing practical robotics knowledge through programming, mathematical modelling, simulation and engineering projects.



My primary project is a \*\*2-Link Planar Robotic Arm Simulation\*\*, developed using Python, NumPy and Matplotlib.



\## Project Overview



The 2-Link Robotic Arm project explores how a robotic manipulator can calculate its position, plan movement, analyse physical behaviour and follow desired joint positions using feedback control.



\### Main Project Features



\- Forward Kinematics

\- Inverse Kinematics

\- Interactive Target Tracking

\- Cartesian Trajectory Planning

\- Joint-Space Trajectory Planning

\- Motion Analysis

\- Gravity Torque Analysis

\- Robot Dynamics Modelling

\- PID Position Control

\- Integrated Animated Robot Simulation



\## Technologies Used



| Technology | Purpose |

|---|---|

| Python | Programming and simulation |

| NumPy | Mathematical calculations |

| Matplotlib | Graphs and visualisation |

| Matplotlib Animation | Animated robotic arm |

| Git | Version control |

| GitHub | Project management and documentation |



\## Repository Structure



```text

robotics-masters/

│

├── notes/

├── projects/

│   ├── 2-link-arm/

│   │   ├── main.py

│   │   ├── inverse\_kinematics.py

│   │   ├── target\_tracking.py

│   │   ├── trajectory\_planning.py

│   │   ├── joint\_space\_trajectory.py

│   │   ├── motion\_analysis.py

│   │   ├── robot\_dynamics.py

│   │   ├── full\_robot\_dynamics.py

│   │   ├── pid\_controller.py

│   │   └── complete\_robot\_simulation.py

│   │

│   └── computer-vision/

│

├── research/

├── resources/

├── semester-1/

├── semester-2/

├── semester-3/

│

├── README.md

├── LICENSE

└── .gitignore

```



\## 2-Link Planar Robotic Arm



The simulated robot consists of two rigid links connected by two rotational joints.



| Parameter | Value |

|---|---:|

| Link 1 length | 0.4 metres in the integrated simulation |

| Link 2 length | 0.3 metres in the integrated simulation |

| Degrees of Freedom | 2 |

| Joint type | Revolute |

| Programming language | Python |



\*\*Note:\*\* Some earlier standalone simulations use different link dimensions. The integrated simulation uses 0.4 m and 0.3 m.



\## Mathematical Concepts



\### 1. Forward Kinematics



Calculates the end-effector position from the joint angles.



\\\[

x=L\_1\\cos(\\theta\_1)+L\_2\\cos(\\theta\_1+\\theta\_2)

\\]



\\\[

y=L\_1\\sin(\\theta\_1)+L\_2\\sin(\\theta\_1+\\theta\_2)

\\]



\### 2. Inverse Kinematics



Calculates the required joint angles for a given target position.



\\\[

\\cos(\\theta\_2)=

\\frac{x^2+y^2-L\_1^2-L\_2^2}{2L\_1L\_2}

\\]



\### 3. Robot Dynamics



The full dynamics model uses the equation:



\\\[

\\tau=M(q)\\ddot q+C(q,\\dot q)\\dot q+G(q)

\\]



Where:



\- \\(M(q)\\): Inertia matrix

\- \\(C(q,\\dot q)\\dot q\\): Coriolis and centrifugal effects

\- \\(G(q)\\): Gravity vector

\- \\(\\tau\\): Joint torque



\### 4. PID Control



The controller calculates the control input using proportional, integral and derivative terms.



\\\[

u(t)=K\_pe(t)+K\_i\\int e(t)\\,dt+K\_d\\frac{de(t)}{dt}

\\]



The current integrated simulation uses a simplified independent-joint motor model.



\## Installation and Setup



\### Requirements



\- Python 3

\- NumPy

\- Matplotlib



Install the dependencies:



```bash

py -m pip install numpy matplotlib

```



\### Run the Integrated Simulation



Navigate to the project folder:



```bash

cd projects/2-link-arm

```



Run:



```bash

py complete\_robot\_simulation.py

```



The simulation displays:



\- Animated two-link robotic arm

\- Desired and actual joint angles

\- PID tracking error

\- Motor control torque



\## Project Development Roadmap



| Phase | Development |

|---|---|

| 1–6 | Kinematics, tracking and motion planning |

| 7 | Gravity torque analysis |

| 8 | Full robot dynamics model |

| 9 | PID control system |

| 10 | Integrated animated simulation |

| 11 | Documentation and portfolio development |



\## Current Model Limitations



This project is an educational simulation and not a physical robot implementation.



\- The integrated simulation uses a simplified independent-joint PID motor model.

\- Full coupled robot dynamics have not yet been integrated into the PID simulation.

\- Motor friction, actuator saturation and sensor noise are not fully modelled.

\- No physical robotic hardware has been connected.



These limitations provide opportunities for future development.



\## Future Improvements



\- Integrate the full dynamics model with the PID controller.

\- Implement more advanced control methods.

\- Improve interactive target selection.

\- Add collision detection.

\- Explore 3D robotic manipulator simulation.

\- Investigate ROS 2 integration.



\## Author



\*\*Iram Khan\*\*



Robotics Engineering | Python | Simulation | Kinematics | Dynamics | Control Systems



GitHub: \[irammmkhan](https://github.com/irammmkhan)



\---



\*This repository is an ongoing learning and engineering portfolio. Projects, experiments and documentation will continue to evolve as new robotics concepts are explored and implemented.\*

