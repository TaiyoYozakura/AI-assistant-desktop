import tkinter as tk
import threading
class Overlay:
    def __init__(self, message):
        self.root = tk.Tk()
        self.root.overrideredirect(True)
        self.root.attributes('-topmost', True)
        self.root.configure(bg='#23272b')
        self.label = tk.Label(self.root, text=message, fg='#00fff7', bg='#23272b', font=('Consolas', 16))
        self.label.pack(padx=20, pady=10)
        self.root.after(3000, self.root.destroy)
        threading.Thread(target=self.show, daemon=True).start()
    def show(self):
        self.root.mainloop()
def show_overlay(message):
    Overlay(message) 