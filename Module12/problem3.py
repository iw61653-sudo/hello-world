from pathlib import Path

names = []
scores = []
with open(Path(__file__).with_name("students.txt")) as file:
    for line in file:
        name, score = line.split()
        names.append(name)
        scores.append(int(score))

def display(names, scores):
    for i in range(len(names)):
        print(names[i], scores[i])

def display_reverse(names, scores):
    for i in range(len(names) - 1, -1, -1):
        print(names[i], scores[i])

def display_high_low(names, scores):
    high_var = 0
    low_var = 999
    high_index = 0
    low_index = 0
    for i in range(len(scores)):
        if scores[i] > high_var:
            high_var = scores[i]
            high_index = i
        if scores[i] < low_var:
            low_var = scores[i]
            low_index = i
    print("Highest score:", names[high_index], high_var)
    print("Lowest score:", names[low_index], low_var)

print("Original order:")
display(names, scores)
print("\nReverse order:")
display_reverse(names, scores)

print()
display_high_low(names, scores)
