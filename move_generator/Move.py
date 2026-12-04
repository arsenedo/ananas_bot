from enum import Enum

class MoveType(Enum):
    QUIET = 0
    CAPTURE = 1
    PROMOTE_QUEEN = 2
    PROMOTE_QUEEN_CAPTURE = 3

class Move:
    def __init__(self, from_square, to_square, move_type):
        self.from_square = from_square
        self.to_square = to_square
        self.move_type = move_type

    def is_capture(self):
        return self.move_type in (MoveType.CAPTURE, MoveType.PROMOTE_QUEEN_CAPTURE)

    def is_promotion(self):
        return self.move_type in (MoveType.PROMOTE_QUEEN, MoveType.PROMOTE_QUEEN_CAPTURE)