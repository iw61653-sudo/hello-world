def compute_batting_average(hits, at_bats):
    if at_bats == 0:
        return 0
    return hits / at_bats


def main():
    player_count = 0
    while True:
        last_name = input("Enter player last name (or Q to quit): ").strip()
        if last_name.upper() == "Q":
            break
        try:
            hits = int(input("Enter number of hits: "))
            at_bats = int(input("Enter number of at bats: "))
            if hits < 0 or at_bats < 0 or hits > at_bats:
                print("Hits must be between 0 and at bats.")
                continue
        except ValueError:
            print("Please enter whole numbers.")
            continue
        average = compute_batting_average(hits, at_bats)
        player_count += 1
        print(f"Player: {last_name} | Batting average: {average:.3f}")
    print(f"Number of players entered: {player_count}")


if __name__ == "__main__":
    main()
