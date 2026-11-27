
import tkinter as tk

root = tk.Tk()
root.title("Simple Calculator")
root.geometry("320x450")
root.resizable(False, False)
root.configure(bg="#222222")

expression = ""

def press(value):
    global expression
    expression += str(value)
    display_var.set(expression)

def clear():
    global expression
    expression = ""
    display_var.set("")

def delete():
    global expression
    expression = expression[:-1]
    display_var.set(expression)

def calculate():
    global expression
    try:
        result = eval(expression, {"__builtins__": {}})
        expression = str(result)
        display_var.set(expression)
    except:
        expression = ""
        display_var.set("Error")

display_var = tk.StringVar()

display = tk.Entry(
    root,
    textvariable=display_var,
    font=("Arial", 24),
    bg="#eeeeee",
    fg="black",
    justify="right",
    bd=5
)
display.pack(fill="x", padx=10, pady=15, ipady=15)

buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"]
]

for row in buttons:
    frame = tk.Frame(root, bg="#222222")
    frame.pack(expand=True, fill="both")

    for button in row:
        if button == "=":
            command = calculate
            color = "#16a085"
        else:
            command = lambda x=button: press(x)
            color = "#444444"

        tk.Button(
            frame,
            text=button,
            font=("Arial", 20, "bold"),
            bg=color,
            fg="white",
            command=command
        ).pack(side="left", expand=True, fill="both",
               padx=3, pady=3)

bottom = tk.Frame(root, bg="#222222")
bottom.pack(expand=True, fill="both")

tk.Button(
    bottom, text="CLEAR", font=("Arial", 16),
    bg="#e74c3c", fg="white", command=clear
).pack(side="left", expand=True, fill="both", padx=3, pady=3)

tk.Button(
    bottom, text="DELETE", font=("Arial", 16),
    bg="#e67e22", fg="white", command=delete
).pack(side="left", expand=True, fill="both", padx=3, pady=3)

root.mainloop()
