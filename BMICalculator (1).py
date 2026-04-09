import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

def calculate_bmi(weight, height):
    """
    Calculates the Body Mass Index (BMI) based on weight and height.
    Returns the calculated BMI value.
    """
    if height == 0:
        return 0
    bmi = weight / (height ** 2)
    return bmi


def get_bmi_category(bmi):
    """
    Determines the BMI category based on the BMI value.
    Returns the BMI category as a string.
    """
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 25:
        return "Normal Weight"
    elif 25 <= bmi < 30:
        return "Overweight"
    else:
        return "Obese"


def flash_widget(widget, original_color, flash_color, steps=3):
    """
    Flashes a widget's background color without blocking the event loop.
    """
    def do_flash(count):
        if count > 0:
            widget.configure(background=flash_color)
            root.after(200, lambda: widget.configure(background=original_color))
            root.after(400, lambda: do_flash(count - 1))
    
    # Only try to flash if the widget supports 'background'
    try:
        do_flash(steps)
    except tk.TclError:
        pass


def calculate():
    try:
        weight_str = weight_entry.get().strip()
        height_str = height_entry.get().strip()
        
        if not weight_str or not height_str:
            messagebox.showwarning("Incomplete Input", "Please enter both weight and height.")
            return
            
        weight = float(weight_str)
        height = float(height_str)
        
        if weight <= 0 or height <= 0:
            messagebox.showerror("Invalid Input", "Weight and height must be positive numbers.")
            return

    except ValueError:
        messagebox.showerror("Error", "Please enter valid numeric values for weight and height.")
        return

    if weight_unit_var.get() == "lbs":
        weight = weight * 0.453592

    if height_unit_var.get() == "feet":
        height = height * 0.3048

    bmi = calculate_bmi(weight, height)
    bmi_category = get_bmi_category(bmi)

    bmi_label.config(text="BMI: {:.2f}".format(bmi))
    category_label.config(text="Category: {}".format(bmi_category))

    weight_range = get_weight_range(height)
    height_range = get_height_range(weight)

    weight_range_label.config(text="Suggested Weight Range: {:.2f} - {:.2f} kg".format(weight_range[0], weight_range[1]))
    height_range_label.config(text="Suggested Height Range: {:.2f} - {:.2f} meters".format(height_range[0], height_range[1]))

    # Flash the labels to draw attention
    flash_widget(bmi_label, "#f0f0f0", "#90EE90")
    flash_widget(category_label, "#f0f0f0", "#FFFFE0")


def get_weight_range(height):
    lower_limit = 18.5 * (height ** 2)
    upper_limit = 24.9 * (height ** 2)
    return lower_limit, upper_limit


def get_height_range(weight):
    lower_limit = (weight / 24.9) ** 0.5
    upper_limit = (weight / 18.5) ** 0.5
    return lower_limit, upper_limit


root = tk.Tk()
root.title("BMI Calculator")
root.geometry("450x450")
root.configure(bg="#f0f0f0")

main_frame = tk.Frame(root, bg="#f0f0f0", padx=20, pady=20)
main_frame.pack(expand=True, fill="both")

title_label = tk.Label(main_frame, text="BMI Calculator", font=("Helvetica", 16, "bold"), bg="#f0f0f0", fg="#333")
title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))

# Weight Input
tk.Label(main_frame, text="Weight:", font=("Helvetica", 11), bg="#f0f0f0").grid(row=1, column=0, sticky="w", pady=5)
weight_entry = tk.Entry(main_frame, font=("Helvetica", 11), width=15)
weight_entry.grid(row=1, column=1, pady=5, padx=5)
weight_unit_var = tk.StringVar(value="kgs")
weight_unit_combo = ttk.Combobox(main_frame, textvariable=weight_unit_var, values=("kgs", "lbs"), state="readonly", width=5)
weight_unit_combo.grid(row=1, column=2, padx=5)

# Height Input
tk.Label(main_frame, text="Height:", font=("Helvetica", 11), bg="#f0f0f0").grid(row=2, column=0, sticky="w", pady=5)
height_entry = tk.Entry(main_frame, font=("Helvetica", 11), width=15)
height_entry.grid(row=2, column=1, pady=5, padx=5)
height_unit_var = tk.StringVar(value="meters")
height_unit_combo = ttk.Combobox(main_frame, textvariable=height_unit_var, values=("meters", "feet"), state="readonly", width=5)
height_unit_combo.grid(row=2, column=2, padx=5)

# Calculate Button
calculate_button = tk.Button(main_frame, text="Calculate BMI", command=calculate, bg="#4CAF50", fg="white", font=("Helvetica", 12, "bold"), relief="flat", pady=10)
calculate_button.grid(row=3, column=0, columnspan=3, pady=20, sticky="we")

# Results
bmi_label = tk.Label(main_frame, text="BMI: --", font=("Helvetica", 12, "bold"), bg="#f0f0f0")
bmi_label.grid(row=4, column=0, columnspan=3, sticky="w", pady=5)

category_label = tk.Label(main_frame, text="Category: --", font=("Helvetica", 12), bg="#f0f0f0")
category_label.grid(row=5, column=0, columnspan=3, sticky="w", pady=5)

weight_range_label = tk.Label(main_frame, text="Suggested Weight Range: --", font=("Helvetica", 10), bg="#f0f0f0", fg="#555")
weight_range_label.grid(row=6, column=0, columnspan=3, sticky="w", pady=(10, 0))

height_range_label = tk.Label(main_frame, text="Suggested Height Range: --", font=("Helvetica", 10), bg="#f0f0f0", fg="#555")
height_range_label.grid(row=7, column=0, columnspan=3, sticky="w", pady=2)

# Hover effect for button
def on_enter(e):
    calculate_button.config(bg="#45a049")
def on_leave(e):
    calculate_button.config(bg="#4CAF50")

calculate_button.bind("<Enter>", on_enter)
calculate_button.bind("<Leave>", on_leave)

root.mainloop()
