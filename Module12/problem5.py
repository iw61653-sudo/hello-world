from pathlib import Path

names = []
averages = []
with open(Path(__file__).with_name("players.txt")) as file:
    for line in file:
        name, average = line.split()
        names.append(name)
        averages.append(float(average))

def display(names, averages):
    for i in range(len(names)):
        print(names[i], format(averages[i], ".3f"))

def search(names, averages, target):
    for i in range(len(names)):
        if names[i].lower() == target.lower():
            print(names[i], format(averages[i], ".3f"))
            return
    print("Name not found")

display(names, averages)
while True:
    target = input("Enter last name (or quit): ")
    if target.lower() == "quit":
        break
    search(names, averages, target)
