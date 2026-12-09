import tkinter as tk
from datetime import datetime

class CarWeatherScreen:
    def __init__(self, root):
        self.root = root
        self.root.title("Driver Weather Assist")
        self.root.geometry("480x720")
        self.root.configure(bg="#0d1117")
        self.root.resizable(False, False)

        # Dark theme colors
        self.bg = "#0d1117"
        self.card = "#161b22"
        self.text = "#e6edf3"
        self.muted = "#8b949e"
        self.accent = "#58a6ff"

        self.create_widgets()
        self.load_fixed_weather()   # one fixed scenario per run

    def create_widgets(self):
        # ── Header ──────────────────────────────────────────────
        header = tk.Frame(self.root, bg=self.bg)
        header.pack(fill="x", padx=20, pady=(16, 6))

        tk.Label(
            header, text="ROUTE WEATHER",
            font=("Segoe UI", 11, "bold"),
            fg=self.muted, bg=self.bg
        ).pack(side="left")

        self.time_label = tk.Label(
            header, text="",
            font=("Segoe UI", 11),
            fg=self.muted, bg=self.bg
        )
        self.time_label.pack(side="right")
        self.update_clock()

        # ── Main temperature card ───────────────────────────────
        temp_card = tk.Frame(self.root, bg=self.card, padx=20, pady=16)
        temp_card.pack(fill="x", padx=16, pady=6)

        # Actual temperature (largest)
        self.actual_temp_label = tk.Label(
            temp_card, text="45°F",
            font=("Segoe UI", 42, "bold"),
            fg=self.text, bg=self.card
        )
        self.actual_temp_label.pack(anchor="w")

        # Icon + feels-like / high-low row
        mid_row = tk.Frame(temp_card, bg=self.card)
        mid_row.pack(fill="x", pady=(8, 0))

        self.icon_label = tk.Label(
            mid_row, text="🌧️",
            font=("Segoe UI Emoji", 42),
            bg=self.card, fg=self.text
        )
        self.icon_label.pack(side="left")

        temp_col = tk.Frame(mid_row, bg=self.card)
        temp_col.pack(side="left", padx=14)

        self.feels_label = tk.Label(
            temp_col, text="Feels like 42°F",
            font=("Segoe UI", 16, "bold"),
            fg=self.text, bg=self.card
        )
        self.feels_label.pack(anchor="w")

        self.high_low_label = tk.Label(
            temp_col, text="H: 48°   L: 36°",
            font=("Segoe UI", 13),
            fg=self.muted, bg=self.card
        )
        self.high_low_label.pack(anchor="w", pady=(2, 0))

        # ── Stats row ───────────────────────────────────────────
        stats = tk.Frame(self.root, bg=self.bg)
        stats.pack(fill="x", padx=16, pady=8)

        self.wind_box = self._stat_box(stats, "WIND", "14 mph")
        self.precip_box = self._stat_box(stats, "PRECIP", "70%")
        self.vis_box = self._stat_box(stats, "VISIBILITY", "3.5 mi")

        # ── Visibility warning (shown only when needed) ─────────
        self.warning_frame = tk.Frame(self.root, bg="#3d1a1a", padx=16, pady=10)
        self.warning_label = tk.Label(
            self.warning_frame,
            text="⚠  LOW VISIBILITY — Reduce speed",
            font=("Segoe UI", 12, "bold"),
            fg="#ff7b72", bg="#3d1a1a"
        )
        self.warning_label.pack()

        # ── Bird's-eye route view ───────────────────────────────
        route_header = tk.Label(
            self.root, text="ROUTE CONDITIONS AHEAD  •  BIRD'S-EYE",
            font=("Segoe UI", 11, "bold"),
            fg=self.muted, bg=self.bg
        )
        route_header.pack(anchor="w", padx=20, pady=(16, 6))

        self.route_canvas = tk.Canvas(
            self.root, height=220, bg=self.card,
            highlightthickness=0
        )
        self.route_canvas.pack(fill="x", padx=16)

        # Legend
        legend = tk.Frame(self.root, bg=self.bg)
        legend.pack(fill="x", padx=16, pady=10)

        self._legend_item(legend, "#1f6feb", "Rain")
        self._legend_item(legend, "#a371f7", "Snow / Ice")
        self._legend_item(legend, "#d29922", "Crosswinds")
        self._legend_item(legend, "#238636", "Clear")

    def _stat_box(self, parent, title, value):
        box = tk.Frame(parent, bg=self.card, padx=12, pady=10)
        box.pack(side="left", expand=True, fill="x", padx=4)

        tk.Label(box, text=title, font=("Segoe UI", 9),
                 fg=self.muted, bg=self.card).pack()
        val = tk.Label(box, text=value, font=("Segoe UI", 15, "bold"),
                       fg=self.text, bg=self.card)
        val.pack()
        return val

    def _legend_item(self, parent, color, text):
        frame = tk.Frame(parent, bg=self.bg)
        frame.pack(side="left", padx=8)
        tk.Label(frame, text="■", font=("Segoe UI", 14),
                 fg=color, bg=self.bg).pack(side="left")
        tk.Label(frame, text=text, font=("Segoe UI", 10),
                 fg=self.muted, bg=self.bg).pack(side="left", padx=3)

    def update_clock(self):
        now = datetime.now().strftime("%H:%M")
        self.time_label.config(text=now)
        self.root.after(30000, self.update_clock)

    def load_fixed_weather(self):
        """
        Fixed weather scenario for this run.
        Change the values below, then close & re-run the script
        to see a different condition.
        """
        data = {
            "actual": 45,
            "icon": "🌧️",
            "feels_like": 42,
            "high": 48,
            "low": 36,
            "wind": 14,
            "precip": 70,
            "visibility": 3.5,          # miles – under 4 triggers warning
            # Route segments from near (bottom) to far (top)
            # (condition, relative_length)
            "route": [
                ("rain", 0.22),
                ("clear", 0.18),
                ("snow", 0.28),
                ("wind", 0.17),
                ("rain", 0.15),
            ]
        }
        self.update_display(data)

    def update_display(self, data):
        # Temperatures
        self.actual_temp_label.config(text=f"{data['actual']}°F")
        self.icon_label.config(text=data["icon"])
        self.feels_label.config(text=f"Feels like {data['feels_like']}°F")
        self.high_low_label.config(text=f"H: {data['high']}°   L: {data['low']}°")

        # Stats
        self.wind_box.config(text=f"{data['wind']} mph")
        self.precip_box.config(text=f"{data['precip']}%")
        self.vis_box.config(text=f"{data['visibility']} mi")

        # Visibility warning
        if data["visibility"] < 4:
            self.warning_frame.pack(fill="x", padx=16, pady=(6, 0))
        else:
            self.warning_frame.pack_forget()

        # Draw bird's-eye route with car
        self.draw_birds_eye_route(data["route"])

    def draw_birds_eye_route(self, segments):
        """Simple top-down road with colored condition segments and a car."""
        self.route_canvas.delete("all")
        w = self.route_canvas.winfo_width() or 448
        h = 220

        # Road background (dark asphalt)
        road_left = w * 0.28
        road_right = w * 0.72
        self.route_canvas.create_rectangle(
            road_left, 8, road_right, h - 8,
            fill="#2d333b", outline="#444c56", width=2
        )

        # Center dashed line
        dash_y = 16
        while dash_y < h - 20:
            self.route_canvas.create_line(
                w / 2, dash_y, w / 2, dash_y + 12,
                fill="#8b949e", width=2
            )
            dash_y += 22

        # Color condition bands (from bottom = near to top = far)
        colors = {
            "rain":  "#1f6feb",
            "snow":  "#a371f7",
            "wind":  "#d29922",
            "clear": "#238636",
        }

        y = h - 12
        for condition, ratio in segments:
            seg_h = int((h - 24) * ratio)
            color = colors.get(condition, "#30363d")
            # semi-transparent feel by using a lighter overlay rectangle
            self.route_canvas.create_rectangle(
                road_left + 3, y - seg_h,
                road_right - 3, y,
                fill=color, outline="", stipple="gray50"
            )
            # small label if segment is tall enough
            if seg_h > 28:
                self.route_canvas.create_text(
                    w / 2, y - seg_h / 2,
                    text=condition.upper(),
                    fill="white", font=("Segoe UI", 9, "bold")
                )
            y -= seg_h

        # ── Car (simple top-down view) near the bottom ──────────
        car_x = w / 2
        car_y = h - 48
        car_w, car_h = 22, 36

        # car body
        self.route_canvas.create_rectangle(
            car_x - car_w / 2, car_y - car_h / 2,
            car_x + car_w / 2, car_y + car_h / 2,
            fill="#58a6ff", outline="#1f6feb", width=2
        )
        # windshield
        self.route_canvas.create_rectangle(
            car_x - car_w / 2 + 3, car_y - car_h / 2 + 4,
            car_x + car_w / 2 - 3, car_y - car_h / 2 + 14,
            fill="#0d1117", outline=""
        )
        # rear window
        self.route_canvas.create_rectangle(
            car_x - car_w / 2 + 3, car_y + car_h / 2 - 12,
            car_x + car_w / 2 - 3, car_y + car_h / 2 - 4,
            fill="#0d1117", outline=""
        )

        # direction arrow (pointing up / forward)
        self.route_canvas.create_polygon(
            car_x, car_y - car_h / 2 - 10,
            car_x - 7, car_y - car_h / 2 - 2,
            car_x + 7, car_y - car_h / 2 - 2,
            fill="#e6edf3", outline=""
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = CarWeatherScreen(root)
    root.mainloop()