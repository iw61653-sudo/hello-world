# Module 16 - Problem 2
# Employee bonus calculator with graphical input
import tkinter as tk
from tkinter import simpledialog, messagebox
from pathlib import Path

# Stores employee information and calculates bonuses.
class Employee:
    # Initializes the employee's name and salary.
    def __init__(self, first_name, last_name, salary):
        self.first_name = first_name
        self.last_name = last_name
        self.salary = salary

    # Returns the salary multiplied by the bonus rate.
    def compute_bonus(self, rate):
        return self.salary * rate

# Formats employee information and calculated bonus for display.
def format_results(employee, rate):
    return (f"Employee: {employee.first_name} {employee.last_name}\n"
            f"Salary: ${employee.salary:,.2f}\n"
            f"Bonus rate: {rate:.2%}\n"
            f"Employee bonus: ${employee.compute_bonus(rate):,.2f}")

# Creates the results file if missing or appends to an existing file.
def save_results(results, file_path):
    with open(file_path, 'a', encoding='utf-8') as results_file:
        results_file.write(results + '\n' + '-' * 40 + '\n')

# Opens a graphical input window and displays the calculated results.
def main():
    root = tk.Tk()
    root.withdraw()
    try:
        employee = Employee('John', 'Smith', 50000)
        percentage = simpledialog.askfloat(
            'Employee Bonus Calculator',
            'Enter bonus rate as a percentage (example: 10):',
            parent=root, minvalue=0)
        if percentage is None:
            return
        rate = percentage / 100
        results = format_results(employee, rate)
        print(results)
        file_path = Path(__file__).resolve().parent / 'EmployeeResults.txt'
        save_results(results, file_path)
        print('Results saved to EmployeeResults.txt')
        messagebox.showinfo('Employee Bonus Results', results + "\n\nSaved to EmployeeResults.txt", parent=root)
    finally:
        root.destroy()

if __name__ == '__main__':
    main()
