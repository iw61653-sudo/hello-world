def display(names):
    for i in range(len(names)):
        print(names[i])

def display_reverse(names):
    for i in range(len(names) - 1, -1, -1):
        print(names[i])

names = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis', 'Wilson', 'Taylor']
print("Original order:")
display(names)
print("\nReverse order:")
display_reverse(names)
