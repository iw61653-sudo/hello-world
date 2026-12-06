# Module 13 - Problem 1
# Student grades dictionary
students = {'John': 90, 'Maria': 85, 'David': 92, 'Sarah': 88, 'Michael': 95}

print(f"{'Student Name':<20}{'Grade':>10}")
print('-' * 30)
for name, grade in students.items():
    print(f'{name:<20}{grade:>10}')

average = sum(students.values()) / len(students)
print('-' * 30)
print(f"{'Class Average':<20}{average:>10.2f}")
