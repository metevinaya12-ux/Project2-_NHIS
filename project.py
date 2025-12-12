import tkinter as tk
import math

# --- FUNCTIONS ---

def button_click(value):
    """Insert button value into the entry box."""
    entry.insert(tk.END, value)

def clear():
    """Clear the entry box."""
    entry.delete(0, tk.END)

def backspace():
    """Delete the last character."""
    current = entry.get()
    entry.delete(len(current)-1, tk.END)

def calculate():
    """Safely evaluate the expression."""
    try:
        expression = entry.get()
        
        # Replace operators for math module
        expression = expression.replace("^", "**")
        expression = expression.replace("√", "math.sqrt")
        expression = expression.replace("π", "math.pi")
        expression = expression.replace("e", "math.e")

        # Safe evaluation
        result = eval(expression, {"__builtins__": None}, math.__dict__)
        
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    except Exception:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "ERROR")

# --- GUI SETUP ---

root = tk.Tk()
root.title("Advanced Calculator")
root.geometry("420x540")
root.resizable(False, False)

entry = tk.Entry(root, font=("Arial", 24), bd=8, relief=tk.RIDGE, justify="right")
entry.pack(fill=tk.BOTH, ipadx=8, ipady=8, padx=10, pady=10)

# --- BUTTON LAYOUT ---

buttons = [
    ["(", ")", "√", "C"],
    ["sin(", "cos(", "tan(", "⌫"],
    ["log(", "ln(", "^", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "π", "="]
]

# --- CREATE BUTTONS ---

for row in buttons:
    frame = tk.Frame(root)
    frame.pack(expand=True, fill="both")

    for btn_text in row:
        
        def create_handler(x=btn_text):
            if x == "C":
                return clear
            elif x == "⌫":
                return backspace
            elif x == "=":
                return calculate
            elif x == "ln(":
                return lambda: button_click("log(")
            else:
                return lambda: button_click(x)

        btn = tk.Button(
            frame,
            text=btn_text,
            font=("Arial", 18),
            relief=tk.RAISED,
            bd=3,
            command=create_handler(),
        )
        btn.pack(side="left", expand=True, fill="both", padx=3, pady=3)

root.mainloop()
