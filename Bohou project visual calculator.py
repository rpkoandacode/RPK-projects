import tkinter as tk
from tkinter import messagebox

# Safe evaluation
def safe_eval(expr):
    try:
        expr = expr.replace("×", "*").replace("÷", "/").replace("^", "**")
        result = eval(expr)
        return result
    except Exception:
        messagebox.showerror("Error", "Invalid Expression")
        return ""

# Button click
def press(key):
    if key == "C":
        entry_var.set("")
    elif key == "⌫":
        entry_var.set(entry_var.get()[:-1])
    elif key == "=":
        result = safe_eval(entry_var.get())
        entry_var.set(str(result))
    else:
        entry_var.set(entry_var.get() + key)

# Main window
root = tk.Tk()
root.title("RPK's Calculator")
root.configure(bg="white")
root.resizable(False, False)

entry_var = tk.StringVar()

# Display entry
entry = tk.Entry(
    root, textvariable=entry_var,
    font=("Arial", 24, "bold"),
    bd=0, bg="white", fg="black",
    justify="right", insertbackground="black"
)
entry.grid(row=0, column=0, columnspan=4, padx=15, pady=15, ipadx=8, ipady=15)

# Styles
btn_font = ("Arial", 18, "bold")
num_bg = "white"
num_fg = "black"
op_bg = "#3b82f6"       # blue
op_fg = "white"
eq_bg = "#2563eb"       # darker blue
sp_bg = "#e5e5e5"       # clear/backspace
btn_padx = 10
btn_pady = 10

# Buttons layout
buttons = [
    ("C",1,0,sp_bg,num_fg), ("⌫",1,1,sp_bg,num_fg), ("%",1,2,op_bg,op_fg), ("÷",1,3,op_bg,op_fg),
    ("7",2,0,num_bg,num_fg), ("8",2,1,num_bg,num_fg), ("9",2,2,num_bg,num_fg), ("×",2,3,op_bg,op_fg),
    ("4",3,0,num_bg,num_fg), ("5",3,1,num_bg,num_fg), ("6",3,2,num_bg,num_fg), ("-",3,3,op_bg,op_fg),
    ("1",4,0,num_bg,num_fg), ("2",4,1,num_bg,num_fg), ("3",4,2,num_bg,num_fg), ("+",4,3,op_bg,op_fg),
    ("0",5,0,num_bg,num_fg), (".",5,1,num_bg,num_fg), ("^",5,2,op_bg,op_fg), ("=",5,3,eq_bg,op_fg),
]

# Create buttons with rounded corners
for (text, row, col, bg, fg) in buttons:
    btn = tk.Button(
        root, text=text, font=btn_font, bg=bg, fg=fg,
        bd=0, relief="flat", activebackground="#bfdbfe",
        activeforeground="black", padx=btn_padx, pady=btn_pady,
        command=lambda t=text: press(t)
    )
    # Make "0" button span two columns
    if text == "0":
        btn.grid(row=row, column=col, columnspan=2, sticky="nsew", padx=6, pady=6)
    elif text == ".":
        btn.grid(row=row, column=col+1, sticky="nsew", padx=6, pady=6)
    else:
        btn.grid(row=row, column=col, sticky="nsew", padx=6, pady=6)

# Grid expand
for i in range(6):
    root.grid_rowconfigure(i, weight=1)
for j in range(4):
    root.grid_columnconfigure(j, weight=1)

root.mainloop()
