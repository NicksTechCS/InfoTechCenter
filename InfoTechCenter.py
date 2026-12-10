


import tkinter as tk
from tkinter import ttk
from datetime import datetime


def create_welcome_screen():
    root = tk.Tk()
    root.title("Car Welcome Screen")

    # Window size
    window_width = 900
    window_height = 650
    root.geometry(f"{window_width}x{window_height}")

    # Center window
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x = (screen_width - window_width) // 2
    y = (screen_height - window_height) // 2
    root.geometry(f"{window_width}x{window_height}+{x}+{y}")

    # Rainforest color palette
    BG_COLOR = "#0d1f1a"
    TEXT_MAIN = "#e8f5e9"
    TEXT_SECONDARY = "#a8d5c0"
    ACCENT = "#7dcea0"

    root.configure(bg=BG_COLOR)
    root.bind("<Escape>", lambda e: root.destroy())
    root.resizable(True, True)

    # ======================
    # STARTUP SCREEN
    # ======================

    startup_frame = tk.Frame(root, bg=BG_COLOR)
    startup_frame.pack(expand=True)

    startup_title = tk.Label(
        startup_frame,
        text="Initializing Systems",
        font=("Helvetica", 32, "bold"),
        fg=TEXT_MAIN,
        bg=BG_COLOR
    )
    startup_title.pack(pady=(80, 20))

    status_label = tk.Label(
        startup_frame,
        text="Checking sensors...",
        font=("Helvetica", 18),
        fg=TEXT_SECONDARY,
        bg=BG_COLOR
    )
    status_label.pack(pady=15)

    progress_label = tk.Label(
        startup_frame,
        text="",
        font=("Helvetica", 14),
        fg=ACCENT,
        bg=BG_COLOR
    )
    progress_label.pack(pady=10)

    # Loading bar style
    style = ttk.Style()
    style.theme_use("clam")

    style.configure(
        "Green.Horizontal.TProgressbar",
        troughcolor="#143028",
        background=ACCENT,
        thickness=18,
        bordercolor="#143028",
        lightcolor=ACCENT,
        darkcolor=ACCENT
    )

    # Loading bar
    loading_bar = ttk.Progressbar(
        startup_frame,
        style="Green.Horizontal.TProgressbar",
        orient="horizontal",
        length=450,
        mode="determinate",
        maximum=100
    )
    loading_bar.pack(pady=25)

    loading_percentage = tk.Label(
        startup_frame,
        text="0%",
        font=("Helvetica", 14, "bold"),
        fg=ACCENT,
        bg=BG_COLOR
    )
    loading_percentage.pack()

    # ======================
    # MAIN WELCOME SCREEN
    # ======================

    welcome_frame = tk.Frame(root, bg=BG_COLOR)

    welcome_title = tk.Label(
        welcome_frame,
        text="Hi Nick",
        font=("Helvetica", 48, "bold"),
        fg=TEXT_MAIN,
        bg=BG_COLOR
    )
    welcome_title.pack(pady=(40, 5))

    # Change Driver - directly underneath name
    change_frame = tk.Frame(welcome_frame, bg=BG_COLOR)
    change_frame.pack(pady=(0, 15))

    def show_name_entry():
        change_button.pack_forget()
        name_entry.pack(side="left", padx=(0, 8))
        confirm_button.pack(side="left")
        name_entry.focus()

    def update_name():
        new_name = name_entry.get().strip()

        if new_name:
            welcome_title.config(text=f"Hi {new_name}")

        name_entry.pack_forget()
        confirm_button.pack_forget()
        change_button.pack()

    change_button = tk.Button(
        change_frame,
        text="Not Nick?",
        font=("Helvetica", 11),
        fg="#5d8a76",
        bg=BG_COLOR,
        activebackground=BG_COLOR,
        activeforeground=ACCENT,
        relief="flat",
        bd=0,
        cursor="hand2",
        command=show_name_entry
    )
    change_button.pack()

    name_entry = tk.Entry(
        change_frame,
        font=("Helvetica", 14),
        width=14,
        justify="center",
        bg="#143028",
        fg=TEXT_MAIN,
        insertbackground=TEXT_MAIN,
        relief="flat"
    )

    confirm_button = tk.Button(
        change_frame,
        text="✓",
        font=("Helvetica", 12, "bold"),
        fg=TEXT_MAIN,
        bg="#1a6b4f",
        activebackground="#145a42",
        relief="flat",
        padx=8,
        command=update_name
    )

    # Subtitle
    subtitle = tk.Label(
        welcome_frame,
        text="Welcome Aboard",
        font=("Helvetica", 22),
        fg=ACCENT,
        bg=BG_COLOR
    )
    subtitle.pack(pady=(0, 8))

    drive_safe_label = tk.Label(
        welcome_frame,
        text="Drive Safe",
        font=("Helvetica", 18),
        fg=TEXT_SECONDARY,
        bg=BG_COLOR
    )
    drive_safe_label.pack(pady=(0, 20))

    # ======================
    # SEATBELT SECTION
    # ======================

    seatbelt_frame = tk.Frame(welcome_frame, bg=BG_COLOR)
    seatbelt_frame.pack(pady=15)

    seatbelt_status = tk.Label(
        seatbelt_frame,
        text="Seatbelt: Not Fastened",
        font=("Helvetica", 18, "bold"),
        fg="#e57373",
        bg=BG_COLOR
    )
    seatbelt_status.pack(pady=5)

    seatbelt_on = tk.BooleanVar(value=False)

    def toggle_seatbelt():
        if seatbelt_on.get():
            seatbelt_on.set(False)

            seatbelt_status.config(
                text="Seatbelt: Not Fastened",
                fg="#e57373"
            )

            seatbelt_button.config(
                text="Fasten Seatbelt",
                bg="#c62828"
            )

        else:
            seatbelt_on.set(True)

            seatbelt_status.config(
                text="Seatbelt: Fastened ✓",
                fg="#81c784"
            )

            seatbelt_button.config(
                text="Unfasten Seatbelt",
                bg="#2e7d32"
            )

    seatbelt_button = tk.Button(
        seatbelt_frame,
        text="Fasten Seatbelt",
        font=("Helvetica", 14, "bold"),
        bg="#c62828",
        fg="white",
        activebackground="#b71c1c",
        activeforeground="white",
        relief="flat",
        padx=20,
        pady=6,
        command=toggle_seatbelt
    )
    seatbelt_button.pack(pady=10)

    # ======================
    # LIVE CLOCK
    # ======================

    time_label = tk.Label(
        welcome_frame,
        text="",
        font=("Helvetica", 18),
        fg=TEXT_SECONDARY,
        bg=BG_COLOR
    )
    time_label.pack(pady=20)

    def update_time():
        current_time = datetime.now().strftime(
            "%A, %B %d  •  %I:%M:%S %p"
        )

        time_label.config(text=current_time)
        root.after(1000, update_time)

    # Exit hint
    exit_hint = tk.Label(
        root,
        text="Press ESC to exit",
        font=("Helvetica", 11),
        fg="#5d8a76",
        bg=BG_COLOR
    )
    exit_hint.pack(side="bottom", pady=15)

    # ======================
    # STARTUP SEQUENCE
    # ======================

    messages = [
        ("Checking sensors...", "Engine • Brakes • Tires"),
        ("Verifying safety systems...", "Airbags • ABS • Stability Control"),
        ("Scanning environment...", "Cameras • Radar • Proximity Sensors"),
        ("Preparing driver assistance...", "Lane Keep • Adaptive Cruise"),
        ("All systems ready", "Your drive will be as safe as possible")
    ]

    def run_startup(index=0):

        if index < len(messages):

            main_text, sub_text = messages[index]

            status_label.config(text=main_text)
            progress_label.config(text=sub_text)

            # Smooth loading animation
            start_value = index * 20
            end_value = (index + 1) * 20

            def animate_progress(value=start_value):

                if value <= end_value:

                    loading_bar["value"] = value

                    loading_percentage.config(
                        text=f"{int(value)}%"
                    )

                    root.after(
                        25,
                        lambda: animate_progress(value + 1)
                    )

                else:
                    root.after(
                        200,
                        lambda: run_startup(index + 1)
                    )

            animate_progress()

        else:
            startup_frame.pack_forget()
            welcome_frame.pack(expand=True)
            update_time()

    # Start startup animation
    run_startup()

    root.mainloop()


if __name__ == "__main__":
    create_welcome_screen()

# gasoline_screen_gui.py
# Simulated car gasoline dashboard with custom little icons (no GPS readout)

import math
import random
import time
import tkinter as tk
from tkinter import messagebox


PRETEND_STATIONS = [
    {"name": "Speedway #4102", "lat": 42.9685, "lon": -85.6610, "price": 3.49},
    {"name": "Meijer Express", "lat": 42.9560, "lon": -85.6750, "price": 3.39},
    {"name": "Shell Station", "lat": 42.9740, "lon": -85.6540, "price": 3.59},
    {"name": "Marathon Gas", "lat": 42.9510, "lon": -85.6590, "price": 3.45},
    {"name": "BP Connect", "lat": 42.9810, "lon": -85.6790, "price": 3.64},
]


class GasolineScreen:

    def __init__(
        self,
        tank_capacity=15.0,
        current_fuel=10.5,
        mpg=28.0,
        fill_side="Right",
        start_lat=42.9634,
        start_lon=-85.6681,
        speed_mph=35.0,
    ):
        if tank_capacity <= 0:
            raise ValueError("tank_capacity must be greater than 0")

        self.tank_capacity = float(tank_capacity)
        self.current_fuel = max(0.0, min(self.tank_capacity, float(current_fuel)))
        self.mpg = max(0.0, float(mpg))
        self.fill_side = fill_side if fill_side in ("Left", "Right") else "Right"

        # Background pretend movement & station scan state
        self.lat = float(start_lat)
        self.lon = float(start_lon)
        self.speed_mph = max(0.0, float(speed_mph))
        self.heading_deg = random.uniform(0.0, 360.0)
        self.last_station_refresh = 0.0
        self.station_refresh_interval = 4.0

        # Fuel simulation (gallons consumed per minute)
        if self.mpg > 0:
            self.fuel_burn_per_minute = max(
                0.02, (self.speed_mph / self.mpg) * (self.speed_mph / 60.0)
            )
        else:
            self.fuel_burn_per_minute = 0.06

        self.last_update = time.monotonic()

        # Alert tracking
        self.low_alert_shown = False
        self.critical_alert_shown = False

        # Simulated gasoline price
        self.gas_price = 3.49

        # Nearby gas station information
        self.station_name = "Scanning..."
        self.station_distance = "--"
        self.station_price = self.gas_price

        self.root = None
        self.canvas = None
        self.fuel_label = None
        self.status_label = None
        self.info_labels = {}

    # ==========================================
    # FUEL & COST CALCULATIONS
    # ==========================================

    def fuel_percent(self):
        return max(0.0, min(100.0, (self.current_fuel / self.tank_capacity) * 100.0))

    def miles_to_empty(self):
        return self.current_fuel * self.mpg

    def gallons_to_full(self):
        return max(0.0, self.tank_capacity - self.current_fuel)

    def cost_per_mile(self):
        if self.mpg <= 0:
            return 0.0
        return self.gas_price / self.mpg

    # ==========================================
    # DISTANCE & PRETEND STATION DISCOVERY
    # ==========================================

    def calculate_distance(self, lat1, lon1, lat2, lon2):
        earth_radius_miles = 3958.8

        lat1_rad = math.radians(lat1)
        lat2_rad = math.radians(lat2)
        d_lat = math.radians(lat2 - lat1)
        d_lon = math.radians(lon2 - lon1)

        a = (
            math.sin(d_lat / 2) ** 2
            + math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(d_lon / 2) ** 2
        )
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(max(0.0, 1.0 - a)))

        return earth_radius_miles * c

    def _advance_pretend_gps(self, elapsed_seconds):
        if self.current_fuel <= 0.0 or self.speed_mph <= 0.0:
            return

        self.heading_deg = (self.heading_deg + random.uniform(-12.0, 12.0)) % 360.0
        distance_miles = self.speed_mph * (elapsed_seconds / 3600.0)

        heading_rad = math.radians(self.heading_deg)
        d_lat = (distance_miles * math.cos(heading_rad)) / 69.0
        cos_lat = max(0.1, math.cos(math.radians(self.lat)))
        d_lon = (distance_miles * math.sin(heading_rad)) / (69.172 * cos_lat)

        self.lat += d_lat
        self.lon += d_lon

    def refresh_pretend_station(self, force=False):
        now = time.monotonic()
        if not force and (now - self.last_station_refresh) < self.station_refresh_interval:
            return

        self.last_station_refresh = now
        nearest = None
        nearest_dist = float("inf")

        for station in PRETEND_STATIONS:
            dist = self.calculate_distance(
                self.lat, self.lon, station["lat"], station["lon"]
            )
            if dist < nearest_dist:
                nearest_dist = dist
                nearest = station

        if nearest is not None:
            self.station_name = nearest["name"]
            self.station_distance = f"{nearest_dist:.1f} mi"
            self.station_price = nearest["price"]
            self.gas_price = nearest["price"]
        else:
            self.station_name = "No pretend station in range"
            self.station_distance = "--"

        self.update_station_display()

    # ==========================================
    # LITTLE ICON DRAWINGS
    # ==========================================

    def _draw_small_icon(self, canvas, icon_type):
        canvas.delete("all")
        if icon_type == "fuel":
            # Fuel droplet
            canvas.create_oval(7, 8, 17, 18, fill="#44ff88", outline="")
            canvas.create_polygon(7, 12, 12, 3, 17, 12, fill="#44ff88", outline="")
        elif icon_type == "range":
            # Forward arrow
            canvas.create_line(3, 11, 17, 11, fill="#66b3ff", width=2)
            canvas.create_polygon(13, 6, 20, 11, 13, 16, fill="#66b3ff", outline="")
        elif icon_type == "mpg":
            # Mini gauge arc + needle
            canvas.create_arc(3, 4, 21, 22, start=0, extent=180, style="arc", outline="#ffaa00", width=2)
            canvas.create_line(12, 13, 17, 8, fill="#ffaa00", width=2)
        elif icon_type == "side":
            # Left/right tank indicator
            canvas.create_rectangle(7, 6, 17, 18, outline="#cccccc", width=2)
            if self.fill_side == "Right":
                canvas.create_polygon(18, 9, 22, 12, 18, 15, fill="#44ff88", outline="")
            else:
                canvas.create_polygon(6, 9, 2, 12, 6, 15, fill="#44ff88", outline="")
        elif icon_type == "cost_mile":
            # Coin / dollar tag
            canvas.create_oval(4, 4, 20, 20, outline="#ffd166", width=2)
            canvas.create_text(12, 12, text="$", fill="#ffd166", font=("Helvetica", 9, "bold"))
        elif icon_type == "cost_fill":
            # Plus badge for topping off tank
            canvas.create_rectangle(4, 4, 20, 20, outline="#44ff88", width=2)
            canvas.create_line(12, 7, 12, 17, fill="#44ff88", width=2)
            canvas.create_line(7, 12, 17, 12, fill="#44ff88", width=2)
        elif icon_type == "station":
            # Location pin
            canvas.create_oval(6, 3, 18, 15, fill="#ff6b6b", outline="")
            canvas.create_polygon(7, 13, 12, 21, 17, 13, fill="#ff6b6b", outline="")
        elif icon_type == "distance":
            # Distance dots
            canvas.create_oval(4, 10, 8, 14, fill="#66b3ff", outline="")
            canvas.create_line(8, 12, 16, 12, fill="#aaaaaa", width=2)
            canvas.create_oval(16, 10, 20, 14, fill="#44ff88", outline="")
        elif icon_type == "price":
            # Price tag
            canvas.create_oval(4, 4, 20, 20, outline="#ffd166", width=2)
            canvas.create_text(12, 12, text="$", fill="#ffd166", font=("Helvetica", 9, "bold"))

    # ==========================================
    # FUEL GAUGE & CONTROLS
    # ==========================================

    def refuel_tank(self):
        self.current_fuel = self.tank_capacity
        self.low_alert_shown = False
        self.critical_alert_shown = False
        self.last_update = time.monotonic()
        self.update_gauge()
        self.update_information()
        self.refresh_pretend_station(force=True)

    def update_gauge(self):
        if self.fuel_label is None or self.canvas is None:
            return

        percent = self.fuel_percent()

        if percent <= 10.0:
            color = "#ff3333"
        elif percent <= 20.0:
            color = "#ffaa00"
        else:
            color = "#44ff88"

        self.fuel_label.config(text=f"{percent:.1f}%", fg=color)

        self.canvas.delete("all")
        self.canvas.create_rectangle(0, 8, 420, 30, fill="#333333", outline="")

        fill_width = 420.0 * (percent / 100.0)
        if fill_width > 0:
            self.canvas.create_rectangle(0, 8, fill_width, 30, fill=color, outline="")

        self.canvas.create_text(
            210,
            48,
            text="EMPTY                                      FULL",
            fill="#aaaaaa",
            font=("Helvetica", 9),
        )

    # ==========================================
    # DASHBOARD INFORMATION
    # ==========================================

    def update_information(self):
        if self.status_label is None:
            return

        percent = self.fuel_percent()
        side_arrow = "->" if self.fill_side == "Right" else "<-"

        values = {
            "Fuel Level": f"{self.current_fuel:.2f} / {self.tank_capacity:.1f} gallons",
            "Miles to Empty": f"{self.miles_to_empty():.0f} miles",
            "Average MPG": f"{self.mpg:.1f} MPG",
            "Fill-up Side": f"{self.fill_side} ({side_arrow})",
            "Cost Per Mile": f"${self.cost_per_mile():.3f}",
            "Cost to Fill": f"${self.gallons_to_full() * self.gas_price:.2f}",
        }

        for name, value in values.items():
            if name in self.info_labels:
                self.info_labels[name].config(text=value)

        if percent <= 10.0:
            self.status_label.config(text="CRITICAL FUEL LEVEL", fg="#ff3333")
        elif percent <= 20.0:
            self.status_label.config(text="LOW FUEL - REFUEL SOON", fg="#ffaa00")
        else:
            self.status_label.config(text="FUEL LEVEL NORMAL", fg="#44ff88")

    def update_station_display(self):
        if "Station Name" in self.info_labels:
            self.info_labels["Station Name"].config(text=self.station_name)
        if "Station Distance" in self.info_labels:
            self.info_labels["Station Distance"].config(text=self.station_distance)
        if "Station Price" in self.info_labels:
            self.info_labels["Station Price"].config(
                text=f"${self.station_price:.2f} / gallon"
            )

    # ==========================================
    # AUTOMATIC SIMULATION LOOP
    # ==========================================

    def simulate_fuel(self):
        if self.root is None:
            return

        try:
            if not self.root.winfo_exists():
                return
        except tk.TclError:
            return

        now = time.monotonic()
        elapsed = max(0.0, now - self.last_update)
        self.last_update = now

        self._advance_pretend_gps(elapsed)

        fuel_used = self.fuel_burn_per_minute * (elapsed / 60.0)
        self.current_fuel = max(0.0, self.current_fuel - fuel_used)

        percent = self.fuel_percent()

        if percent > 20.0:
            self.low_alert_shown = False
        if percent > 10.0:
            self.critical_alert_shown = False

        self.update_gauge()
        self.update_information()
        self.refresh_pretend_station(force=False)

        if percent <= 20.0 and not self.low_alert_shown:
            self.low_alert_shown = True
            messagebox.showwarning(
                "Low Fuel Warning",
                "Your fuel level is getting low!\n\n"
                f"Remaining: {self.current_fuel:.2f} gallons\n"
                f"Miles remaining: {self.miles_to_empty():.0f}",
            )

        if percent <= 10.0 and not self.critical_alert_shown:
            self.critical_alert_shown = True
            messagebox.showwarning(
                "Critical Fuel Warning",
                "CRITICAL FUEL LEVEL!\n\n"
                "Please plan to refuel soon.\n"
                f"Remaining: {self.current_fuel:.2f} gallons",
            )

        try:
            if self.root.winfo_exists():
                self.root.after(1000, self.simulate_fuel)
        except tk.TclError:
            pass

    # ==========================================
    # DASHBOARD GUI
    # ==========================================

    def show_popup(self):
        root = tk.Tk()
        self.root = root
        self.last_update = time.monotonic()

        width, height = 600, 780
        root.title("Car Fuel Screen (Simulated)")
        root.geometry(f"{width}x{height}")
        root.configure(bg="#121212")
        root.resizable(False, False)

        root.update_idletasks()
        x = (root.winfo_screenwidth() - width) // 2
        y = (root.winfo_screenheight() - height) // 2
        root.geometry(f"+{max(0, x)}+{max(0, y)}")

        main = tk.Frame(root, bg="#121212", padx=25, pady=12)
        main.pack(fill="both", expand=True)

        tk.Label(
            main,
            text="GASOLINE DASHBOARD",
            font=("Helvetica", 22, "bold"),
            fg="white",
            bg="#121212",
        ).pack(pady=8)

        self.fuel_label = tk.Label(
            main, text="", font=("Helvetica", 44, "bold"), bg="#121212"
        )
        self.fuel_label.pack()

        self.canvas = tk.Canvas(
            main, width=420, height=60, bg="#121212", highlightthickness=0
        )
        self.canvas.pack(pady=5)

        self.status_label = tk.Label(
            main,
            text="FUEL LEVEL NORMAL",
            font=("Helvetica", 13, "bold"),
            bg="#121212",
            fg="#44ff88",
        )
        self.status_label.pack(pady=5)

        tk.Frame(main, bg="#444444", height=2).pack(fill="x", pady=10)

        tk.Label(
            main,
            text="VEHICLE INFORMATION",
            font=("Helvetica", 14, "bold"),
            fg="white",
            bg="#121212",
        ).pack(anchor="w", pady=4)

        info = tk.Frame(main, bg="#121212")
        info.pack(fill="x")

        def add_visual_row(icon_type, name, value):
            row = tk.Frame(info, bg="#121212")
            row.pack(fill="x", pady=4)

            icon_canvas = tk.Canvas(
                row,
                width=24,
                height=24,
                bg="#121212",
                highlightthickness=0,
            )
            icon_canvas.pack(side="left", padx=(0, 8))
            self._draw_small_icon(icon_canvas, icon_type)

            tk.Label(
                row,
                text=name,
                font=("Helvetica", 11),
                fg="#aaaaaa",
                bg="#121212",
                width=17,
                anchor="w",
            ).pack(side="left")

            value_label = tk.Label(
                row,
                text=value,
                font=("Helvetica", 11, "bold"),
                fg="white",
                bg="#121212",
                anchor="w",
            )
            value_label.pack(side="left")
            self.info_labels[name] = value_label

        add_visual_row("fuel", "Fuel Level", "")
        add_visual_row("range", "Miles to Empty", "")
        add_visual_row("mpg", "Average MPG", "")
        add_visual_row("side", "Fill-up Side", "")
        add_visual_row("cost_mile", "Cost Per Mile", "")
        add_visual_row("cost_fill", "Cost to Fill", "")

        tk.Frame(main, bg="#444444", height=2).pack(fill="x", pady=10)

        tk.Label(
            main,
            text="NEAREST GAS STATION",
            font=("Helvetica", 14, "bold"),
            fg="white",
            bg="#121212",
        ).pack(anchor="w", pady=4)

        add_visual_row("station", "Station Name", "Scanning...")
        add_visual_row("distance", "Station Distance", "--")
        add_visual_row("price", "Station Price", f"${self.station_price:.2f} / gallon")

        button_frame = tk.Frame(main, bg="#121212")
        button_frame.pack(pady=14)

        tk.Button(
            button_frame,
            text="FORCE STATION SCAN",
            font=("Helvetica", 10, "bold"),
            bg="#167c50",
            fg="white",
            activebackground="#229966",
            relief="flat",
            padx=12,
            pady=6,
            command=lambda: self.refresh_pretend_station(force=True),
        ).pack(side="left", padx=6)

        tk.Button(
            button_frame,
            text="REFUEL TANK",
            font=("Helvetica", 10, "bold"),
            bg="#2b4c7e",
            fg="white",
            activebackground="#3a65a6",
            relief="flat",
            padx=12,
            pady=6,
            command=self.refuel_tank,
        ).pack(side="left", padx=6)

        self.update_gauge()
        self.update_information()
        self.refresh_pretend_station(force=True)

        root.lift()
        root.attributes("-topmost", True)
        root.after(200, lambda: root.attributes("-topmost", False))
        self.root.after(1000, self.simulate_fuel)
        root.mainloop()


if __name__ == "__main__":
    car = GasolineScreen(
        tank_capacity=15.0,
        current_fuel=10.5,
        mpg=28.0,
        fill_side="Right",
        start_lat=42.9634,
        start_lon=-85.6681,
        speed_mph=35.0,
    )
    car.show_popup()


import random
from datetime import datetime
import tkinter as tk


class CarWeatherScreen:
    COLORS = {
        "rain": "#1f6feb",
        "snow": "#a371f7",
        "wind": "#d29922",
        "clear": "#238636",
    }

    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Driver Weather Assist")
        self.root.geometry("480x720")
        self.root.configure(bg="#0d1117")
        self.root.resizable(False, False)

        # Color palette
        self.bg = "#0d1117"
        self.card = "#161b22"
        self.text = "#e6edf3"
        self.accent = "#58a6ff"
        self.warning_bg = "#3d1a1a"
        self.warning_fg = "#ff7b72"
        self.muted = "#8b949e"

        self._clock_job = None
        self.root.protocol("WM_DELETE_WINDOW", self._on_close)

        self.create_widgets()
        self.load_demo_data()

    def create_widgets(self):
        # ── Header ──────────────────────────────────────────────
        header = tk.Frame(self.root, bg=self.bg)
        header.pack(fill="x", padx=20, pady=(16, 6))

        tk.Label(
            header,
            text="ROUTE WEATHER",
            font=("Segoe UI", 11, "bold"),
            fg=self.muted,
            bg=self.bg,
        ).pack(side="left")

        self.time_label = tk.Label(
            header,
            text="",
            font=("Segoe UI", 11),
            fg=self.muted,
            bg=self.bg,
        )
        self.time_label.pack(side="right")
        self.update_clock()

        # ── Main temperature card ───────────────────────────────
        temp_card = tk.Frame(self.root, bg=self.card, padx=20, pady=16)
        temp_card.pack(fill="x", padx=16, pady=6)

        self.actual_temp_label = tk.Label(
            temp_card,
            text="45°F",
            font=("Segoe UI", 36, "bold"),
            fg=self.text,
            bg=self.card,
        )
        self.actual_temp_label.pack(anchor="w")

        top_row = tk.Frame(temp_card, bg=self.card)
        top_row.pack(fill="x", pady=(6, 0))

        self.icon_label = tk.Label(
            top_row,
            text="🌧️",
            font=("Segoe UI Emoji", 42),
            bg=self.card,
            fg=self.text,
        )
        self.icon_label.pack(side="left")

        temp_col = tk.Frame(top_row, bg=self.card)
        temp_col.pack(side="left", padx=16)

        self.feels_label = tk.Label(
            temp_col,
            text="Feels like 42°F",
            font=("Segoe UI", 18, "bold"),
            fg=self.text,
            bg=self.card,
        )
        self.feels_label.pack(anchor="w")

        self.high_low_label = tk.Label(
            temp_col,
            text="H: 48°   L: 36°",
            font=("Segoe UI", 13),
            fg=self.muted,
            bg=self.card,
        )
        self.high_low_label.pack(anchor="w", pady=(4, 0))

        # ── Stats row ───────────────────────────────────────────
        stats = tk.Frame(self.root, bg=self.bg)
        stats.pack(fill="x", padx=16, pady=8)

        self.wind_box = self._stat_box(stats, "WIND", "12 mph")
        self.precip_box = self._stat_box(stats, "PRECIP", "65%")
        self.vis_box = self._stat_box(stats, "VISIBILITY", "4 mi")

        # ── Fixed alert slot (prevents layout jump) ─────────────
        self.alert_container = tk.Frame(self.root, bg=self.bg, height=52)
        self.alert_container.pack(fill="x", padx=16, pady=(4, 2))
        self.alert_container.pack_propagate(False)

        self.warning_frame = tk.Frame(
            self.alert_container, bg=self.warning_bg, padx=16, pady=10
        )
        self.warning_label = tk.Label(
            self.warning_frame,
            text="",
            font=("Segoe UI", 12, "bold"),
            fg=self.warning_fg,
            bg=self.warning_bg,
        )
        self.warning_label.pack()

        # ── Color-coded route ahead ─────────────────────────────
        route_header = tk.Label(
            self.root,
            text="ROUTE CONDITIONS AHEAD",
            font=("Segoe UI", 11, "bold"),
            fg=self.muted,
            bg=self.bg,
        )
        route_header.pack(anchor="w", padx=20, pady=(12, 6))

        self.route_canvas = tk.Canvas(
            self.root, height=70, bg=self.card, highlightthickness=0
        )
        self.route_canvas.pack(fill="x", padx=16)
        self.route_canvas.bind("<Configure>", self._on_canvas_resize)

        # Legend
        legend = tk.Frame(self.root, bg=self.bg)
        legend.pack(fill="x", padx=16, pady=10)

        self._legend_item(legend, self.COLORS["rain"], "Rain")
        self._legend_item(legend, self.COLORS["snow"], "Snow / Ice")
        self._legend_item(legend, self.COLORS["wind"], "Crosswinds")
        self._legend_item(legend, self.COLORS["clear"], "Clear")

        # ── Demo button ─────────────────────────────────────────
        btn_frame = tk.Frame(self.root, bg=self.bg)
        btn_frame.pack(side="bottom", fill="x", padx=16, pady=16)

        tk.Button(
            btn_frame,
            text="Simulate New Conditions",
            command=self.randomize_demo,
            font=("Segoe UI", 11),
            bg="#21262d",
            fg=self.text,
            activebackground="#30363d",
            activeforeground=self.text,
            relief="flat",
            padx=12,
            pady=10,
        ).pack(fill="x")

        self._current_route = []

    def _stat_box(self, parent, title: str, value: str) -> tk.Label:
        box = tk.Frame(parent, bg=self.card, padx=12, pady=10)
        box.pack(side="left", expand=True, fill="x", padx=4)

        tk.Label(
            box, text=title, font=("Segoe UI", 9), fg=self.muted, bg=self.card
        ).pack()
        val = tk.Label(
            box, text=value, font=("Segoe UI", 16, "bold"), fg=self.text, bg=self.card
        )
        val.pack()
        return val

    def _legend_item(self, parent, color: str, text: str):
        frame = tk.Frame(parent, bg=self.bg)
        frame.pack(side="left", padx=8)
        tk.Label(
            frame, text="■", font=("Segoe UI", 14), fg=color, bg=self.bg
        ).pack(side="left")
        tk.Label(
            frame, text=text, font=("Segoe UI", 10), fg=self.muted, bg=self.bg
        ).pack(side="left", padx=3)

    def update_clock(self):
        now = datetime.now().strftime("%I:%M:%S %p")
        self.time_label.config(text=now)
        self._clock_job = self.root.after(1000, self.update_clock)

    def _on_close(self):
        if self._clock_job is not None:
            self.root.after_cancel(self._clock_job)
            self._clock_job = None
        self.root.destroy()

    def _on_canvas_resize(self, _event):
        if self._current_route:
            self.draw_route(self._current_route)

    def _build_hazard_message(self, data: dict) -> str | None:
        alerts = []
        if data["visibility"] < 4.0:
            alerts.append("LOW VISIBILITY")
        if data["wind"] >= 25:
            alerts.append("STRONG CROSSWINDS")
        if data["actual"] >= 100:
            alerts.append("EXTREME HEAT")
        elif data["feels_like"] <= 5:
            alerts.append("EXTREME COLD")
        if not alerts:
            return None
        return f"⚠  {' • '.join(alerts)} — Reduce speed"

    def load_demo_data(self):
        data = {
            "actual": 45,
            "icon": "🌧️",
            "feels_like": 42,
            "high": 48,
            "low": 36,
            "wind": 14,
            "precip": 70,
            "visibility": 3.5,
            "route": [
                ("rain", 0.25),
                ("clear", 0.20),
                ("snow", 0.30),
                ("wind", 0.15),
                ("rain", 0.10),
            ],
        }
        self.update_display(data)

    def update_display(self, data: dict):
        self.actual_temp_label.config(text=f"{data['actual']}°F")
        self.icon_label.config(text=data["icon"])
        self.feels_label.config(text=f"Feels like {data['feels_like']}°F")
        self.high_low_label.config(text=f"H: {data['high']}°   L: {data['low']}°")

        self.wind_box.config(text=f"{data['wind']} mph")
        self.precip_box.config(text=f"{data['precip']}%")
        self.vis_box.config(text=f"{data['visibility']} mi")

        hazard_msg = self._build_hazard_message(data)
        if hazard_msg:
            self.warning_label.config(text=hazard_msg)
            self.warning_frame.pack(fill="x", expand=True)
        else:
            self.warning_frame.pack_forget()

        self._current_route = data["route"]
        self.draw_route(self._current_route)

    @staticmethod
    def _normalize_segments(segments: list[tuple[str, float]]) -> list[tuple[str, float]]:
        total = sum(max(0.0, ratio) for _, ratio in segments)
        if total <= 0:
            return [("clear", 1.0)]
        return [(cond, max(0.0, ratio) / total) for cond, ratio in segments]

    def draw_route(self, segments: list[tuple[str, float]]):
        self.route_canvas.delete("all")
        width = self.route_canvas.winfo_width()
        if width < 50:
            width = 448

        normalized = self._normalize_segments(segments)
        x = 0.0
        count = len(normalized)

        for idx, (condition, ratio) in enumerate(normalized):
            if idx == count - 1:
                x_end = float(width)
            else:
                x_end = min(float(width), x + width * ratio)

            seg_w = max(1.0, x_end - x)
            color = self.COLORS.get(condition, "#30363d")
            self.route_canvas.create_rectangle(
                x, 12, x + seg_w, 58, fill=color, outline=""
            )
            if seg_w > 55:
                self.route_canvas.create_text(
                    x + seg_w / 2,
                    35,
                    text=condition.upper(),
                    fill="white",
                    font=("Segoe UI", 9, "bold"),
                )
            x += seg_w

        self.route_canvas.create_oval(4, 28, 16, 40, fill="#e6edf3", outline="")
        self.route_canvas.create_oval(
            width - 16, 28, width - 4, 40, fill="#e6edf3", outline=""
        )

    @staticmethod
    def _calc_feels_like(temp_f: int, wind_mph: int, precip_pct: int) -> int:
        if temp_f <= 50 and wind_mph >= 3:
            chill = (
                35.74
                + 0.6215 * temp_f
                - 35.75 * (wind_mph ** 0.16)
                + 0.4275 * temp_f * (wind_mph ** 0.16)
            )
            return round(chill)
        if temp_f >= 80:
            humidity_boost = (precip_pct / 100.0) * random.uniform(2.0, 9.0)
            return round(temp_f + humidity_boost)
        return temp_f + random.randint(-2, 2)

    def randomize_demo(self):
        # (primary_cond, icons, temp_range, wind_range, precip_range, vis_range, route_pool)
        regimes = [
            (
                "clear",
                ["☀️", "🌞"],
                (86, 106),
                (3, 16),
                (0, 15),
                (7.5, 10.0),
                ["clear", "clear", "wind"],
            ),
            (
                "clear",
                ["☀️", "⛅"],
                (62, 82),
                (4, 15),
                (0, 25),
                (7.0, 10.0),
                ["clear", "clear", "rain", "wind"],
            ),
            (
                "rain",
                ["⛈️", "🌧️"],
                (66, 88),
                (14, 34),
                (65, 100),
                (1.2, 5.5),
                ["rain", "rain", "wind", "clear"],
            ),
            (
                "rain",
                ["🌧️", "🌦️"],
                (38, 56),
                (8, 24),
                (50, 95),
                (2.0, 7.0),
                ["rain", "rain", "clear", "wind"],
            ),
            (
                "snow",
                ["❄️", "🌨️"],
                (14, 31),
                (10, 32),
                (55, 100),
                (0.5, 4.0),
                ["snow", "snow", "wind", "clear"],
            ),
            (
                "snow",
                ["🥶", "❄️"],
                (-8, 12),
                (8, 26),
                (15, 65),
                (1.5, 8.5),
                ["snow", "clear", "wind"],
            ),
            (
                "wind",
                ["🌬️", "🌫️"],
                (34, 78),
                (24, 42),
                (0, 40),
                (0.8, 6.5),
                ["wind", "wind", "clear", "rain"],
            ),
        ]

        primary_cond, icons, t_range, w_range, p_range, v_range, pool = random.choice(
            regimes
        )

        actual = random.randint(*t_range)
        wind = random.randint(*w_range)
        precip = random.randint(*p_range)
        visibility = round(random.uniform(*v_range), 1)
        feels_like = self._calc_feels_like(actual, wind, precip)

        span_up = random.randint(2, 10)
        span_down = random.randint(3, 12)
        high = max(actual + random.randint(0, 4), actual + span_up)
        low = min(actual - random.randint(0, 4), actual - span_down)
        if feels_like > high:
            high = feels_like + random.randint(1, 3)
        if feels_like < low:
            low = feels_like - random.randint(1, 3)

        seg_count = random.randint(3, 6)
        raw_weights = [random.uniform(0.15, 0.55) for _ in range(seg_count)]
        total_w = sum(raw_weights)
        segs = [
            (primary_cond if i == 0 else random.choice(pool), w / total_w)
            for i, w in enumerate(raw_weights)
        ]
        random.shuffle(segs)

        data = {
            "actual": actual,
            "icon": random.choice(icons),
            "feels_like": feels_like,
            "high": high,
            "low": low,
            "wind": wind,
            "precip": precip,
            "visibility": visibility,
            "route": segs,
        }
        self.update_display(data)


if __name__ == "__main__":
    root = tk.Tk()
    app = CarWeatherScreen(root)
    root.mainloop()

