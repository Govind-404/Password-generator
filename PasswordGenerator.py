import tkinter as tk
from tkinter import messagebox
import string
import random
import pyperclip

# Password generation logic
def generate_password():
    try:
        length = int(length_entry.get())
        if length < 4:
            messagebox.showwarning("Weak Password", "Password length should be at least 4.")
            return
    except ValueError:
        messagebox.showerror("Input Error", "Please enter a valid number for length.")
        return

    char_sets = []
    if var_upper.get():
        char_sets.append(string.ascii_uppercase)
    if var_lower.get():
        char_sets.append(string.ascii_lowercase)
    if var_digits.get():
        char_sets.append(string.digits)
    if var_symbols.get():
        char_sets.append(string.punctuation)

    if not char_sets:
        messagebox.showerror("Selection Error", "Please select at least one character set.")
        return

    # Ensure password has at least one character from each selected set
    password = [random.choice(char_set) for char_set in char_sets]

    # Fill the rest of the password
    all_chars = ''.join(char_sets)
    password += random.choices(all_chars, k=length - len(password))

    random.shuffle(password)
    final_password = ''.join(password)

    result_var.set(final_password)

# Clipboard copy
def copy_to_clipboard():
    password = result_var.get()
    if password:
        pyperclip.copy(password)
        messagebox.showinfo("Copied", "Password copied to clipboard.")
    else:
        messagebox.showwarning("Empty", "No password to copy.")

# GUI setup
root = tk.Tk()
root.title("Advanced Password Generator")
root.geometry("400x350")
root.resizable(False, False)

# Title label
tk.Label(root, text="Advanced Password Generator", font=("Arial", 16, "bold")).pack(pady=10)

# Length input
frame_length = tk.Frame(root)
frame_length.pack(pady=5)
tk.Label(frame_length, text="Password Length:").pack(side=tk.LEFT, padx=5)
length_entry = tk.Entry(frame_length, width=5)
length_entry.pack(side=tk.LEFT)
length_entry.insert(0, "12")

# Character type checkboxes
var_upper = tk.BooleanVar(value=True)
var_lower = tk.BooleanVar(value=True)
var_digits = tk.BooleanVar(value=True)
var_symbols = tk.BooleanVar(value=True)

tk.Checkbutton(root, text="Include Uppercase (A-Z)", variable=var_upper).pack(anchor="w", padx=20)
tk.Checkbutton(root, text="Include Lowercase (a-z)", variable=var_lower).pack(anchor="w", padx=20)
tk.Checkbutton(root, text="Include Numbers (0-9)", variable=var_digits).pack(anchor="w", padx=20)
tk.Checkbutton(root, text="Include Symbols (!@#...)", variable=var_symbols).pack(anchor="w", padx=20)

# Generate button
tk.Button(root, text="Generate Password", command=generate_password, bg="#4CAF50", fg="white").pack(pady=10)

# Result display
result_var = tk.StringVar()
tk.Entry(root, textvariable=result_var, font=("Courier", 14), justify="center", state="readonly", width=30).pack(pady=5)

# Copy button
tk.Button(root, text="Copy to Clipboard", command=copy_to_clipboard).pack(pady=5)

# Run the application
root.mainloop()
