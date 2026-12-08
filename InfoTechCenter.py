# gasoline_screen_gui.py
# Simulated car gasoline dashboard
# Features:
# - White dashboard icons
# - Animated fuel gauge
# - Automatic fuel consumption
# - Low and critical fuel alerts
# - Nearby gas station API
# - Simulated gasoline prices

import tkinter as tk
from tkinter import ttk, messagebox
import time
import threading
import urllib.request
import urllib.parse
import json
import math


class GasolineScreen:

    def __init__(
        self,
        tank_capacity=15.0,
        current_fuel=10.5,
        mpg=28.0,
        fill_side="Right"
    ):
        self.tank_capacity = tank_capacity
        self.current_fuel = current_fuel
        self.mpg = mpg
        self.fill_side = fill_side

        # Fuel simulation
        self.fuel_burn_per_minute = 0.06
        self.last_update = time.monotonic()

        # Alert tracking
        self.low_alert_shown = False
        self.critical_alert_shown = False

        # Simulated gasoline price
        self.gas_price = 3.49

        # Nearby gas station information
        self.station_name = "Searching for station..."
        self.station_distance = "--"
        self.station_price = self.gas_price

        self.root = None
        self.canvas = None
        self.fuel_label = None
        self.status_label = None
        self.info_labels = {}

    # ==========================================
    # FUEL CALCULATIONS
    # ==========================================

    def fuel_percent(self):
        return max(
            0,
            min(100, (self.current_fuel / self.tank_capacity) * 100)
        )

    def miles_to_empty(self):
        return self.current_fuel * self.mpg

    def gallons_to_full(self):
        return max(0, self.tank_capacity - self.current_fuel)

    def cost_per_mile(self):
        if self.mpg <= 0:
            return 0
        return self.gas_price / self.mpg

    # ==========================================
    # DISTANCE CALCULATION
    # ==========================================

    def calculate_distance(self, lat1, lon1, lat2, lon2):

        earth_radius = 3958.8

        lat1 = math.radians(lat1)
        lat2 = math.radians(lat2)

        difference_lat = math.radians(lat2 - lat1)
        difference_lon = math.radians(lon2 - lon1)

        a = (
            math.sin(difference_lat / 2) ** 2
            + math.cos(lat1)
            * math.cos(lat2)
            * math.sin(difference_lon / 2) ** 2
        )

        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

        return earth_radius * c

    # ==========================================
    # GAS STATION API
    # ==========================================

    def find_gas_station(self, latitude, longitude):

        try:

            query = f"""
            [out:json][timeout:25];

            (
                node["amenity"="fuel"]
                (around:10000,{latitude},{longitude});

                way["amenity"="fuel"]
                (around:10000,{latitude},{longitude});

                relation["amenity"="fuel"]
                (around:10000,{latitude},{longitude});
            );

            out center tags;
            """

            url = "https://overpass-api.de/api/interpreter"

            data = urllib.parse.urlencode({
                "data": query
            }).encode("utf-8")

            request = urllib.request.Request(
                url,
                data=data,
                headers={
                    "User-Agent": "GasolineDashboardDemo/1.0"
                }
            )

            with urllib.request.urlopen(
                request,
                timeout=30
            ) as response:

                result = json.loads(response.read().decode("utf-8"))

            stations = []

            for station in result.get("elements", []):

                tags = station.get("tags", {})

                if "lat" in station and "lon" in station:
                    station_lat = station["lat"]
                    station_lon = station["lon"]

                elif "center" in station:
                    station_lat = station["center"]["lat"]
                    station_lon = station["center"]["lon"]

                else:
                    continue

                distance = self.calculate_distance(
                    latitude,
                    longitude,
                    station_lat,
                    station_lon
                )

                name = (
                    tags.get("name")
                    or tags.get("brand")
                    or "Unnamed Gas Station"
                )

                stations.append({
                    "name": name,
                    "distance": distance
                })

            if stations:

                nearest = min(
                    stations,
                    key=lambda station: station["distance"]
                )

                self.station_name = nearest["name"]
                self.station_distance = (
                    f"{nearest['distance']:.1f} miles"
                )

                # Demonstration price, NOT a live station price
                self.station_price = 3.49

            else:
                self.station_name = "No stations found nearby"
                self.station_distance = "--"

            self.root.after(0, self.update_station_display)

        except Exception as error:

            print("Gas station API error:", error)

            self.station_name = "Station search unavailable"
            self.station_distance = "--"

            self.root.after(0, self.update_station_display)

    def start_station_search(self):

        try:

            latitude = float(self.latitude_entry.get())
            longitude = float(self.longitude_entry.get())

            if not (-90 <= latitude <= 90):
                raise ValueError("Invalid latitude")

            if not (-180 <= longitude <= 180):
                raise ValueError("Invalid longitude")

        except ValueError:

            messagebox.showerror(
                "Invalid Coordinates",
                "Please enter valid latitude and longitude."
            )
            return

        self.station_name = "Searching..."
        self.station_distance = "--"

        self.update_station_display()

        threading.Thread(
            target=self.find_gas_station,
            args=(latitude, longitude),
            daemon=True
        ).start()

    # ==========================================
    # FUEL GAUGE
    # ==========================================

    def update_gauge(self):

        percent = self.fuel_percent()

        if percent <= 10:
            color = "#ff3333"

        elif percent <= 20:
            color = "#ffaa00"

        else:
            color = "#44ff88"

        self.fuel_label.config(
            text=f"{percent:.1f}%"
        )

        self.canvas.delete("all")

        self.canvas.create_rectangle(
            0, 8, 420, 30,
            fill="#333333",
            outline=""
        )

        fill_width = 420 * (percent / 100)

        self.canvas.create_rectangle(
            0, 8, fill_width, 30,
            fill=color,
            outline=""
        )

        self.canvas.create_text(
            210, 48,
            text="EMPTY                                      FULL",
            fill="#aaaaaa",
            font=("Segoe UI", 9)
        )

        self.fuel_label.config(fg=color)

    # ==========================================
    # DASHBOARD INFORMATION
    # ==========================================

    def update_information(self):

        percent = self.fuel_percent()

        values = {
            "Fuel Level": (
                f"{self.current_fuel:.2f} / "
                f"{self.tank_capacity:.1f} gallons"
            ),

            "Miles to Empty": (
                f"{self.miles_to_empty():.0f} miles"
            ),

            "Average MPG": f"{self.mpg:.1f} MPG",

            "Fill-up Side": self.fill_side,

            "Cost Per Mile": (
                f"${self.cost_per_mile():.3f}"
            ),

            "Cost to Fill": (
                f"${self.gallons_to_full() * self.gas_price:.2f}"
            )
        }

        for name, value in values.items():

            self.info_labels[name].config(
                text=value
            )

        if percent <= 10:

            self.status_label.config(
                text="CRITICAL FUEL LEVEL",
                fg="#ff3333"
            )

        elif percent <= 20:

            self.status_label.config(
                text="LOW FUEL - REFUEL SOON",
                fg="#ffaa00"
            )

        else:

            self.status_label.config(
                text="FUEL LEVEL NORMAL",
                fg="#44ff88"
            )

    # ==========================================
    # AUTOMATIC FUEL CONSUMPTION
    # ==========================================

    def simulate_fuel(self):

        now = time.monotonic()

        elapsed = now - self.last_update

        self.last_update = now

        # Fuel decreases gradually over time
        fuel_used = (
            self.fuel_burn_per_minute
            * elapsed / 60
        )

        self.current_fuel = max(
            0,
            self.current_fuel - fuel_used
        )

        percent = self.fuel_percent()

        self.update_gauge()
        self.update_information()

        # Low fuel warning at 20%
        if percent <= 20 and not self.low_alert_shown:

            self.low_alert_shown = True

            messagebox.showwarning(
                "Low Fuel Warning",
                "Your fuel level is getting low!\n\n"
                f"Remaining: {self.current_fuel:.2f} gallons\n"
                f"Miles remaining: {self.miles_to_empty():.0f}"
            )

        # Critical warning at 10%
        if percent <= 10 and not self.critical_alert_shown:

            self.critical_alert_shown = True

            messagebox.showwarning(
                "Critical Fuel Warning",
                "CRITICAL FUEL LEVEL!\n\n"
                "Please plan to refuel soon.\n"
                f"Remaining: {self.current_fuel:.2f} gallons"
            )

        self.root.after(1000, self.simulate_fuel)

    # ==========================================
    # GAS STATION DISPLAY
    # ==========================================

    def update_station_display(self):

        self.info_labels["Station Name"].config(
            text=self.station_name
        )

        self.info_labels["Station Distance"].config(
            text=self.station_distance
        )

        self.info_labels["Station Price"].config(
            text=f"${self.station_price:.2f} / gallon"
        )

    # ==========================================
    # DASHBOARD GUI
    # ==========================================

    def show_popup(self):

        root = tk.Tk()

        self.root = root

        root.title("Car Fuel Screen")
        root.geometry("600x850")
        root.configure(bg="#121212")
        root.resizable(False, False)

        root.update_idletasks()

        x = (root.winfo_screenwidth() - 600) // 2
        y = (root.winfo_screenheight() - 850) // 2

        root.geometry(f"+{x}+{y}")

        # Main container
        main = tk.Frame(
            root,
            bg="#121212",
            padx=25,
            pady=12
        )

        main.pack(fill="both", expand=True)

        # TITLE
        tk.Label(
            main,
            text="GASOLINE DASHBOARD",
            font=("Segoe UI", 23, "bold"),
            fg="white",
            bg="#121212"
        ).pack(pady=8)

        # FUEL PERCENTAGE
        self.fuel_label = tk.Label(
            main,
            text="",
            font=("Segoe UI", 46, "bold"),
            bg="#121212"
        )

        self.fuel_label.pack()

        # FUEL GAUGE
        self.canvas = tk.Canvas(
            main,
            width=420,
            height=60,
            bg="#121212",
            highlightthickness=0
        )

        self.canvas.pack(pady=5)

        # STATUS
        self.status_label = tk.Label(
            main,
            text="FUEL LEVEL NORMAL",
            font=("Segoe UI", 13, "bold"),
            bg="#121212",
            fg="#44ff88"
        )

        self.status_label.pack(pady=5)

        # DIVIDER
        tk.Frame(
            main,
            bg="#444444",
            height=2
        ).pack(fill="x", pady=12)

        # INFORMATION SECTION
        tk.Label(
            main,
            text="VEHICLE INFORMATION",
            font=("Segoe UI", 15, "bold"),
            fg="white",
            bg="#121212"
        ).pack(anchor="w", pady=5)

        info = tk.Frame(main, bg="#121212")
        info.pack(fill="x")

        def add_visual_row(icon, name, value):

            row = tk.Frame(
                info,
                bg="#121212"
            )

            row.pack(fill="x", pady=4)

            # Monochrome symbols and white icons
            tk.Label(
                row,
                text=icon,
                font=("Segoe UI Symbol", 19),
                fg="white",
                bg="#121212",
                width=3
            ).pack(side="left")

            tk.Label(
                row,
                text=name,
                font=("Segoe UI", 11),
                fg="#aaaaaa",
                bg="#121212",
                width=17,
                anchor="w"
            ).pack(side="left")

            value_label = tk.Label(
                row,
                text=value,
                font=("Segoe UI", 11, "bold"),
                fg="white",
                bg="#121212",
                anchor="w"
            )

            value_label.pack(side="left")

            self.info_labels[name] = value_label

        add_visual_row("◉", "Fuel Level", "")
        add_visual_row("➤", "Miles to Empty", "")
        add_visual_row("▥", "Average MPG", "")
        add_visual_row("⇄", "Fill-up Side", "")
        add_visual_row("$", "Cost Per Mile", "")
        add_visual_row("＋", "Cost to Fill", "")

        # GAS STATION SECTION
        tk.Frame(
            main,
            bg="#444444",
            height=2
        ).pack(fill="x", pady=12)

        tk.Label(
            main,
            text="NEAREST GAS STATION",
            font=("Segoe UI", 15, "bold"),
            fg="white",
            bg="#121212"
        ).pack(anchor="w", pady=5)

        add_visual_row("⌖", "Station Name", "Searching...")
        add_visual_row("➤", "Station Distance", "--")
        add_visual_row("$", "Station Price", "$3.49 / gallon")

        tk.Label(
            main,
            text="DEMO PRICE - NOT A LIVE GAS PRICE",
            font=("Segoe UI", 8),
            fg="#ffaa00",
            bg="#121212"
        ).pack(anchor="w", pady=(3, 5))

        # COORDINATE INPUTS
        tk.Label(
            main,
            text="Enter coordinates for station search:",
            font=("Segoe UI", 10),
            fg="#aaaaaa",
            bg="#121212"
        ).pack(anchor="w", pady=(5, 3))

        coordinate_frame = tk.Frame(
            main,
            bg="#121212"
        )

        coordinate_frame.pack(fill="x")

        tk.Label(
            coordinate_frame,
            text="Latitude:",
            fg="white",
            bg="#121212"
        ).pack(side="left")

        self.latitude_entry = tk.Entry(
            coordinate_frame,
            width=12,
            bg="#333333",
            fg="white",
            insertbackground="white"
        )

        self.latitude_entry.pack(side="left", padx=5)

        self.latitude_entry.insert(0, "42.9634")

        tk.Label(
            coordinate_frame,
            text="Longitude:",
            fg="white",
            bg="#121212"
        ).pack(side="left")

        self.longitude_entry = tk.Entry(
            coordinate_frame,
            width=12,
            bg="#333333",
            fg="white",
            insertbackground="white"
        )

        self.longitude_entry.pack(side="left", padx=5)

        self.longitude_entry.insert(0, "-85.6681")

        # SEARCH BUTTON
        tk.Button(
            main,
            text="FIND NEAREST GAS STATION",
            font=("Segoe UI", 10, "bold"),
            bg="#167c50",
            fg="white",
            activebackground="#229966",
            relief="flat",
            command=self.start_station_search
        ).pack(pady=9)

        # INITIAL INFORMATION
        self.update_gauge()
        self.update_information()
        self.update_station_display()

        # START FUEL SIMULATION
        self.root.after(1000, self.simulate_fuel)

        root.mainloop()


# ==============================================
# RUN DASHBOARD
# ==============================================

if __name__ == "__main__":

    car = GasolineScreen(
        tank_capacity=15.0,
        current_fuel=10.5,
        mpg=28.0,
        fill_side="Right"
    )

    car.show_popup()
