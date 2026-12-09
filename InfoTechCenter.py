import tkinter as tk
from tkinter import font as tkfont
from datetime import datetime
import random  # only used for the demo "update" button

class CarWeatherScreen:
    def __init__(self, root):
        self.root = root
        self.root.title("Driver Weather Assist")
        self.root.geometry("480x640")          # typical in-car portrait screen size
        self.root.configure(bg="#0d1117")
        self.root.resizable(False, False)

        # Color palette (dark theme for night driving)
        self.bg = "#0d1117"
        self.card = "#161b22"
        self.text = "#e6edf3"
        self.accent = "#58a6ff"
        self.warning = "#f85149"
        self.muted = "#8b949e"

        self.create_widgets()
        self.load_demo_data()          # pretend data – replace with real API later

    def create_widgets(self):
        # ── Header ──────────────────────────────────────────────
        header = tk.Frame(self.root, bg=self.bg)
        header.pack(fill="x", padx=20, pady=(18, 8))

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
        temp_card = tk.Frame(self.root, bg=self.card, padx=20, pady=18)
        temp_card.pack(fill="x", padx=16, pady=6)

        # Icon + feels-like
        top_row = tk.Frame(temp_card, bg=self.card)
        top_row.pack(fill="x")

        self.icon_label = tk.Label(
            top_row, text="🌧️",
            font=("Segoe UI Emoji", 48),
            bg=self.card, fg=self.text
        )
        self.icon_label.pack(side="left")

        temp_col = tk.Frame(top_row, bg=self.card)
        temp_col.pack(side="left", padx=16)

        self.feels_label = tk.Label(
            temp_col, text="Feels like 42°F",
            font=("Segoe UI", 22, "bold"),
            fg=self.text, bg=self.card
        )
        self.feels_label.pack(anchor="w")

        self.high_low_label = tk.Label(
            temp_col, text="H: 48°  L: 36°",
            font=("Segoe UI", 13),
            fg=self.muted, bg=self.card
        )
        self.high_low_label.pack(anchor="w", pady=(4, 0))

        # ── Stats row ───────────────────────────────────────────
        stats = tk.Frame(self.root, bg=self.bg)
        stats.pack(fill="x", padx=16, pady=8)

        self.wind_box = self._stat_box(stats, "WIND", "12 mph")
        self.precip_box = self._stat_box(stats, "PRECIP", "65%")
        self.vis_box = self._stat_box(stats, "VISIBILITY", "4 mi")

        # ── Visibility warning (hidden by default) ──────────────
        self.warning_frame = tk.Frame(self.root, bg="#3d1a1a", padx=16, pady=10)
        self.warning_label = tk.Label(
            self.warning_frame,
            text="⚠  LOW VISIBILITY — Reduce speed",
            font=("Segoe UI", 12, "bold"),
            fg="#ff7b72", bg="#3d1a1a"
        )
        self.warning_label.pack()
        # starts hidden

        # ── Color-coded route ahead ─────────────────────────────
        route_header = tk.Label(
            self.root, text="ROUTE CONDITIONS AHEAD",
            font=("Segoe UI", 11, "bold"),
            fg=self.muted, bg=self.bg
        )
        route_header.pack(anchor="w", padx=20, pady=(18, 6))

        self.route_canvas = tk.Canvas(
            self.root, height=70, bg=self.card,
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

        # ── Demo controls (remove in real car version) ──────────
        btn_frame = tk.Frame(self.root, bg=self.bg)
        btn_frame.pack(side="bottom", fill="x", padx=16, pady=16)

        tk.Button(
            btn_frame, text="Simulate New Conditions",
            command=self.randomize_demo,
            font=("Segoe UI", 11),
            bg="#21262d", fg=self.text,
            activebackground="#30363d", activeforeground=self.text,
            relief="flat", padx=12, pady=8
        ).pack(fill="x")

    def _stat_box(self, parent, title, value):
        box = tk.Frame(parent, bg=self.card, padx=12, pady=10)
        box.pack(side="left", expand=True, fill="x", padx=4)

        tk.Label(box, text=title, font=("Segoe UI", 9),
                 fg=self.muted, bg=self.card).pack()
        val = tk.Label(box, text=value, font=("Segoe UI", 16, "bold"),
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
        self.root.after(30000, self.update_clock)  # refresh every 30 s

    def load_demo_data(self):
        """Pretend weather data – replace this with a real API call."""
        data = {
            "icon": "🌧️",
            "feels_like": 42,
            "high": 48,
            "low": 36,
            "wind": 14,
            "precip": 70,
            "visibility": 3.5,          # miles
            # Route segments: list of (condition, length_ratio)
            "route": [
                ("rain", 0.25),
                ("clear", 0.20),
                ("snow", 0.30),
                ("wind", 0.15),
                ("rain", 0.10),
            ]
        }
        self.update_display(data)

    def update_display(self, data):
        # Temperature
        self.icon_label.config(text=data["icon"])
        self.feels_label.config(text=f"Feels like {data['feels_like']}°F")
        self.high_low_label.config(text=f"H: {data['high']}°   L: {data['low']}°")

        # Stats
        self.wind_box.config(text=f"{data['wind']} mph")
        self.precip_box.config(text=f"{data['precip']}%")
        self.vis_box.config(text=f"{data['visibility']} mi")

        # Visibility warning
        if data["visibility"] < 4:
            self.warning_frame.pack(fill="x", padx=16, pady=(4, 0),
                                    before=self.route_canvas.master.winfo_children()[4]
                                    if False else None)
            # simpler approach:
            self.warning_frame.pack(fill="x", padx=16, pady=(8, 0))
        else:
            self.warning_frame.pack_forget()

        # Draw color-coded route
        self.draw_route(data["route"])

    def draw_route(self, segments):
        self.route_canvas.delete("all")
        width = self.route_canvas.winfo_width() or 448
        height = 70
        x = 0

        colors = {
            "rain":  "#1f6feb",
            "snow":  "#a371f7",
            "wind":  "#d29922",
            "clear": "#238636",
        }

        for condition, ratio in segments:
            seg_w = int(width * ratio)
            color = colors.get(condition, "#30363d")
            self.route_canvas.create_rectangle(
                x, 12, x + seg_w, height - 12,
                fill=color, outline=""
            )
            # tiny label inside the segment if wide enough
            if seg_w > 55:
                self.route_canvas.create_text(
                    x + seg_w / 2, height / 2,
                    text=condition.upper(),
                    fill="white", font=("Segoe UI", 9, "bold")
                )
            x += seg_w

        # start / end markers
        self.route_canvas.create_oval(4, 28, 16, 40, fill="#e6edf3", outline="")
        self.route_canvas.create_oval(width - 16, 28, width - 4, 40,
                                      fill="#e6edf3", outline="")

    def randomize_demo(self):
        """Just for testing different conditions while developing."""
        icons = ["☀️", "⛅", "🌧️", "❄️", "🌫️", "⛈️", "🌬️"]
        conditions = ["rain", "snow", "wind", "clear"]

        # generate a random route of 4–6 segments
        segs = []
        remaining = 1.0
        while remaining > 0.08:
            cond = random.choice(conditions)
            length = round(random.uniform(0.1, min(0.35, remaining)), 2)
            segs.append((cond, length))
            remaining -= length
        if remaining > 0:
            segs.append((random.choice(conditions), round(remaining, 2)))

        data = {
            "icon": random.choice(icons),
            "feels_like": random.randint(28, 55),
            "high": random.randint(40, 62),
            "low": random.randint(25, 40),
            "wind": random.randint(5, 28),
            "precip": random.randint(0, 95),
            "visibility": round(random.uniform(0.8, 10), 1),
            "route": segs,
        }
        self.update_display(data)


if __name__ == "__main__":
    root = tk.Tk()
    app = CarWeatherScreen(root)
    root.mainloop()