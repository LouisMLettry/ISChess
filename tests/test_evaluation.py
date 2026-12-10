import numpy as np
import pytest

from Bots.LC_evaluation import WIN_SCORE, evaluate

WHITE = "0w0"
BLACK = "1b2"

START = """
rw,nw,bw,kw,qw,bw,nw,rw
pw,pw,pw,pw,pw,pw,pw,pw
--,--,--,--,--,--,--,--
--,--,--,--,--,--,--,--
--,--,--,--,--,--,--,--
--,--,--,--,--,--,--,--
pb,pb,pb,pb,pb,pb,pb,pb
rb,nb,bb,kb,qb,bb,nb,rb
"""


def make_board(text):
    rows = []
    for line in text.strip().splitlines():
        row = []
        for square in line.split(","):
            if square == "--":
                row.append("")
            else:
                row.append(square)
        rows.append(row)
    return np.array(rows)


def remove(board, *positions):
    new_board = board.copy()
    for row, col in positions:
        new_board[row, col] = ""
    return new_board


@pytest.fixture
def start():
    return make_board(START)


def test_depart_egalite(start):
    assert evaluate(start, WHITE) == 0
    assert evaluate(start, BLACK) == 0


@pytest.mark.parametrize(
    "position, piece, valeur",
    [
        ((6, 0), "pion", 1),
        ((7, 1), "cavalier", 3),
        ((7, 2), "fou", 3),
        ((7, 0), "tour", 5),
        ((7, 4), "dame", 9),
    ],
)
def test_piece_noire_retiree(start, position, piece, valeur):
    board = remove(start, position)
    assert evaluate(board, WHITE) == valeur
    assert evaluate(board, BLACK) == -valeur


def test_plusieurs_pieces_retirees(start):
    board = remove(start, (7, 4), (7, 0), (1, 1))
    assert evaluate(board, WHITE) == 9 + 5 - 1


def test_roi_adverse_pris(start):
    board = remove(start, (7, 3))
    assert evaluate(board, WHITE) == WIN_SCORE


def test_notre_roi_pris(start):
    board = remove(start, (0, 3))
    assert evaluate(board, WHITE) == -WIN_SCORE


def test_roi_pris_plus_fort_que_le_materiel(start):
    toutes_les_pieces_blanches_sauf_le_roi = [
        (0, 0), (0, 1), (0, 2), (0, 4), (0, 5), (0, 6), (0, 7),
    ] + [(1, col) for col in range(8)]
    board = remove(start, (7, 3), *toutes_les_pieces_blanches_sauf_le_roi)
    assert evaluate(board, WHITE) == WIN_SCORE


def test_seulement_les_rois():
    board = make_board("""
kw,--,--
--,--,--
--,--,kb
""")
    assert evaluate(board, WHITE) == 0


def test_dame_apres_promotion():
    board = make_board("""
kw,--,--
--,--,--
--,qw,kb
""")
    assert evaluate(board, WHITE) == 9
    assert evaluate(board, BLACK) == -9


def test_symetrie(start):
    board = remove(start, (7, 4), (1, 2), (6, 6))
    assert evaluate(board, WHITE) == -evaluate(board, BLACK)
