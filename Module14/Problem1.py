# Module 14 - Problem 1
# Employee bonus calculation

class Employee:
    def __init__(self, first_name, last_name, salary):
        self.first_name = first_name
        self.last_name = last_name
        self.salary = salary

    def compute_bonus(self, rate):
        return self.salary * rate

employee = Employee('John', 'Smith', 50000)
rate = float(input('Enter bonus rate as a percentage (example: 10): ')) / 100
print(f'Employee: {employee.first_name} {employee.last_name}')
print(f'Salary: ${employee.salary:,.2f}')
print(f'Bonus rate: {rate:.2%}')
print(f'Employee bonus: ${employee.compute_bonus(rate):,.2f}')
