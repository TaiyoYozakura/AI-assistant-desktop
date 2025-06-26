"""
GUI Components for Jarvis AI
Iron Man-inspired interface with animations and visual effects
"""

import tkinter as tk
from tkinter import ttk, scrolledtext
import math
import threading
import time
from datetime import datetime
from PIL import Image, ImageTk
import os

class JarvisGUI:
    def __init__(self, root, jarvis_ai):
        self.root = root
        self.jarvis = jarvis_ai
        
        # Colors - Iron Man theme
        self.colors = {
            'bg': '#000000',
            'primary': '#00BFFF',    # Deep sky blue
            'secondary': '#1E90FF',  # Dodger blue
            'accent': '#00CED1',     # Dark turquoise
            'text': '#FFFFFF',
            'text_secondary': '#B0C4DE',
            'danger': '#FF4500',
            'success': '#32CD32',
            'warning': '#FFD700'
        }
        
        # Animation variables
        self.animation_running = False
        self.pulse_value = 0
        self.listening_animation = False
        self.arc_angle = 0
        
        # Load background image
        self.background_image = None
        self.load_background_image()
        
        # Initialize GUI
        self.setup_styles()
        self.create_widgets()
        self.setup_callbacks()
        
        # Start animations
        self.start_animations()
    
    def load_background_image(self):
        """Load and prepare the Iron Man interface background image"""
        try:
            bg_path = os.path.join("assets", "jarvis_bg.jpg")
            if os.path.exists(bg_path):
                # Load and resize image
                image = Image.open(bg_path)
                # Resize to fit window while maintaining aspect ratio
                image = image.resize((1200, 800), Image.Resampling.LANCZOS)
                self.background_image = ImageTk.PhotoImage(image)
                print("Background image loaded successfully")
            else:
                print("Background image not found, using default visualization")
        except Exception as e:
            print(f"Error loading background image: {e}")
            self.background_image = None
    
    def setup_styles(self):
        """Setup custom styles for the application"""
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Configure styles
        self.style.configure('Jarvis.TFrame', background=self.colors['bg'])
        self.style.configure('Jarvis.TLabel', 
                           background=self.colors['bg'], 
                           foreground=self.colors['text'],
                           font=('Arial', 10))
        self.style.configure('JarvisTitle.TLabel',
                           background=self.colors['bg'],
                           foreground=self.colors['primary'],
                           font=('Arial', 16, 'bold'))
        self.style.configure('JarvisButton.TButton',
                           background=self.colors['primary'],
                           foreground=self.colors['bg'],
                           font=('Arial', 10, 'bold'))
    
    def create_widgets(self):
        """Create and arrange GUI widgets"""
        # Main container
        self.main_frame = ttk.Frame(self.root, style='Jarvis.TFrame')
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Title section
        self.create_title_section()
        
        # Voice visualization
        self.create_voice_visualization()
        
        # Status and controls
        self.create_status_section()
        
        # Conversation area
        self.create_conversation_area()
        
        # Input section
        self.create_input_section()
        
        # Control buttons
        self.create_control_buttons()
    
    def create_title_section(self):
        """Create title and header section"""
        title_frame = ttk.Frame(self.main_frame, style='Jarvis.TFrame')
        title_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Main title
        title_label = ttk.Label(title_frame, 
                               text="J.A.R.V.I.S",
                               style='JarvisTitle.TLabel')
        title_label.pack(side=tk.TOP)
        
        # Subtitle
        subtitle_label = ttk.Label(title_frame,
                                 text="Just A Rather Very Intelligent System",
                                 style='Jarvis.TLabel')
        subtitle_label.pack(side=tk.TOP)
        
        # Status indicator
        self.status_label = ttk.Label(title_frame,
                                    text="Initializing...",
                                    style='Jarvis.TLabel')
        self.status_label.pack(side=tk.TOP, pady=(10, 0))
    
    def create_voice_visualization(self):
        """Create voice visualization canvas with Iron Man interface"""
        viz_frame = ttk.Frame(self.main_frame, style='Jarvis.TFrame')
        viz_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Canvas for voice visualization
        self.viz_canvas = tk.Canvas(viz_frame, 
                                  width=600, 
                                  height=400,
                                  bg=self.colors['bg'],
                                  highlightthickness=0)
        self.viz_canvas.pack(side=tk.TOP)
        
        # Add background image if available
        if self.background_image:
            self.bg_image_id = self.viz_canvas.create_image(300, 200, image=self.background_image)
            # Make background semi-transparent by adding overlay
            self.viz_canvas.create_rectangle(0, 0, 600, 400, fill=self.colors['bg'], stipple='gray50')
        
        # Initialize visualization elements
        self.viz_elements = []
        self.create_visualization_elements()
    
    def create_visualization_elements(self):
        """Create elements for voice visualization with Iron Man style"""
        center_x, center_y = 300, 200
        
        # Create multiple orbital rings
        self.orbital_elements = []
        
        # Inner ring - 8 elements
        for i in range(8):
            angle = (i * 45) * math.pi / 180
            x = center_x + 80 * math.cos(angle)
            y = center_y + 80 * math.sin(angle)
            
            circle = self.viz_canvas.create_oval(x-4, y-4, x+4, y+4,
                                               fill=self.colors['primary'],
                                               outline=self.colors['secondary'],
                                               width=2)
            self.orbital_elements.append({'element': circle, 'ring': 1, 'index': i})
        
        # Middle ring - 12 elements
        for i in range(12):
            angle = (i * 30) * math.pi / 180
            x = center_x + 120 * math.cos(angle)
            y = center_y + 120 * math.sin(angle)
            
            circle = self.viz_canvas.create_oval(x-3, y-3, x+3, y+3,
                                               fill=self.colors['accent'],
                                               outline=self.colors['primary'],
                                               width=1)
            self.orbital_elements.append({'element': circle, 'ring': 2, 'index': i})
        
        # Outer ring - 16 elements
        for i in range(16):
            angle = (i * 22.5) * math.pi / 180
            x = center_x + 160 * math.cos(angle)
            y = center_y + 160 * math.sin(angle)
            
            circle = self.viz_canvas.create_oval(x-2, y-2, x+2, y+2,
                                               fill=self.colors['warning'],
                                               outline=self.colors['accent'],
                                               width=1)
            self.orbital_elements.append({'element': circle, 'ring': 3, 'index': i})
        
        # Center arc reactor
        self.center_circle = self.viz_canvas.create_oval(center_x-30, center_y-30,
                                                       center_x+30, center_y+30,
                                                       fill=self.colors['bg'],
                                                       outline=self.colors['primary'],
                                                       width=4)
        
        # Inner core
        self.inner_core = self.viz_canvas.create_oval(center_x-15, center_y-15,
                                                    center_x+15, center_y+15,
                                                    fill=self.colors['accent'],
                                                    outline=self.colors['secondary'],
                                                    width=2)
        
        # Arc lines
        self.arc_lines = []
        for i in range(4):
            angle = (i * 90) * math.pi / 180
            x1 = center_x + 20 * math.cos(angle)
            y1 = center_y + 20 * math.sin(angle)
            x2 = center_x + 25 * math.cos(angle)
            y2 = center_y + 25 * math.sin(angle)
            
            line = self.viz_canvas.create_line(x1, y1, x2, y2,
                                             fill=self.colors['primary'],
                                             width=3)
            self.arc_lines.append(line)
    
    def create_status_section(self):
        """Create status and information section"""
        status_frame = ttk.Frame(self.main_frame, style='Jarvis.TFrame')
        status_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Time display
        self.time_label = ttk.Label(status_frame,
                                  text="",
                                  style='Jarvis.TLabel')
        self.time_label.pack(side=tk.LEFT)
        
        # Language indicator
        self.lang_label = ttk.Label(status_frame,
                                  text="Language: Auto",
                                  style='Jarvis.TLabel')
        self.lang_label.pack(side=tk.RIGHT)
        
        # Update time
        self.update_time()
    
    def create_conversation_area(self):
        """Create conversation display area"""
        conv_frame = ttk.Frame(self.main_frame, style='Jarvis.TFrame')
        conv_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20))
        
        # Conversation text widget
        self.conversation_text = scrolledtext.ScrolledText(
            conv_frame,
            height=15,
            bg=self.colors['bg'],
            fg=self.colors['text'],
            font=('Consolas', 10),
            insertbackground=self.colors['primary'],
            selectbackground=self.colors['secondary']
        )
        self.conversation_text.pack(fill=tk.BOTH, expand=True)
        
        # Configure text tags for different message types
        self.conversation_text.tag_configure('user', foreground=self.colors['accent'])
        self.conversation_text.tag_configure('jarvis', foreground=self.colors['primary'])
        self.conversation_text.tag_configure('system', foreground=self.colors['warning'])
        self.conversation_text.tag_configure('error', foreground=self.colors['danger'])
        
        # Add welcome message
        self.add_message("Jarvis AI System Initialized", "system")
        self.add_message("Ready to assist you, Sir.", "jarvis")
    
    def create_input_section(self):
        """Create manual input section"""
        input_frame = ttk.Frame(self.main_frame, style='Jarvis.TFrame')
        input_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Input label
        input_label = ttk.Label(input_frame,
                              text="Manual Input:",
                              style='Jarvis.TLabel')
        input_label.pack(side=tk.LEFT, padx=(0, 10))
        
        # Input entry
        self.input_entry = tk.Entry(input_frame,
                                  bg=self.colors['bg'],
                                  fg=self.colors['text'],
                                  insertbackground=self.colors['primary'],
                                  font=('Arial', 10))
        self.input_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        
        # Send button
        send_button = ttk.Button(input_frame,
                               text="Send",
                               style='JarvisButton.TButton',
                               command=self.send_manual_input)
        send_button.pack(side=tk.RIGHT)
        
        # Bind Enter key
        self.input_entry.bind('<Return>', lambda e: self.send_manual_input())
    
    def create_control_buttons(self):
        """Create control buttons"""
        control_frame = ttk.Frame(self.main_frame, style='Jarvis.TFrame')
        control_frame.pack(fill=tk.X)
        
        # Listen toggle button
        self.listen_button = ttk.Button(control_frame,
                                      text="Start Listening",
                                      style='JarvisButton.TButton',
                                      command=self.toggle_listening)
        self.listen_button.pack(side=tk.LEFT, padx=(0, 10))
        
        # Clear conversation button
        clear_button = ttk.Button(control_frame,
                                text="Clear",
                                command=self.clear_conversation)
        clear_button.pack(side=tk.LEFT, padx=(0, 10))
        
        # Language selection
        lang_frame = ttk.Frame(control_frame, style='Jarvis.TFrame')
        lang_frame.pack(side=tk.RIGHT)
        
        lang_label = ttk.Label(lang_frame,
                             text="Language:",
                             style='Jarvis.TLabel')
        lang_label.pack(side=tk.LEFT, padx=(0, 5))
        
        self.lang_var = tk.StringVar(value="auto")
        lang_combo = ttk.Combobox(lang_frame,
                                textvariable=self.lang_var,
                                values=["auto", "en", "hi"],
                                width=8,
                                state="readonly")
        lang_combo.pack(side=tk.LEFT)
    
    def setup_callbacks(self):
        """Setup callbacks with Jarvis AI"""
        self.jarvis.set_callbacks(
            status_callback=self.update_status,
            response_callback=self.add_jarvis_response,
            listening_callback=self.update_listening_status
        )
    
    def start_animations(self):
        """Start GUI animations"""
        self.animation_running = True
        self.animate_visualization()
    
    def animate_visualization(self):
        """Animate Iron Man-style voice visualization"""
        if not self.animation_running:
            return
        
        # Update pulse value and arc angle
        self.pulse_value += 0.1
        self.arc_angle += 2
        
        center_x, center_y = 300, 200
        
        # Animate orbital elements
        for element_data in self.orbital_elements:
            element = element_data['element']
            ring = element_data['ring']
            index = element_data['index']
            
            # Calculate ring-specific animations
            if ring == 1:  # Inner ring
                radius = 80 + math.sin(self.pulse_value + index * 0.5) * 10
                angle = (index * 45 + self.arc_angle * 0.5) * math.pi / 180
                color = self.colors['success'] if self.listening_animation else self.colors['primary']
                size = 4
            elif ring == 2:  # Middle ring
                radius = 120 + math.sin(self.pulse_value * 1.5 + index * 0.3) * 8
                angle = (index * 30 - self.arc_angle * 0.8) * math.pi / 180
                color = self.colors['warning'] if self.listening_animation else self.colors['accent']
                size = 3
            else:  # Outer ring
                radius = 160 + math.sin(self.pulse_value * 2 + index * 0.2) * 6
                angle = (index * 22.5 + self.arc_angle * 1.2) * math.pi / 180
                color = self.colors['primary'] if self.listening_animation else self.colors['warning']
                size = 2
            
            # Update position
            x = center_x + radius * math.cos(angle)
            y = center_y + radius * math.sin(angle)
            
            self.viz_canvas.coords(element, x-size, y-size, x+size, y+size)
            self.viz_canvas.itemconfig(element, fill=color)
        
        # Animate center arc reactor
        center_scale = 1 + math.sin(self.pulse_value * 3) * 0.15
        core_scale = 1 + math.sin(self.pulse_value * 4) * 0.2
        
        # Update center circle
        size = 30 * center_scale
        self.viz_canvas.coords(self.center_circle,
                             center_x - size, center_y - size,
                             center_x + size, center_y + size)
        
        # Update inner core
        core_size = 15 * core_scale
        self.viz_canvas.coords(self.inner_core,
                             center_x - core_size, center_y - core_size,
                             center_x + core_size, center_y + core_size)
        
        # Animate arc lines
        for i, line in enumerate(self.arc_lines):
            angle = (i * 90 + self.arc_angle * 2) * math.pi / 180
            x1 = center_x + 20 * math.cos(angle)
            y1 = center_y + 20 * math.sin(angle)
            x2 = center_x + 25 * math.cos(angle)
            y2 = center_y + 25 * math.sin(angle)
            
            self.viz_canvas.coords(line, x1, y1, x2, y2)
            
            # Change color based on listening status
            color = self.colors['success'] if self.listening_animation else self.colors['primary']
            self.viz_canvas.itemconfig(line, fill=color)
        
        # Reset arc angle to prevent overflow
        if self.arc_angle > 360:
            self.arc_angle = 0
        
        # Schedule next animation frame
        self.root.after(30, self.animate_visualization)
    
    def update_time(self):
        """Update time display"""
        current_time = datetime.now().strftime("%H:%M:%S")
        self.time_label.config(text=f"Time: {current_time}")
        
        # Schedule next update
        self.root.after(1000, self.update_time)
    
    def update_status(self, message):
        """Update status label"""
        self.status_label.config(text=message)
    
    def update_listening_status(self, is_listening):
        """Update listening status and animation"""
        self.listening_animation = is_listening
        
        if is_listening:
            self.listen_button.config(text="Stop Listening")
        else:
            self.listen_button.config(text="Start Listening")
    
    def add_message(self, message, message_type="system"):
        """Add message to conversation area"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        # Format message based on type
        if message_type == "user":
            formatted_message = f"[{timestamp}] You: {message}\n"
        elif message_type == "jarvis":
            formatted_message = f"[{timestamp}] Jarvis: {message}\n"
        elif message_type == "system":
            formatted_message = f"[{timestamp}] System: {message}\n"
        elif message_type == "error":
            formatted_message = f"[{timestamp}] Error: {message}\n"
        else:
            formatted_message = f"[{timestamp}] {message}\n"
        
        # Add to conversation
        self.conversation_text.insert(tk.END, formatted_message, message_type)
        self.conversation_text.see(tk.END)
    
    def add_jarvis_response(self, message, language):
        """Add Jarvis response to conversation"""
        lang_indicator = " (Hindi)" if language == 'hi' else " (English)"
        self.add_message(message + lang_indicator, "jarvis")
    
    def send_manual_input(self):
        """Send manual input to Jarvis"""
        user_input = self.input_entry.get().strip()
        
        if user_input:
            # Add user message to conversation
            self.add_message(user_input, "user")
            
            # Clear input
            self.input_entry.delete(0, tk.END)
            
            # Send to Jarvis
            language = self.lang_var.get()
            if language == "auto":
                language = "en"  # Default to English
            
            self.jarvis.manual_command(user_input, language)
    
    def toggle_listening(self):
        """Toggle listening state"""
        self.jarvis.toggle_listening()
    
    def clear_conversation(self):
        """Clear conversation area"""
        self.conversation_text.delete(1.0, tk.END)
        self.add_message("Conversation cleared", "system")
        
        # Clear Jarvis conversation history
        self.jarvis.openai_handler.clear_conversation()
    
    def cleanup(self):
        """Cleanup GUI resources"""
        self.animation_running = False
