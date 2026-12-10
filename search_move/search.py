import random

from Bots.ananas_bot.Piece import Piece, Color
from Bots.ananas_bot.move_generator.MoveGenerator import MoveGenerator

class Search:
    def randomSearch (self, board: list[Piece], white_to_move: bool):
       move = (0, 0), (0, 0)

       moves = MoveGenerator().generate_moves(board, white_to_move)

       index = random.randrange(len(moves))

       return moves[index]

'''function minimax(node, depth, maximizingPlayer) is
    if depth = 0 or node is a terminal node then
        return the heuristic value of node
    if maximizingPlayer then
        value := −∞
        for each child of node do
            value := max(value, minimax(child, depth − 1, FALSE))
    else (* minimizing player *)
        value := +∞
        for each child of node do
            value := min(value, minimax(child, depth − 1, TRUE))
    return value'''