import tkinter as tk
from tkinter import ttk

class CustomWindow(tk.Tk):
    def __init__(self, title="⏱️ Stopwatch", width=400, height=300):
        super().__init__()

        # --- Window Style ---
        self.title(title)
        self.geometry(f"{width}x{height}")
        self.minsize(620, 550)
        self.configure(bg="#1e1e1e")

        self.update_idletasks()
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        x = (screen_width // 2) - (width // 2)
        y = (screen_height // 2) - (height // 2)
        self.geometry(f"{width}x{height}+{x}+{y}")

        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure("TCombobox", fieldbackground="#333", background="#444", foreground="#fff")
        style.map("TCombobox", fieldbackground=[("readonly", "#222")])
