import tkinter as tk
from tkinter import messagebox, filedialog

def calculate_rent():
    try:
        rent = int(entry_rent.get())
        food = int(entry_food.get())
        electricity_spend = int(entry_electricity.get())
        charge_per_unit = int(entry_charge.get())
        persons = int(entry_persons.get())

        total_bill = electricity_spend * charge_per_unit
        total_rent = (rent + food + total_bill) // persons

        result_label.config(text=f"Rent per person = ₹{total_rent}")
        global last_result
        last_result = f"""
        🏠 Rent Calculator Result
        ----------------------------
        Flat/Hostel Rent: ₹{rent}
        Food Cost: ₹{food}
        Electricity Units: {electricity_spend}
        Charge per Unit: ₹{charge_per_unit}
        Persons: {persons}
        ----------------------------
        Rent per Person: ₹{total_rent}
        """
    except ValueError:
        messagebox.showerror("Invalid Input", "Please enter only numbers!")

def save_to_file():
    if not last_result:
        messagebox.showwarning("No Data", "Please calculate rent before saving!")
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text files", "*.txt")]
    )
    if file_path:
        with open(file_path, "w") as file:
            file.write(last_result)
        messagebox.showinfo("Saved", f"Results saved to {file_path}")

# Main window
root = tk.Tk()
root.title("Rent Calculator")
root.geometry("420x420")
root.config(bg="#f0f0f0")

last_result = ""

# Heading
heading = tk.Label(root, text="🏠 Rent Calculator", font=("Arial", 16, "bold"), bg="#f0f0f0")
heading.pack(pady=10)

# Input fields
frame = tk.Frame(root, bg="#f0f0f0")
frame.pack(pady=5)

tk.Label(frame, text="Flat/Hostel Rent:", bg="#f0f0f0").grid(row=0, column=0, sticky="w", padx=5, pady=5)
entry_rent = tk.Entry(frame)
entry_rent.grid(row=0, column=1, pady=5)

tk.Label(frame, text="Food Cost:", bg="#f0f0f0").grid(row=1, column=0, sticky="w", padx=5, pady=5)
entry_food = tk.Entry(frame)
entry_food.grid(row=1, column=1, pady=5)

tk.Label(frame, text="Electricity Units:", bg="#f0f0f0").grid(row=2, column=0, sticky="w", padx=5, pady=5)
entry_electricity = tk.Entry(frame)
entry_electricity.grid(row=2, column=1, pady=5)

tk.Label(frame, text="Charge per Unit:", bg="#f0f0f0").grid(row=3, column=0, sticky="w", padx=5, pady=5)
entry_charge = tk.Entry(frame)
entry_charge.grid(row=3, column=1, pady=5)

tk.Label(frame, text="Number of Persons:", bg="#f0f0f0").grid(row=4, column=0, sticky="w", padx=5, pady=5)
entry_persons = tk.Entry(frame)
entry_persons.grid(row=4, column=1, pady=5)

# Buttons
btn_frame = tk.Frame(root, bg="#f0f0f0")
btn_frame.pack(pady=15)

calc_btn = tk.Button(btn_frame, text="Calculate", command=calculate_rent, bg="#4CAF50", fg="white", font=("Arial", 12, "bold"))
calc_btn.grid(row=0, column=0, padx=10)

save_btn = tk.Button(btn_frame, text="Save Result", command=save_to_file, bg="#2196F3", fg="white", font=("Arial", 12, "bold"))
save_btn.grid(row=0, column=1, padx=10)

# Result Label
result_label = tk.Label(root, text="", font=("Arial", 14, "bold"), fg="blue", bg="#f0f0f0")
result_label.pack(pady=10)

root.mainloop()
