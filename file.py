@here
Write a simple rule/knowledge-based AI to play tic-tac-toe. All you need to do is give me a single function called play(). Play will recieve a single array of strings of length 9 that contains either an x, an o or an empty string ''. The mapping of the board to the array is as follows:

|0|1|2|
|3|4|5|
|6|7|8|


So an array like ['', 'x', 'x', 'o', '', '', '', '', ''] maps to a board that looks like so:

| |X|X|
|O| | |
| | | |


It also means that it is O's turn to play.

Your play() method will receive this argument and must return a single number (from 0 to 8) representing the next square to be filled with either an X or an O. Of course, it should be obvious which one should come next.

Remember:
- The first move is an X
- You can only place on vacant squares
- Placing on an already occupied square is illegal
- An illegal move will result in a loss
- The winner is the first to line up `O`s or `X`s horizontally, vertically or diagonally

An example of a play() function:
python
def play(board):
    # Write your code here
    if not ('x' in board or 'o' in board):
        return 4
    return 3
