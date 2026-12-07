# gasoline_screen_gui.py
# Pretend car gasoline screen with sensor check + extra info

import tkinter as tk
from tkinter import ttk, messagebox
import time


class GasolineScreen:
    def __init__(self, tank_capacity=15.0, current_fuel=10.5, mpg=28.0, fill_side="Right"):
        self.tank_capacity = tank_capacity
        self.current_fuel = current_fuel
        self.mpg = mpg
        self.fill_side = fill_side  # "Left" or "Right"

    def fuel_percent(self):
        return (self.current_fuel / self.tank_capacity) * 100

    def miles_to_empty(self):
        return self.current_fuel * self.mpg

    def needs_refuel(self, threshold=20):
        return self.fuel_percent() < threshold

    def gallons_to_full(self):
        return max(0, self.tank_capacity - self.current_fuel)

    def cost_per_mile(self, gas_price):
        if self.mpg <= 0:
            return 0
        return gas_price / self.mpg

    def show_popup(self, gas_price=3.49):
        # ---------- Main Window ----------
        root = tk.Tk()
        root.title("Car Fuel Screen")
        root.geometry("520x580")          # bigger window
        root.resizable(False, False)
        root.configure(bg="#1a1a1a")

        # Center on screen
        root.update_idletasks()
        x = (root.winfo_screenwidth() // 2) - (520 // 2)
        y = (root.winfo_screenheight() // 2) - (580 // 2)
        root.geometry(f"+{x}+{y}")

        # ---------- Startup Sensor Check ----------
        startup_frame = tk.Frame(root, bg="#1a1a1a")
        startup_frame.pack(expand=True, fill="both")

        sensor_label = tk.Label(
            startup_frame,
            text="Checking Gasoline Sensor...",
            font=("Segoe UI", 16),
            fg="#00ccff",
            bg="#1a1a1a"
        )
        sensor_label.pack(expand=True)

        root.update()
        time.sleep(1.4)          # short delay so it feels real

        # Clear startup screen
        startup_frame.destroy()

        # ---------- Main Content ----------
        main_frame = tk.Frame(root, bg="#1a1a1a")
        main_frame.pack(expand=True, fill="both", padx=20, pady=15)

        # Title
        title = tk.Label(
            main_frame,
            text="⛽  GASOLINE",
            font=("Segoe UI", 20, "bold"),
            fg="#ffffff",
            bg="#1a1a1a"
        )
        title.pack(pady=(5, 8))

        # Big percentage
        percent = self.fuel_percent()
        if percent < 20:
            percent_color = "#ff4444"
        elif percent < 40:
            percent_color = "#ffaa00"
        else:
            percent_color = "#44ff88"

        percent_label = tk.Label(
            main_frame,
            text=f"{percent:.0f}%",
            font=("Segoe UI", 48, "bold"),
            fg=percent_color,
            bg="#1a1a1a"
        )
        percent_label.pack()

        # Progress bar
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Fuel.Horizontal.TProgressbar",
            troughcolor="#333333",
            background=percent_color,
            thickness=24
        )

        bar = ttk.Progressbar(
            main_frame,
            style="Fuel.Horizontal.TProgressbar",
            length=380,
            maximum=100,
            value=percent
        )
        bar.pack(pady=12)

        # Info section
        info_frame = tk.Frame(main_frame, bg="#1a1a1a")
        info_frame.pack(pady=10, fill="x")

        def add_row(label, value, value_color="#ffffff"):
            row = tk.Frame(info_frame, bg="#1a1a1a")
            row.pack(fill="x", pady=4)
            tk.Label(
                row, text=label, font=("Segoe UI", 12),
                fg="#aaaaaa", bg="#1a1a1a", width=18, anchor="w"
            ).pack(side="left")
            tk.Label(
                row, text=value, font=("Segoe UI", 12, "bold"),
                fg=value_color, bg="#1a1a1a", anchor="w"
            ).pack(side="left")

        add_row("Fuel Level", f"{self.current_fuel:.1f} / {self.tank_capacity:.1f} gal")
        add_row("Miles to Empty", f"{self.miles_to_empty():.0f} miles")
        add_row("Avg MPG", f"{self.mpg:.1f}")
        add_row("Fill-up Side", self.fill_side)
        add_row("Cost Per Mile", f"${self.cost_per_mile(gas_price):.3f}")

        # Cost to fill
        gallons_needed = self.gallons_to_full()
        cost_to_fill = gallons_needed * gas_price
        add_row("Cost to Fill", f"${cost_to_fill:.2f}  ({gallons_needed:.1f} gal)")

        # Low fuel alert
        if self.needs_refuel():
            warning = tk.Label(
                main_frame,
                text="⚠  LOW FUEL – Please refuel soon",
                font=("Segoe UI", 13, "bold"),
                fg="#ff4444",
                bg="#1a1a1a"
            )
            warning.pack(pady=12)

            # Extra popup alert
            root.after(300, lambda: messagebox.showwarning(
                "Low Fuel Alert",
                f"Fuel is low!\n\nOnly {self.miles_to_empty():.0f} miles remaining.\nPlease refuel soon."
            ))
        else:
            ok = tk.Label(
                main_frame,
                text="✓  Fuel level is good",
                font=("Segoe UI", 13),
                fg="#44ff88",
                bg="#1a1a1a"
            )
            ok.pack(pady=12)

        # Close button
        close_btn = tk.Button(
            main_frame,
            text="Close",
            font=("Segoe UI", 12),
            bg="#333333",
            fg="white",
            activebackground="#555555",
            activeforeground="white",
            relief="flat",
            padx=25,
            pady=8,
            command=root.destroy
        )
        close_btn.pack(pady=10)

        # Keep window on top briefly
        root.attributes("-topmost", True)
        root.after(150, lambda: root.attributes("-topmost", False))

        root.mainloop()


# ---------- Run it ----------
if __name__ == "__main__":
    car = GasolineScreen(
        tank_capacity=15.0,
        current_fuel=10.5,      # change to 2.8 to test low fuel alert
        mpg=28.0,
        fill_side="Right"       # or "Left"
    )

    car.show_popup(gas_price=3.49)