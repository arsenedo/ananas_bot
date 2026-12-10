from Bots.ananas_bot.Piece import *

def uci_to_int(uci): # assuming 0 is a8 and 63 is h1
    col = uci[0]
    row = uci[1]

    return (ord(col) - ord("a")) + ((7 - (int(row) - 1)) * 8)

def int_to_uci(pos):
    col = chr(ord("a") + pos % 8)
    row = 8 - pos // 8

    return f"{col}{row}"

def dist(from_square: int, to_square: int):
        vertical_distance = abs((from_square // 8 + 1) - (to_square // 8 + 1))
        print(vertical_distance)
        horizontal_distance = abs((from_square % 8) - (to_square % 8))
        print(horizontal_distance)

        return vertical_distance + horizontal_distance

def debug_print_board(board: list[str], cols: int = 8) -> None:
    if not board:
        print("(empty board)")
        return

    cell_width = max(len(str(piece)) for piece in board)
    padded = [str(piece).center(cell_width) for piece in board]

    horizontal_border = "+" + "+".join("-" * (cell_width + 2) for _ in range(cols)) + "+"

    for row_start in range(0, len(padded), cols):
        row = padded[row_start : row_start + cols]
        if len(row) < cols:
            row.extend([" " * cell_width] * (cols - len(row)))
        print(horizontal_border)
        print("| " + " | ".join(row) + " |")
    print(horizontal_border)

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