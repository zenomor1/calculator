#!/usr/bin/env python3
"""
Simple Calculator - GUI Application
Compiled with PyInstaller for Windows
"""

import tkinter as tk
from tkinter import messagebox
import sys

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("300x400")
        self.root.resizable(False, False)
        
        # Display
        self.display = tk.Entry(root, font=('Arial', 20), justify='right', bd=10)
        self.display.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky='nsew')
        
        # Current expression
        self.current = ""
        
        # Button layout
        buttons = [
            ('C', 1, 0), ('←', 1, 1), ('/', 1, 2), ('*', 1, 3),
            ('7', 2, 0), ('8', 2, 1), ('9', 2, 2), ('-', 2, 3),
            ('4', 3, 0), ('5', 3, 1), ('6', 3, 2), ('+', 3, 3),
            ('1', 4, 0), ('2', 4, 1), ('3', 4, 2), ('=', 4, 3),
            ('0', 5, 0), ('.', 5, 1), ('(', 5, 2), (')', 5, 3),
        ]
        
        for (text, row, col) in buttons:
            if text == '=':
                btn = tk.Button(root, text=text, font=('Arial', 16), 
                               command=lambda t=text: self.on_button(t),
                               bg='#4CAF50', fg='white')
                btn.grid(row=row, column=col, rowspan=2, sticky='nsew', padx=2, pady=2)
            elif text == 'C':
                btn = tk.Button(root, text=text, font=('Arial', 16),
                               command=lambda t=text: self.on_button(t),
                               bg='#f44336', fg='white')
                btn.grid(row=row, column=col, sticky='nsew', padx=2, pady=2)
            elif text in ['+', '-', '*', '/']:
                btn = tk.Button(root, text=text, font=('Arial', 16),
                               command=lambda t=text: self.on_button(t),
                               bg='#FF9800', fg='white')
                btn.grid(row=row, column=col, sticky='nsew', padx=2, pady=2)
            else:
                btn = tk.Button(root, text=text, font=('Arial', 16),
                               command=lambda t=text: self.on_button(t))
                btn.grid(row=row, column=col, sticky='nsew', padx=2, pady=2)
        
        # Configure grid weights
        for i in range(6):
            root.grid_rowconfigure(i, weight=1)
        for i in range(4):
            root.grid_columnconfigure(i, weight=1)
    
    def on_button(self, char):
        if char == 'C':
            self.current = ""
            self.update_display()
        elif char == '←':
            self.current = self.current[:-1]
            self.update_display()
        elif char == '=':
            self.calculate()
        else:
            self.current += str(char)
            self.update_display()
    
    def calculate(self):
        try:
            result = eval(self.current)
            self.current = str(result)
            self.update_display()
        except Exception as e:
            messagebox.showerror("Error", f"Invalid expression: {e}")
            self.current = ""
            self.update_display()
    
    def update_display(self):
        self.display.delete(0, tk.END)
        self.display.insert(0, self.current)

def main():
    root = tk.Tk()
    app = Calculator(root)
    
    # Center window
    root.update_idletasks()
    width = root.winfo_width()
    height = root.winfo_height()
    x = (root.winfo_screenwidth() // 2) - (width // 2)
    y = (root.winfo_screenheight() // 2) - (height // 2)
    root.geometry(f'+{x}+{y}')
    
    root.mainloop()

if __name__ == "__main__":
    main()
