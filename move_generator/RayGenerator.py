from Bots.ananas_bot.Piece import Piece, Type, Color
from Bots.ananas_bot.move_generator.Move import Move, MoveType

mailbox = [
    -1, -1, -1, -1, -1, -1, -1, -1, -1, -1,
    -1, -1, -1, -1, -1, -1, -1, -1, -1, -1,
    -1,  0,  1,  2,  3,  4,  5,  6,  7, -1,
    -1,  8,  9, 10, 11, 12, 13, 14, 15, -1,
    -1, 16, 17, 18, 19, 20, 21, 22, 23, -1,
    -1, 24, 25, 26, 27, 28, 29, 30, 31, -1,
    -1, 32, 33, 34, 35, 36, 37, 38, 39, -1,
    -1, 40, 41, 42, 43, 44, 45, 46, 47, -1,
    -1, 48, 49, 50, 51, 52, 53, 54, 55, -1,
    -1, 56, 57, 58, 59, 60, 61, 62, 63, -1,
    -1, -1, -1, -1, -1, -1, -1, -1, -1, -1,
    -1, -1, -1, -1, -1, -1, -1, -1, -1, -1
]

mailbox64 = [
    21, 22, 23, 24, 25, 26, 27, 28,
    31, 32, 33, 34, 35, 36, 37, 38,
    41, 42, 43, 44, 45, 46, 47, 48,
    51, 52, 53, 54, 55, 56, 57, 58,
    61, 62, 63, 64, 65, 66, 67, 68,
    71, 72, 73, 74, 75, 76, 77, 78,
    81, 82, 83, 84, 85, 86, 87, 88,
    91, 92, 93, 94, 95, 96, 97, 98
]

offsets = {
    Type.BISHOP: [-11, -9, 9, 11],
    Type.ROOK: [-10, -1, 1, 10],
    Type.QUEEN: [-11, -10, -9, -1, 1,  9, 10, 11]
}    

class RayGenerator():
    def generate_ray(board: list[Piece], from_pos: int):
        moving_color = board[from_pos].color
        moves: list[Move] = []
        for offset in offsets[board[from_pos].type]:
            pos = from_pos
            while True:
                pos = mailbox[mailbox64[pos] + offset]
                if pos == -1: # out of bounds
                    break
                piece = board[pos]
                if piece.type != Type.EMPTY:
                    if piece.color != moving_color:
                        moves.append(Move(from_pos, pos, MoveType.CAPTURE))
                    break
                moves.append(Move(from_pos, pos, MoveType.QUIET))

        return moves