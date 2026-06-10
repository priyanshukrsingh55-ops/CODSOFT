import tkinter as tk
from tkinter import messagebox

contacts = []


def add_contact():
    name = name_entry.get()
    phone = phone_entry.get()
    email = email_entry.get()
    address = address_entry.get()

    if name == "" or phone == "":
        messagebox.showwarning(
            "Warning",
            "Name and Phone required!"
        )
        return

    contacts.append(
        [name, phone, email, address]
    )

    update_list()

    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    address_entry.delete(0, tk.END)


def update_list():

    listbox.delete(
        0,
        tk.END
    )

    for c in contacts:

        listbox.insert(
            tk.END,
            f"{c[0]}   |   📞 {c[1]}"
        )


def search_contact():

    text = search_entry.get().lower()

    listbox.delete(
        0,
        tk.END
    )

    for c in contacts:

        if (
            text in c[0].lower()
            or text in c[1]
        ):

            listbox.insert(
                tk.END,
                f"{c[0]}   |   📞 {c[1]}"
            )


def delete_contact():

    try:

        selected = (
            listbox.curselection()[0]
        )

        del contacts[selected]

        update_list()

    except:

        messagebox.showinfo(
            "Info",
            "Select a Contact"
        )


root = tk.Tk()

root.title(
    "Contact Book"
)

root.geometry(
    "1000x800"
)

root.configure(
    bg="#111827"
)


title = tk.Label(
    root,
    text="📒 Contact Book",
    font=(
        "Arial",
        30,
        "bold"
    ),
    bg="#111827",
    fg="white"
)

title.pack(
    pady=20
)


frame = tk.Frame(
    root,
    bg="#111827"
)

frame.pack()


def create_field(text):

    tk.Label(
        frame,
        text=text,
        bg="#111827",
        fg="white",
        font=("Arial", 15)
    ).pack()

    e = tk.Entry(
        frame,
        width=35,
        font=("Arial", 16),
        bg="#1F2937",
        fg="white",
        insertbackground="white"
    )

    e.pack(
        pady=10
    )

    return e


name_entry = create_field(
    "Name"
)

phone_entry = create_field(
    "Phone"
)

email_entry = create_field(
    "Email"
)

address_entry = create_field(
    "Address"
)


tk.Button(
    frame,
    text="➕ Add Contact",
    width=18,
    height=2,
    font=(
        "Arial",
        14,
        "bold"
    ),
    bg="#22C55E",
    fg="white",
    command=add_contact
).pack(
    pady=20
)


search_entry = tk.Entry(
    root,
    width=35,
    font=("Arial", 15),
    bg="#1F2937",
    fg="white",
    insertbackground="white"
)

search_entry.pack(
    pady=10
)


tk.Button(
    root,
    text="🔍 Search",
    width=15,
    height=2,
    font=(
        "Arial",
        14,
        "bold"
    ),
    bg="#3B82F6",
    fg="white",
    command=search_contact
).pack(
    pady=10
)


listbox = tk.Listbox(
    root,
    width=60,
    height=3,
    font=("Arial", 15),
    bg="#1F2937",
    fg="white"
)

listbox.pack(
    pady=15
)


tk.Button(
    root,
    text="🗑 Delete Contact",
    width=18,
    height=2,
    font=(
        "Arial",
        14,
        "bold"
    ),
    bg="#EF4444",
    fg="white",
    command=delete_contact
).pack(
    pady=15
)

root.bind("<Return>", lambda event: search_contact())
root.mainloop()