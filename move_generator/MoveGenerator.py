from Bots.ananas_bot.Piece import Piece, Type, Color
from Bots.ananas_bot.move_generator.Move import Move, MoveType
from Bots.ananas_bot.helpers.helpers import dist
from Bots.ananas_bot.move_generator.RayGenerator import RayGenerator
from enum import Enum

class MoveGenerator:
    def __init__(self):
        self.ray_generator = RayGenerator()

    def generate_moves(self, board: list[Piece], white_to_move: bool):
        moving_color = Color.WHITE if white_to_move else Color.BLACK

        moves: list[Move] = []
        for pos, piece in enumerate(board):
            if piece.color != moving_color:
                continue

            match piece.type:
                case Type.PAWN:
                    moves.extend(self.generate_pawn_moves(pos, board, white_to_move))
                case Type.KNIGHT:
                    moves.extend(self.generate_knight_moves(pos, board, white_to_move))
                case Type.KING:
                    moves.extend(self.generate_king_moves(pos, board, white_to_move))
                case Type.BISHOP | Type.ROOK | Type.QUEEN:
                    moves.extend(self.generate_sliding_piece_moves(pos, board))
        return moves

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
        if ((0 <= capture_square_right <= 63) and (board[capture_square_right].type != Type.EMPTY) and (board[capture_square_right].color != moving_color) and dist(pawn_pos, capture_square_right) == 2):
            moves.append(Move(pawn_pos, capture_square_right, MoveType.CAPTURE if not is_attack_promoting else MoveType.PROMOTE_QUEEN_CAPTURE))
        if ((0 <= capture_square_left <= 63) and (board[capture_square_left].type != Type.EMPTY) and (board[capture_square_left].color != moving_color) and dist(pawn_pos, capture_square_left) == 2):
            moves.append(Move(pawn_pos, capture_square_left, MoveType.CAPTURE if not is_attack_promoting else MoveType.PROMOTE_QUEEN_CAPTURE))

        return moves

    def generate_knight_moves(self, knight_pos, board, white_to_move):
        if board[knight_pos].type != Type.KNIGHT:
            return []

        moving_color = Color.WHITE if white_to_move else Color.BLACK

        moves: list[Move] = []

        possible_move = [-17, -15, -10, -6, 6, 10, 15, 17]

        for offset in possible_move :
            target = knight_pos + offset
            if dist(knight_pos, target) == 3 and target >= 0 and target <= 63:
                if board[target].color != moving_color :
                    if board[target].type != Type.EMPTY:
                        moves.append(Move(knight_pos, target, MoveType.CAPTURE))
                    else :
                        moves.append(Move(knight_pos, target, MoveType.QUIET))

        return moves


    def generate_king_moves(self, king_pos, board, white_to_move):
        if board[king_pos].type != Type.KING:
            return []

        moving_color = Color.WHITE if white_to_move else Color.BLACK

        moves: list[Move] = []

        possible_move = [-9, -8, -7, -1, 1, 7, 8, 9]

        for offset in possible_move :
            target = king_pos + offset
            if dist(king_pos, target) in (1, 2) and target >= 0 and target <= 63:
                if board[target].color != moving_color :
                    if board[target].type != Type.EMPTY:
                        moves.append(Move(king_pos, target, MoveType.CAPTURE))
                    else :
                        moves.append(Move(king_pos, target, MoveType.QUIET))

        return moves


    def generate_sliding_piece_moves(self, sliding_piece_pos: int, board: list[Piece]):
        return RayGenerator.generate_ray(board, sliding_piece_pos)

    def make_move(self, board, move: Move):
        piece_to_move = board[move.from_square]
        board[move.from_square] = Piece(Type.EMPTY, Color.NONE)
        board[move.to_square] = piece_to_move
