def print_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 9)

def winner(board, player):
    for i in range(3):
        if all(board[i][j] == player for j in range(3)):
            return True
        if all(board[j][i] == player for j in range(3)):
            return True
    return all(board[i][i] == player for i in range(3)) or all(board[i][2 - i] == player for i in range(3))

def minimax(board, is_max):
    if winner(board, "O"):
        return 1
    if winner(board, "X"):
        return -1
    if all(board[i][j] != " " for i in range(3) for j in range(3)):
        return 0
    if is_max:
        best = -100
        for i in range(3):
            for j in range(3):
                if board[i][j] == " ":
                    board[i][j] = "O"
                    best = max(best, minimax(board, False))
                    board[i][j] = " "
        return best
    best = 100
    for i in range(3):
        for j in range(3):
            if board[i][j] == " ":
                board[i][j] = "X"
                best = min(best, minimax(board, True))
                board[i][j] = " "
    return best

board = [[" " for _ in range(3)] for _ in range(3)]
while True:
    print_board(board)
    r, c = map(int, input("Enter row and column (1-3): ").split())
    if r not in range(1, 4) or c not in range(1, 4) or board[r-1][c-1] != " ":
        print("Invalid move")
        continue
    board[r-1][c-1] = "X"
    if winner(board, "X"):
        print_board(board)
        print("You win")
        break
    if all(board[i][j] != " " for i in range(3) for j in range(3)):
        print_board(board)
        print("Draw")
        break
    best_score = -100
    move = None
    for i in range(3):
        for j in range(3):
            if board[i][j] == " ":
                board[i][j] = "O"
                score = minimax(board, False)
                board[i][j] = " "
                if score > best_score:
                    best_score = score
                    move = (i, j)
    board[move[0]][move[1]] = "O"
    if winner(board, "O"):
        print_board(board)
        print("Computer wins")
        break
    if all(board[i][j] != " " for i in range(3) for j in range(3)):
        print_board(board)
        print("Draw")
        break
