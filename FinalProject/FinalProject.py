# CIS106 Final Project - IT Equipment Inventory Manager
# Manage equipment records and save the current inventory to a text file.
from pathlib import Path
import math

OUTPUT = Path(__file__).resolve().parent / 'InventoryResults.txt'

# Display navigation choices and return the user's selection.
def menu():
    print('\nIT EQUIPMENT INVENTORY MANAGER')
    print('1. Add equipment\n2. Delete equipment\n3. View inventory\n4. Save inventory\n5. Exit')
    return input('Choose an option: ').strip()

# Collect and validate equipment information before adding a record.
def add_item(inventory):
    name = input('Equipment name: ').strip()
    if not name:
        print('Name cannot be empty.')
        return
    try:
        quantity = int(input('Quantity: '))
        price = float(input('Price per item: $'))
        if quantity <= 0 or price < 0 or not math.isfinite(price) or not math.isfinite(quantity * price):
            raise ValueError
    except (ValueError, OverflowError):
        print('Enter a positive whole quantity and a valid nonnegative price.')
        return
    inventory.append({'name': name, 'quantity': quantity, 'price': price})
    print('Equipment added successfully.')

# Remove a record using its displayed item number.
def delete_item(inventory):
    if not inventory:
        print('Inventory is empty.')
        return
    view_items(inventory)
    try:
        number = int(input('Item number to delete: '))
        if not 1 <= number <= len(inventory):
            raise ValueError
    except ValueError:
        print('Invalid item number.')
        return
    item = inventory.pop(number - 1)
    print(item['name'] + ' deleted successfully.')

# Build an aligned inventory report and calculate the total value.
def build_report(inventory):
    width = max([20] + [len(item['name']) for item in inventory])
    lines = ['IT EQUIPMENT INVENTORY', f"{'No.':<5}{'Equipment':<{width}} {'Qty':>8} {'Unit price':>15} {'Value':>15}"]
    lines.append('-' * len(lines[1]))
    total = 0
    for number, item in enumerate(inventory, 1):
        value = item['quantity'] * item['price']
        total += value
        lines.append(f"{number:<5}{item['name']:<{width}} {item['quantity']:>8} {item['price']:>15,.2f} {value:>15,.2f}")
    if not inventory:
        lines.append('No equipment in inventory.')
    lines.append(f'Total inventory value: ${total:,.2f}')
    return '\n'.join(lines)

# Display the current inventory report on screen.
def view_items(inventory):
    print(build_report(inventory))

# Write the current inventory report to a file beside this program.
def save_items(inventory):
    try:
        OUTPUT.write_text(build_report(inventory) + '\n', encoding='utf-8')
        print('Inventory saved to InventoryResults.txt.')
    except OSError as error:
        print('Unable to save inventory:', error)

# Initialize the inventory and run the menu until the user exits.
def main():
    inventory = []
    while True:
        choice = menu()
        if choice == '1':
            add_item(inventory)
        elif choice == '2':
            delete_item(inventory)
        elif choice == '3':
            view_items(inventory)
        elif choice == '4':
            save_items(inventory)
        elif choice == '5':
            print('Goodbye!')
            break
        else:
            print('Invalid option. Choose 1 through 5.')

# Start the application when this file is run directly.
if __name__ == '__main__':
    main()
