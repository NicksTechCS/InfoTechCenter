# gasoline_screen_gui.py
# Pretend car gasoline screen that pops up as a window

import tkinter as tk
from tkinter import ttk, messagebox


class GasolineScreen:
    def __init__(self, tank_capacity=15.0, current_fuel=10.5, mpg=28.0):
        self.tank_capacity = tank_capacity
        self.current_fuel = current_fuel
        self.mpg = mpg

    def fuel_percent(self):
        return (self.current_fuel / self.tank_capacity) * 100

    def estimated_range(self):
        return self.current_fuel * self.mpg

    def needs_refuel(self, threshold=20):
        return self.fuel_percent() < threshold

    def gallons_to_full(self):
        return max(0, self.tank_capacity - self.current_fuel)

    def show_popup(self, gas_price=None):
        # Create the main window
        root = tk.Tk()
        root.title("Car Fuel Screen")
        root.geometry("420x380")
        root.resizable(False, False)
        root.configure(bg="#1a1a1a")  # dark background like a car screen

        # Center the window on screen
        root.update_idletasks()
        x = (root.winfo_screenwidth() // 2) - (420 // 2)
        y = (root.winfo_screenheight() // 2) - (380 // 2)
        root.geometry(f"+{x}+{y}")

        # Title
        title = tk.Label(
            root,
            text="⛽  GASOLINE",
            font=("Segoe UI", 18, "bold"),
            fg="#ffffff",
            bg="#1a1a1a"
        )
        title.pack(pady=(20, 10))

        # Fuel percentage (big number)
        percent = self.fuel_percent()
        percent_color = "#ff4444" if percent < 20 else "#44ff88" if percent > 50 else "#ffaa00"

        percent_label = tk.Label(
            root,
            text=f"{percent:.0f}%",
            font=("Segoe UI", 42, "bold"),
            fg=percent_color,
            bg="#1a1a1a"
        )
        percent_label.pack()

        # Progress bar for visual fuel level
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Fuel.Horizontal.TProgressbar",
            troughcolor="#333333",
            background=percent_color,
            thickness=22
        )

        bar = ttk.Progressbar(
            root,
            style="Fuel.Horizontal.TProgressbar",
            length=300,
            maximum=100,
            value=percent
        )
        bar.pack(pady=15)

        # Info frame
        info_frame = tk.Frame(root, bg="#1a1a1a")
        info_frame.pack(pady=10)

        def add_row(label, value):
            row = tk.Frame(info_frame, bg="#1a1a1a")
            row.pack(fill="x", pady=3)
            tk.Label(row, text=label, font=("Segoe UI", 11), fg="#aaaaaa", bg="#1a1a1a", width=16, anchor="w").pack(side="left")
            tk.Label(row, text=value, font=("Segoe UI", 11, "bold"), fg="#ffffff", bg="#1a1a1a", anchor="w").pack(side="left")

        add_row("Fuel Level", f"{self.current_fuel:.1f} / {self.tank_capacity:.1f} gal")
        add_row("Est. Range", f"{self.estimated_range():.0f} miles")
        add_row("Avg MPG", f"{self.mpg:.1f}")

        # Low fuel warning
        if self.needs_refuel():
            warning = tk.Label(
                root,
                text="⚠  LOW FUEL – Refuel soon",
                font=("Segoe UI", 12, "bold"),
                fg="#ff4444",
                bg="#1a1a1a"
            )
            warning.pack(pady=8)
        else:
            ok = tk.Label(
                root,
                text="✓  Fuel level is good",
                font=("Segoe UI", 12),
                fg="#44ff88",
                bg="#1a1a1a"
            )
            ok.pack(pady=8)

        # Optional cost to fill
        if gas_price is not None:
            gallons_needed = self.gallons_to_full()
            cost = gallons_needed * gas_price
            cost_label = tk.Label(
                root,
                text=f"To fill: {gallons_needed:.1f} gal  •  ${cost:.2f}",
                font=("Segoe UI", 10),
                fg="#cccccc",
                bg="#1a1a1a"
            )
            cost_label.pack(pady=5)

        # Close button
        close_btn = tk.Button(
            root,
            text="Close",
            font=("Segoe UI", 11),
            bg="#333333",
            fg="white",
            activebackground="#555555",
            activeforeground="white",
            relief="flat",
            padx=20,
            pady=6,
            command=root.destroy
        )
        close_btn.pack(pady=15)

        # Make the window stay on top a bit (optional)
        root.attributes("-topmost", True)
        root.after(100, lambda: root.attributes("-topmost", False))

        root.mainloop()


# --- Run it ---
if __name__ == "__main__":
    car = GasolineScreen(
        tank_capacity=15.0,
        current_fuel=10.5,   # try changing this to 2.5 to see the low fuel warning
        mpg=28.0
    )

    # Open the popup (with optional gas price)
    car.show_popup(gas_price=3.49)