# Student Expense Tracker

A simple desktop application for recording and reviewing personal expenses. The app is built with Python's Tkinter GUI toolkit and stores records in a local SQLite database.

## Features

- Add an expense with a date, category, amount, and description
- View all saved expenses in a sortable table
- Delete a selected expense
- Calculate the total expense amount
- Calculate expenses for the current month
- Refresh saved records from the database
- Validate dates and require a positive expense amount

## Expense Categories

- Food
- Travel
- Education
- Shopping
- Entertainment
- Other

## Requirements

- Python 3
- Tkinter, included with most standard Python installations
- SQLite, provided by Python's `sqlite3` module

No third-party Python packages are required.

## Run the Application

Clone the repository and start the application from the project directory:

```bash
git clone https://github.com/guneshpatil1/Student_Expense_Tracker.git
cd Student_Expense_Tracker
python3 expense_tracker.py
```

On Windows, you can usually run the file with:

```powershell
py expense_tracker.py
```

If a graphical Tkinter environment is unavailable, install the Tkinter package provided by your operating system or Python distribution.

## How to Use

1. Confirm or edit the date in `YYYY-MM-DD` format.
2. Select an expense category.
3. Enter a positive amount.
4. Add an optional description.
5. Click **Add Expense** to save the record.
6. Select a row and click **Delete Expense** to remove it.
7. Click **Refresh** to reload records from the database.

The app automatically shows the overall total and the total for the current month.

## Project Files

- `expense_tracker.py` - Contains the Tkinter interface, validation, and SQLite operations.
- `expenses.db` - SQLite database containing saved expense records.
- `README.md` - Project overview and usage instructions.

## Database Schema

The application creates an `expenses` table automatically if it does not exist:

| Column | Type | Description |
| --- | --- | --- |
| `id` | INTEGER | Primary key and auto-incrementing record identifier |
| `expense_date` | TEXT | Expense date in `YYYY-MM-DD` format |
| `category` | TEXT | One of the available expense categories |
| `amount` | REAL | Positive expense amount |
| `description` | TEXT | Optional expense details |

## Data Storage

The database file is `expenses.db` in the directory from which the application is run. Keep this file alongside `expense_tracker.py` to preserve saved records.
