from Bots.ananas_bot.Piece import Type, Color, Piece
from Bots.ananas_bot.move_generator.Move import Move, MoveType
from Bots.ananas_bot.helpers.translation_helpers import uci_to_int

def generate_piece(char: str):
    piece_type = None
    piece_color = None
    match char.lower():
        case 'r':
            piece_type = Type.ROOK
        case 'n':
            piece_type = Type.KNIGHT
        case 'b':
            piece_type = Type.BISHOP
        case 'q':
            piece_type = Type.QUEEN
        case 'k':
            piece_type = Type.KING
        case 'p':
            piece_type = Type.PAWN

    piece_color = Color.WHITE if char.isupper() else Color.BLACK

    return Piece(piece_type, piece_color)


def generate_board(fen_board: str):
    board = ['' for _ in range(64)]
    board_pos = 0
    for char in fen_board:
        if char == '/':
            continue
        if char.isnumeric():
            for i in range(board_pos, board_pos + int(char)):
                board[i] = Piece(Type.EMPTY, Color.NONE)

            board_pos += int(char)
            continue

        piece = generate_piece(char)
        board[board_pos] = piece
        board_pos += 1

    return board

def generate_moves(board: list[Piece], moves_str: str):
    # d3d6 f8d8 d6d8 f6d8 (each move written like: fromto)
    moves_split = moves_str.split(" ")

    moves: list[Move] = []
    for move in moves_split:
        from_square = uci_to_int(move[:2])
        to_square = uci_to_int(move[2:4])
        move_type = MoveType.QUIET
        if board[to_square].type != Type.EMPTY:
            move_type = MoveType.CAPTURE
        moves.append(Move(from_square, to_square, move_type))
    return moves