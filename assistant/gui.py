import tkinter as tk
from tkinter import scrolledtext
from datetime import datetime
import threading
import psutil
from assistant import logger, voice
from assistant.commands import command_parser, apps, websites, tasks, reminders, alarm, screenshot, system, media, translate, weather, wiki, focus, docs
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

class JarvisGUI:
    def __init__(self, config):
        self.config = config
        self.root = tk.Tk()
        self.root.title(config['assistant_name'] + ' - JARVIS')
        self.root.configure(bg='#181c20')
        self.root.geometry('900x650')
        self.input_mode = 'voice'  # Start in voice mode
        self.low_battery_announced = False
        self.full_battery_announced = False
        self.current_profile = None
        self.build_profile_selector()
        self.build_ui()
        self.apply_theme()
        self.update_status()
        self.animate_pulse()
        self.set_input_mode('voice')

    def build_profile_selector(self):
        # Simple profile selector at startup
        if not profiles:
            profiles['default'] = {'voice': 'default', 'rate': 200, 'volume': 1.0}
            save_profiles(profiles)
        self.profile_win = tk.Toplevel(self.root)
        self.profile_win.title('Select Profile')
        self.profile_win.geometry('300x200')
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
        # Main split frame
        self.main_frame = tk.Frame(self.root, bg='#181c20')
        self.main_frame.pack(fill='both', expand=True)

        # Left: Status, display, input
        self.left_frame = tk.Frame(self.main_frame, bg='#181c20')
        self.left_frame.pack(side='left', fill='both', expand=True)

        # Theme switcher
        self.theme_var = tk.StringVar(value='default')
        self.theme_menu = tk.OptionMenu(self.left_frame, self.theme_var, *THEMES.keys(), command=self.on_theme_change)
        self.theme_menu.config(font=('Consolas', 10), bg='#23272b', fg='#00fff7', activebackground='#00fff7', activeforeground='#23272b')
        self.theme_menu.pack(pady=(10, 0))

        # Jarvis animation (pulsing circle)
        self.anim_canvas = tk.Canvas(self.left_frame, width=120, height=60, bg='#181c20', highlightthickness=0)
        self.anim_canvas.pack(pady=(10, 0))
        self.pulse_radius = 20
        self.pulse_growing = True
        self.pulse_circle = self.anim_canvas.create_oval(60 - self.pulse_radius, 30 - self.pulse_radius, 60 + self.pulse_radius, 30 + self.pulse_radius, fill='#00fff7', outline='')

        # Status bar (time, date, battery)
        self.status_frame = tk.Frame(self.left_frame, bg='#181c20')
        self.status_frame.pack(fill='x', pady=(10, 0))
        self.time_label = tk.Label(self.status_frame, fg='#00fff7', bg='#181c20', font=('Consolas', 14))
        self.time_label.pack(side='left', padx=(10, 0))
        self.battery_label = tk.Label(self.status_frame, fg='#00fff7', bg='#181c20', font=('Consolas', 14))
        self.battery_label.pack(side='right', padx=(0, 10))

        # Message display area
        self.display = scrolledtext.ScrolledText(self.left_frame, state='disabled', height=25, bg='#23272b', fg='#00fff7', font=('Consolas', 12), wrap='word', borderwidth=0)
        self.display.pack(fill='both', expand=True, padx=10, pady=10)

        # Input area
        self.input_frame = tk.Frame(self.left_frame, bg='#181c20')
        self.input_frame.pack(fill='x', pady=(0, 10))
        self.input_var = tk.StringVar()
        self.input_entry = tk.Entry(self.input_frame, textvariable=self.input_var, font=('Consolas', 14), bg='#23272b', fg='#00fff7', insertbackground='#00fff7', borderwidth=0)
        self.input_entry.pack(side='left', fill='x', expand=True, padx=(10, 0))
        self.input_entry.bind('<Return>', self.on_submit)
        self.voice_btn = tk.Button(self.input_frame, text='🎤', font=('Consolas', 14), bg='#23272b', fg='#00fff7', command=self.toggle_input_mode, borderwidth=0, activebackground='#00fff7', activeforeground='#23272b')
        self.voice_btn.pack(side='right', padx=(5, 10))
        self.input_entry.focus_set()

        # Right: Sample commands
        self.right_frame = tk.Frame(self.main_frame, bg='#181c20', width=350)
        self.right_frame.pack(side='right', fill='y')
        self.commands_label = tk.Label(self.right_frame, text='Sample Commands', fg='#00fff7', bg='#181c20', font=('Consolas', 14, 'bold'))
        self.commands_label.pack(pady=(10, 0))
        self.commands_display = scrolledtext.ScrolledText(self.right_frame, state='disabled', height=40, width=40, bg='#23272b', fg='#00fff7', font=('Consolas', 11), wrap='word', borderwidth=0)
        self.commands_display.pack(fill='both', expand=True, padx=10, pady=10)
        self.load_commands()

        # Add settings, history, fun buttons
        self.settings_btn = tk.Button(self.left_frame, text='⚙️', font=('Consolas', 14), command=self.open_settings, borderwidth=0)
        self.settings_btn.pack(pady=(0, 5))
        self.history_btn = tk.Button(self.left_frame, text='📜', font=('Consolas', 14), command=self.show_history, borderwidth=0)
        self.history_btn.pack(pady=(0, 5))
        self.fun_btn = tk.Button(self.left_frame, text='🤖', font=('Consolas', 14), command=self.show_fun, borderwidth=0)
        self.fun_btn.pack(pady=(0, 5))

    def animate_pulse(self):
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
            threading.Thread(target=self.listen_voice, daemon=True).start()
        else:
            self.input_entry.config(state='normal')
            self.voice_btn.config(text='🎤')
            self.input_entry.focus_set()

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
        self.display.config(state='normal')
        self.display.insert('end', f'{sender}: {message}\n')
        self.display.see('end')
        self.display.config(state='disabled')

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

    def on_theme_change(self, theme_name):
        set_theme(theme_name)
        self.apply_theme()

    def apply_theme(self):
        theme = get_theme()
        # Main window and frames
        self.root.configure(bg=theme['bg'])
        self.main_frame.configure(bg=theme['bg'])
        self.left_frame.configure(bg=theme['bg'])
        self.right_frame.configure(bg=theme['bg'])
        # Theme menu
        self.theme_menu.config(bg=theme['accent'], fg=theme['fg'], activebackground=theme['fg'], activeforeground=theme['accent'])
        # Animation
        self.anim_canvas.config(bg=theme['bg'])
        self.anim_canvas.itemconfig(self.pulse_circle, fill=theme['fg'])
        # Status
        self.status_frame.configure(bg=theme['bg'])
        self.time_label.config(bg=theme['bg'], fg=theme['fg'])
        self.battery_label.config(bg=theme['bg'], fg=theme['fg'])
        # Display
        self.display.config(bg=theme['accent'], fg=theme['fg'])
        # Input
        self.input_frame.configure(bg=theme['bg'])
        self.input_entry.config(bg=theme['accent'], fg=theme['fg'], insertbackground=theme['fg'])
        self.voice_btn.config(bg=theme['accent'], fg=theme['fg'], activebackground=theme['fg'], activeforeground=theme['accent'])
        # Commands panel
        self.commands_label.config(bg=theme['bg'], fg=theme['fg'])
        self.commands_display.config(bg=theme['accent'], fg=theme['fg'])

    def open_settings(self):
        win = tk.Toplevel(self.root)
        win.title('Settings')
        win.geometry('350x350')
        # Voice settings
        tk.Label(win, text='Voice:', font=('Consolas', 12)).pack()
        voice_entry = tk.Entry(win, font=('Consolas', 11))
        voice_entry.insert(0, get_user().get('voice', 'default'))
        voice_entry.pack()
        tk.Label(win, text='Rate:', font=('Consolas', 12)).pack()
        rate_entry = tk.Entry(win, font=('Consolas', 11))
        rate_entry.insert(0, str(get_user().get('rate', 200)))
        rate_entry.pack()
        tk.Label(win, text='Volume:', font=('Consolas', 12)).pack()
        volume_entry = tk.Entry(win, font=('Consolas', 11))
        volume_entry.insert(0, str(get_user().get('volume', 1.0)))
        volume_entry.pack()
        # Accessibility
        tk.Label(win, text='Font Size:', font=('Consolas', 12)).pack()
        font_entry = tk.Entry(win, font=('Consolas', 11))
        font_entry.insert(0, str(get_accessibility()['font_size']))
        font_entry.pack()
        high_contrast_var = tk.BooleanVar(value=get_accessibility()['high_contrast'])
        tk.Checkbutton(win, text='High Contrast', variable=high_contrast_var, font=('Consolas', 11)).pack()
        def save():
            v = voice_entry.get()
            r = int(rate_entry.get())
            vol = float(volume_entry.get())
            fs = int(font_entry.get())
            hc = high_contrast_var.get()
            profiles[self.current_profile]['voice'] = v
            profiles[self.current_profile]['rate'] = r
            profiles[self.current_profile]['volume'] = vol
            save_profiles(profiles)
            set_font_size(fs)
            set_high_contrast(hc)
            win.destroy()
            self.apply_theme()
        tk.Button(win, text='Save', command=save).pack(pady=10)

    def show_history(self):
        win = tk.Toplevel(self.root)
        win.title('Command History')
        win.geometry('400x400')
        history = get_history()
        txt = scrolledtext.ScrolledText(win, state='normal', font=('Consolas', 11))
        txt.pack(fill='both', expand=True)
        txt.insert('end', '\n'.join(history))
        txt.config(state='disabled')

    def show_fun(self):
        win = tk.Toplevel(self.root)
        win.title('Fun')
        win.geometry('350x200')
        joke = tell_joke()
        quote = random_quote()
        tk.Label(win, text='Joke:', font=('Consolas', 12)).pack()
        tk.Label(win, text=joke, font=('Consolas', 11)).pack()
        tk.Label(win, text='Quote:', font=('Consolas', 12)).pack()
        tk.Label(win, text=quote, font=('Consolas', 11)).pack()

    def run(self):
        self.root.mainloop()

def launch_gui(config):
    gui = JarvisGUI(config)
    gui.run() 