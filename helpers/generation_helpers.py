from Bots.ananas_bot.Piece import Type, Color, Piece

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