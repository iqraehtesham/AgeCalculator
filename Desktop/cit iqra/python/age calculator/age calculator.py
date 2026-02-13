import tkinter as tk
from tkinter import messagebox
from datetime import date

window = tk.Tk()
window.title("Age Calculator")
window.geometry("350x350")
window.resizable(False, False)

tk.Label(window, text="Enter Date of Birth", font=("Arial", 12, "bold")).pack(pady=10)

tk.Label(window, text="Day").pack()
day_entry = tk.Entry(window)
day_entry.pack()

tk.Label(window, text="Month").pack()
month_entry = tk.Entry(window)
month_entry.pack()

tk.Label(window, text="Year").pack()
year_entry = tk.Entry(window)
year_entry.pack()

def calculate_age():
    try:
        day = int(day_entry.get())
        month = int(month_entry.get())
        year = int(year_entry.get())

        if day <= 0 or month <= 0 or year <= 0:
            messagebox.showerror("Error", "Please enter valid numbers")
            return

        birth_date = date(year, month, day)
        today = date.today()

        if birth_date > today:
            messagebox.showerror("Error", "Birth date cannot be in future")
            return

        age_years = today.year - birth_date.year
        age_months = today.month - birth_date.month
        age_days = today.day - birth_date.day

        if age_days < 0:
            age_months -= 1
            age_days += 30

        if age_months < 0:
            age_years -= 1
            age_months += 12

        result_label.config(
            text=f"Age:\n{age_years} Years\n{age_months} Months\n{age_days} Days"
        )

    except ValueError:
        messagebox.showerror("Error", "Please fill all fields correctly")

tk.Button(window, text="Calculate Age", command=calculate_age).pack(pady=15)

result_label = tk.Label(window, text="", font=("Arial", 11))
result_label.pack()

window.mainloop()
