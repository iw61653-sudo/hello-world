def calculate_scores(score1, score2, score3):
    total_points = score1 + score2 + score3
    average = total_points / 3
    return total_points, average


def main():
    last_name = input("Enter student's last name: ")
    score1 = float(input("Enter first exam score: "))
    score2 = float(input("Enter second exam score: "))
    score3 = float(input("Enter third exam score: "))
    total_points, average = calculate_scores(score1, score2, score3)
    print(f"Student: {last_name}")
    print(f"Total points: {total_points:.2f}")
    print(f"Average exam score: {average:.2f}")


if __name__ == "__main__":
    main()
