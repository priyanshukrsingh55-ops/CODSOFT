from tkinter import *

root = Tk()
root.title("Modern Calculator")
root.geometry("380x600")
root.configure(bg="#1e1e1e")
root.resizable(True, True)

expression = ""

def press(num):
    global expression
    expression += str(num)
    display.set(expression)

def equal():
    global expression
    try:
        result = str(eval(expression))
        display.set(result)
        expression = result
    except:
        display.set("Error")
        expression = ""

def clear():
    global expression
    expression = ""
    display.set("")

display = StringVar()

entry = Entry(
    root,
    textvariable=display,
    font=("Arial", 28),
    bd=0,
    bg="#2d2d2d",
    fg="green",
    justify="right",
    state="readonly"
)

entry.pack(fill="both", padx=15, pady=20, ipady=25)

buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["C", "0", ".", "+"],
    ["="]
]

frame = Frame(root, bg="#1e1e1e")
frame.pack()

for row in buttons:
    row_frame = Frame(frame, bg="#1e1e1e")
    row_frame.pack()

    for btn in row:

        if btn == "=":
            cmd = equal
        elif btn == "C":
            cmd = clear
        else:
            cmd = lambda x=btn: press(x)

        Button(
            row_frame,
            text=btn,
            command=cmd,
            font=("Arial", 18, "bold"),
            width=5,
            height=2,
            bg="#3b82f6" if btn == "=" else "#2d2d2d",
            fg="white",
            bd=0
        ).pack(side=LEFT, padx=6, pady=6)

root.mainloop()