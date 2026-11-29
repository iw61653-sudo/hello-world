def display(names, scores):
    for i in range(len(names)):
        print(names[i], scores[i])

def display_reverse(names, scores):
    for i in range(len(names) - 1, -1, -1):
        print(names[i], scores[i])

names = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis', 'Wilson', 'Taylor']
scores = [85, 92, 78, 96, 88, 74, 91, 83, 89, 80]
print("Original order:")
display(names, scores)
print("\nReverse order:")
display_reverse(names, scores)
