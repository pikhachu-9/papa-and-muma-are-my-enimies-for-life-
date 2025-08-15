import tkinter as tk
from datetime import date

def calculate_age():
    try:
        day = int(entry_day.get())
        month = int(entry_month.get())
        year = int(entry_year.get())

        today = date.today()
        age = today.year - year - ((today.month, today.day) < (month, day))
        result_label.config(text=f"Your age is: {age} years")
    except ValueError:
        result_label.config(text="Please enter valid numbers")

root = tk.Tk()
root.title("Age Calculator")
root.geometry("400x250")

tk.Label(root, text="Enter your Date of Birth", font=("Arial", 14)).pack(pady=10)

frame = tk.Frame(root)
frame.pack()

tk.Label(frame, text="Day:").grid(row=0, column=0, padx=5)
entry_day = tk.Entry(frame, width=5)
entry_day.grid(row=0, column=1, padx=5)

tk.Label(frame, text="Month:").grid(row=0, column=2, padx=5)
entry_month = tk.Entry(frame, width=5)
entry_month.grid(row=0, column=3, padx=5)

tk.Label(frame, text="Year:").grid(row=0, column=4, padx=5)
entry_year = tk.Entry(frame, width=8)
entry_year.grid(row=0, column=5, padx=5)

tk.Button(root, text="Calculate Age", command=calculate_age, font=("Arial", 12)).pack(pady=10)

result_label = tk.Label(root, text="", font=("Arial", 14, "bold"))
result_label.pack()

root.mainloop()
