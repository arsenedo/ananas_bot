from enum import Enum
from Bots.ananas_bot.helpers.translation_helpers import int_to_uci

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

    def __eq__(self, other):
        if not isinstance(other, Move):
            return False

        return (
            self.from_square == other.from_square
            and self.to_square == other.to_square
            and self.move_type == other.move_type
        )

    def __repr__(self):
        return (
            f"Move(from_square={int_to_uci(self.from_square)}, "
            f"to_square={int_to_uci(self.to_square)}, "
            f"move_type={self.move_type!r})"
        )

    def is_capture(self):
        return self.move_type in (MoveType.CAPTURE, MoveType.PROMOTE_QUEEN_CAPTURE)

    def is_promotion(self):
        return self.move_type in (MoveType.PROMOTE_QUEEN, MoveType.PROMOTE_QUEEN_CAPTURE)