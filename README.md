# 4-dof-3D-printed-recordable-robotic-arm
 4-DOF 3D-printed recordable robotic arm powered by Arduino Uno and a custom Python Tkinter GUI, featuring direct-drive PWM control, isolated 5V-10A SMPS power, and automated record-and-playback sequences.
 <img width="1200" height="1600" alt="WhatsApp Image 2026-11-26 at 8 22 23 PM" src="https://github.com/user-attachments/assets/f777c267-82b6-44eb-b466-297667de51ce" />
<img width="1200" height="1600" alt="WhatsApp Image 2026-11-26 at 8 22 24 PM" src="https://github.com/user-attachments/assets/f7500fc1-da48-46c4-96bc-ccee9361ab93" />


https://github.com/user-attachments/assets/ede1ec3b-83db-4307-97b6-76d55558dcef


A cost-effective, 4-Degree-of-Freedom (4-DOF) 3D-printed robotic manipulator designed for educational demonstrations, rapid prototyping, and automated pick-and-place tasks. Powered by an **Arduino Uno** and controlled via a custom **Python Tkinter GUI**, the system replaces noisy analog joysticks and external I2C driver boards with a direct-drive, digital-first architecture capable of recording and autonomously replaying motion sequences.

---

## Live Demo & Video Explanation

<!-- DRAG AND DROP YOUR "WhatsApp Video 2026-11-26 at 8.02.38 PM.mp4" FILE HERE -->

**What the demo shows:**
* **Autonomous Record-and-Playback Loop:** The laptop in the background runs the custom Python Tkinter GUI (`Robot Arm Controller`) over USB serial to the Arduino Uno.
* **Synchronized Multi-Axis Motion:** The robotic arm executes a pre-recorded pick-and-place cycle—starting from an elevated home position, rotating its base while lowering the shoulder and elbow toward the target zone, actuating the gripper, and lifting back up.
* **High Repeatability & Stability:** The arm smoothly repeats the exact same trajectory across consecutive cycles without mechanical jitter or microcontroller resets, demonstrating stable high-current delivery from the dedicated 5V–10A SMPS.

---

## Key Features
* **Direct-Drive PWM Architecture:** The Arduino Uno natively generates 50Hz PWM signals on pins `D3`, `D5`, `D6`, and `D9`, eliminating the need for external I2C servo driver boards (like PCA9685) and reducing wiring complexity.
* **Custom Python Tkinter GUI:** Features COM port selection, four real-time joint sliders, and one-click buttons for **Record Position**, **Clear Last Position**, **Clear All Positions**, and **Replay Positions**.
* **Isolated High-Current Power:** Uses an external **5V–10A SMPS** wired directly to the servo power bus with a common ground tied to the Arduino, preventing voltage drops and brownouts during simultaneous multi-axis movement.
* **Software Safety Constraints:** Enforces strict `0°` to `180°` angular limits in firmware to prevent servo over-rotation and structural collisions.
* **Accuracy & Build Cost:** Achieves **±2° to ±3°** positioning accuracy at a total prototype cost of approximately **₹4,300** (including 200g of 3D-printed PLA parts).

---

## Hardware & Software Stack
* **Microcontroller:** Arduino Uno R3
* **Actuators:** MG996R High-Torque Servos (Base, Shoulder, Elbow) & SG90 Micro Servo (Gripper)
* **Power Supply:** 5V–10A Switched-Mode Power Supply (SMPS)
* **Mechanical Frame:** Custom 3D-printed PLA 4-DOF linkages
* **Firmware:** Arduino IDE (C++ with `Servo.h`)
* **Desktop Software:** Python 3, `tkinter`, `pyserial`

---

## Pinout & Wiring

| Component | Arduino Uno Pin | Power Source | Function |
| :--- | :--- | :--- | :--- |
| **Base Servo** | `D3` (PWM) | 5V–10A SMPS | Base horizontal rotation |
| **Shoulder Servo** | `D5` (PWM) | 5V–10A SMPS | Main arm lift |
| **Elbow Servo** | `D6` (PWM) | 5V–10A SMPS | Forearm reach/extension |
| **Gripper Servo** | `D9` (PWM) | 5V–10A SMPS | End-effector jaw open/close |
| **Common Ground** | `GND` | SMPS `GND` | Shared reference to prevent signal noise |

---

## Project Gallery

### 1. Final Prototype & Hardware Setup
<!-- DRAG AND DROP YOUR FINAL PROTOTYPE PHOTO (Fig. 5.1) HERE -->

### 2. Python Tkinter Control Panel
<!-- DRAG AND DROP YOUR GUI SCREENSHOT (Control Panel slide) HERE -->

### 3. Gripper Object Handling Test (Cup Pick-and-Place)
<!-- DRAG AND DROP YOUR GRIPPER HANDLING CUP PHOTO (Fig. 5.5) HERE -->

### 4. System Architecture & Wiring Diagram
<!-- DRAG AND DROP YOUR HARDWARE IMPLEMENTATION DIAGRAM (Fig. 4.2) HERE -->

---

## How to Run
1. **Flash Firmware:** Open `firmware/arduino_code.ino` in the Arduino IDE and upload it to your Arduino Uno.
2. **Power Up:** Connect the 5V–10A SMPS to the servo power rail (ensure common ground with Arduino) and plug the Arduino into your PC via USB.
3. **Install Dependency:**
   ```bash
   pip install pyserial
