import random

def check_win(board, letter):
    # rows
    for r in range(3):
        if all(board[r][c] == letter for c in range(3)):
            return True

    # columns
    for c in range(3):
        if all(board[r][c] == letter for r in range(3)):
            return True

    # diagonals
    if board[0][0] == letter and board[1][1] == letter and board[2][2] == letter:
        return True
    if board[0][2] == letter and board[1][1] == letter and board[2][0] == letter:
        return True

    return False


def board_full(board):
    for row in board:
        if '-' in row:
            return False
    return True


def choose_move(board):
    empty = []
    for r in range(3):
        for c in range(3):
            # makes sure spot is empty
            if board[r][c] == '-':
                empty.append((r, c))
    return random.choice(empty)
