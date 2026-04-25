# visual/overlay_engine.py

import tkinter as tk
from utils.logger import log

class OverlayEngine:
    def __init__(self):
        self.root = tk.Tk()

        # Hide first (IMPORTANT on macOS)
        self.root.withdraw()

        # Remove window decorations
        self.root.overrideredirect(True)
        self.root.attributes("-type", "utility")

        # macOS-specific: allow transparency properly
        self.root.attributes("-transparent", True)

        # Window size & position
        width = 200
        height = 200

        screen_w = self.root.winfo_screenwidth()
        screen_h = self.root.winfo_screenheight()

        x = (screen_w - width) // 2
        y = screen_h - height - 120

        self.root.geometry(f"{width}x{height}+{x}+{y}")

        # Force geometry calculation
        self.root.update_idletasks()

        # Canvas (DEBUG VISIBLE)
        self.canvas = tk.Canvas(
            self.root,
            width=width,
            height=height,
            highlightthickness=0,
            bg="black"
        )
        self.canvas.pack(fill="both", expand=True)

        # Show window properly
        self.root.deiconify()
        self.root.update()

        # Visible alpha
        self.root.attributes("-alpha", 0.9)

        log("[VISUAL] Overlay initialized and mapped")

    def draw_orb(self):
        self.canvas.delete("all")
    
        width = int(self.canvas["width"])
        height = int(self.canvas["height"])
    
        radius = 60
        cx = width // 2
        cy = height // 2
    
        self.canvas.create_oval(
            cx - radius,
            cy - radius,
            cx + radius,
            cy + radius,
            fill="#7aa7c7",     # calm soft blue
            outline=""
        )
    
        log("[VISUAL] Orb drawn")

    def show(self):
        self.draw_orb()
        self.root.deiconify()
        self.root.attributes("-alpha", 0.6)
        self.root.update()
        log("[VISUAL] Overlay shown")

    def hide(self):
        self.root.attributes("-alpha", 0.0)
        log("[VISUAL] Overlay hidden")

    def run(self):
        self.root.mainloop()