def print_board(board):
    print("\n")
    for i, row in enumerate(board):
        print(" | ".join(row))
        if i < 2:
            print("-----------")
    print("\n")

def check_winner(board, mark):
    win_states = [
        # Rows
        [(0,0), (0,1), (0,2)],
        [(1,0), (1,1), (1,2)],
        [(2,0), (2,1), (2,2)],
        # Columns
        [(0,0), (1,0), (2,0)],
        [(0,1), (1,1), (2,1)],
        [(0,2), (1,2), (2,2)],
        # Diagonals
        [(0,0), (1,1), (2,2)],
        [(0,2), (1,1), (2,0)],
    ]
    for state in win_states:
        if all(board[r][c] == mark for r, c in state):
            return True
    return False

def board_full(board):
    return all(cell != " " for row in board for cell in row)

def get_move(player, board):
    while True:
        try:
            pos = int(input(f"Player {player}, select your position (1-9): "))
            if pos < 1 or pos > 9:
                print("Invalid position. Choose a number between 1 and 9.")
                continue
            row = (pos - 1) // 3
            col = (pos - 1) % 3
            if board[row][col] != " ":
                print("That position is already taken. Choose another.")
                continue
            return row, col
        except ValueError:
            print("Please enter a valid number (1-9).")

def play_game():
    board = [[" "]*3 for _ in range(3)]
    current_mark = "X"
    print("Tic Tac Toe")
    print("Positions are numbered as follows:")
    print(" 1 | 2 | 3 ")
    print("-----------")
    print(" 4 | 5 | 6 ")
    print("-----------")
    print(" 7 | 8 | 9 ")
    print_board(board)

    while True:
        row, col = get_move(current_mark, board)
        board[row][col] = current_mark
        print_board(board)

        if check_winner(board, current_mark):
            print(f"Player {current_mark} wins!")
            break

        if board_full(board):
            print("It's a draw!")
            break

        current_mark = "O" if current_mark == "X" else "X"


play_game()
