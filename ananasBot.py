
from Bots.ananas_bot.search_move.search import Search
from Bots.ChessBotList import register_chess_bot
from Bots.ananas_bot.Piece import Piece, Color, Type

""" Fonction print_board de visualisation, faite par IA"""
def print_board(board: list[Piece]) -> None:
    print("    " + " ".join(str(y) for y in range(8)))
    for x in range(8):
        cases = [str(board[x * 8 + y]) or "·" for y in range(8)]
        print(f" {x}  " + " ".join(cases))
    print()


def ananas_bot(player_sequence, board, time_budget, **kwargs):

    bestBoard: list[Piece] = []

    for lin in board:
        for col in lin:
            couleur: Color
            if col == '' :
                bestBoard.append(Piece(Type.EMPTY, Color.NONE))

            else :
                match col[1]:
                    case "w":
                        couleur = Color.WHITE
                    case "b":
                        couleur = Color.BLACK
                    case _:
                        print("ERROR COLOR UNRECOGNISED")

                match col[0]:
                    case "p":
                        bestBoard.append(Piece(Type.PAWN, couleur))
                    case "r":
                        bestBoard.append(Piece(Type.ROOK, couleur))
                    case "n":
                        bestBoard.append(Piece(Type.KNIGHT, couleur))
                    case "b":
                        bestBoard.append(Piece(Type.BISHOP, couleur))
                    case "q":
                        bestBoard.append(Piece(Type.QUEEN, couleur))
                    case "k":
                        bestBoard.append(Piece(Type.KING, couleur))
                    case _:
                        print("ERROR PIECE UNRECOGNISED")

    print(player_sequence[1])
    if player_sequence[1] == "w" :
        bestBoard.reverse()

    print_board(bestBoard)

    is_white = player_sequence[1] == "w"
    move = Search().randomSearch(bestBoard, is_white)

    if is_white:
        origin = divmod(63 - move.from_square, 8)
        destination = divmod(63 - move.to_square, 8)
    else:
        start = divmod(move.from_square, 8)
        destination = divmod(move.to_square, 8)

    return origin, destination

register_chess_bot("ananas", ananas_bot)
