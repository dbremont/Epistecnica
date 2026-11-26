---
tags: [note, control, cybernetics, automation, technique]
---

# Servomechanism

> A **servomechanism** is a control system that drives a mechanical output — position, velocity, acceleration — to follow a reference by measuring the output and correcting the error. The name comes from the Latin *servus*: the mechanism serves the reference. It is the closed loop of the [control system](/view.html?p=notes/epistemica/adaptative/control-system.md) given a body to move, and the technical unit behind every positioning axis in numerical control, robotics and flight control.

## The loop

| Element | Function | Typical instance |
| --- | --- | --- |
| **Reference** | The position or trajectory to be followed | G-code move, joystick command, guidance law |
| **Error detector** | Subtracts the measured output from the reference | Synchro pair, comparator, encoder count |
| **Controller / amplifier** | Converts the error into an actuating signal | PID loop, servo amplifier, valve driver |
| **Servomotor** | Applies the torque or force | DC or AC servo motor, hydraulic ram, torque motor |
| **Transmission** | Couples the motor to the load | Ball screw, gear train, belt, direct drive |
| **Sensor** | Measures the output | Encoder, resolver, tachometer, LVDT |
| **Load / plant** | What is moved | Machine slide, robot joint, control surface |

The loop is closed at the **sensor**, not at the motor: an actuator without output feedback is open-loop and is not a servo. Most industrial servos are cascaded — a fast inner velocity loop inside a slower position loop, with a torque loop beneath both — because each stage is easier to stabilise over its own bandwidth.

## Servo and regulator

The distinction is in the reference. A **regulator** holds a value against disturbance — a thermostat, a pressure regulator. A **servo** follows a reference that moves — a machine axis, an antenna tracker, a rudder. The same loop serves both; what changes is whether the design problem is disturbance rejection or tracking error and bandwidth.

## Types

| Kind | What it controls | Note |
| --- | --- | --- |
| **Position servo** | Angle or displacement | Encoder or resolver feedback; the machine-tool axis |
| **Velocity servo** | Speed | Tachometer feedback; the inner loop of most position servos |
| **Torque servo** | Force or torque | Current control; force-controlled manipulation |
| **On-off (bang-bang)** | A limit | Relay and limit switch; cheap, oscillates about the setpoint |
| **Continuous** | A range | Proportional-integral-derivative control; the industrial default |
| **Hydraulic or pneumatic** | Large force, fast response | High power density, needs a supply and leaks |
| **Digital** | Sampled control | The loop is a program on a controller; the default since the 1980s |

## A short history

The windmill's **fantail** kept the sails into the wind from the eighteenth century; Watt's **centrifugal governor** (1788) held engine speed by feeding back shaft speed; the **torpedo** needed heading control in the 1860s; Sperry's gyrocompass and gyrostabiliser took the servo to sea; fire-control and radar tracking in the Second World War produced the first large electrical and hydraulic servo systems. Numerical control, from 1952, put a servo on every machine axis, and the industrial robot, from 1961, put several on one arm.

The concept was already general when it reached engineering: the same feedback loop appears in the [control system](/view.html?p=notes/epistemica/adaptative/control-system.md) of a plant, the governor of an engine and the stabiliser of a ship, which is why cybernetics treated the servo as its elementary case rather than its whole subject.

## References

- [Servomechanism — Wikipedia](https://en.wikipedia.org/wiki/Servomechanism)
- [Control system — Wikipedia](https://en.wikipedia.org/wiki/Control_system)
- Tsien, H. S. (1954). *Engineering Cybernetics*. McGraw-Hill. [Corpus note](/view.html?p=documents/books/tsien-1954-engineering-cybernetics.md)
- [Control System](/view.html?p=notes/epistemica/adaptative/control-system.md) — the general loop this mechanism instantiates
- [Computer Numerical Control (CNC)](/view.html?p=notes/technica/robotics/computer-numerical-control-cnc.md) — the positioning servo as a production system
