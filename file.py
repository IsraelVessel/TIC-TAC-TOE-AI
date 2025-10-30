```python
def play(board):
    # Determine who's turn it is
    x_count = board.count('x')
    o_count = board.count('o')
    player = 'x' if x_count == o_count else 'o'

    # Winning lines: rows, columns, diagonals
    lines = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # columns
        [0, 4, 8], [2, 4, 6]              # diagonals
    ]

    # 1. Try to win
    for line in lines:
        vals = [board[i] for i in line]
        if vals.count(player) == 2 and vals.count('') == 1:
            return line[vals.index('')]

    # 2. Block opponent
    opponent = 'o' if player == 'x' else 'x'
    for line in lines:
        vals = [board[i] for i in line]
        if vals.count(opponent) == 2 and vals.count('') == 1:
            return line[vals.index('')]

    # 3. Take center if open
    if board[4] == '':
        return 4

    # 4. Take a corner if open
    for i in [0, 2, 6, 8]:
        if board[i] == '':
            return i

    # 5. Take any open spot
    for i in range(9):
        if board[i] == '':
            return i
```

- This function plays as either X or O, depending on turn.
- It tries to win, block, then prefers center, corners, and any open spot.
- Returns the index of the square to play.
