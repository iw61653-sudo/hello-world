# Module 13 - Problem 2
# Student and class grade averages
students = {
    'John': [90, 85, 95],
    'Maria': [85, 90, 88],
    'David': [92, 89, 94],
    'Sarah': [88, 92, 90],
    'Michael': [95, 98, 96]
}

# Calculate the class average for each of the three grades.
def class_averages(students):
    averages = []
    for i in range(3):
        total = 0
        for grades in students.values():
            total += grades[i]
        averages.append(total / len(students))
    return averages

print(f"{'Student Name':<20}{'Average':>10}")
print('-' * 30)
for name, grades in students.items():
    average = sum(grades) / len(grades)
    print(f'{name:<20}{average:>10.2f}')

print('\nClass Grade Averages')
print('-' * 30)
averages = class_averages(students)
for i in range(3):
    print(f'Grade {i + 1} Average: {averages[i]:.2f}')
