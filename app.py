import tkinter as tk
from tkinter import messagebox

class TrafficSignal:
    def __init__(self, name):
        self.name = name
        self.green_time = 10

    def update_time(self, vehicles):
        if vehicles > 50:
            self.green_time = 30
        elif vehicles > 30:
            self.green_time = 20
        elif vehicles > 10:
            self.green_time = 15
        else:
            self.green_time = 10


class SmartTrafficGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Smart Traffic Management System")
        self.root.geometry("6000x800")
        self.root.configure(bg="lightblue")

        self.roads = ["North", "South", "East", "West"]
        self.entries = {}
        self.current_index = 0

        heading = tk.Label(
            root,
            text="SMART TRAFFIC MANAGEMENT SYSTEM",
            font=("Arial", 18, "bold"),
            bg="lightblue",
            fg="darkblue"
        )
        heading.pack(pady=15)

        input_frame = tk.Frame(root, bg="lightblue")
        input_frame.pack(pady=10)

        for road in self.roads:
            label = tk.Label(
                input_frame,
                text=f"{road} Vehicles:",
                font=("Arial", 12),
                bg="lightblue"
            )
            label.grid(row=self.roads.index(road), column=0, padx=10, pady=8)

            entry = tk.Entry(input_frame, font=("Arial", 12))
            entry.grid(row=self.roads.index(road), column=1, padx=10)

            self.entries[road] = entry

        self.start_btn = tk.Button(
            root,
            text="Start Traffic Control",
            font=("Arial", 12, "bold"),
            bg="green",
            fg="white",
            command=self.start_traffic
        )
        self.start_btn.pack(pady=15)

        self.status_label = tk.Label(
            root,
            text="Signal Status",
            font=("Arial", 16, "bold"),
            width=20,
            height=2,
            bg="white"
        )
        self.status_label.pack(pady=20)

        self.timer_label = tk.Label(
            root,
            text="",
            font=("Arial", 22, "bold"),
            bg="lightblue",
            fg="red"
        )
        self.timer_label.pack()

        self.road_label = tk.Label(
            root,
            text="",
            font=("Arial", 15, "bold"),
            bg="lightblue",
            fg="purple"
        )
        self.road_label.pack(pady=10)

        self.signals = []

    def start_traffic(self):
        self.signals.clear()

        try:
            for road in self.roads:
                vehicles = int(self.entries[road].get())

                signal = TrafficSignal(road)
                signal.update_time(vehicles)

                self.signals.append(signal)

            self.current_index = 0
            self.process_signal()

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Please enter valid numbers!"
            )

    def process_signal(self):
        if self.current_index >= len(self.signals):
            self.status_label.config(
                text="Traffic Managed Successfully",
                bg="blue",
                fg="white"
            )
            self.timer_label.config(text="")
            self.road_label.config(text="")
            return

        self.current_signal = self.signals[self.current_index]

        self.road_label.config(
            text=f"Current Road: {self.current_signal.name}"
        )

        self.show_red()

    def show_red(self):
        self.status_label.config(
            text="RED",
            bg="red",
            fg="white"
        )

        self.timer_label.config(text="Stop")

        self.root.after(2000, self.show_yellow)

    def show_yellow(self):
        self.status_label.config(
            text="YELLOW",
            bg="yellow",
            fg="black"
        )

        self.timer_label.config(text="Ready")

        self.root.after(2000, self.show_green)

    def show_green(self):
        self.status_label.config(
            text="GREEN",
            bg="green",
            fg="white"
        )

        self.countdown(self.current_signal.green_time)

    def countdown(self, time_left):
        self.timer_label.config(
            text=f"Remaining: {time_left} sec"
        )

        if time_left > 0:
            self.root.after(
                1000,
                self.countdown,
                time_left - 1
            )
        else:
            self.current_index += 1
            self.process_signal()


root = tk.Tk()
app = SmartTrafficGUI(root)
root.mainloop()