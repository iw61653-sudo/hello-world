def compute_mpg(miles, gallons):
    return miles / gallons


def main():
    trip_count = 0
    while True:
        destination = input("Enter destination city (or Q to quit): ").strip()
        if destination.upper() == "Q":
            break
        try:
            miles = float(input("Enter miles traveled: "))
            gallons = float(input("Enter gallons used: "))
            if miles < 0 or gallons <= 0:
                print("Miles cannot be negative and gallons must be greater than zero.")
                continue
        except ValueError:
            print("Please enter valid numbers.")
            continue
        mpg = compute_mpg(miles, gallons)
        trip_count += 1
        print(f"Destination: {destination} | Miles: {miles:.1f} | MPG: {mpg:.2f}")
    print(f"Number of trips entered: {trip_count}")


if __name__ == "__main__":
    main()
