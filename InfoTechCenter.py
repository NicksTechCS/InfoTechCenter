import tkinter as tk
from datetime import datetime

def create_welcome_screen():
    root = tk.Tk()
    root.title("Car Welcome Screen")
    
    # Window size
    window_width = 900
    window_height = 650
    root.geometry(f"{window_width}x{window_height}")
    
    # Center the window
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

    # ---------- WELCOME SCREEN ----------
    welcome_frame = tk.Frame(root, bg=BG_COLOR)
    welcome_frame.pack(expand=True)

    # Main greeting
    welcome_title = tk.Label(
        welcome_frame,
        text="Hi Nick",
        font=("Helvetica", 48, "bold"),
        fg=TEXT_MAIN,
        bg=BG_COLOR
    )
    welcome_title.pack(pady=(60, 10))

    subtitle = tk.Label(
        welcome_frame,
        text="Welcome Aboard",
        font=("Helvetica", 22),
        fg=ACCENT,
        bg=BG_COLOR
    )
    subtitle.pack(pady=(0, 30))

    # ----- SEATBELT SECTION -----
    seatbelt_frame = tk.Frame(welcome_frame, bg=BG_COLOR)
    seatbelt_frame.pack(pady=20)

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

    # Time with seconds
    time_label = tk.Label(
        welcome_frame,
        text="",
        font=("Helvetica", 18),
        fg=TEXT_SECONDARY,
        bg=BG_COLOR
    )
    time_label.pack(pady=30)

    def update_time():
        # Shows hours, minutes, AND seconds
        current_time = datetime.now().strftime("%A, %B %d  •  %I:%M:%S %p")
        time_label.config(text=current_time)
        root.after(1000, update_time)  # Update every second

    update_time()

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