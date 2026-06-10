from tkinter import *
import random
import string

root = Tk()
root.title("Premium Password Generator")
root.geometry("520x500")
root.configure(bg="#0f172a")
root.resizable(True, True)

password_var = StringVar()
length_var = StringVar(value="12")
strength_var = StringVar()

def generate_password():

    try:
        length = int(length_var.get())

        if length < 4:
            strength_var.set("Weak")
            length = 4

        chars = (
            string.ascii_letters +
            string.digits +
            "!@#$%^&*"
        )

        password = "".join(
            random.choice(chars)
            for _ in range(length)
        )

        password_var.set(password)

        if length < 8:
            strength_var.set("Weak 🔴")
        elif length < 14:
            strength_var.set("Medium 🟡")
        else:
            strength_var.set("Strong 🟢")

    except:
        password_var.set("Enter Number")

def copy_password():
    root.clipboard_clear()
    root.clipboard_append(password_var.get())

Label(
    root,
    text="🔐 Password Generator",
    font=("Arial", 26, "bold"),
    bg="#0f172a",
    fg="white"
).pack(pady=25)

Entry(
    root,
    textvariable=password_var,
    font=("Consolas", 22),
    width=22,
    justify="center",
    bg="#1e293b",
    fg="#4ade80",
    bd=0
).pack(ipady=18)

Label(
    root,
    text="Enter Password Length",
    font=("Arial", 14),
    bg="#0f172a",
    fg="white"
).pack(pady=15)

Entry(
    root,
    textvariable=length_var,
    font=("Arial", 18),
    width=10,
    justify="center",
    bg="#1e293b",
    fg="white",
    insertbackground="white",
    bd=0
).pack()

Label(
    root,
    text="(Example: 8, 12, 16)",
    bg="#0f172a",
    fg="#94a3b8"
).pack(pady=8)

Button(
    root,
    text="Generate",
    command=generate_password,
    font=("Arial", 15, "bold"),
    bg="#2563eb",
    fg="white",
    width=16,
    height=2,
    bd=0
).pack(pady=20)

Button(
    root,
    text="Copy Password",
    command=copy_password,
    font=("Arial", 13),
    bg="#22c55e",
    fg="white",
    width=14,
    bd=0
).pack()

Label(
    root,
    textvariable=strength_var,
    font=("Arial", 14, "bold"),
    bg="#0f172a",
    fg="white"
).pack(pady=20)

generate_password()

root.mainloop()