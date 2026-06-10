import tkinter as tk
import random

choices = ["Rock", "Paper", "Scissors"]

user_score = 0
computer_score = 0

def play(user_choice):
    global user_score, computer_score

    computer_choice = random.choice(choices)

    user_label.config(text=f"🧑 You: {user_choice}")
    comp_label.config(text=f"💻 Computer: {computer_choice}")

    if user_choice == computer_choice:
        result = "🤝 It's a Tie!"

    elif (
        (user_choice == "Rock" and computer_choice == "Scissors")
        or (user_choice == "Paper" and computer_choice == "Rock")
        or (user_choice == "Scissors" and computer_choice == "Paper")
    ):
        result = "🏆 You Win!"
        user_score += 1

    else:
        result = "😎 Computer Wins!"
        computer_score += 1

    result_label.config(text=result)

    score_label.config(
        text=f"Score → You: {user_score} | Computer: {computer_score}"
    )


root = tk.Tk()
root.title("Rock Paper Scissors")
root.geometry("900x650")
root.configure(bg="#222")

title = tk.Label(
    root,
    text="🎮 Rock Paper Scissors",
    font=("Arial", 20, "bold"),
    bg="#222",
    fg="white"
)
title.pack(pady=20)

user_label = tk.Label(
    root,
    text="🧑 You: -",
    font=("Arial", 14),
    bg="#222",
    fg="white"
)
user_label.pack()

comp_label = tk.Label(
    root,
    text="💻 Computer: -",
    font=("Arial", 14),
    bg="#222",
    fg="white"
)
comp_label.pack()

result_label = tk.Label(
    root,
    text="Choose your move",
    font=("Arial", 16, "bold"),
    bg="#222",
    fg="yellow"
)
result_label.pack(pady=20)

frame = tk.Frame(root, bg="#222")
frame.pack(pady=40)   # thoda niche aur center


tk.Button(
    frame,
    text="🪨 Rock",
    font=("Arial", 16, "bold"),
    width=12,
    height=2,
    bg="#ef4444",
    fg="white",
    bd=0,
    command=lambda: play("Rock")
).grid(row=0, column=0, padx=20)


tk.Button(
    frame,
    text="📄 Paper",
    font=("Arial", 16, "bold"),
    width=12,
    height=2,
    bg="#3b82f6",
    fg="white",
    bd=0,
    command=lambda: play("Paper")
).grid(row=0, column=1, padx=20)


tk.Button(
    frame,
    text="✂️ Scissors",
    font=("Arial", 16, "bold"),
    width=12,
    height=2,
    bg="#22c55e",
    fg="white",
    bd=0,
    command=lambda: play("Scissors")
).grid(row=0, column=2, padx=20)


score_label = tk.Label(
    root,
    text="Score → You: 0 | Computer: 0",
    font=("Arial", 14),
    bg="#222",
    fg="lightgreen"
)
score_label.pack(pady=20)

root.mainloop()