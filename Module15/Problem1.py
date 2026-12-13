# Module 15 - Problem 1
# Employee and Manager bonus calculation

class Employee:
    def __init__(self, first_name, last_name, salary):
        self.first_name = first_name
        self.last_name = last_name
        self.salary = salary

    def compute_bonus(self, rate):
        return self.salary * rate

class Manager(Employee):
    def long_term_bonus(self):
        return self.salary * 0.40

employee1 = Employee('John', 'Smith', 50000)
employee2 = Employee('Jane', 'Brown', 60000)
manager1 = Manager('David', 'Jones', 80000)
manager2 = Manager('Maria', 'Garcia', 100000)

rate = float(input('Enter bonus rate as a percentage (example: 10): ')) / 100

for employee in [employee1, employee2, manager1, manager2]:
    print(f'\n{type(employee).__name__}: {employee.first_name} {employee.last_name}')
    print(f'Salary: ${employee.salary:,.2f}')
    print(f'Bonus rate: {rate:.2%}')
    print(f'Employee bonus: ${employee.compute_bonus(rate):,.2f}')
    if isinstance(employee, Manager):
        print(f'Long term bonus: ${employee.long_term_bonus():,.2f}')
