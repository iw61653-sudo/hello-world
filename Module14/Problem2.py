# Module 14 - Problem 2
# Student tuition calculation

class Student:
    def __init__(self, first_name, last_name, district_code, credits):
        self.first_name = first_name
        self.last_name = last_name
        self.district_code = district_code.upper()
        self.credits = credits

    def compute_tuition(self):
        if self.district_code == 'I':
            rate = 250.00
        else:
            rate = 500.00
        return self.credits * rate

student1 = Student('John', 'Smith', 'I', 12)
student2 = Student('Maria', 'Garcia', 'O', 12)

for student in [student1, student2]:
    print(f'Student: {student.first_name} {student.last_name}')
    print(f'District code: {student.district_code}')
    print(f'Enrolled credits: {student.credits}')
    print(f'Tuition owed: ${student.compute_tuition():,.2f}')
    print()
