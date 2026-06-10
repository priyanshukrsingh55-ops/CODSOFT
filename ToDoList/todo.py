from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("Modern To-Do List")
root.geometry("500x650")
root.configure(bg="#0f172a")
root.resizable(True, True)

def add_task():
    task = entry.get()

    if task.strip() == "":
        messagebox.showwarning(
            "Warning",
            "Enter a task"
        )
        return

    task_list.insert(END, "⬜ " + task)
    entry.delete(0, END)

def delete_task():
    try:
        selected = task_list.curselection()
        task_list.delete(selected)
    except:
        pass

def complete_task():
    try:
        selected = task_list.curselection()

        text = task_list.get(selected)

        if "⬜" in text:
            task_list.delete(selected)

            task_list.insert(
                selected,
                text.replace(
                    "⬜",
                    "✅"
                )
            )

    except:
        pass


Label(
    root,
    text="📝 My To-Do List",
    bg="#0f172a",
    fg="white",
    font=("Arial", 26, "bold")
).pack(pady=20)

entry = Entry(
    root,
    font=("Arial", 18),
    width=24,
    bd=0,
    bg="#1e293b",
    fg="white",
    justify="center",
    insertbackground="white"

)

entry.pack(ipady=15)

Button(
    root,
    text="➕ Add Task",
    command=add_task,
    bg="#2563eb",
    fg="white",
    font=("Arial", 13, "bold"),
    width=18,
    height=2,
    bd=0
).pack(pady=15)

frame = Frame(root)

frame.pack()

scroll = Scrollbar(frame)

scroll.pack(side=RIGHT, fill=Y)

task_list = Listbox(
    frame,
    width=30,
    height=12,
    font=("Arial", 16),
    bg="#1e293b",
    fg="white",
    selectbackground="#22c55e",
    bd=0,
    yscrollcommand=scroll.set
)

task_list.pack()

scroll.config(
    command=task_list.yview
)

Button(
    root,
    text="✅ Complete",
    command=complete_task,
    bg="#22c55e",
    fg="white",
    font=("Arial", 12),
    width=14,
    bd=0
).pack(pady=12)

Button(
    root,
    text="🗑 Delete",
    command=delete_task,
    bg="#ef4444",
    fg="white",
    font=("Arial", 12),
    width=14,
    bd=0
).pack()

root.mainloop()