"""
A freehand drawing pad on a tkinter canvas. Pick a color, drag to paint, and
adjust the brush with the slider. The eraser is just painting in white, and you
can save your artwork to a PostScript file when you're done.
"""
import tkinter as tk
from tkinter import colorchooser, filedialog


class PaintApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Paint App")
        self.geometry("900x600")

        self.color = "#000000"
        self.brush_size = 4
        self.last = None

        toolbar = tk.Frame(self, bg="#e0e0e0", padx=6, pady=6)
        toolbar.pack(fill="x")

        tk.Button(toolbar, text="🎨 Color", command=self.pick_color).pack(side="left", padx=4)
        tk.Button(toolbar, text="🧽 Eraser", command=self.use_eraser).pack(side="left", padx=4)
        tk.Button(toolbar, text="🗑 Clear", command=lambda: self.canvas.delete("all")).pack(side="left", padx=4)
        tk.Button(toolbar, text="💾 Save", command=self.save).pack(side="left", padx=4)

        tk.Label(toolbar, text="Brush:", bg="#e0e0e0").pack(side="left", padx=(16, 2))
        self.size_slider = tk.Scale(toolbar, from_=1, to=40, orient="horizontal",
                                    bg="#e0e0e0", command=lambda v: self.set_size(int(v)))
        self.size_slider.set(self.brush_size)
        self.size_slider.pack(side="left")

        self.canvas = tk.Canvas(self, bg="white", cursor="crosshair")
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Button-1>", self.start_stroke)
        self.canvas.bind("<B1-Motion>", self.draw)
        self.canvas.bind("<ButtonRelease-1>", lambda e: setattr(self, "last", None))

    def pick_color(self):
        chosen = colorchooser.askcolor(color=self.color)[1]
        if chosen:
            self.color = chosen

    def use_eraser(self):
        self.color = "white"

    def set_size(self, size):
        self.brush_size = size

    def start_stroke(self, event):
        self.last = (event.x, event.y)

    def draw(self, event):
        if self.last:
            self.canvas.create_line(*self.last, event.x, event.y,
                                    fill=self.color, width=self.brush_size,
                                    capstyle="round", smooth=True)
        self.last = (event.x, event.y)

    def save(self):
        path = filedialog.asksaveasfilename(defaultextension=".ps",
                                            filetypes=[("PostScript", "*.ps")])
        if path:
            self.canvas.postscript(file=path)


if __name__ == "__main__":
    PaintApp().mainloop()
