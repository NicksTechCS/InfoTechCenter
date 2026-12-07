# gasoline_screen_gui.py
# Visual gasoline screen – icons + pictures for quick recognition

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
        root = tk.Tk()
        root.title("Car Fuel Screen")
        root.geometry("560x640")
        root.resizable(False, False)
        root.configure(bg="#121212")

        # Center window
        root.update_idletasks()
        x = (root.winfo_screenwidth() // 2) - (560 // 2)
        y = (root.winfo_screenheight() // 2) - (640 // 2)
        root.geometry(f"+{x}+{y}")

        # ========== STARTUP SENSOR CHECK ==========
        startup = tk.Frame(root, bg="#121212")
        startup.pack(expand=True, fill="both")

        tk.Label(
            startup,
            text="🔍",
            font=("Segoe UI", 48),
            bg="#121212",
            fg="#00ccff"
        ).pack(pady=(180, 10))

        tk.Label(
            startup,
            text="Checking Gasoline Sensor...",
            font=("Segoe UI", 16),
            fg="#00ccff",
            bg="#121212"
        ).pack()

        root.update()
        time.sleep(1.5)
        startup.destroy()

        # ========== MAIN SCREEN ==========
        main = tk.Frame(root, bg="#121212")
        main.pack(expand=True, fill="both", padx=25, pady=15)

        # Title with icon
        tk.Label(
            main,
            text="⛽  GASOLINE",
            font=("Segoe UI", 22, "bold"),
            fg="white",
            bg="#121212"
        ).pack(pady=(5, 5))

        # Big percentage + color
        percent = self.fuel_percent()
        if percent < 20:
            color = "#ff4444"
            status_icon = "🔴"
        elif percent < 40:
            color = "#ffaa00"
            status_icon = "🟡"
        else:
            color = "#44ff88"
            status_icon = "🟢"

        tk.Label(
            main,
            text=f"{status_icon}  {percent:.0f}%",
            font=("Segoe UI", 46, "bold"),
            fg=color,
            bg="#121212"
        ).pack()

        # Visual fuel bar (canvas)
        canvas = tk.Canvas(main, width=420, height=36, bg="#121212", highlightthickness=0)
        canvas.pack(pady=12)

        # Background bar
        canvas.create_rectangle(0, 8, 420, 28, fill="#333333", outline="")
        # Filled portion
        fill_width = int(420 * (percent / 100))
        canvas.create_rectangle(0, 8, fill_width, 28, fill=color, outline="")

        # ========== INFO ROWS WITH ICONS ==========
        info = tk.Frame(main, bg="#121212")
        info.pack(pady=8, fill="x")

        def add_visual_row(icon, label, value, value_color="white"):
            row = tk.Frame(info, bg="#121212")
            row.pack(fill="x", pady=6)

            # Icon (big so it’s easy to see while driving)
            tk.Label(
                row, text=icon, font=("Segoe UI", 20),
                bg="#121212", width=3
            ).pack(side="left")

            # Text label
            tk.Label(
                row, text=label, font=("Segoe UI", 12),
                fg="#aaaaaa", bg="#121212", width=16, anchor="w"
            ).pack(side="left")

            # Value
            tk.Label(
                row, text=value, font=("Segoe UI", 13, "bold"),
                fg=value_color, bg="#121212", anchor="w"
            ).pack(side="left")

        # All the information with matching pictures/icons
        add_visual_row("⛽", "Fuel Level", f"{self.current_fuel:.1f} / {self.tank_capacity:.1f} gal")
        add_visual_row("🛣️", "Miles to Empty", f"{self.miles_to_empty():.0f} miles")
        add_visual_row("📊", "Average MPG", f"{self.mpg:.1f}")
        add_visual_row("⬅️" if self.fill_side == "Left" else "➡️", "Fill-up Side", self.fill_side)
        add_visual_row("💵", "Cost Per Mile", f"${self.cost_per_mile(gas_price):.3f}")
        add_visual_row("🛒", "Cost to Fill", f"${self.gallons_to_full() * gas_price:.2f}")

        # ========== LOW FUEL ALERT ==========
        if self.needs_refuel():
            alert_frame = tk.Frame(main, bg="#2a0000", pady=10)
            alert_frame.pack(fill="x", pady=12)

            tk.Label(
                alert_frame,
                text="⚠️  LOW FUEL",
                font=("Segoe UI", 16, "bold"),
                fg="#ff4444",
                bg="#2a0000"
            ).pack()

            tk.Label(
                alert_frame,
                text=f"Only {self.miles_to_empty():.0f} miles left • Please refuel",
                font=("Segoe UI", 11),
                fg="#ffaaaa",
                bg="#2a0000"
            ).pack()

            # Extra popup alert
            root.after(400, lambda: messagebox.showwarning(
                "Low Fuel Alert",
                f"Fuel is getting low!\n\nOnly {self.miles_to_empty():.0f} miles remaining."
            ))
        else:
            tk.Label(
                main,
                text="✅  Fuel level is good",
                font=("Segoe UI", 14),
                fg="#44ff88",
                bg="#121212"
            ).pack(pady=12)

        # Close button
        tk.Button(
            main,
            text="Close",
            font=("Segoe UI", 12),
            bg="#333333",
            fg="white",
            activebackground="#555555",
            relief="flat",
            padx=30,
            pady=8,
            command=root.destroy
        ).pack(pady=8)

        root.attributes("-topmost", True)
        root.after(200, lambda: root.attributes("-topmost", False))
        root.mainloop()


# ---------- Run the screen ----------
if __name__ == "__main__":
    car = GasolineScreen(
        tank_capacity=15.0,
        current_fuel=10.5,        # try 2.5 to see the red alert
        mpg=28.0,
        fill_side="Right"         # change to "Left" if you want
    )

    car.show_popup(gas_price=3.49)