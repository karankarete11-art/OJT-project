import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import string
import random

def generate_password():
    try:
        length = int(length_entry.get())
    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number for password length.")
        return

    if length <= 0:
        messagebox.showerror("Error", "Please enter a positive password length.")
        return
    if length > 128:
        messagebox.showerror("Error", "Password length is too long (max 128).")
        return

    character_set = ''
    if uppercase_var.get():
        character_set += string.ascii_uppercase
    if lowercase_var.get():
        character_set += string.ascii_lowercase
    if digits_var.get():
        character_set += string.digits
    if symbols_var.get():
        character_set += string.punctuation

    if not character_set:
        messagebox.showerror("Error", "Please select at least one character set.")
        return

    password = ''.join(random.choice(character_set) for _ in range(length))
    password_entry.delete(0, 'end')
    password_entry.insert('end', password)

def copy_password():
    password = password_entry.get()
    if password:
        root.clipboard_clear()
        root.clipboard_append(password)
        root.update() # Keep it on the clipboard after closing
        messagebox.showinfo("Password Copied", "Password copied to clipboard successfully!")
    else:
        messagebox.showwarning("No Password", "No password to copy!")

root = tk.Tk()
root.title("Random Password Generator")
root.geometry("400x500")
root.configure(bg="#f0f0f0")

frame = tk.Frame(root, bg="#f0f0f0")
frame.pack(expand=True, padx=20, pady=20)

length_label = tk.Label(frame, text="Password Length:", bg="#f0f0f0", font=("Helvetica", 12))
length_label.grid(row=0, column=0, sticky="w", pady=5)

length_entry = tk.Entry(frame, font=("Helvetica", 12), width=10)
length_entry.insert(0, "12")
length_entry.grid(row=0, column=1, sticky="w", pady=5)

uppercase_var = tk.BooleanVar(value=True)
uppercase_checkbox = tk.Checkbutton(frame, text="Uppercase (A-Z)", variable=uppercase_var, bg="#f0f0f0", font=("Helvetica", 10))
uppercase_checkbox.grid(row=1, column=0, columnspan=2, sticky="w", pady=2)

lowercase_var = tk.BooleanVar(value=True)
lowercase_checkbox = tk.Checkbutton(frame, text="Lowercase (a-z)", variable=lowercase_var, bg="#f0f0f0", font=("Helvetica", 10))
lowercase_checkbox.grid(row=2, column=0, columnspan=2, sticky="w", pady=2)

digits_var = tk.BooleanVar(value=True)
digits_checkbox = tk.Checkbutton(frame, text="Digits (0-9)", variable=digits_var, bg="#f0f0f0", font=("Helvetica", 10))
digits_checkbox.grid(row=3, column=0, columnspan=2, sticky="w", pady=2)

symbols_var = tk.BooleanVar()
symbols_checkbox = tk.Checkbutton(frame, text="Symbols (!@#$%...)", variable=symbols_var, bg="#f0f0f0", font=("Helvetica", 10))
symbols_checkbox.grid(row=4, column=0, columnspan=2, sticky="w", pady=2)

generate_button = tk.Button(frame, text="Generate Password", command=generate_password, bg="#4CAF50", fg="white", font=("Helvetica", 12, "bold"), relief="flat", padx=10, pady=5)
generate_button.grid(row=5, column=0, columnspan=2, pady=15, sticky="we")

password_entry = tk.Entry(frame, font=("Helvetica", 14), justify="center", bg="white", relief="flat", borderwidth=2)
password_entry.grid(row=6, column=0, columnspan=2, pady=10, sticky="we")

copy_button = tk.Button(frame, text="Copy to Clipboard", command=copy_password, bg="#008CBA", fg="white", font=("Helvetica", 12, "bold"), relief="flat", padx=10, pady=5)
copy_button.grid(row=7, column=0, columnspan=2, pady=5, sticky="we")

# Hover effects
def on_enter_gen(event):
    generate_button.config(bg="#45a049")

def on_leave_gen(event):
    generate_button.config(bg="#4CAF50")

def on_enter_copy(event):
    copy_button.config(bg="#007ba7")

def on_leave_copy(event):
    copy_button.config(bg="#008CBA")

generate_button.bind("<Enter>", on_enter_gen)
generate_button.bind("<Leave>", on_leave_gen)
copy_button.bind("<Enter>", on_enter_copy)
copy_button.bind("<Leave>", on_leave_copy)

root.mainloop()