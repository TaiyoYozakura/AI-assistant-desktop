import ttkbootstrap as tb  # type: ignore[import]
from ttkbootstrap.constants import *  # type: ignore[import]
import tkinter as tk
from tkinter import ttk
from tkinter import scrolledtext
from datetime import datetime
import threading
import psutil
from assistant import logger, voice, tasks  # Move import to top to avoid linter error
from assistant.commands import command_parser, apps, websites, reminders, alarm, screenshot, system, media, translate, weather, wiki, focus, docs
from assistant.themes import THEMES, set_theme, get_theme
from assistant.profiles import profiles, set_user, get_user, save_profiles
from assistant.voice_settings import VOICE_SETTINGS, set_voice, set_rate, set_volume, get_settings
from assistant.resource_monitor import get_resource_usage
from assistant.accessibility import set_high_contrast, set_font_size, get_accessibility
from assistant.history import add_command, get_history
from assistant.overlay import show_overlay
from assistant.fun import tell_joke, random_quote
from assistant.context import context_manager
from assistant.nlp import parse_natural_command
from assistant.commands.code_analyzer import analyze_code_on_screen
from typing import Optional
import time
import colorsys

class JarvisGUI:
    def __init__(self, config):
        self.config = config
        self.root = tb.Window(themename="darkly")
        self.root.title('Jarvis Assistant')
        self.root.geometry('1120x630')
        self.root.attributes('-topmost', True)
        self.input_mode = 'voice'
        self.low_battery_announced = False
        self.full_battery_announced = False
        self.current_profile = None
        self.anim_canvas: Optional[tk.Canvas] = None
        self.pulse_circle: Optional[int] = None
        self.display: Optional[scrolledtext.ScrolledText] = None
        self.time_label: Optional[ttk.Label] = None
        self.battery_label: Optional[ttk.Label] = None
        self.bg_canvas: Optional[tk.Canvas] = None
        self.waveform_canvas: Optional[tk.Canvas] = None
        self.waveform_animating: bool = False
        self.progress_bar: Optional[ttk.Progressbar] = None
        self.task_listbox: Optional[tk.Listbox] = None
        self.tasks_data: list = []
        self.task_categories = ['Work', 'Personal', 'Urgent', 'Other']
        self.selected_category = tk.StringVar(value='All')
        self.task_search_var = tk.StringVar()
        self.undo_stack = []
        self.redo_stack = []
        self.sidebar_buttons = ['Tasks', 'Reminders', 'History', 'Settings', 'Fun', 'Calendar', 'Voice']
        self.dark_mode = True
        self.build_profile_selector()
        self.build_ui()
        self.animate_pulse()
        self.update_status()
        self.set_input_mode('voice')

    def build_profile_selector(self):
        # Simple profile selector at startup
        if not profiles:
            profiles['default'] = {'voice': 'default', 'rate': 200, 'volume': 1.0}
            save_profiles(profiles)
        self.profile_win = tk.Toplevel(self.root)
        self.profile_win.title('Select Profile')
        self.profile_win.geometry('300x200')
        self.profile_win.attributes('-topmost', True)
        tk.Label(self.profile_win, text='Select User Profile:', font=('Consolas', 12)).pack(pady=10)
        self.profile_var = tk.StringVar(value=list(profiles.keys())[0])
        for name in profiles:
            tk.Radiobutton(self.profile_win, text=name, variable=self.profile_var, value=name, font=('Consolas', 11)).pack(anchor='w')
        tk.Button(self.profile_win, text='Select', command=self.select_profile).pack(pady=10)
        tk.Button(self.profile_win, text='New Profile', command=self.new_profile).pack()
        self.root.wait_window(self.profile_win)

    def select_profile(self):
        set_user(self.profile_var.get())
        self.current_profile = self.profile_var.get()
        self.profile_win.destroy()

    def new_profile(self):
        win = tk.Toplevel(self.profile_win)
        win.title('New Profile')
        win.attributes('-topmost', True)
        tk.Label(win, text='Enter new profile name:', font=('Consolas', 11)).pack(pady=5)
        entry = tk.Entry(win, font=('Consolas', 11))
        entry.pack(pady=5)
        def create():
            name = entry.get().strip()
            if name and name not in profiles:
                profiles[name] = {'voice': 'default', 'rate': 200, 'volume': 1.0}
                save_profiles(profiles)
                self.profile_var.set(name)
                win.destroy()
        tk.Button(win, text='Create', command=create).pack(pady=5)

    def build_ui(self):
        # Sidebar
        self.sidebar = ttk.Frame(self.root, width=180, style='secondary.TFrame')
        self.sidebar.pack(side='left', fill='y')
        # Sidebar header/avatar
        self.avatar = ttk.Label(self.sidebar, text='🙂', font=('Segoe UI Emoji', 32), anchor='center', style='secondary.TLabel')
        self.avatar.pack(pady=(30, 10))
        self.profile_label = ttk.Label(self.sidebar, text='Profile', font=('Segoe UI', 12, 'bold'), style='secondary.TLabel')
        self.profile_label.pack(pady=(0, 20))
        # Sidebar navigation buttons
        for btn in self.sidebar_buttons:
            if btn == 'Calendar':
                ttk.Button(self.sidebar, text=btn, command=self.sync_calendar, style='info.TButton').pack(fill='x', padx=20, pady=8)
            elif btn == 'Voice':
                ttk.Button(self.sidebar, text=btn, command=self.trigger_voice_command, style='info.TButton').pack(fill='x', padx=20, pady=8)
            else:
                ttk.Button(self.sidebar, text=btn, command=getattr(self, f'show_{btn.lower()}', lambda: None), style='info.TButton').pack(fill='x', padx=20, pady=8)
        # Dark/Light mode toggle
        self.theme_toggle_btn = ttk.Button(self.sidebar, text='🌙', command=self.toggle_theme, style='info.TButton')
        self.theme_toggle_btn.pack(fill='x', padx=20, pady=8)
        # Main content frame
        self.main_frame = ttk.Frame(self.root, style='TFrame')
        self.main_frame.pack(side='left', fill='both', expand=True)
        # Header (must be created before lift)
        self.header = ttk.Label(self.main_frame, text='Jarvis Assistant', font=('Segoe UI', 22, 'bold'), anchor='center', style='info.TLabel')
        self.header.pack(pady=(20, 10))
        # Animated gradient background
        self.bg_canvas = tk.Canvas(self.main_frame, width=900, height=600, highlightthickness=0, bd=0)
        self.bg_canvas.place(x=0, y=0, relwidth=1, relheight=1)
        self.animate_background()
        # Message display area
        self.display = scrolledtext.ScrolledText(self.main_frame, state='disabled', height=20, font=('Segoe UI', 12), wrap='word', borderwidth=0)
        self.display.pack(fill='both', expand=True, padx=30, pady=10)
        # Input area
        self.input_frame = ttk.Frame(self.main_frame)
        self.input_frame.pack(fill='x', pady=(0, 20), padx=30)
        self.input_var = tk.StringVar()
        self.input_entry = ttk.Entry(self.input_frame, textvariable=self.input_var, font=('Segoe UI', 14))
        self.input_entry.pack(side='left', fill='x', expand=True)
        self.input_entry.bind('<Return>', self.on_submit)
        self.voice_btn = ttk.Button(self.input_frame, text='🎤', command=self.toggle_input_mode, style='info.TButton')
        self.voice_btn.pack(side='right', padx=(10, 0))
        self.input_entry.focus_set()
        # Theme switcher (optional, can be moved to settings)
        self.theme_var = tk.StringVar(value='darkly')
        self.theme_menu = ttk.Combobox(self.sidebar, textvariable=self.theme_var, values=tb.Style().theme_names(), state='readonly')
        self.theme_menu.pack(pady=(30, 0), padx=20, fill='x')
        self.theme_menu.bind('<<ComboboxSelected>>', self.on_theme_change)
        # Dummy canvas for animation (to avoid linter errors)
        self.anim_canvas = tk.Canvas(self.main_frame, width=1, height=1)
        self.pulse_circle = self.anim_canvas.create_oval(0, 0, 1, 1)
        # Dummy commands_display for linter
        self.commands_display = scrolledtext.ScrolledText(self.main_frame, state='disabled', height=1, width=1)
        # Status bar (time, date, battery)
        self.status_frame = ttk.Frame(self.main_frame)
        self.status_frame.pack(fill='x', pady=(10, 0))
        self.time_label = ttk.Label(self.status_frame, font=('Segoe UI', 14))
        self.time_label.pack(side='left', padx=(10, 0))
        self.battery_label = ttk.Label(self.status_frame, font=('Segoe UI', 14))
        self.battery_label.pack(side='right', padx=(0, 10))
        # Voice waveform visualizer
        self.waveform_canvas = tk.Canvas(self.main_frame, height=40, bg='#222', highlightthickness=0)
        self.waveform_canvas.pack(fill='x', padx=30, pady=(0, 10))
        # Animated loading/progress indicator
        self.progress_bar = ttk.Progressbar(self.main_frame, mode='indeterminate', style='info.Horizontal.TProgressbar')
        self.progress_bar.pack(fill='x', padx=30, pady=(0, 10))
        self.progress_bar.pack_forget()  # Hide by default
        # Task Listbox with drag-and-drop and context menu
        self.task_listbox = tk.Listbox(self.main_frame, font=('Segoe UI', 12), selectmode='browse')
        self.task_listbox.pack(fill='both', expand=True, padx=30, pady=(0, 10))
        self.task_listbox.bind('<Button-3>', self.show_task_context_menu)
        self.task_listbox.bind('<Button-1>', self.on_task_click)
        self.task_listbox.bind('<B1-Motion>', self.on_task_drag)
        self.task_listbox.bind('<ButtonRelease-1>', self.on_task_drop)
        self.drag_data = {'item': None, 'index': None}
        self.refresh_task_list()
        # Task category dropdown
        ttk.Label(self.main_frame, text='Category:', font=('Segoe UI', 11)).pack(anchor='nw', padx=30, pady=(0, 2))
        cat_menu = ttk.Combobox(self.main_frame, textvariable=self.selected_category, values=['All'] + self.task_categories, state='readonly')
        cat_menu.pack(anchor='nw', padx=30, pady=(0, 10))
        cat_menu.bind('<<ComboboxSelected>>', lambda e: self.refresh_task_list())
        # Task search bar
        search_entry = ttk.Entry(self.main_frame, textvariable=self.task_search_var, font=('Segoe UI', 11))
        search_entry.pack(anchor='nw', padx=30, pady=(0, 10), fill='x')
        search_entry.bind('<KeyRelease>', lambda e: self.refresh_task_list())
        # Undo/Redo buttons
        undo_redo_frame = ttk.Frame(self.main_frame)
        undo_redo_frame.pack(anchor='ne', padx=30, pady=(0, 10))
        ttk.Button(undo_redo_frame, text='Undo', command=self.undo_task_action, style='info.TButton').pack(side='left', padx=5)
        ttk.Button(undo_redo_frame, text='Redo', command=self.redo_task_action, style='info.TButton').pack(side='left', padx=5)
        # Raise widgets above background (after all are created)
        self.header.lift()  # type: ignore[attr-defined]
        self.display.lift()  # type: ignore[attr-defined]
        self.input_frame.lift()  # type: ignore[attr-defined]
        self.status_frame.lift()  # type: ignore[attr-defined]

    def animate_pulse(self):
        if self.anim_canvas is not None and self.pulse_circle is not None:
            # Animate the pulsing circle
            if self.pulse_growing:
                self.pulse_radius += 1
                if self.pulse_radius >= 32:
                    self.pulse_growing = False
            else:
                self.pulse_radius -= 1
                if self.pulse_radius <= 20:
                    self.pulse_growing = True
            self.anim_canvas.coords(self.pulse_circle, 60 - self.pulse_radius, 30 - self.pulse_radius, 60 + self.pulse_radius, 30 + self.pulse_radius)
            self.anim_canvas.itemconfig(self.pulse_circle, fill='#00fff7')
            self.root.after(40, self.animate_pulse)

    def load_commands(self):
        try:
            with open('commands.md', 'r', encoding='utf-8') as f:
                commands_text = f.read()
            self.commands_display.config(state='normal')
            self.commands_display.delete('1.0', 'end')
            self.commands_display.insert('end', commands_text)
            self.commands_display.config(state='disabled')
        except Exception:
            self.commands_display.config(state='normal')
            self.commands_display.delete('1.0', 'end')
            self.commands_display.insert('end', 'Could not load commands.md')
            self.commands_display.config(state='disabled')

    def update_status(self):
        now = datetime.now()
        time_str = now.strftime('%H:%M:%S')
        date_str = now.strftime('%A, %d %B %Y')
        self.time_label.config(text=f'{time_str}\n{date_str}')
        try:
            battery = psutil.sensors_battery()
            if battery:
                percent = battery.percent
                self.battery_label.config(text=f'🔋 {percent}%')
                if percent < 35 and not self.low_battery_announced:
                    show_overlay(f"Battery is at {percent}%. Please connect the charger.")
                    voice.speak(f"Warning: Battery is at {percent} percent. Please connect the charger.")
                    self.display_message('JARVIS', f'Warning: Battery is at {percent}%. Please connect the charger.')
                    self.low_battery_announced = True
                elif percent >= 35 and self.low_battery_announced:
                    self.low_battery_announced = False
                if percent == 100 and not self.full_battery_announced:
                    show_overlay("Battery is fully charged.")
                    voice.speak("Battery is fully charged.")
                    self.display_message('JARVIS', 'Battery is fully charged.')
                    self.full_battery_announced = True
                elif percent < 100 and self.full_battery_announced:
                    self.full_battery_announced = False
            else:
                self.battery_label.config(text='')
        except Exception:
            self.battery_label.config(text='')
        # System resource monitoring
        usage = get_resource_usage()
        if hasattr(self, 'resource_label'):
            self.resource_label.config(text=f"CPU: {usage['cpu']}%  RAM: {usage['ram']}%  Net: {usage['net_sent']//1024}KB↑/{usage['net_recv']//1024}KB↓")
        else:
            self.resource_label = tk.Label(self.status_frame, font=('Consolas', 11), fg='#00fff7', bg='#181c20')
            self.resource_label.pack(side='bottom', fill='x')
        self.root.after(1000, self.update_status)

    def set_input_mode(self, mode):
        self.input_mode = mode
        if mode == 'voice':
            self.input_entry.config(state='disabled')
            self.voice_btn.config(text='⌨️')
            self.start_waveform()
            threading.Thread(target=self.listen_voice, daemon=True).start()
        else:
            self.input_entry.config(state='normal')
            self.voice_btn.config(text='🎤')
            self.input_entry.focus_set()
            self.stop_waveform()

    def toggle_input_mode(self):
        if self.input_mode == 'text':
            self.set_input_mode('voice')
        else:
            self.set_input_mode('text')

    def listen_voice(self):
        self.display_message('JARVIS', 'Listening for voice command...')
        command = voice.listen_command()
        if command:
            self.display_message('User', command)
            self.handle_command(command)
        self.set_input_mode('text')

    def on_submit(self, event=None):
        command = self.input_var.get().strip()
        if not command:
            return
        self.display_message('User', command)
        self.input_var.set('')
        self.handle_command(command)

    def display_message(self, sender, message):
        if self.display is not None:
            self.display.config(state='normal')  # type: ignore[attr-defined]
            self.display.insert('end', f'{sender}: {message}\n')  # type: ignore[attr-defined]
            self.display.see('end')  # type: ignore[attr-defined]
            self.display.config(state='disabled')  # type: ignore[attr-defined]

    def handle_command(self, command):
        # Use NLP for natural language expansion
        parsed = parse_natural_command(command)
        add_command(parsed)
        context_manager.update(parsed)
        action, args = command_parser.parse_command(parsed)
        try:
            if action == 'analyze_code_on_screen':
                # Prompt for Claude API key if not set
                api_key = getattr(self, 'claude_api_key', None)
                if not api_key:
                    from tkinter.simpledialog import askstring
                    api_key = askstring('Claude API Key', 'Enter your Claude API key:')
                    self.claude_api_key = api_key
                def gui_callback(result):
                    self.display_message('JARVIS', result)
                result = analyze_code_on_screen(api_key, gui_callback=gui_callback)
                self.display_message('JARVIS', result)
            elif action == 'open_app':
                if len(args) >= 1:
                    apps.open_app(args[0])
                    self.display_message('JARVIS', f'Opened {args[0]}')
                else:
                    self.display_message('JARVIS', 'Please specify the app to open.')
            elif action == 'close_app':
                if len(args) >= 1:
                    apps.close_app(args[0])
                    self.display_message('JARVIS', f'Closed {args[0]}')
                else:
                    self.display_message('JARVIS', 'Please specify the app to close.')
            elif action == 'open_website':
                if len(args) >= 1:
                    websites.open_website(args[0])
                    self.display_message('JARVIS', f'Opened {args[0]}')
                else:
                    self.display_message('JARVIS', 'Please specify the website to open.')
            elif action == 'add_task':
                if len(args) >= 1:
                    tasks.add_task(self.config, args[0])
                    self.display_message('JARVIS', f'Task added: {args[0]}')
                else:
                    self.display_message('JARVIS', 'Please specify the task to add.')
            elif action == 'show_tasks':
                tasks_list = tasks.show_tasks(self.config)
                self.display_message('JARVIS', f'Tasks: {tasks_list}')
            elif action == 'clear_tasks':
                tasks.clear_tasks(self.config)
                self.display_message('JARVIS', 'All tasks cleared.')
            elif action == 'add_reminder':
                if len(args) >= 1:
                    reminders.add_reminder(self.config, args[0])
                    self.display_message('JARVIS', f'Reminder added: {args[0]}')
                else:
                    self.display_message('JARVIS', 'Please specify the reminder to add.')
            elif action == 'show_reminders':
                reminders_list = reminders.show_reminders(self.config)
                self.display_message('JARVIS', f'Reminders: {reminders_list}')
            elif action == 'clear_reminders':
                reminders.clear_reminders(self.config)
                self.display_message('JARVIS', 'All reminders cleared.')
            elif action == 'set_alarm':
                if len(args) >= 2:
                    alarm.set_alarm(args[0], args[1])
                    self.display_message('JARVIS', f'Alarm set for {args[0]}: {args[1]}')
                else:
                    self.display_message('JARVIS', 'Please specify both time and label for the alarm.')
            elif action == 'take_screenshot':
                screenshot.take_screenshot()
                self.display_message('JARVIS', 'Screenshot taken.')
            elif action == 'shutdown':
                system.shutdown()
                self.display_message('JARVIS', 'System shutting down.')
            elif action == 'restart':
                system.restart()
                self.display_message('JARVIS', 'System restarting.')
            elif action == 'sleep':
                system.sleep()
                self.display_message('JARVIS', 'System sleeping.')
            elif action == 'reload_graphics_driver':
                system.reload_graphics_driver()
                self.display_message('JARVIS', 'Reloading graphics driver.')
            elif action == 'translate_text':
                if len(args) >= 2:
                    result = translate.translate_text(args[0], args[1])
                    self.display_message('JARVIS', f'Translation: {result}')
                else:
                    self.display_message('JARVIS', 'Please specify the text and target language.')
            elif action == 'get_weather':
                if len(args) >= 1:
                    weather.get_weather(args[0])
                    self.display_message('JARVIS', f'Weather for {args[0]} requested.')
                else:
                    self.display_message('JARVIS', 'Please specify the city for weather.')
            elif action == 'get_news':
                if len(args) >= 1:
                    weather.get_news(args[0])
                    self.display_message('JARVIS', f'News ({args[0]}) requested.')
                else:
                    weather.get_news('technology')
                    self.display_message('JARVIS', 'Technology news requested.')
            elif action == 'search_wikipedia':
                if len(args) >= 1:
                    wiki.search_wikipedia(args[0])
                    self.display_message('JARVIS', f'Wikipedia search: {args[0]}')
                else:
                    self.display_message('JARVIS', 'Please specify the search term for Wikipedia.')
            elif action == 'block_sites':
                focus.block_sites()
                self.display_message('JARVIS', 'Focus mode enabled.')
            elif action == 'unblock_sites':
                focus.unblock_sites()
                self.display_message('JARVIS', 'Focus mode disabled.')
            elif action == 'play_audio':
                if len(args) >= 1:
                    media.play_audio(args[0])
                    self.display_message('JARVIS', f'Playing audio: {args[0]}')
                else:
                    self.display_message('JARVIS', 'Please specify what to play.')
            elif action == 'open_docs':
                docs.open_docs()
                self.display_message('JARVIS', 'User guide opened.')
            elif action == 'open_commands':
                docs.open_commands()
                self.display_message('JARVIS', 'Command list opened.')
            elif action == 'change_name':
                if len(args) >= 1:
                    self.display_message('JARVIS', 'Name change requested.')
                else:
                    self.display_message('JARVIS', 'Please specify the new name.')
            elif action == 'change_hotword':
                if len(args) >= 1:
                    self.display_message('JARVIS', 'Hotword change requested.')
                else:
                    self.display_message('JARVIS', 'Please specify the new hotword.')
            elif action == 'change_password':
                if len(args) >= 1:
                    self.display_message('JARVIS', 'Password change requested.')
                else:
                    self.display_message('JARVIS', 'Please specify the new password.')
            elif action == 'goto_sleep':
                self.display_message('JARVIS', 'Going to sleep mode.')
            elif action == 'shutdown_cmd':
                self.display_message('JARVIS', 'Shutting down assistant.')
                self.root.destroy()
            else:
                self.display_message('JARVIS', "Sorry, I didn't understand that command.")
        except Exception as e:
            logger.error(f"Error handling command '{command}': {e}")
            self.display_message('JARVIS', f"Error: {e}")

    def on_theme_change(self, event=None):
        theme = self.theme_var.get()
        self.root.style.theme_use(theme)

    def open_settings(self):
        pass

    def show_history(self):
        pass

    def show_fun(self):
        pass

    def show_tasks(self):
        pass

    def show_reminders(self):
        pass

    def animate_background(self):
        if self.bg_canvas is None:
            return
        # Simple animated vertical gradient
        t = time.time() % 10
        for i in range(0, 630, 4):
            hue = (t/10 + i/700) % 1.0
            r, g, b = [int(x*255) for x in colorsys.hsv_to_rgb(hue, 0.3, 0.15 + 0.15*(i/630))]
            color = f'#{r:02x}{g:02x}{b:02x}'
            self.bg_canvas.create_rectangle(0, i, 1120, i+4, outline=color, fill=color)
        self.bg_canvas.after(50, self.animate_background)
        self.bg_canvas.delete('all')

    def start_waveform(self):
        self.waveform_animating = True
        self.animate_waveform()
    def stop_waveform(self):
        self.waveform_animating = False
        if self.waveform_canvas:
            self.waveform_canvas.delete('all')
    def animate_waveform(self):
        if not self.waveform_animating or not self.waveform_canvas:
            return
        import random
        self.waveform_canvas.delete('all')
        width = self.waveform_canvas.winfo_width()
        height = self.waveform_canvas.winfo_height()
        bars = 32
        bar_width = width // bars
        for i in range(bars):
            bar_height = random.randint(8, height-8)
            x0 = i * bar_width + 2
            y0 = height//2 - bar_height//2
            x1 = x0 + bar_width - 4
            y1 = y0 + bar_height
            self.waveform_canvas.create_rectangle(x0, y0, x1, y1, fill='#00fff7', outline='')
        self.waveform_canvas.after(60, self.animate_waveform)

    def show_loading(self):
        if self.progress_bar:
            self.progress_bar.pack(fill='x', padx=30, pady=(0, 10))
            self.progress_bar.start(10)
    def hide_loading(self):
        if self.progress_bar:
            self.progress_bar.stop()
            self.progress_bar.pack_forget()

    def run(self):
        self.root.mainloop()

    def refresh_task_list(self):
        if self.task_listbox is not None:
            self.task_listbox.delete(0, 'end')
        self.tasks_data = self.get_tasks() or []
        # Filter by category
        cat = self.selected_category.get()
        filtered = [t for t in self.tasks_data if cat == 'All' or f'[{cat}]' in t]
        # Filter by search
        search = self.task_search_var.get().lower()
        filtered = [t for t in filtered if search in t.lower()]
        if self.task_listbox is not None:
            for task in filtered:
                self.task_listbox.insert('end', task)

    def get_tasks(self):
        # Replace with actual tasks module integration
        try:
            from assistant.commands import tasks
            return tasks.show_tasks(self.config) or []
        except Exception:
            return []

    def show_task_context_menu(self, event):
        if self.task_listbox is None:
            return
        menu = tk.Menu(self.root, tearoff=0)
        menu.add_command(label='Edit', command=lambda: self.edit_task(event))
        menu.add_command(label='Delete', command=lambda: self.delete_task(event))
        menu.add_command(label='Mark as Done', command=lambda: self.mark_task_done(event))
        menu.tk_popup(event.x_root, event.y_root)

    def edit_task(self, event):
        if self.task_listbox is None:
            return
        idx = self.task_listbox.nearest(event.y)
        task = self.task_listbox.get(idx)
        edit_win = tk.Toplevel(self.root)
        edit_win.title('Edit Task')
        edit_win.geometry('350x200')
        tk.Label(edit_win, text='Task:', font=('Segoe UI', 11)).pack(pady=5)
        entry = ttk.Entry(edit_win, font=('Segoe UI', 11))
        entry.insert(0, task)
        entry.pack(pady=5)
        tk.Label(edit_win, text='Category:', font=('Segoe UI', 11)).pack(pady=5)
        cat_var = tk.StringVar(value=self.task_categories[0])
        cat_menu = ttk.Combobox(edit_win, textvariable=cat_var, values=self.task_categories, state='readonly')
        cat_menu.pack(pady=5)
        tk.Label(edit_win, text='Due Date:', font=('Segoe UI', 11)).pack(pady=5)
        due_var = tk.StringVar()
        due_entry = ttk.Entry(edit_win, textvariable=due_var, font=('Segoe UI', 11))
        due_entry.pack(pady=5)
        def save_edit():
            new_task = entry.get()
            cat = cat_var.get()
            due = due_var.get()
            self.tasks_data[idx] = f'{new_task} [{cat}] [Due: {due}]'
            self.refresh_task_list()
            self.show_notification('Task edited')
            edit_win.destroy()
        ttk.Button(edit_win, text='Save', command=save_edit).pack(pady=10)

    def delete_task(self, event):
        if self.task_listbox is None:
            return
        idx = self.task_listbox.nearest(event.y)
        task = self.task_listbox.get(idx)
        self.task_listbox.delete(idx)
        del self.tasks_data[idx]
        # Update in tasks module as needed
        self.show_notification('Task deleted')

    def mark_task_done(self, event):
        if self.task_listbox is None:
            return
        idx = self.task_listbox.nearest(event.y)
        task = self.task_listbox.get(idx)
        self.tasks_data[idx] = f'[Done] {task}'
        self.refresh_task_list()
        self.animate_task_completion(idx)
        self.show_notification('Task marked as done')

    def animate_task_completion(self, idx):
        # Simple highlight animation
        if self.task_listbox is None:
            return
        for i in range(3):
            self.task_listbox.itemconfig(idx, bg='#00ff99')
            self.task_listbox.update()
            self.root.after(100, lambda: None)
            self.task_listbox.itemconfig(idx, bg='white')
            self.task_listbox.update()
            self.root.after(100, lambda: None)

    def on_task_click(self, event):
        if self.task_listbox is None:
            return
        if event.type == '2':  # Double-click
            idx = self.task_listbox.nearest(event.y)
            task = self.task_listbox.get(idx)
            self.open_task_details_panel(task)
        else:
            self.drag_data['item'] = self.task_listbox.get(event.y) if self.task_listbox.size() > 0 else None
            self.drag_data['index'] = event.y

    def on_task_drag(self, event):
        if self.task_listbox is None:
            return
        idx = self.task_listbox.nearest(event.y)
        item = self.drag_data.get('item')
        index = self.drag_data.get('index')
        if (
            item is not None and isinstance(item, str) and
            index is not None and isinstance(index, int) and
            idx != index
        ):
            self.task_listbox.delete(index)
            self.task_listbox.insert(idx, item)
            self.drag_data['index'] = idx

    def on_task_drop(self, event):
        if self.task_listbox is None:
            return
        # Persist new order if needed
        self.show_notification('Task reordered')

    def open_task_details_panel(self, task):
        win = tk.Toplevel(self.root)
        win.title('Task Details')
        win.geometry('400x300')
        tk.Label(win, text='Task Details', font=('Segoe UI', 14, 'bold')).pack(pady=10)
        tk.Label(win, text=task, font=('Segoe UI', 12)).pack(pady=10)
        tk.Label(win, text='Notes:', font=('Segoe UI', 11)).pack(pady=5)
        notes = tk.Text(win, height=5, font=('Segoe UI', 11))
        notes.pack(pady=5)
        tk.Label(win, text='Subtasks:', font=('Segoe UI', 11)).pack(pady=5)
        subtasks = tk.Text(win, height=3, font=('Segoe UI', 11))
        subtasks.pack(pady=5)
        ttk.Button(win, text='Close', command=win.destroy).pack(pady=10)

    def undo_task_action(self):
        if self.undo_stack:
            self.redo_stack.append(self.tasks_data[:])
            self.tasks_data = self.undo_stack.pop()
            self.refresh_task_list()
            self.show_notification('Undo')

    def redo_task_action(self):
        if self.redo_stack:
            self.undo_stack.append(self.tasks_data[:])
            self.tasks_data = self.redo_stack.pop()
            self.refresh_task_list()
            self.show_notification('Redo')

    def sync_calendar(self):
        self.show_notification('Calendar sync not implemented (stub)')

    def trigger_voice_command(self):
        self.show_notification('Voice command (stub)')

    def toggle_theme(self):
        self.dark_mode = not self.dark_mode
        theme = 'darkly' if self.dark_mode else 'flatly'
        self.root.style.theme_use(theme)
        self.theme_toggle_btn.config(text='🌙' if self.dark_mode else '☀️')

    def show_notification(self, message):
        # Simple notification stub (can be improved)
        import tkinter.messagebox
        tkinter.messagebox.showinfo('Notification', message)

def launch_gui(config):
    gui = JarvisGUI(config)
    gui.run() 