"""
Tic Tac Toe Player
"""

import math

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    o_count = 0
    x_count = 0

    for row in board:
        for cell in row:
            if cell == X:
                x_count += 1
            elif cell == O:
                o_count += 1

    if x_count > o_count:
        return O
    else:
        return X
    # raise NotImplementedError


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    possible_moves = set()

    for i in range(len(board)):
        for j in range(len(board[0])):
            if board[i][j] == EMPTY:
                possible_moves.add((i,j))

    return possible_moves
    # raise NotImplementedError


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    import copy

    i , j = action
    current_player = player(board)

    if board[i][j] != EMPTY:
        raise Exception("Invalid Action")

    if not(0<= i < 3 and 0 <= j < 3):
        raise Exception("Invalid Move")

    new_board = copy.deepcopy(board)

    new_board[i][j] = current_player
    return new_board
    # raise NotImplementedError


def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    lines = [
            [(0, 0), (0, 1), (0, 2)],  # Top row
            [(1, 0), (1, 1), (1, 2)],  # Middle row
            [(2, 0), (2, 1), (2, 2)],  # Bottom row

            # Columns
            [(0, 0), (1, 0), (2, 0)],  # Left column
            [(0, 1), (1, 1), (2, 1)],  # Middle column
            [(0, 2), (1, 2), (2, 2)],  # Right column

            # Diagonals
            [(0, 0), (1, 1), (2, 2)],  # Top-left to bottom-right
            [(0, 2), (1, 1), (2, 0)]   # Top-right to bottom-left
        ]

    for line in lines:
        cell_values = [board[r][c] for r,c in line]
        if all(val == X for val in cell_values):
            return X
        elif all(val == O for val in cell_values):
            return O
    return None
    # raise NotImplementedError


def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    if winner(board) is not None:
        return True

    for row in board:
        if EMPTY in row:
            return False

    return True
# raise NotImplementedError


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    w = winner(board)

    if w == X:
        return 1
    elif w == O:
        return -1

    return 0

def Max_value(board):
    if terminal(board):
        return utility(board)
    v = -math.inf

    for action in actions(board):
        v = max(v, Min_value(result(board, action)))

    return v

def Min_value(board):
    if terminal(board):
        return utility(board)

    v = math.inf

    for action in actions(board):
        v = min(v,Max_value(result(board,action)))

    return v

def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    if terminal(board):
        return None

    current_player = player(board)

    if current_player == X: #maximizer
        best_score = -math.inf
        best_action = None

        for action in actions(board):
            score = Min_value(result(board,action))

            if score > best_score: #max score
                best_score = score
                best_action = action

        return best_action
    else: #minimizer
        best_score = math.inf
        best_action = None

        for action in actions(board):
            score = Max_value(result(board,action))

            if score < best_score: #min score
                best_score = score
                best_action = action

        return best_action


    # raise NotImplementedError
