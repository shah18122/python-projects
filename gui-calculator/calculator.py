"""
A desktop calculator with a dark theme, built on tkinter. You can click the
buttons or just type — number keys, operators, Enter to evaluate, Backspace to
delete, and Escape to clear all work as you'd expect.
"""
import tkinter as tk

BG, BTN, OP, TXT = "#1e1e2e", "#313244", "#89b4fa", "#cdd6f4"


class Calculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Calculator")
        self.configure(bg=BG)
        self.resizable(False, False)
        self.expression = ""

        self.display = tk.Entry(self, font=("Helvetica", 24), bd=0, bg=BG, fg=TXT,
                                justify="right", insertbackground=TXT)
        self.display.grid(row=0, column=0, columnspan=4, sticky="nsew",
                          padx=12, pady=(16, 8), ipady=10)

        buttons = [
            ("C", 1, 0), ("(", 1, 1), (")", 1, 2), ("/", 1, 3),
            ("7", 2, 0), ("8", 2, 1), ("9", 2, 2), ("*", 2, 3),
            ("4", 3, 0), ("5", 3, 1), ("6", 3, 2), ("-", 3, 3),
            ("1", 4, 0), ("2", 4, 1), ("3", 4, 2), ("+", 4, 3),
            ("0", 5, 0), (".", 5, 1), ("⌫", 5, 2), ("=", 5, 3),
        ]
        for text, row, col in buttons:
            color = OP if text in "C()/*-+=⌫" else BTN
            tk.Button(self, text=text, font=("Helvetica", 16), bd=0, bg=color,
                      fg=BG if color == OP else TXT, activebackground=TXT,
                      command=lambda t=text: self.press(t)
                      ).grid(row=row, column=col, sticky="nsew", padx=4, pady=4,
                             ipadx=14, ipady=12)

        self.bind("<Key>", self.on_key)

    def press(self, key):
        if key == "C":
            self.expression = ""
        elif key == "⌫":
            self.expression = self.expression[:-1]
        elif key == "=":
            self.evaluate()
            return
        else:
            self.expression += key
        self.refresh()

    def evaluate(self):
        try:
            # Guard eval() by whitelisting characters — only math symbols allowed through
            if self.expression and all(c in "0123456789.+-*/() " for c in self.expression):
                self.expression = str(round(eval(self.expression), 10))
            else:
                self.expression = ""
        except (SyntaxError, ZeroDivisionError):
            self.expression = "Error"
        self.refresh()
        if self.expression == "Error":
            self.expression = ""

    def on_key(self, event):
        if event.char in "0123456789.+-*/()":
            self.press(event.char)
        elif event.keysym == "Return":
            self.evaluate()
        elif event.keysym == "BackSpace":
            self.press("⌫")
        elif event.keysym == "Escape":
            self.press("C")

    def refresh(self):
        self.display.delete(0, tk.END)
        self.display.insert(0, self.expression)


if __name__ == "__main__":
    Calculator().mainloop()
