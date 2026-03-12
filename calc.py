# This program is free software. It comes without any warranty, to
# the extent permitted by applicable law. You can redistribute it
# and/or modify it under the terms of the Do What The Fuck You Want
# To Public License, Version 2, as published by Sam Hocevar. See
# http://www.wtfpl.net/ for more details.

import customtkinter as ctk
from tkinter import font as tkfont
import math
import random
import time
import threading
from tkinter import messagebox


class ModernCalculator:
    def __init__(self):
        # Initialize the main window
        self.window = ctk.CTk()
        self.window.title("Worst Calculator Ever™")
        self.window.geometry("400x600")
        self.window.resizable(False, False)
        
        # Set theme
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        # Calculator state
        self.current_expression = ""
        self.display_text = ""
        
        # Create UI
        self.create_display()
        self.create_buttons()
        
        # Bind keyboard
        self.window.bind('<Key>', self.key_press)
        
    def create_display(self):
        """Create the calculator display"""
        # Display frame
        display_frame = ctk.CTkFrame(self.window, fg_color="transparent")
        display_frame.pack(pady=20, padx=20, fill="both")
        
        # Expression label (shows the calculation)
        self.expression_label = ctk.CTkLabel(
            display_frame,
            text="",
            font=("Segoe UI", 16),
            text_color="#888888",
            anchor="e",
            height=30
        )
        self.expression_label.pack(fill="x", padx=10)
        
        # Result display
        self.display = ctk.CTkLabel(
            display_frame,
            text="0",
            font=("Segoe UI", 48, "bold"),
            anchor="e",
            height=80,
            fg_color="#1a1a1a",
            corner_radius=10,
            padx=20
        )
        self.display.pack(fill="both", padx=10, pady=(5, 0))
        
    def create_buttons(self):
        """Create calculator buttons"""
        # Button frame
        button_frame = ctk.CTkFrame(self.window, fg_color="transparent")
        button_frame.pack(pady=10, padx=20, fill="both", expand=True)
        
        # Button layout
        buttons = [
            ['C', '⌫', '%', '÷'],
            ['7', '8', '9', '×'],
            ['4', '5', '6', '-'],
            ['1', '2', '3', '+'],
            ['±', '0', '.', '=']
        ]
        
        # Color schemes
        number_color = "#2b2b2b"
        operator_color = "#3a3a3a"
        special_color = "#1f538d"
        equals_color = "#1a7fd4"
        
        # Create buttons
        for i, row in enumerate(buttons):
            button_frame.grid_rowconfigure(i, weight=1)
            for j, btn_text in enumerate(row):
                button_frame.grid_columnconfigure(j, weight=1)
                
                # Determine button color
                if btn_text == '=':
                    btn_color = equals_color
                    hover_color = "#1a8fef"
                elif btn_text in ['C', '⌫', '%']:
                    btn_color = special_color
                    hover_color = "#2563a8"
                elif btn_text in ['÷', '×', '-', '+']:
                    btn_color = operator_color
                    hover_color = "#4a4a4a"
                else:
                    btn_color = number_color
                    hover_color = "#3b3b3b"
                
                # Create button
                btn = ctk.CTkButton(
                    button_frame,
                    text=btn_text,
                    font=("Segoe UI", 24, "bold"),
                    fg_color=btn_color,
                    hover_color=hover_color,
                    corner_radius=10,
                    command=lambda x=btn_text: self.button_click(x)
                )
                
                # Place button (0 takes 2 columns)
                if btn_text == '0':
                    btn.grid(row=i, column=j, columnspan=1, sticky="nsew", padx=5, pady=5)
                else:
                    btn.grid(row=i, column=j, sticky="nsew", padx=5, pady=5)
    
    def button_click(self, value):
        """Handle button clicks"""
        if value == 'C':
            self.clear()
        elif value == '⌫':
            self.backspace()
        elif value == '=':
            self.calculate()
        elif value == '±':
            self.toggle_sign()
        elif value == '%':
            self.percentage()
        else:
            self.append_value(value)
    
    def append_value(self, value):
        """Append value to current expression"""
        # Convert symbols
        if value == '×':
            value = '*'
        elif value == '÷':
            value = '/'
        
        self.current_expression += value
        self.update_display()
    
    def clear(self):
        """Clear the calculator"""
        self.current_expression = ""
        self.display_text = "0"
        self.update_display()
    
    def backspace(self):
        """Remove last character"""
        if self.current_expression:
            self.current_expression = self.current_expression[:-1]
            self.update_display()
    
    def toggle_sign(self):
        """Toggle positive/negative"""
        if self.current_expression:
            try:
                result = eval(self.current_expression)
                result = -result
                self.current_expression = str(result)
                self.update_display()
            except:
                pass
    
    def percentage(self):
        """Calculate percentage"""
        if self.current_expression:
            try:
                result = eval(self.current_expression) / 100
                self.current_expression = str(result)
                self.update_display()
            except:
                pass
    
    def calculate(self):
        if self.current_expression:
            chaos_mode = random.randint(1, 9)
            
            if chaos_mode == 1:
                self.stupid_loading_bar()
            elif chaos_mode == 2:
                self.string_concatenation_madness()
            elif chaos_mode == 3:
                self.hello_world_nonsense()
            elif chaos_mode == 4:
                self.overflow_traceback()
            elif chaos_mode == 5:
                self.java_main_method()
            elif chaos_mode == 6:
                self.unnecessary_loading()
            elif chaos_mode == 7:
                self.off_by_one()
            elif chaos_mode == 8:
                self.rage_quit()
            else:
                self.complete_chaos()
    
    def stupid_loading_bar(self):
        """Show a loading bar in a dialog window then say 'i don't know'"""
        loading_window = ctk.CTkToplevel(self.window)
        loading_window.title("Processing...")
        loading_window.geometry("400x150")
        loading_window.resizable(False, False)
        
        loading_window.transient(self.window)
        loading_window.grab_set()
        
        label = ctk.CTkLabel(
            loading_window,
            text="Calculating your request...",
            font=("Segoe UI", 16)
        )
        label.pack(pady=20)
        
        progress = ctk.CTkProgressBar(
            loading_window,
            width=350,
            height=20
        )
        progress.pack(pady=10)
        progress.set(0)
        
        percent_label = ctk.CTkLabel(
            loading_window,
            text="0%",
            font=("Segoe UI", 14)
        )
        percent_label.pack(pady=5)
        
        def animate():
            steps = 100
            for i in range(steps + 1):
                progress.set(i / 100)
                percent_label.configure(text=f"{i}%")
                time.sleep(0.1)
            
            time.sleep(0.5)
            loading_window.destroy()
            self.display.configure(text="i don't know", font=("Segoe UI", 48, "bold"))
            self.current_expression = ""
        
        thread = threading.Thread(target=animate)
        thread.daemon = True
        thread.start()
    
    def string_concatenation_madness(self):
        """Concatenate numbers instead of adding them"""
        import re
        numbers = re.findall(r'\d+\.?\d*', self.current_expression)
        if numbers:
            result = ''.join(numbers)
            self.expression_label.configure(text=self.format_expression(self.current_expression))
            self.display.configure(text=result)
            self.current_expression = result
        else:
            self.display.configure(text="???")
            self.current_expression = ""
    
    def hello_world_nonsense(self):
        """Pop up hello world and give no answer"""
        messagebox.showinfo("Calculator says:", "Hello, World!")
        self.display.configure(text="")
        self.expression_label.configure(text=self.format_expression(self.current_expression))
        self.current_expression = ""
    
    def overflow_traceback(self):
        """Generate a fake traceback that overflows"""
        traceback = """Traceback (most recent call last):
  File "calc.py", line 999, in calculate
    result = self.do_math()
  File "calc.py", line 1337, in do_math
    return self.add_numbers()
  File "calc.py", line 42069, in add_numbers
    raise CalculatorBrokenError()
CalculatorBrokenError: lol idk man
  at java.base/java.lang.Math.add()
  at python.exe.sys.modules.numpy()
  at /usr/lib/brain.so.missing()
ERROR: calculation failed successfully
segmentation fault (core dumped)
[object Object]
undefined is not a function
NullPointerException
"""

        self.display.configure(text=traceback, font=("Courier", 8))
        self.current_expression = ""
    
    def java_main_method(self):
        """Output Java main method signature"""
        java_code = "public static void main(String args[])"
        self.display.configure(text=java_code, font=("Courier", 12))
        self.expression_label.configure(text=self.format_expression(self.current_expression))
        self.current_expression = ""
    
    def unnecessary_loading(self):
        """Actually calculate but pretend it's super hard"""
        def animate():
            messages = [
                "Thinking...",
                "Calculating...",
                "Consulting ancient texts...",
                "Asking ChatGPT...",
                "Running supercomputer...",
                "Almost there..."
            ]
            for msg in messages:
                self.display.configure(text=msg)
                time.sleep(0.8)
            
            try:
                result = eval(self.current_expression)
                if isinstance(result, float):
                    if result.is_integer():
                        result = int(result)
                    else:
                        result = round(result, 10)
                self.display.configure(text=str(result))
                self.current_expression = str(result)
            except:
                self.display.configure(text="Error (obviously)")
                self.current_expression = ""
        
        thread = threading.Thread(target=animate)
        thread.daemon = True
        thread.start()
    
    def off_by_one(self):
        """Classic off-by-one error"""
        try:
            result = eval(self.current_expression)
            result = result + random.choice([-1, 1])
            self.expression_label.configure(text=self.format_expression(self.current_expression))
            self.display.configure(text=f"{result} (probably)")
            self.current_expression = str(result)
        except:
            self.display.configure(text="NaN")
            self.current_expression = ""
    
    def complete_chaos(self):
        """Just output random nonsense"""
        nonsense = random.choice([
            "sudo rm -rf /",
            "poopy",
            "Absolutely not",
            "RPCParadox died for this",
            "From Claude Sonnett with Love",
            "Might be 69",
            "SIH SEVEN",
            "localhost:3000"
        ])
        self.display.configure(text=nonsense, font=("Segoe UI", 24, "bold"))
        self.expression_label.configure(text=self.format_expression(self.current_expression))
        self.current_expression = ""
    
    def rage_quit(self):
        """Calculator has had enough and quits"""
        def quit_sequence():
            self.display.configure(text="I've had enough", font=("Segoe UI", 28, "bold"))
            time.sleep(1.5)
            self.display.configure(text="of this pain,", font=("Segoe UI", 28, "bold"))
            time.sleep(1.5)
            self.display.configure(text="goodbye.", font=("Segoe UI", 28, "bold"))
            time.sleep(1.5)
            self.window.destroy()
        
        thread = threading.Thread(target=quit_sequence)
        thread.daemon = True
        thread.start()
    
    def update_display(self):
        """Update the display"""
        if self.current_expression:
            display_expr = self.format_expression(self.current_expression)
            self.display.configure(text=display_expr)
            self.expression_label.configure(text="")
        else:
            self.display.configure(text="0")
            self.expression_label.configure(text="")
    
    def format_expression(self, expr):
        """Format expression for display"""
        expr = expr.replace('*', '×').replace('/', '÷')
        return expr
    
    def key_press(self, event):
        """Handle keyboard input"""
        key = event.char
        
        if key.isdigit() or key in ['.', '+', '-', '*', '/']:
            self.append_value(key)
        elif event.keysym == 'Return':
            self.calculate()
        elif event.keysym == 'BackSpace':
            self.backspace()
        elif event.keysym == 'Escape' or key.lower() == 'c':
            self.clear()
        elif key == '%':
            self.percentage()
    
    def run(self):
        """Start the calculator"""
        self.window.mainloop()


if __name__ == "__main__":
    calculator = ModernCalculator()
    calculator.run()
