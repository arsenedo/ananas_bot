
from Bots.ChessBotList import register_chess_bot
from Bots.ananas_bot.Piece import Piece, Color, Type


def ananas_bot(player_sequence, board, time_budget, **kwargs):

    bestBoard: list[Piece] = []

    for lin in board:
        for col in lin:
            print(col)
            couleur: Color
            if col == '' :
                bestBoard.append(Piece(Color.NONE, Type.EMPTY))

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
                        bestBoard.append(Piece(couleur, Type.PAWN))
                    case "r":
                        bestBoard.append(Piece(couleur, Type.ROOK))
                    case "n":
                        bestBoard.append(Piece(couleur, Type.KNIGHT))
                    case "b":
                        bestBoard.append(Piece(couleur, Type.BISHOP))
                    case "q":
                        bestBoard.append(Piece(couleur, Type.QUEEN))
                    case "k":
                        bestBoard.append(Piece(couleur, Type.KING))
                    case _:
                        print("ERROR PIECE UNRECOGNISED")

    """
    color = player_sequence[1]
    for x in range(board.shape[0]-1):
        for y in range(board.shape[1]):
            if board[x,y] != "p"+color:
                continue
            if y > 0 and board[x+1,y-1] != '' and board[x+1,y-1][-1] != color:
                return (x,y), (x+1,y-1)
            if y < board.shape[1] - 1 and board[x+1,y+1] != '' and board[x+1,y+1][1] != color:
                return (x,y), (x+1,y+1)
            elif board[x+1,y] == '':
                return (x,y), (x+1,y)

    return (0,0), (0,0)
    """

register_chess_bot("ananas", ananas_bot)
