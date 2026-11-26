import tkinter as tk
from tkinter import messagebox
import serial
import time

class RobotArmController:
    def __init__(self, root):
        self.root = root
        self.root.title("Robot Arm Controller")
        self.root.geometry("420x360")
        self.root.resizable(False, False)

        self.ser = None
        self.recorded_positions = []
        self.is_replaying = False

        # --- COM Port Frame ---
        port_frame = tk.Frame(root, pady=10)
        port_frame.pack(fill="x", padx=15)

        tk.Label(port_frame, text="Set Port:", font=("Arial", 10)).pack(anchor="w")

        entry_row = tk.Frame(port_frame)
        entry_row.pack(fill="x", pady=2)

        self.port_entry = tk.Entry(entry_row, width=15, font=("Arial", 10))
        self.port_entry.insert(0, "COM3")
        self.port_entry.pack(side="left", padx=(0, 8))

        self.connect_btn = tk.Button(entry_row, text="Enter", width=8, command=self.connect_serial)
        self.connect_btn.pack(side="left")

        self.status_label = tk.Label(entry_row, text="Disconnected", fg="red", font=("Arial", 9))
        self.status_label.pack(side="right")

        # --- Sliders Frame ---
        sliders_frame = tk.Frame(root, pady=10)
        sliders_frame.pack(fill="x", padx=15)

        self.sliders = []
        servo_names = ["Servo 1", "Servo 2", "Servo 3", "Servo 4"]
        default_vals = [90, 90, 90, 45]

        for i in range(4):
            col = tk.Frame(sliders_frame, padx=12)
            col.pack(side="left")

            tk.Label(col, text=servo_names[i], font=("Arial", 9)).pack()
            slider = tk.Scale(
                col,
                from_=180,
                to=0,
                orient="vertical",
                length=130,
                command=lambda val, idx=i: self.on_slider_move()
            )
            slider.set(default_vals[i])
            slider.pack()
            self.sliders.append(slider)

        # --- Action Buttons Frame ---
        btn_frame = tk.Frame(root, pady=12)
        btn_frame.pack(fill="x", padx=15)

        left_btns = tk.Frame(btn_frame)
        left_btns.pack(side="left")

        tk.Button(left_btns, text="Record Position", width=16, command=self.record_position).grid(row=0, column=0, padx=4, pady=3)
        tk.Button(left_btns, text="Clear Last Position", width=16, command=self.clear_last).grid(row=0, column=1, padx=4, pady=3)
        tk.Button(left_btns, text="Clear All Positions", width=16, command=self.clear_all).grid(row=1, column=1, padx=4, pady=3)

        self.replay_btn = tk.Button(
            btn_frame,
            text="Replay Positions",
            width=15,
            height=3,
            command=self.replay_positions
        )
        self.replay_btn.pack(side="right", padx=4)

    def connect_serial(self):
        port = self.port_entry.get().strip()
        try:
            if self.ser and self.ser.is_open:
                self.ser.close()
            self.ser = serial.Serial(port, 9600, timeout=1)
            time.sleep(2)  # Wait for Arduino reset
            self.status_label.config(text=f"Connected ({port})", fg="green")
        except Exception as e:
            self.status_label.config(text="Connection Failed", fg="red")
            messagebox.showerror("Serial Error", f"Could not open {port}:\n{e}")

    def get_current_angles(self):
        return [s.get() for s in self.sliders]

    def send_positions(self, angles):
        if self.ser and self.ser.is_open:
            packet = f"{angles[0]},{angles[1]},{angles[2]},{angles[3]}\n"
            self.ser.write(packet.encode("utf-8"))

    def on_slider_move(self):
        if not self.is_replaying:
            self.send_positions(self.get_current_angles())

    def record_position(self):
        pos = self.get_current_angles()
        self.recorded_positions.append(pos)
        print(f"Recorded [{len(self.recorded_positions)}]: {pos}")

    def clear_last(self):
        if self.recorded_positions:
            removed = self.recorded_positions.pop()
            print(f"Removed last position: {removed}")

    def clear_all(self):
        self.recorded_positions.clear()
        print("Cleared all recorded positions.")

    def replay_positions(self):
        if not self.recorded_positions:
            messagebox.showinfo("Replay", "No positions recorded yet!")
            return

        self.is_replaying = True
        for idx, pos in enumerate(self.recorded_positions):
            print(f"Replaying step {idx + 1}: {pos}")
            for i, angle in enumerate(pos):
                self.sliders[i].set(angle)
            self.send_positions(pos)
            self.root.update()
            time.sleep(0.8)  # Delay between waypoints
        self.is_replaying = False

if __name__ == "__main__":
    root = tk.Tk()
    app = RobotArmController(root)
    root.mainloop()
