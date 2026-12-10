from Bots.ananas_bot.Piece import Piece, Type, Color
from Bots.ananas_bot.move_generator.Move import Move, MoveType
from Bots.ananas_bot.helpers import dist

class MoveGenerator:
    def generate_moves(self, board: list[Piece], white_to_move: bool):
        moving_color = Color.WHITE if white_to_move else Color.BLACK

        moves: list[Move] = []
        for pos, piece in enumerate(board):
            if piece.color != moving_color:
                continue

            match piece.type:
                case Type.PAWN:
                    moves.extend(self.generate_pawn_moves(pos, board, white_to_move))

    def generate_pawn_moves(self, pawn_pos: int, board: list[Piece], white_to_move: bool):
        if board[pawn_pos].type != Type.PAWN:
            return []

        direction = -1 if white_to_move else 1 # if white, pawn attacks -8, if black, pawn attacks +8
        attack_square = 8 * direction + pawn_pos
        capture_square_left =  attack_square - 1
        capture_square_right = attack_square + 1
        moving_color = Color.WHITE if white_to_move else Color.BLACK
        is_attack_promoting = (white_to_move and 0 <= attack_square <= 7) or (not white_to_move and 56 <= attack_square <= 63)
        moves: list[Move] = []

        if (board[attack_square].type == Type.EMPTY):
            moves.append(Move(pawn_pos, attack_square, MoveType.QUIET if not is_attack_promoting else MoveType.PROMOTE_QUEEN))
        if (board[capture_square_right].type != Type.EMPTY and board[capture_square_right].color != moving_color and dist(pawn_pos, capture_square_right) == 2):
            moves.append(Move(pawn_pos, capture_square_right, MoveType.CAPTURE if not is_attack_promoting else MoveType.PROMOTE_QUEEN_CAPTURE))
        if (board[capture_square_left].type != Type.EMPTY and board[capture_square_left].color != moving_color and dist(pawn_pos, capture_square_left) == 2):
            moves.append(Move(pawn_pos, capture_square_left, MoveType.CAPTURE if not is_attack_promoting else MoveType.PROMOTE_QUEEN_CAPTURE))

        return moves