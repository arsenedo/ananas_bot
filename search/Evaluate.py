from Bots.ananas_bot.Piece import Piece, Type, Color

PIECE_VALUE_TABLE = {
    Type.PAWN: 1,
    Type.KNIGHT: 3,
    Type.BISHOP: 3,
    Type.ROOK: 5,
    Type.QUEEN: 9,
    Type.KING: 200
}

MOBILITY_WEIGHT = 0.1

class Evaluate:
    @staticmethod
    def get_material_score(board: list[Piece], is_score_for_white: bool, mobility_w: int, mobility_b: int):
        who_to_move = 1 if is_score_for_white else -1

        mobility_score = (mobility_w - mobility_b) * MOBILITY_WEIGHT
        material_score = 0
        for piece in board:
            if piece.type == Type.EMPTY:
                continue

            color_adjusted_piece_value = PIECE_VALUE_TABLE[piece.type] * (1 if piece.color == Color.WHITE else -1)
            material_score += color_adjusted_piece_value

        return (material_score + mobility_score) * who_to_move