from enum import Enum

class Color(Enum):
    WHITE = 1
    BLACK = 2
    NONE = 3

class Type(Enum):
    PAWN = 1
    BISHOP = 2
    ROOK = 3
    KNIGHT = 4
    QUEEN = 5
    KING = 6
    EMPTY = 7

class Piece:
    def __init__(self, type: Type, color: Color):
        self.type = type
        self.color = color

