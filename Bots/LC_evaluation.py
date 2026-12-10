WIN_SCORE = 1000000.0

PIECE_VALUES = {"p": 1, "n": 3, "b": 3, "r": 5, "q": 9}


def evaluate(board, player_sequence):
    my_color = player_sequence[1]
    score = 0
    my_king_alive = False
    enemy_king_alive = False

    for row in board:
        for square in row:
            if not square:
                continue

            piece, color = square[0], square[1]
            is_mine = color == my_color

            if piece == "k":
                if is_mine:
                    my_king_alive = True
                else:
                    enemy_king_alive = True
            elif is_mine:
                score += PIECE_VALUES[piece]
            else:
                score -= PIECE_VALUES[piece]

    if not my_king_alive:
        score = -WIN_SCORE
    elif not enemy_king_alive:
        score = WIN_SCORE

    return score
