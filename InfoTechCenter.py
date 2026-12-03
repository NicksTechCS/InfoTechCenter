import tkinter as tk
from datetime import datetime

def create_welcome_screen():
    root = tk.Tk()
    root.title("Car Welcome Screen")
    
    # Window size (you can change these numbers)
    window_width = 900
    window_height = 650
    root.geometry(f"{window_width}x{window_height}")
    
    # Center the window on the screen
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x = (screen_width - window_width) // 2
    y = (screen_height - window_height) // 2
    root.geometry(f"{window_width}x{window_height}+{x}+{y}")
    
    root.configure(bg="#0a0a0a")
    root.bind("<Escape>", lambda e: root.destroy())
    root.resizable(True, True)  # Allow resizing

    # ---------- INPUT SECTION ----------
    input_frame = tk.Frame(root, bg="#0a0a0a")
    input_frame.pack(expand=True)

    title = tk.Label(
        input_frame,
        text="Enter Names",
        font=("Helvetica", 36, "bold"),
        fg="#ffffff",
        bg="#0a0a0a"
    )
    title.pack(pady=(0, 40))

    # Driver name
    tk.Label(
        input_frame,
        text="Driver's Name:",
        font=("Helvetica", 16),
        fg="#aaaaaa",
        bg="#0a0a0a"
    ).pack()

    driver_entry = tk.Entry(
        input_frame,
        font=("Helvetica", 20),
        width=20,
        justify="center",
        bg="#1a1a1a",
        fg="#ffffff",
        insertbackground="#ffffff",
        relief="flat"
    )
    driver_entry.pack(pady=10)
    driver_entry.focus()

    # Passengers
    tk.Label(
        input_frame,
        text="Passengers (separate with commas):",
        font=("Helvetica", 16),
        fg="#aaaaaa",
        bg="#0a0a0a"
    ).pack(pady=(30, 0))

    passengers_entry = tk.Entry(
        input_frame,
        font=("Helvetica", 18),
        width=30,
        justify="center",
        bg="#1a1a1a",
        fg="#ffffff",
        insertbackground="#ffffff",
        relief="flat"
    )
    passengers_entry.pack(pady=10)

    # ---------- WELCOME SCREEN (hidden at first) ----------
    welcome_frame = tk.Frame(root, bg="#0a0a0a")

    welcome_title = tk.Label(
        welcome_frame,
        text="Welcome Aboard",
        font=("Helvetica", 42, "bold"),
        fg="#ffffff",
        bg="#0a0a0a"
    )
    welcome_title.pack(pady=(60, 20))

    driver_label = tk.Label(
        welcome_frame,
        text="",
        font=("Helvetica", 24),
        fg="#66ccff",
        bg="#0a0a0a"
    )
    driver_label.pack(pady=10)

    passengers_title = tk.Label(
        welcome_frame,
        text="Passengers",
        font=("Helvetica", 16),
        fg="#888888",
        bg="#0a0a0a"
    )

    passengers_label = tk.Label(
        welcome_frame,
        text="",
        font=("Helvetica", 20),
        fg="#ffffff",
        bg="#0a0a0a"
    )

    time_label = tk.Label(
        welcome_frame,
        text="",
        font=("Helvetica", 15),
        fg="#aaaaaa",
        bg="#0a0a0a"
    )
    time_label.pack(pady=35)

    def update_time():
        current_time = datetime.now().strftime("%A, %B %d  •  %I:%M %p")
        time_label.config(text=current_time)
        root.after(1000, update_time)

    def show_welcome():
        driver_name = driver_entry.get().strip()
        passengers_text = passengers_entry.get().strip()

        if not driver_name:
            driver_name = "Driver"

        # Hide input screen
        input_frame.pack_forget()

        # Show welcome screen
        welcome_frame.pack(expand=True)

        driver_label.config(text=f"Driver: {driver_name}")

        if passengers_text:
            passengers_title.pack(pady=(20, 5))
            passengers_label.config(text=passengers_text)
            passengers_label.pack()
        else:
            no_passengers = tk.Label(
                welcome_frame,
                text="No passengers today",
                font=("Helvetica", 16),
                fg="#666666",
                bg="#0a0a0a"
            )
            no_passengers.pack(pady=12)

        update_time()

    # Start button
    start_button = tk.Button(
        input_frame,
        text="Start",
        font=("Helvetica", 16, "bold"),
        bg="#1a73e8",
        fg="white",
        activebackground="#1557b0",
        activeforeground="white",
        relief="flat",
        padx=30,
        pady=8,
        command=show_welcome
    )
    start_button.pack(pady=40)

    # Press Enter to start
    root.bind("<Return>", lambda event: show_welcome())

    # Exit hint
    exit_hint = tk.Label(
        root,
        text="Press ESC to exit",
        font=("Helvetica", 11),
        fg="#444444",
        bg="#0a0a0a"
    )
    exit_hint.pack(side="bottom", pady=20)

    root.mainloop()

if __name__ == "__main__":
    create_welcome_screen()