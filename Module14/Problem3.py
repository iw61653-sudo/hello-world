# Module 14 - Problem 3
# Student tuition using a dictionary

class Student:
    def __init__(self, first_name, last_name, district_code, credits):
        self.first_name = first_name
        self.last_name = last_name
        self.district_code = district_code.upper()
        self.credits = credits

    def compute_tuition(self):
        rates = {'I': 250.00, 'O': 500.00,
                 'X': 800.00, 'G': 250.00}
        return self.credits * rates[self.district_code]

# Create one student for each district code.
students = [Student('John', 'Smith', 'I', 12),
            Student('Maria', 'Garcia', 'O', 12),
            Student('David', 'Lee', 'X', 12),
            Student('Sarah', 'Brown', 'G', 12)]

print(f"{'Student Name':<20}{'Code':<8}{'Credits':>8}{'Tuition':>15}")
print('-' * 51)
for student in students:
    name = student.first_name + ' ' + student.last_name
    tuition = f'${student.compute_tuition():,.2f}'
    print(f'{name:<20}{student.district_code:<8}{student.credits:>8}{tuition:>15}')
