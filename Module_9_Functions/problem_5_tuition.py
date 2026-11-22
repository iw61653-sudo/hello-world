def compute_tuition(credit_hours, district_code):
    if district_code == "I":
        return credit_hours * 250
    elif district_code == "O":
        return credit_hours * 550
    return 0


def main():
    total_tuition = 0
    while True:
        last_name = input("Enter student last name (or Q to quit): ").strip()
        if last_name.upper() == "Q":
            break
        try:
            credit_hours = float(input("Enter credit hours: "))
            if credit_hours < 0:
                print("Credit hours cannot be negative.")
                continue
        except ValueError:
            print("Please enter valid credit hours.")
            continue
        district_code = input("Enter district code (I or O): ").strip().upper()
        if district_code not in ("I", "O"):
            print("Invalid district code.")
            continue
        tuition = compute_tuition(credit_hours, district_code)
        total_tuition += tuition
        print(f"Student: {last_name} | Tuition owed: ${tuition:,.2f}")
    print(f"Total tuition owed: ${total_tuition:,.2f}")


if __name__ == "__main__":
    main()
