def compute_extended_price(quantity, unit_price):
    total = quantity * unit_price
    if total > 10000:
        total = total * 0.90
    return total


def main():
    total_extended_price = 0
    while True:
        entry = input("Enter quantity (or Q to quit): ").strip()
        if entry.upper() == "Q":
            break
        try:
            quantity = int(entry)
            price = float(input("Enter unit price: "))
            if quantity < 0 or price < 0:
                print("Quantity and price cannot be negative.")
                continue
        except ValueError:
            print("Please enter valid numbers.")
            continue
        extended_price = compute_extended_price(quantity, price)
        total_extended_price += extended_price
        print(f"Quantity: {quantity} | Unit price: ${price:,.2f} | Extended price: ${extended_price:,.2f}")
    print(f"Total extended price for all items: ${total_extended_price:,.2f}")


if __name__ == "__main__":
    main()
