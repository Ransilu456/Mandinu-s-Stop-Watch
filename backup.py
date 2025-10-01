import tkinter as tk
from tkinter import ttk

class Stopwatch:
    def __init__(self, root):
        self.root = root
        self.root.title("⏱️ Keyboard Stopwatch")
        self.root.geometry("400x300")
        self.root.minsize(320, 250)
        self.root.configure(bg="#1e1e1e")

        self.time_elapsed = 0
        self.running = False

        # --- Input Section (Time Selection) ---
        input_frame = tk.Frame(root, bg="#1e1e1e")
        input_frame.pack(pady=20)

        tk.Label(input_frame, text="Hours:", bg="#1e1e1e", fg="#ccc", font=("Helvetica", 12)).grid(row=0, column=0, padx=5)
        self.hours_var = tk.StringVar(value="0")
        self.hours_entry = ttk.Combobox(input_frame, textvariable=self.hours_var, width=5, values=[str(i) for i in range(0, 24)])
        self.hours_entry.grid(row=0, column=1, padx=5)

        tk.Label(input_frame, text="Minutes:", bg="#1e1e1e", fg="#ccc", font=("Helvetica", 12)).grid(row=0, column=2, padx=5)
        self.mins_var = tk.StringVar(value="0")
        self.mins_entry = ttk.Combobox(input_frame, textvariable=self.mins_var, width=5, values=[str(i) for i in range(0, 60)])
        self.mins_entry.grid(row=0, column=3, padx=5)

        # --- Timer Display ---
        self.label = tk.Label(
            root,
            text="00:00:00",
            font=("DS-Digital", 48),
            bg="#1e1e1e",
            fg="#00ff88"
        )
        self.label.pack(pady=20, expand=True)

        # --- Shortcut Guide (instead of buttons) ---
        self.info = tk.Label(
            root,
            text="⏵ Enter: Start   ⏸ Space: Pause/Resume   🔁 R: Reset   ❌ Esc: Exit",
            bg="#1e1e1e",
            fg="#888",
            font=("Helvetica", 10)
        )
        self.info.pack(pady=10)

        # --- Key bindings ---
        self.root.bind("<Return>", lambda e: self.start())
        self.root.bind("<space>", lambda e: self.pause())
        self.root.bind("<r>", lambda e: self.reset())
        self.root.bind("<Escape>", lambda e: self.root.destroy())

    def update_time(self):
        if self.running and self.time_elapsed > 0:
            self.time_elapsed -= 1
            minutes, seconds = divmod(self.time_elapsed // 10, 60)
            hours, minutes = divmod(minutes, 60)
            self.label.config(text=f"{hours:02}:{minutes:02}:{seconds:02}")
            self.root.after(100, self.update_time)
        elif self.time_elapsed <= 0 and self.running:
            self.label.config(text="⏰ Time's up!")
            self.running = False

    def start(self):
        if not self.running:
            h = int(self.hours_var.get())
            m = int(self.mins_var.get())
            self.time_elapsed = (h * 3600 + m * 60) * 10
            if self.time_elapsed == 0:
                return
            self.running = True
            self.update_time()

    def pause(self):
        self.running = not self.running
        if self.running:
            self.update_time()

    def reset(self):
        self.running = False
        self.time_elapsed = 0
        self.label.config(text="00:00:00")


if __name__ == "__main__":
    root = tk.Tk()
    app = Stopwatch(root)
    root.mainloop()
