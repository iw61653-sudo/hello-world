def calculate_discount(quantity, price, discount_rate):
    subtotal = quantity * price
    discount_amount = subtotal * discount_rate
    discounted_price = subtotal - discount_amount
    return discount_amount, discounted_price


def main():
    quantity = int(input("Enter quantity: "))
    price = float(input("Enter unit price: "))
    discount_rate = float(input("Enter discount rate (example: 0.10 for 10%): "))
    discount_amount, discounted_price = calculate_discount(quantity, price, discount_rate)
    print(f"Quantity: {quantity}")
    print(f"Unit price: ${price:.2f}")
    print(f"Discount amount: ${discount_amount:.2f}")
    print(f"Discounted price: ${discounted_price:.2f}")


if __name__ == "__main__":
    main()
