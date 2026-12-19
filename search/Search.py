from Bots.ananas_bot.move_generator.MoveGenerator import MoveGenerator
from Bots.ananas_bot.move_generator.Move import Move
from Bots.ananas_bot.Piece import Piece
from Bots.ananas_bot.search.Evaluate import Evaluate
import math

class Search():
    def __init__(self):
        self.move_generator = MoveGenerator()

    def search_best_move(self, board, white_to_move, depth = 3):
        best_score = -math.inf
        best_move = None

        alpha = -math.inf
        beta = math.inf
        for move in self.move_generator.generate_moves(board, white_to_move):
            next_board = board.copy()
            self.move_generator.make_move(next_board, move)
            score = -self.alpha_beta(next_board, -beta, -alpha, depth - 1, not white_to_move)
            if score > best_score:
                best_score = score
                best_move = move
                if score > alpha:
                    alpha = score
                if score >= beta:
                    continue

        return best_move


    def evaluate(self, board, root_is_white):
        material_score = Evaluate.get_material_score(
            board,
            root_is_white,
            len(self.move_generator.generate_moves(board, True)), 
            len(self.move_generator.generate_moves(board, False)))

        return material_score

    def minimax(self, board: list[Piece], depth, maximizing_player: bool, white_to_move: bool, root_is_white: bool):
        value = 0
        if depth == 0:
            return self.evaluate(board, root_is_white)

        if maximizing_player:
            value = -math.inf
            for move in self.move_generator.generate_moves(board, white_to_move):
                next_board = board.copy()
                self.move_generator.make_move(next_board, move)
                value = max(value, self.minimax(next_board, depth - 1, False, not white_to_move, root_is_white))
        else:
            value = math.inf
            for move in self.move_generator.generate_moves(board, white_to_move):
                next_board = board.copy()
                self.move_generator.make_move(next_board, move)
                value = min(value, self.minimax(next_board, depth - 1, True, not white_to_move, root_is_white))
        return value

    def negamax(self, board: list[Piece], depth, white_to_move: bool):
        if depth == 0:
            return self.evaluate(board, white_to_move)
        value = -math.inf
        for move in self.move_generator.generate_moves(board, white_to_move):
            next_board = board.copy()
            self.move_generator.make_move(next_board, move)
            value = max(value, -self.negamax(next_board, depth - 1, not white_to_move))
        return value

    def alpha_beta(self, board: list[Piece], alpha, beta, depth, white_to_move):
        if depth == 0:
            return self.evaluate(board, white_to_move)

        best_value = -math.inf
        for move in self.move_generator.generate_moves(board, white_to_move):
            next_board = board.copy()
            self.move_generator.make_move(next_board, move)

            score = -self.alpha_beta(next_board, -beta, -alpha, depth - 1, not white_to_move)
            if score > best_value:
                best_value = score
                if score > alpha:
                    alpha  = score # alpha acts like max in minimax
            if score >= beta:
                return best_value # beta cutoff

        return best_value