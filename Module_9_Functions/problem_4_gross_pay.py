def determine_pay_rate(job_code):
    if job_code == "L":
        return 25.00
    elif job_code == "A":
        return 30.00
    elif job_code == "J":
        return 50.00
    return 0


def main():
    total_gross_pay = 0
    while True:
        last_name = input("Enter employee last name (or Q to quit): ").strip()
        if last_name.upper() == "Q":
            break
        job_code = input("Enter job code (L, A, or J): ").strip().upper()
        rate = determine_pay_rate(job_code)
        if rate == 0:
            print("Invalid job code.")
            continue
        try:
            hours = float(input("Enter hours worked: "))
            if hours < 0:
                print("Hours cannot be negative.")
                continue
        except ValueError:
            print("Please enter valid hours.")
            continue
        if hours > 40:
            gross_pay = 40 * rate + (hours - 40) * rate * 1.5
        else:
            gross_pay = hours * rate
        total_gross_pay += gross_pay
        print(f"Employee: {last_name} | Gross pay: ${gross_pay:,.2f}")
    print(f"Total gross pay for all employees: ${total_gross_pay:,.2f}")


if __name__ == "__main__":
    main()
