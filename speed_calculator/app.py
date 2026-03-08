"""
Professional Typing Speed Calculator Application
A feature-rich GUI-based typing speed test with real-time feedback.
"""

import tkinter as tk
from tkinter import ttk, messagebox, font
import random
import time
import json
import os
from datetime import datetime


class TypingSpeedCalculator:
    """Main application class for the Professional Typing Speed Calculator."""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Typing Speed Pro - Professional Typing Calculator")
        self.root.geometry("900x700")
        self.root.minsize(800, 600)
        
        # Sample texts organized by difficulty
        self.texts_by_difficulty = {
            "Easy": [
                "The quick brown fox jumps over the lazy dog.",
                "A journey of a thousand miles begins with a single step.",
                "Practice makes perfect.",
                "Time and tide wait for no man.",
                "Where there is a will there is a way.",
                "Actions speak louder than words.",
                "Every cloud has a silver lining.",
                "Better late than never.",
                "Birds of a feather flock together.",
                "Knowledge is power."
            ],
            "Medium": [
                "Programming is the art of telling a computer what to do through a set of instructions.",
                "Success is not final, failure is not fatal: it is the courage to continue that counts.",
                "In the middle of difficulty lies opportunity. Every challenge we face is a chance to learn.",
                "The best way to predict the future is to create it. Don't wait for opportunities.",
                "Code is like humor. When you have to explain it, it's bad. Good code speaks for itself.",
                "First, solve the problem. Then, write the code. Understanding comes before implementation.",
                "Experience is the name everyone gives to their mistakes. Learn from errors to grow.",
                "Simplicity is the soul of efficiency. Complex solutions often hide simple problems.",
                "Innovation distinguishes between a leader and a follower. Think differently to succeed.",
                "The only way to do great work is to love what you do. Find your passion daily."
            ],
            "Hard": [
                "The quick brown fox jumps over the lazy dog. This pangram contains every letter of the English alphabet at least once.",
                "Programming is the art of telling a computer what to do through a set of instructions that the machine can interpret and execute.",
                "Success is not final, failure is not fatal: it is the courage to continue that counts. Persistence is the key to achievement.",
                "In the middle of difficulty lies opportunity. Every challenge we face is a chance to learn, grow, and become stronger.",
                "Code is like humor. When you have to explain it, it's bad. Good code speaks for itself and requires no documentation.",
                "First, solve the problem. Then, write the code. Understanding the problem thoroughly before implementation saves time.",
                "Experience is the name everyone gives to their mistakes. Learn from errors to grow professionally and personally.",
                "Simplicity is the soul of efficiency. Complex solutions often hide simple problems that could be solved easily.",
                "Innovation distinguishes between a leader and a follower. Think differently to succeed in a competitive world.",
                "The only way to do great work is to love what you do. Find your passion and pursue it with dedication."
            ]
        }
        
        # Application state
        self.current_text = ""
        self.current_difficulty = "Medium"
        self.start_time = None
        self.end_time = None
        self.is_timer_running = False
        self.test_completed = False
        self.typing_history = []
        
        # Color scheme
        self.colors = {
            'bg': '#1e1e2e',
            'fg': '#cdd6f4',
            'accent': '#89b4fa',
            'success': '#a6e3a1',
            'error': '#f38ba8',
            'warning': '#fab387',
            'surface': '#313244',
            'surface_light': '#45475a'
        }
        
        self.setup_styles()
        self.create_widgets()
        self.load_history()
    
    def setup_styles(self):
        """Configure custom styles for the application."""
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Configure frame styles
        self.style.configure('TFrame', background=self.colors['bg'])
        self.style.configure('Card.TLabelframe', 
                            background=self.colors['surface'],
                            bordercolor=self.colors['surface_light'])
        self.style.configure('Card.TLabelframe.Label',
                            background=self.colors['surface'],
                            foreground=self.colors['fg'],
                            font=('Segoe UI', 11, 'bold'))
        
        # Configure button styles
        self.style.configure('Accent.TButton',
                            background=self.colors['accent'],
                            foreground=self.colors['bg'],
                            font=('Segoe UI', 10, 'bold'),
                            borderwidth=0)
        self.style.map('Accent.TButton',
                      background=[('active', self.colors['surface_light'])])
        
        self.style.configure('TButton',
                            background=self.colors['surface'],
                            foreground=self.colors['fg'],
                            font=('Segoe UI', 10))
        
        # Configure label styles
        self.style.configure('Title.TLabel',
                            background=self.colors['bg'],
                            foreground=self.colors['fg'],
                            font=('Segoe UI', 24, 'bold'))
        
        self.style.configure('Stats.TLabel',
                            background=self.colors['bg'],
                            foreground=self.colors['fg'],
                            font=('Segoe UI', 14))
        
        self.style.configure('StatsValue.TLabel',
                            background=self.colors['bg'],
                            foreground=self.colors['accent'],
                            font=('Segoe UI', 18, 'bold'))
        
        self.style.configure('Instruction.TLabel',
                            background=self.colors['bg'],
                            foreground='#6c7086',
                            font=('Segoe UI', 10))
    
    def create_widgets(self):
        """Create all GUI widgets with professional design."""
        
        # Main container
        main_container = ttk.Frame(self.root)
        main_container.pack(fill='both', expand=True)
        
        # Configure root background
        self.root.configure(bg=self.colors['bg'])
        
        # ====== HEADER SECTION ======
        header_frame = tk.Frame(main_container, bg=self.colors['bg'])
        header_frame.pack(fill='x', padx=20, pady=15)
        
        # Title
        title_label = tk.Label(
            header_frame,
            text="Typing Speed Pro",
            font=('Segoe UI', 22, 'bold'),
            bg=self.colors['bg'],
            fg=self.colors['fg']
        )
        title_label.pack(side='left')
        
        # Difficulty selector
        difficulty_frame = tk.Frame(header_frame, bg=self.colors['bg'])
        difficulty_frame.pack(side='right')
        
        tk.Label(difficulty_frame, text="Difficulty:", bg=self.colors['bg'], 
                fg=self.colors['fg'], font=('Segoe UI', 10)).pack(side='left', padx=5)
        
        self.difficulty_var = tk.StringVar(value="Medium")
        difficulty_combo = ttk.Combobox(
            difficulty_frame,
            textvariable=self.difficulty_var,
            values=["Easy", "Medium", "Hard"],
            state='readonly',
            width=10,
            font=('Segoe UI', 10)
        )
        difficulty_combo.pack(side='left', padx=5)
        difficulty_combo.bind('<<ComboboxSelected>>', lambda e: self.new_test())
        
        # ====== STATS DASHBOARD ======
        stats_container = tk.Frame(main_container, bg=self.colors['surface'], relief='flat')
        stats_container.pack(fill='x', padx=20, pady=(0, 15))
        
        # Create stats cards
        self.create_stat_card(stats_container, "WPM", "wpm_value", "0", 0)
        self.create_stat_card(stats_container, "Accuracy", "accuracy_value", "0%", 1)
        self.create_stat_card(stats_container, "Characters", "chars_value", "0", 2)
        self.create_stat_card(stats_container, "Time", "time_value", "0s", 3)
        self.create_stat_card(stats_container, "Errors", "errors_value", "0", 4)
        
        # ====== PROGRESS BAR ======
        self.progress = ttk.Progressbar(
            main_container,
            mode='determinate',
            length=100
        )
        self.progress.pack(fill='x', padx=20, pady=(0, 15))
        
        # ====== TEXT DISPLAY SECTION ======
        text_frame = ttk.LabelFrame(
            main_container,
            text="Text to Type:",
            padding=15
        )
        text_frame.pack(fill='both', expand=True, padx=20, pady=(0, 15))
        
        # Canvas for character-by-character display
        self.text_canvas = tk.Canvas(
            text_frame,
            bg=self.colors['surface'],
            highlightthickness=0,
            height=80
        )
        self.text_canvas.pack(fill='both', expand=True)
        
        # ====== INPUT SECTION ======
        input_frame = ttk.LabelFrame(
            main_container,
            text="Your Typing:",
            padding=15
        )
        input_frame.pack(fill='both', expand=True, padx=20, pady=(0, 15))
        
        # Text input with custom styling
        self.input_text = tk.Text(
            input_frame,
            height=4,
            wrap='word',
            font=('Consolas', 14),
            bg=self.colors['surface'],
            fg=self.colors['fg'],
            insertbackground=self.colors['fg'],
            relief='flat',
            highlightthickness=1,
            highlightcolor=self.colors['accent'],
            highlightbackground=self.colors['surface_light']
        )
        self.input_text.pack(fill='both', expand=True)
        self.input_text.bind('<KeyRelease>', self.on_key_release)
        self.input_text.bind('<Control-a>', self.select_all)
        
        # ====== BUTTONS SECTION ======
        button_frame = tk.Frame(main_container, bg=self.colors['bg'])
        button_frame.pack(fill='x', padx=20, pady=15)
        
        # Left side buttons
        left_buttons = tk.Frame(button_frame, bg=self.colors['bg'])
        left_buttons.pack(side='left')
        
        btn_new_test = tk.Button(
            left_buttons,
            text="New Test",
            command=self.new_test,
            bg=self.colors['accent'],
            fg=self.colors['bg'],
            font=('Segoe UI', 11, 'bold'),
            relief='flat',
            padx=20,
            pady=8,
            cursor='hand2'
        )
        btn_new_test.pack(side='left', padx=5)
        
        btn_reset = tk.Button(
            left_buttons,
            text="Reset",
            command=self.reset_test,
            bg=self.colors['surface'],
            fg=self.colors['fg'],
            font=('Segoe UI', 11),
            relief='flat',
            padx=20,
            pady=8,
            cursor='hand2'
        )
        btn_reset.pack(side='left', padx=5)
        
        btn_custom = tk.Button(
            left_buttons,
            text="Custom Text",
            command=self.show_custom_text_dialog,
            bg=self.colors['surface'],
            fg=self.colors['fg'],
            font=('Segoe UI', 11),
            relief='flat',
            padx=20,
            pady=8,
            cursor='hand2'
        )
        btn_custom.pack(side='left', padx=5)
        
        # Right side - History button
        right_buttons = tk.Frame(button_frame, bg=self.colors['bg'])
        right_buttons.pack(side='right')
        
        btn_history = tk.Button(
            right_buttons,
            text="History",
            command=self.show_history,
            bg=self.colors['surface'],
            fg=self.colors['fg'],
            font=('Segoe UI', 11),
            relief='flat',
            padx=20,
            pady=8,
            cursor='hand2'
        )
        btn_history.pack(side='left', padx=5)
        
        # ====== INSTRUCTION ======
        instruction_label = tk.Label(
            main_container,
            text="Press Ctrl+A to select all | Start typing to begin | Press Reset to try again",
            bg=self.colors['bg'],
            fg='#6c7086',
            font=('Segoe UI', 9)
        )
        instruction_label.pack(pady=(0, 10))
        
        # Initialize first test
        self.new_test()
    
    def create_stat_card(self, parent, label, key, default_value, position):
        """Create a statistics card widget."""
        card = tk.Frame(parent, bg=self.colors['surface'], width=150)
        card.pack(side='left', padx=10, pady=15, fill='both', expand=True)
        card.pack_propagate(False)
        
        # Label
        tk.Label(
            card,
            text=label,
            bg=self.colors['surface'],
            fg='#6c7086',
            font=('Segoe UI', 10)
        ).pack(pady=(5, 0))
        
        # Value
        value_label = tk.Label(
            card,
            text=default_value,
            bg=self.colors['surface'],
            fg=self.colors['fg'],
            font=('Segoe UI', 20, 'bold')
        )
        value_label.pack(pady=5)
        
        # Store reference
        setattr(self, f'{key}_label', value_label)
    
    def select_all(self, event):
        """Select all text in input."""
        self.input_text.tag_add('sel', '1.0', 'end')
        return 'break'
    
    def new_test(self):
        """Start a new typing test."""
        self.current_difficulty = self.difficulty_var.get()
        self.current_text = random.choice(self.texts_by_difficulty[self.current_difficulty])
        
        # Reset state
        self.start_time = None
        self.end_time = None
        self.is_timer_running = False
        self.test_completed = False
        
        # Reset displays
        self.update_displayed_text()
        self.input_text.delete('1.0', 'end')
        self.reset_stats()
        self.progress['value'] = 0
        
        # Focus input
        self.input_text.focus_set()
    
    def reset_test(self):
        """Reset the current test."""
        self.input_text.delete('1.0', 'end')
        self.start_time = None
        self.end_time = None
        self.is_timer_running = False
        self.test_completed = False
        self.reset_stats()
        self.progress['value'] = 0
        self.input_text.focus_set()
    
    def reset_stats(self):
        """Reset all statistics displays."""
        self.wpm_value_label.config(text="0")
        self.accuracy_value_label.config(text="0%")
        self.chars_value_label.config(text="0")
        self.time_value_label.config(text="0s")
        self.errors_value_label.config(text="0")
    
    def update_displayed_text(self):
        """Update the text display with character highlighting."""
        self.text_canvas.delete('all')
        
        x, y = 10, 20
        char_width = 9
        line_height = 25
        max_width = self.text_canvas.winfo_width() - 20
        
        line_num = 0
        col_num = 0
        
        for i, char in enumerate(self.current_text):
            if x + char_width > max_width:
                line_num += 1
                x = 10
                col_num = 0
            
            color = self.colors['fg']
            
            self.text_canvas.create_text(
                x + char_width // 2, 
                y + line_num * line_height,
                text=char,
                fill=color,
                font=('Consolas', 14)
            )
            
            x += char_width
            col_num += 1
    
    def on_key_release(self, event):
        """Handle key release events for real-time tracking."""
        if self.test_completed:
            return
        
        # Ignore modifier keys
        if event.keysym in ['Shift', 'Control', 'Alt', 'Caps_Lock', 'Tab', 'Escape']:
            return
        
        user_input = self.input_text.get('1.0', 'end').rstrip('\n')
        
        # Start timer on first keystroke
        if not self.is_timer_running and len(user_input) > 0:
            self.start_time = time.time()
            self.is_timer_running = True
        
        # Update statistics in real-time
        if self.is_timer_running:
            self.update_realtime_stats(user_input)
        
        # Check for completion
        if user_input == self.current_text:
            self.complete_test(user_input)
    
    def update_realtime_stats(self, user_input):
        """Update statistics in real-time as user types."""
        # Calculate elapsed time
        elapsed = time.time() - self.start_time
        
        # Calculate characters typed
        chars_typed = len(user_input)
        
        # Calculate words (5 chars = 1 word)
        words = chars_typed / 5
        
        # Calculate WPM
        if elapsed > 0:
            wpm = (words / elapsed) * 60
        else:
            wpm = 0
        
        # Calculate accuracy
        correct_chars = sum(1 for i, c in enumerate(user_input) 
                          if i < len(self.current_text) and c == self.current_text[i])
        
        accuracy = (correct_chars / chars_typed * 100) if chars_typed > 0 else 0
        
        # Count errors
        errors = sum(1 for i, c in enumerate(user_input) 
                    if i < len(self.current_text) and c != self.current_text[i])
        
        # Update displays
        self.wpm_value_label.config(text=f"{int(wpm)}")
        self.accuracy_value_label.config(text=f"{int(accuracy)}%")
        self.chars_value_label.config(text=f"{chars_typed}")
        self.time_value_label.config(text=f"{int(elapsed)}s")
        self.errors_value_label.config(text=f"{errors}")
        
        # Update progress
        progress = (chars_typed / len(self.current_text)) * 100
        self.progress['value'] = min(progress, 100)
        
        # Update character highlighting
        self.highlight_characters(user_input)
    
    def highlight_characters(self, user_input):
        """Highlight characters in the display based on correctness."""
        self.text_canvas.delete('all')
        
        x, y = 10, 20
        char_width = 9
        line_height = 25
        max_width = max(self.text_canvas.winfo_width() - 20, 100)
        
        line_num = 0
        
        for i, char in enumerate(self.current_text):
            if x + char_width > max_width:
                line_num += 1
                x = 10
            
            # Determine color based on user input
            if i < len(user_input):
                if user_input[i] == char:
                    color = self.colors['success']  # Green - correct
                else:
                    color = self.colors['error']  # Red - incorrect
            else:
                color = self.colors['fg']  # Default - not typed yet
            
            self.text_canvas.create_text(
                x + char_width // 2,
                y + line_num * line_height,
                text=char,
                fill=color,
                font=('Consolas', 14)
            )
            
            x += char_width
        
        # Force canvas update
        self.text_canvas.update_idletasks()
    
    def complete_test(self, user_input):
        """Handle test completion."""
        self.end_time = time.time()
        self.test_completed = True
        
        # Calculate final stats
        time_taken = self.end_time - self.start_time
        chars_typed = len(user_input)
        words = chars_typed / 5
        wpm = (words / time_taken) * 60 if time_taken > 0 else 0
        
        correct_chars = sum(1 for i, c in enumerate(user_input) 
                          if i < len(self.current_text) and c == self.current_text[i])
        accuracy = (correct_chars / chars_typed * 100) if chars_typed > 0 else 0
        
        errors = chars_typed - correct_chars
        
        # Update displays
        self.wpm_value_label.config(text=f"{int(wpm)}")
        self.accuracy_value_label.config(text=f"{int(accuracy)}%")
        self.time_value_label.config(text=f"{int(time_taken)}s")
        self.progress['value'] = 100
        
        # Save to history
        result = {
            'date': datetime.now().strftime("%Y-%m-%d %H:%M"),
            'wpm': int(wpm),
            'accuracy': int(accuracy),
            'time': int(time_taken),
            'errors': errors,
            'difficulty': self.current_difficulty
        }
        self.typing_history.append(result)
        self.save_history()
        
        # Show completion dialog
        self.show_completion_dialog(wpm, accuracy, time_taken, errors)
    
    def show_completion_dialog(self, wpm, accuracy, time_taken, errors):
        """Show completion message dialog."""
        # Determine rating
        if wpm >= 80 and accuracy >= 95:
            rating = "Excellent!"
            color = self.colors['success']
        elif wpm >= 60 and accuracy >= 90:
            rating = "Great Job!"
            color = self.colors['success']
        elif wpm >= 40 and accuracy >= 80:
            rating = "Good Effort!"
            color = self.colors['warning']
        else:
            rating = "Keep Practicing!"
            color = self.colors['error']
        
        message = f"""
{rating}

Your Results:
WPM: {int(wpm)}
Accuracy: {int(accuracy)}%
Time: {int(time_taken)} seconds
Errors: {errors}

Difficulty: {self.current_difficulty}
"""
        
        # Create custom dialog
        dialog = tk.Toplevel(self.root)
        dialog.title("Test Complete!")
        dialog.geometry("400x350")
        dialog.configure(bg=self.colors['surface'])
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Center the dialog
        dialog.geometry(f"+{self.root.winfo_x() + 250}+{self.root.winfo_y() + 150}")
        
        # Rating label
        tk.Label(
            dialog,
            text=rating,
            font=('Segoe UI', 18, 'bold'),
            bg=self.colors['surface'],
            fg=color
        ).pack(pady=20)
        
        # Results frame
        results_frame = tk.Frame(dialog, bg=self.colors['surface'])
        results_frame.pack(pady=10)
        
        results = [
            ("WPM", f"{int(wpm)}"),
            ("Accuracy", f"{int(accuracy)}%"),
            ("Time", f"{int(time_taken)} seconds"),
            ("Errors", str(errors)),
            ("Difficulty", self.current_difficulty)
        ]
        
        for label, value in results:
            tk.Label(
                results_frame,
                text=label,
                font=('Segoe UI', 11),
                bg=self.colors['surface'],
                fg='#6c7086'
            ).grid(row=results.index((label, value)), column=0, sticky='w', padx=20, pady=5)
            
            tk.Label(
                results_frame,
                text=value,
                font=('Segoe UI', 11, 'bold'),
                bg=self.colors['surface'],
                fg=self.colors['fg']
            ).grid(row=results.index((label, value)), column=1, sticky='e', padx=20, pady=5)
        
        # Buttons
        btn_frame = tk.Frame(dialog, bg=self.colors['surface'])
        btn_frame.pack(pady=20)
        
        tk.Button(
            btn_frame,
            text="Try Again",
            command=lambda: [dialog.destroy(), self.reset_test()],
            bg=self.colors['accent'],
            fg=self.colors['bg'],
            font=('Segoe UI', 11, 'bold'),
            relief='flat',
            padx=15,
            pady=5
        ).pack(side='left', padx=5)
        
        tk.Button(
            btn_frame,
            text="New Test",
            command=lambda: [dialog.destroy(), self.new_test()],
            bg=self.colors['surface'],
            fg=self.colors['fg'],
            font=('Segoe UI', 11),
            relief='flat',
            padx=15,
            pady=5
        ).pack(side='left', padx=5)
    
    def show_custom_text_dialog(self):
        """Show dialog for custom text input."""
        dialog = tk.Toplevel(self.root)
        dialog.title("Custom Text")
        dialog.geometry("500x300")
        dialog.configure(bg=self.colors['surface'])
        dialog.transient(self.root)
        dialog.grab_set()
        
        tk.Label(
            dialog,
            text="Enter your custom text:",
            font=('Segoe UI', 12),
            bg=self.colors['surface'],
            fg=self.colors['fg']
        ).pack(pady=10)
        
        text_area = tk.Text(
            dialog,
            height=8,
            font=('Consolas', 11),
            bg=self.colors['bg'],
            fg=self.colors['fg'],
            insertbackground=self.colors['fg']
        )
        text_area.pack(padx=20, pady=10, fill='both', expand=True)
        
        btn_frame = tk.Frame(dialog, bg=self.colors['surface'])
        btn_frame.pack(pady=10)
        
        def apply_custom():
            custom_text = text_area.get('1.0', 'end').strip()
            if custom_text:
                self.current_text = custom_text
                self.current_difficulty = "Custom"
                self.new_test()
                dialog.destroy()
        
        tk.Button(
            btn_frame,
            text="Apply",
            command=apply_custom,
            bg=self.colors['accent'],
            fg=self.colors['bg'],
            font=('Segoe UI', 11, 'bold'),
            relief='flat',
            padx=20,
            pady=5
        ).pack(side='left', padx=5)
        
        tk.Button(
            btn_frame,
            text="Cancel",
            command=dialog.destroy,
            bg=self.colors['surface'],
            fg=self.colors['fg'],
            font=('Segoe UI', 11),
            relief='flat',
            padx=20,
            pady=5
        ).pack(side='left', padx=5)
    
    def show_history(self):
        """Show typing history dialog."""
        if not self.typing_history:
            messagebox.showinfo("History", "No test history yet. Complete some tests to see your history!")
            return
        
        dialog = tk.Toplevel(self.root)
        dialog.title("Test History")
        dialog.geometry("500x400")
        dialog.configure(bg=self.colors['surface'])
        dialog.transient(self.root)
        
        # Header
        tk.Label(
            dialog,
            text="Your Test History",
            font=('Segoe UI', 16, 'bold'),
            bg=self.colors['surface'],
            fg=self.colors['fg']
        ).pack(pady=15)
        
        # History frame with scrollbar
        history_frame = tk.Frame(dialog, bg=self.colors['surface'])
        history_frame.pack(fill='both', expand=True, padx=20)
        
        scrollbar = ttk.Scrollbar(history_frame)
        scrollbar.pack(side='right', fill='y')
        
        history_list = tk.Listbox(
            history_frame,
            font=('Segoe UI', 10),
            bg=self.colors['bg'],
            fg=self.colors['fg'],
            selectbackground=self.colors['accent'],
            yscrollcommand=scrollbar.set
        )
        history_list.pack(fill='both', expand=True)
        scrollbar.config(command=history_list.yview)
        
        # Add history items
        for i, result in enumerate(reversed(self.typing_history[-10:]), 1):
            item = f"#{i} | {result['date']} | {result['wpm']} WPM | {result['accuracy']}% | {result['time']}s | {result['difficulty']}"
            history_list.insert('end', item)
        
        # Stats summary
        if len(self.typing_history) > 1:
            avg_wpm = sum(r['wpm'] for r in self.typing_history) / len(self.typing_history)
            avg_accuracy = sum(r['accuracy'] for r in self.typing_history) / len(self.typing_history)
            
            tk.Label(
                dialog,
                text=f"Average: {int(avg_wpm)} WPM | {int(avg_accuracy)}% Accuracy",
                font=('Segoe UI', 10),
                bg=self.colors['surface'],
                fg=self.colors['accent']
            ).pack(pady=10)
        
        tk.Button(
            dialog,
            text="Close",
            command=dialog.destroy,
            bg=self.colors['surface'],
            fg=self.colors['fg'],
            font=('Segoe UI', 11),
            relief='flat',
            padx=20,
            pady=5
        ).pack(pady=15)
    
    def load_history(self):
        """Load typing history from file."""
        try:
            if os.path.exists('typing_history.json'):
                with open('typing_history.json', 'r') as f:
                    self.typing_history = json.load(f)
        except:
            self.typing_history = []
    
    def save_history(self):
        """Save typing history to file."""
        try:
            with open('typing_history.json', 'w') as f:
                json.dump(self.typing_history[-50:], f)  # Keep last 50 tests
        except:
            pass


def main():
    """Main function to run the application."""
    root = tk.Tk()
    
    # Set window icon (optional - will use default if not available)
    try:
        root.iconname("Typing Speed Pro")
    except:
        pass
    
    app = TypingSpeedCalculator(root)
    root.mainloop()


if __name__ == "__main__":
    main()

