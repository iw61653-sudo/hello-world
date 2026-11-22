def calculate_sales_report(sales):
    if sales > 100000:
        commission = sales * 0.10
    else:
        commission = sales * 0.05
    next_year_target = sales * 0.05
    return commission, next_year_target


def main():
    last_name = input("Enter salesperson's last name: ")
    sales = float(input("Enter sales amount: "))
    commission, next_year_target = calculate_sales_report(sales)
    print(f"Salesperson: {last_name}")
    print(f"Commission: ${commission:.2f}")
    print(f"Next year's target (5% of sales): ${next_year_target:.2f}")


if __name__ == "__main__":
    main()
