def calculate_bowling_average(score1, score2, score3, handicap):
    average_score = (score1 + score2 + score3) / 3
    average_with_handicap = average_score + handicap
    return average_score, average_with_handicap


def main():
    last_name = input("Enter bowler's last name: ")
    score1 = float(input("Enter game 1 score: "))
    score2 = float(input("Enter game 2 score: "))
    score3 = float(input("Enter game 3 score: "))
    handicap = float(input("Enter handicap per game: "))
    average, average_with_handicap = calculate_bowling_average(score1, score2, score3, handicap)
    print(f"Bowler: {last_name}")
    print(f"Average score: {average:.2f}")
    print(f"Average with handicap: {average_with_handicap:.2f}")


if __name__ == "__main__":
    main()
