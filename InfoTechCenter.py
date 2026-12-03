import tkinter as tk
from datetime import datetime

def create_welcome_screen():
    root = tk.Tk()
    root.title("Car Welcome Screen")
    
    # Window size
    window_width = 900
    window_height = 700
    root.geometry(f"{window_width}x{window_height}")
    
    # Center the window
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x = (screen_width - window_width) // 2
    y = (screen_height - window_height) // 2
    root.geometry(f"{window_width}x{window_height}+{x}+{y}")
    
    # Rainforest color palette
    BG_COLOR = "#0d1f1a"          # Deep forest green
    CARD_BG = "#143028"           # Slightly lighter green
    TEXT_MAIN = "#e8f5e9"         # Soft off-white / mint
    TEXT_SECONDARY = "#a8d5c0"    # Soft sage
    ACCENT = "#7dcea0"            # Calm leaf green
    BUTTON_BG = "#1a6b4f"         # Moss green
    BUTTON_HOVER = "#145a42"
    
    root.configure(bg=BG_COLOR)
    root.bind("<Escape>", lambda e: root.destroy())
    root.resizable(True, True)

    # ---------- INPUT SECTION ----------
    input_frame = tk.Frame(root, bg=BG_COLOR)
    input_frame.pack(expand=True)

    title = tk.Label(
        input_frame,
        text="Enter Names",
        font=("Helvetica", 36, "bold"),
        fg=TEXT_MAIN,
        bg=BG_COLOR
    )
    title.pack(pady=(0, 40))

    # Driver name
    tk.Label(
        input_frame,
        text="Driver's Name:",
        font=("Helvetica", 16),
        fg=TEXT_SECONDARY,
        bg=BG_COLOR
    ).pack()

    driver_entry = tk.Entry(
        input_frame,
        font=("Helvetica", 20),
        width=20,
        justify="center",
        bg=CARD_BG,
        fg=TEXT_MAIN,
        insertbackground=TEXT_MAIN,
        relief="flat",
        highlightthickness=1,
        highlightbackground=ACCENT,
        highlightcolor=ACCENT
    )
    driver_entry.pack(pady=10)
    driver_entry.focus()

    # Passengers
    tk.Label(
        input_frame,
        text="Passengers (separate with commas):",
        font=("Helvetica", 16),
        fg=TEXT_SECONDARY,
        bg=BG_COLOR
    ).pack(pady=(30, 0))

    passengers_entry = tk.Entry(
        input_frame,
        font=("Helvetica", 18),
        width=30,
        justify="center",
        bg=CARD_BG,
        fg=TEXT_MAIN,
        insertbackground=TEXT_MAIN,
        relief="flat",
        highlightthickness=1,
        highlightbackground=ACCENT,
        highlightcolor=ACCENT
    )
    passengers_entry.pack(pady=10)

    # ---------- WELCOME SCREEN ----------
    welcome_frame = tk.Frame(root, bg=BG_COLOR)

    welcome_title = tk.Label(
        welcome_frame,
        text="Welcome Aboard",
        font=("Helvetica", 42, "bold"),
        fg=TEXT_MAIN,
        bg=BG_COLOR
    )
    welcome_title.pack(pady=(40, 15))

    driver_label = tk.Label(
        welcome_frame,
        text="",
        font=("Helvetica", 24),
        fg=ACCENT,
        bg=BG_COLOR
    )
    driver_label.pack(pady=8)

    passengers_title = tk.Label(
        welcome_frame,
        text="Passengers",
        font=("Helvetica", 16),
        fg=TEXT_SECONDARY,
        bg=BG_COLOR
    )

    passengers_label = tk.Label(
        welcome_frame,
        text="",
        font=("Helvetica", 20),
        fg=TEXT_MAIN,
        bg=BG_COLOR
    )

    # ----- SEATBELT SECTION -----
    seatbelt_frame = tk.Frame(welcome_frame, bg=BG_COLOR)
    seatbelt_frame.pack(pady=25)

    seatbelt_status = tk.Label(
        seatbelt_frame,
        text="Seatbelt: Not Fastened",
        font=("Helvetica", 18, "bold"),
        fg="#e57373",              # Soft coral red
        bg=BG_COLOR
    )
    seatbelt_status.pack(pady=5)

    seatbelt_on = tk.BooleanVar(value=False)

    def toggle_seatbelt():
        if seatbelt_on.get():
            seatbelt_on.set(False)
            seatbelt_status.config(text="Seatbelt: Not Fastened", fg="#e57373")
            seatbelt_button.config(text="Fasten Seatbelt", bg="#c62828")
        else:
            seatbelt_on.set(True)
            seatbelt_status.config(text="Seatbelt: Fastened ✓", fg="#81c784")
            seatbelt_button.config(text="Unfasten Seatbelt", bg="#2e7d32")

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

    # Time
    time_label = tk.Label(
        welcome_frame,
        text="",
        font=("Helvetica", 15),
        fg=TEXT_SECONDARY,
        bg=BG_COLOR
    )
    time_label.pack(pady=20)

    def update_time():
        current_time = datetime.now().strftime("%A, %B %d  •  %I:%M %p")
        time_label.config(text=current_time)
        root.after(1000, update_time)

    def show_welcome():
        driver_name = driver_entry.get().strip()
        passengers_text = passengers_entry.get().strip()

        if not driver_name:
            driver_name = "Driver"

        input_frame.pack_forget()
        welcome_frame.pack(expand=True)

        driver_label.config(text=f"Driver: {driver_name}")

        if passengers_text:
            passengers_title.pack(pady=(15, 5))
            passengers_label.config(text=passengers_text)
            passengers_label.pack()
        else:
            no_passengers = tk.Label(
                welcome_frame,
                text="No passengers today",
                font=("Helvetica", 16),
                fg=TEXT_SECONDARY,
                bg=BG_COLOR
            )
            no_passengers.pack(pady=10)

        update_time()

    # Start button
    start_button = tk.Button(
        input_frame,
        text="Start",
        font=("Helvetica", 16, "bold"),
        bg=BUTTON_BG,
        fg="white",
        activebackground=BUTTON_HOVER,
        activeforeground="white",
        relief="flat",
        padx=30,
        pady=8,
        command=show_welcome
    )
    start_button.pack(pady=40)

    root.bind("<Return>", lambda event: show_welcome())

    # Exit hint
    exit_hint = tk.Label(
        root,
        text="Press ESC to exit",
        font=("Helvetica", 11),
        fg="#5d8a76",
        bg=BG_COLOR
    )
    exit_hint.pack(side="bottom", pady=15)

    root.mainloop()

if __name__ == "__main__":
    create_welcome_screen()