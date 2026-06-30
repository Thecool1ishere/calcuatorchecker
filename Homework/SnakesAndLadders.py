import random

# Board size
ROWS, COLS = 3, 10

# Create board with numbers 1 to 30
board = [[(r * COLS + c + 1) for c in range(COLS)] for r in range(ROWS)]

# Ladders and snakes: {start: end}
ladders = {3: 15, 8: 22, 19: 28}
snakes = {14: 5, 17: 7, 21: 9, 27: 1}

# Player position
player_pos = 1

def find_position(pos):
    """Return (row, col) for a given board position."""
    pos -= 1
    row = pos // COLS
    col = pos % COLS
    return row, col

def display_board(player_pos):
    display = []
    for r in range(ROWS):
        row = []
        for c in range(COLS):
            num = board[r][c]
            cell = f"{num:2}"
            if num == player_pos:
                cell = "P "
            elif num in ladders:
                cell = "L "
            elif num in snakes:
                cell = "S "
            row.append(cell)
        display.append(row)
    for row in display:
        print(" | ".join(row))
    print()

print("Welcome to Snakes and Ladders!")
while player_pos < ROWS * COLS:
    display_board(player_pos)
    input("Press Enter to roll the dice...")
    roll = random.randint(1, 6)
    print(f"You rolled a {roll}!")
    player_pos += roll
    if player_pos > ROWS * COLS:
        player_pos = ROWS * COLS
    if player_pos in ladders:
        print(f"Hit a ladder! Climb up from {player_pos} to {ladders[player_pos]}")
        player_pos = ladders[player_pos]
    elif player_pos in snakes:
        print(f"Oops, snake! Slide down from {player_pos} to {snakes[player_pos]}")
        player_pos = snakes[player_pos]
    print()

print("Congratulations! You reached the end!")