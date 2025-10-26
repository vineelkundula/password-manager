import tkinter as tk
from tkinter import messagebox
import json
import random
import string
import os

# ---------- PASSWORD GENERATOR ----------
def generate_password():
    length = 12
    chars = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(chars) for _ in range(length))
    entry_password.delete(0, tk.END)
    entry_password.insert(0, password)

# ---------- SAVE PASSWORD ----------
def save_password():
    website = entry_website.get()
    username = entry_username.get()
    password = entry_password.get()

    if not website or not username or not password:
        messagebox.showwarning("Error", "Please fill in all fields.")
        return

    new_data = {website: {"username": username, "password": password}}

    try:
        if os.path.exists("data.json"):
            with open("data.json", "r") as file:
                data = json.load(file)
        else:
            data = {}
    except json.JSONDecodeError:
        data = {}

    data.update(new_data)

    with open("data.json", "w") as file:
        json.dump(data, file, indent=4)

    entry_website.delete(0, tk.END)
    entry_password.delete(0, tk.END)
    messagebox.showinfo("Saved", f"Credentials for {website} saved successfully!")

# ---------- FIND PASSWORD ----------
def find_password():
    website = entry_website.get()
    try:
        with open("data.json", "r") as file:
            data = json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        messagebox.showerror("Error", "No data file found.")
        return

    if website in data:
        username = data[website]["username"]
        password = data[website]["password"]
        messagebox.showinfo(website, f"Username: {username}\nPassword: {password}")
    else:
        messagebox.showerror("Error", f"No details for {website} found.")

# ---------- UI SETUP ----------
window = tk.Tk()
window.title("Password Manager")
window.config(padx=40, pady=40)

# Labels
tk.Label(window, text="Website:").grid(row=0, column=0)
tk.Label(window, text="Username/Email:").grid(row=1, column=0)
tk.Label(window, text="Password:").grid(row=2, column=0)

# Entries
entry_website = tk.Entry(window, width=35)
entry_website.grid(row=0, column=1, columnspan=2)
entry_username = tk.Entry(window, width=35)
entry_username.grid(row=1, column=1, columnspan=2)
entry_username.insert(0, "youremail@example.com")
entry_password = tk.Entry(window, width=21)
entry_password.grid(row=2, column=1)

# Buttons
tk.Button(window, text="Generate", command=generate_password).grid(row=2, column=2)
tk.Button(window, text="Save", width=36, command=save_password).grid(row=3, column=1, columnspan=2)
tk.Button(window, text="Find", width=13, command=find_password).grid(row=0, column=3)

window.mainloop()
