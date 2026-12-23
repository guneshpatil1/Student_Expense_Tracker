
import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import date

# Database connection
conn = sqlite3.connect("expenses.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS expenses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    expense_date TEXT,
    category TEXT,
    amount REAL,
    description TEXT
)
""")
conn.commit()

# Main window
root = tk.Tk()
root.title("Student Expense Tracker")
root.geometry("850x600")
root.configure(bg="#f0f2f5")

# Heading
heading = tk.Label(
    root,
    text="STUDENT EXPENSE TRACKER",
    font=("Arial", 22, "bold"),
    bg="#263859",
    fg="white",
    pady=15
)
heading.pack(fill="x")

# Input frame
frame = tk.Frame(root, bg="#f0f2f5", padx=20, pady=15)
frame.pack(fill="x")

tk.Label(frame, text="Date (YYYY-MM-DD)",
         bg="#f0f2f5").grid(row=0, column=0, padx=5, pady=5)

date_entry = tk.Entry(frame, width=20)
date_entry.grid(row=0, column=1, padx=5)
date_entry.insert(0, str(date.today()))

tk.Label(frame, text="Category",
         bg="#f0f2f5").grid(row=1, column=0, padx=5, pady=5)

category_box = ttk.Combobox(
    frame,
    values=["Food", "Travel", "Education",
            "Shopping", "Entertainment", "Other"],
    state="readonly",
    width=18
)
category_box.grid(row=1, column=1, padx=5)
category_box.set("Food")

tk.Label(frame, text="Amount (₹)",
         bg="#f0f2f5").grid(row=0, column=2, padx=5)

amount_entry = tk.Entry(frame, width=20)
amount_entry.grid(row=0, column=3, padx=5)

tk.Label(frame, text="Description",
         bg="#f0f2f5").grid(row=1, column=2, padx=5)

description_entry = tk.Entry(frame, width=20)
description_entry.grid(row=1, column=3, padx=5)

# Expense table
columns = ("ID", "Date", "Category", "Amount", "Description")

table = ttk.Treeview(
    root, columns=columns, show="headings", height=15
)

for col in columns:
    table.heading(col, text=col)
    table.column(col, width=150)

table.pack(fill="both", expand=True, padx=20, pady=10)

# Summary labels
total_label = tk.Label(
    root, text="Total Expenses: ₹0.00",
    font=("Arial", 14, "bold"),
    bg="#f0f2f5", fg="#263859"
)
total_label.pack(pady=5)

monthly_label = tk.Label(
    root, text="This Month: ₹0.00",
    font=("Arial", 12, "bold"),
    bg="#f0f2f5", fg="#263859"
)
monthly_label.pack(pady=5)


# Refresh table and totals
def refresh_data():
    for item in table.get_children():
        table.delete(item)

    cursor.execute(
        "SELECT * FROM expenses ORDER BY expense_date DESC"
    )
    records = cursor.fetchall()

    total = 0
    monthly_total = 0
    current_month = date.today().strftime("%Y-%m")

    for record in records:
        table.insert("", "end", values=record)

        total += record[3]

        if record[1].startswith(current_month):
            monthly_total += record[3]

    total_label.config(
        text=f"Total Expenses: ₹{total:.2f}"
    )

    monthly_label.config(
        text=f"This Month: ₹{monthly_total:.2f}"
    )


# Add expense
def add_expense():
    expense_date = date_entry.get().strip()
    category = category_box.get()
    amount = amount_entry.get().strip()
    description = description_entry.get().strip()

    try:
        date.fromisoformat(expense_date)
        amount_value = float(amount)

        if amount_value <= 0:
            raise ValueError

    except ValueError:
        messagebox.showerror(
            "Invalid Input",
            "Enter a valid date and positive amount."
        )
        return

    if not category:
        messagebox.showerror("Error", "Select a category.")
        return

    cursor.execute("""
        INSERT INTO expenses
        (expense_date, category, amount, description)
        VALUES (?, ?, ?, ?)
    """, (expense_date, category, amount_value, description))

    conn.commit()

    amount_entry.delete(0, tk.END)
    description_entry.delete(0, tk.END)

    refresh_data()
    messagebox.showinfo("Success", "Expense added successfully!")


# Delete selected expense
def delete_expense():
    selected = table.selection()

    if not selected:
        messagebox.showwarning(
            "Warning", "Please select an expense first."
        )
        return

    expense_id = table.item(selected[0])["values"][0]

    cursor.execute(
        "DELETE FROM expenses WHERE id = ?", (expense_id,)
    )
    conn.commit()

    refresh_data()
    messagebox.showinfo("Success", "Expense deleted successfully!")


# Buttons
button_frame = tk.Frame(root, bg="#f0f2f5")
button_frame.pack(pady=10)

tk.Button(
    button_frame, text="Add Expense",
    command=add_expense,
    bg="#263859", fg="white",
    width=18
).grid(row=0, column=0, padx=10)

tk.Button(
    button_frame, text="Delete Expense",
    command=delete_expense,
    bg="#c0392b", fg="white",
    width=18
).grid(row=0, column=1, padx=10)

tk.Button(
    button_frame, text="Refresh",
    command=refresh_data,
    bg="#287a55", fg="white",
    width=18
).grid(row=0, column=2, padx=10)


# Load saved records
refresh_data()

# Run application
try:
    root.mainloop()
finally:
    conn.close()
