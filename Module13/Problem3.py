# Module 13 - Problem 3
# Baseball batting averages from a file
from pathlib import Path

players = {}
# Read the data file located beside this program.
with open(Path(__file__).with_name('players.txt'), 'r') as file:
    for line in file:
        name, average = line.strip().split(',')
        players[name] = float(average)

# Display the dictionary in two columns.
def display_players(players):
    print(f"{'Player Name':<20}{'Average':>10}")
    print('-' * 30)
    for name, average in players.items():
        print(f'{name:<20}{average:>10.3f}')

display_players(players)
