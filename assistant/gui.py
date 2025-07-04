import tkinter as tk
from tkinter import scrolledtext
from datetime import datetime
import threading

SAMPLE_COMMANDS = [
    'What\'s the weather today?',
    'Set a reminder for 5 PM',
    'Tell me a joke',
    'Open YouTube',
    'Translate hello to Spanish',
    'Play some music',
    'What\'s the news?',
    'Shutdown the system',
]

class JarvisGUI:
    def __init__(self, config):
        self.config = config
        self.root = tk.Tk()
        self.root.title(f"{config.get('assistant_name', 'JARVIS')} - Assistant")
        self.root.geometry('800x500')
        self.root.configure(bg='#181c20')
        self.root.resizable(False, False)
        self.build_layout()
        self.update_datetime()

    def build_layout(self):
        # Main frame
        main_frame = tk.Frame(self.root, bg='#181c20')
        main_frame.pack(fill='both', expand=True)

        # Left: Date, time, chatbox
        left_frame = tk.Frame(main_frame, bg='#181c20', width=500)
        left_frame.pack(side='left', fill='both', expand=True)

        # Date, time, day
        self.datetime_label = tk.Label(left_frame, text='', fg='#00fff7', bg='#181c20', font=('Consolas', 16, 'bold'))
        self.datetime_label.pack(pady=(20, 10), anchor='w', padx=20)

        # Chatbox
        self.chat_display = scrolledtext.ScrolledText(left_frame, state='disabled', height=18, bg='#23272b', fg='#00fff7', font=('Consolas', 12), wrap='word', borderwidth=0)
        self.chat_display.pack(fill='both', expand=True, padx=20, pady=(0, 10))

        # User input
        input_frame = tk.Frame(left_frame, bg='#181c20')
        input_frame.pack(fill='x', padx=20, pady=(0, 20))
        self.input_var = tk.StringVar()
        self.input_entry = tk.Entry(input_frame, textvariable=self.input_var, font=('Consolas', 13), bg='#23272b', fg='#00fff7', insertbackground='#00fff7', borderwidth=0)
        self.input_entry.pack(side='left', fill='x', expand=True)
        self.input_entry.bind('<Return>', self.on_submit)
        send_btn = tk.Button(input_frame, text='Send', font=('Consolas', 12), bg='#00fff7', fg='#181c20', command=self.on_submit)
        send_btn.pack(side='right', padx=(10, 0))
        self.input_entry.focus_set()

        # Right: Sample commands
        right_frame = tk.Frame(main_frame, bg='#23272b', width=300)
        right_frame.pack(side='right', fill='y')
        tk.Label(right_frame, text='Sample Commands', fg='#00fff7', bg='#23272b', font=('Consolas', 14, 'bold')).pack(pady=(20, 10))
        for cmd in SAMPLE_COMMANDS:
            tk.Label(right_frame, text=cmd, fg='#00fff7', bg='#23272b', font=('Consolas', 11)).pack(anchor='w', padx=20, pady=2)

    def update_datetime(self):
        now = datetime.now()
        date_str = now.strftime('%A, %d %B %Y')
        time_str = now.strftime('%I:%M:%S %p')
        self.datetime_label.config(text=f"{date_str}\n{time_str}")
        self.root.after(1000, self.update_datetime)

    def on_submit(self, event=None):
        user_input = self.input_var.get().strip()
        if not user_input:
            return
        self.display_message('User', user_input)
        self.input_var.set('')
        # Here you would call the AI backend and display the response
        self.root.after(500, lambda: self.display_message('JARVIS', f"You said: {user_input}"))

    def display_message(self, sender, message):
        self.chat_display.config(state='normal')
        self.chat_display.insert('end', f"{sender}: {message}\n")
        self.chat_display.see('end')
        self.chat_display.config(state='disabled')

    def run(self):
        self.root.mainloop()

def launch_gui(config):
    gui = JarvisGUI(config)
    gui.run() 