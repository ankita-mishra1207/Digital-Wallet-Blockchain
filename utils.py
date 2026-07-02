import tkinter as tk
from tkinter import messagebox
from tkinter import ttk


def show_info(title, message):

    messagebox.showinfo(title, message)


def show_error(title, message):

    messagebox.showerror(title, message)


def show_warning(title, message):

    messagebox.showwarning(title, message)


def center_window(window, width, height):

    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()

    x = int((screen_width / 2) - (width / 2))
    y = int((screen_height / 2) - (height / 2))

    window.geometry(f"{width}x{height}+{x}+{y}")


def clear_frame(frame):

    for widget in frame.winfo_children():
        widget.destroy()


def create_title(parent, text):

    label = tk.Label(
        parent,
        text=text,
        font=("Arial", 20, "bold")
    )

    label.pack(pady=15)

    return label


def create_button(parent, text, command):

    button = tk.Button(
        parent,
        text=text,
        width=25,
        height=2,
        command=command,
        font=("Arial", 11)
    )

    button.pack(pady=6)

    return button


def create_label(parent, text):

    label = tk.Label(
        parent,
        text=text,
        font=("Arial", 11)
    )

    label.pack(pady=5)

    return label


def create_entry(parent, show=None):

    entry = tk.Entry(
        parent,
        width=35,
        font=("Arial", 11),
        show=show
    )

    entry.pack(pady=5)

    return entry


def create_table(parent, columns):

    table = ttk.Treeview(
        parent,
        columns=columns,
        show="headings",
        height=12
    )

    for column in columns:

        table.heading(column, text=column)
        table.column(column, width=140, anchor="center")

    return table


def copy_to_clipboard(window, text):

    window.clipboard_clear()
    window.clipboard_append(text)
    window.update()

    show_info(
        "Copied",
        "Copied to Clipboard!"
    )


def format_balance(balance):

    return f"{balance} Coins"


def shorten_hash(hash_value, length=18):

    if len(hash_value) <= length:
        return hash_value

    return hash_value[:length] + "..."


def separator(parent):

    line = tk.Frame(
        parent,
        height=2,
        bd=1,
        relief="sunken"
    )

    line.pack(fill="x", padx=10, pady=10)

    return line