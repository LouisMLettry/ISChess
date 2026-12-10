from Bots.ChessBotList import register_chess_bot
from Bots.LC_search import search


def chomeur_bot(player_sequence, board, time_budget, **kwargs):
    return search(board, player_sequence, time_budget)


register_chess_bot("ChomeurBot", chomeur_bot)
