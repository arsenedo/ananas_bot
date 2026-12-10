from Bots.ananas_bot.helpers import generate_board, uci_to_int
from Bots.ananas_bot.move_generator.MoveGenerator import MoveGenerator
from Bots.ananas_bot.move_generator.Move import Move, MoveType
import pytest

@pytest.fixture
def move_generator():
    return MoveGenerator()

@pytest.mark.parametrize(
        "board,pawn_to_move,white_to_move,expected,fail_message",
        [
            (
                generate_board("rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR"),
                uci_to_int("e2"),
                True,
                [Move(uci_to_int("e2"), uci_to_int("e3"), MoveType.QUIET)],
                "Expected the white pawn to only move forward"
            ),
            (
                generate_board("rnbqkb1r/ppp1pppp/3p1n2/4P3/3P4/5N2/PPP2PPP/RNBQKB1R"),
                uci_to_int("e5"),
                True,
                [
                    Move(uci_to_int("e5"), uci_to_int("e6"), MoveType.QUIET), 
                    Move(uci_to_int("e5"), uci_to_int("d6"), MoveType.CAPTURE), 
                    Move(uci_to_int("e5"), uci_to_int("f6"), MoveType.CAPTURE)
                ],
                "Expected the pawn to be able to move forward, capture on the left and on the right"
            ),
            (
                generate_board("rnbqkb1r/ppp1pppp/3p4/3nP3/3P4/5N2/PPP2PPP/RNBQKB1R"),
                uci_to_int("d4"),
                True,
                [],
                "Expected pawn to not be able to move as it's blocked"
            ),
            (
                generate_board("8/1PK5/8/8/8/4q3/8/1k6"),
                uci_to_int("b7"),
                True,
                [
                    Move(uci_to_int("b7"), uci_to_int("b8"), MoveType.PROMOTE_QUEEN)
                ],
                "Expected the pawn to be able to promote"
            ),
            (
                generate_board("r1q5/1P6/1K6/8/8/8/8/1k6"),
                uci_to_int("b7"),
                True,
                [
                    Move(uci_to_int("b7"), uci_to_int("b8"), MoveType.PROMOTE_QUEEN),
                    Move(uci_to_int("b7"), uci_to_int("a8"), MoveType.PROMOTE_QUEEN_CAPTURE),
                    Move(uci_to_int("b7"), uci_to_int("c8"), MoveType.PROMOTE_QUEEN_CAPTURE)
                ],
                "Expected the pawn to be able to promote by attacking and promote by capturing on the left and on the right"
            ),
            (
                generate_board("2q5/8/1K6/8/8/8/r6P/1k6"),
                uci_to_int("h2"),
                True,
                [
                    Move(uci_to_int("h2"), uci_to_int("h3"), MoveType.QUIET)
                ],
                "Edge case: Expected the pawn to only move forward (detection of the boards right wrap-around)"
            ),
            (
                generate_board("2q5/8/1K6/8/7r/8/P7/1k6"),
                uci_to_int("a2"),
                True,
                [
                    Move(uci_to_int("a2"), uci_to_int("a3"), MoveType.QUIET)
                ],
                "Edge case: Expected the pawn to only move forward (detection of the boards left wrap-around)"
            )
        ]
)
def test_pawm_move(move_generator, board, pawn_to_move, white_to_move, expected, fail_message):
    generated_moves = move_generator.generate_pawn_moves(pawn_to_move, board, white_to_move)

    assert len(generated_moves) == len(expected)

    for move in expected:
        assert move in generated_moves, fail_message


@pytest.mark.parametrize(
        "board,knight_to_move,white_to_move,expected,fail_message",
        [
            (
                generate_board("8/8/8/3N4/8/8/8/8"),
                uci_to_int("d5"),
                True,
                [
                    Move(uci_to_int("d5"), uci_to_int("c7"), MoveType.QUIET),
                    Move(uci_to_int("d5"), uci_to_int("e7"), MoveType.QUIET),
                    Move(uci_to_int("d5"), uci_to_int("b6"), MoveType.QUIET),
                    Move(uci_to_int("d5"), uci_to_int("f6"), MoveType.QUIET),
                    Move(uci_to_int("d5"), uci_to_int("b4"), MoveType.QUIET),
                    Move(uci_to_int("d5"), uci_to_int("f4"), MoveType.QUIET),
                    Move(uci_to_int("d5"), uci_to_int("c3"), MoveType.QUIET),
                    Move(uci_to_int("d5"), uci_to_int("e3"), MoveType.QUIET)
                ],
                "Expected a lone knight in the center to have 8 quiet moves"
            ),
            (
                generate_board("N7/8/8/8/8/8/8/8"),
                uci_to_int("a8"),
                True,
                [
                    Move(uci_to_int("a8"), uci_to_int("b6"), MoveType.QUIET),
                    Move(uci_to_int("a8"), uci_to_int("c7"), MoveType.QUIET)
                ],
                "Edge case: Expected a knight in the corner to have only 2 moves and to not wrap around"
            ),
            (
                generate_board("8/8/8/8/7N/8/8/8"),
                uci_to_int("h4"),
                True,
                [
                    Move(uci_to_int("h4"), uci_to_int("g6"), MoveType.QUIET),
                    Move(uci_to_int("h4"), uci_to_int("f5"), MoveType.QUIET),
                    Move(uci_to_int("h4"), uci_to_int("f3"), MoveType.QUIET),
                    Move(uci_to_int("h4"), uci_to_int("g2"), MoveType.QUIET)
                ],
                "Edge case: Expected the knight to not wrap around"
            ),
            (
                generate_board("8/8/2P1P3/1P3P2/3N4/1P3P2/2P1P3/8"),
                uci_to_int("d4"),
                True,
                [],
                "Expected the knight to not be able to land on its own pieces"
            ),
            (
                generate_board("8/8/2p1b3/1n3p2/3N4/1p3r2/2q1p3/8"),
                uci_to_int("d4"),
                True,
                [
                    Move(uci_to_int("d4"), uci_to_int("c6"), MoveType.CAPTURE),
                    Move(uci_to_int("d4"), uci_to_int("e6"), MoveType.CAPTURE),
                    Move(uci_to_int("d4"), uci_to_int("b5"), MoveType.CAPTURE),
                    Move(uci_to_int("d4"), uci_to_int("f5"), MoveType.CAPTURE),
                    Move(uci_to_int("d4"), uci_to_int("b3"), MoveType.CAPTURE),
                    Move(uci_to_int("d4"), uci_to_int("f3"), MoveType.CAPTURE),
                    Move(uci_to_int("d4"), uci_to_int("c2"), MoveType.CAPTURE),
                    Move(uci_to_int("d4"), uci_to_int("e2"), MoveType.CAPTURE)
                ],
                "Expected the knight to be able to capture on all 8 squares"
            ),
            (
                generate_board("8/8/2P1p3/1p3P2/3n4/8/8/8"),
                uci_to_int("d4"),
                False,
                [
                    Move(uci_to_int("d4"), uci_to_int("c6"), MoveType.CAPTURE),
                    Move(uci_to_int("d4"), uci_to_int("f5"), MoveType.CAPTURE),
                    Move(uci_to_int("d4"), uci_to_int("b3"), MoveType.QUIET),
                    Move(uci_to_int("d4"), uci_to_int("f3"), MoveType.QUIET),
                    Move(uci_to_int("d4"), uci_to_int("c2"), MoveType.QUIET),
                    Move(uci_to_int("d4"), uci_to_int("e2"), MoveType.QUIET)
                ],
                "Expected a black knight to capture white pieces and skip black ones"
            )
        ]
)
def test_knight_move(move_generator, board, knight_to_move, white_to_move, expected, fail_message):
    generated_moves = move_generator.generate_knight_moves(knight_to_move, board, white_to_move)

    assert len(generated_moves) == len(expected), fail_message

    for move in expected:
        assert move in generated_moves, fail_message

@pytest.mark.parametrize(
        "board,king_to_move,white_to_move,expected,fail_message",
        [
            (
                generate_board("8/8/8/8/3K4/8/8/8"),
                uci_to_int("d4"),
                True,
                [
                    Move(uci_to_int("d4"), uci_to_int("c5"), MoveType.QUIET),
                    Move(uci_to_int("d4"), uci_to_int("d5"), MoveType.QUIET),
                    Move(uci_to_int("d4"), uci_to_int("e5"), MoveType.QUIET),
                    Move(uci_to_int("d4"), uci_to_int("c4"), MoveType.QUIET),
                    Move(uci_to_int("d4"), uci_to_int("e4"), MoveType.QUIET),
                    Move(uci_to_int("d4"), uci_to_int("c3"), MoveType.QUIET),
                    Move(uci_to_int("d4"), uci_to_int("d3"), MoveType.QUIET),
                    Move(uci_to_int("d4"), uci_to_int("e3"), MoveType.QUIET)
                ],
                "Expected a lone king in the center to have 8 quiet moves"
            ),
            (
                generate_board("8/8/8/2rqb3/2nKp3/2bpr3/8/8"),
                uci_to_int("d4"),
                True,
                [
                    Move(uci_to_int("d4"), uci_to_int("c5"), MoveType.CAPTURE),
                    Move(uci_to_int("d4"), uci_to_int("d5"), MoveType.CAPTURE),
                    Move(uci_to_int("d4"), uci_to_int("e5"), MoveType.CAPTURE),
                    Move(uci_to_int("d4"), uci_to_int("c4"), MoveType.CAPTURE),
                    Move(uci_to_int("d4"), uci_to_int("e4"), MoveType.CAPTURE),
                    Move(uci_to_int("d4"), uci_to_int("c3"), MoveType.CAPTURE),
                    Move(uci_to_int("d4"), uci_to_int("d3"), MoveType.CAPTURE),
                    Move(uci_to_int("d4"), uci_to_int("e3"), MoveType.CAPTURE)
                ],
                "Expected the king to be able to capture all 8 surrounding enemy pieces"
            ),
            (
                generate_board("8/8/8/2RQB3/2NKP3/2BPR3/8/8"),
                uci_to_int("d4"),
                True,
                [],
                "Expected the king to not be able to move when surrounded by its own pieces"
            ),
            (
                generate_board("8/8/8/2r1B3/2PKn3/2Nq4/8/8"),
                uci_to_int("d4"),
                True,
                [
                    Move(uci_to_int("d4"), uci_to_int("c5"), MoveType.CAPTURE),
                    Move(uci_to_int("d4"), uci_to_int("e4"), MoveType.CAPTURE),
                    Move(uci_to_int("d4"), uci_to_int("d3"), MoveType.CAPTURE),
                    Move(uci_to_int("d4"), uci_to_int("d5"), MoveType.QUIET),
                    Move(uci_to_int("d4"), uci_to_int("e3"), MoveType.QUIET)
                ],
                "Expected the king to capture enemies, move to empty squares and skip its own pieces"
            ),
            (
                generate_board("K7/8/8/8/8/8/8/8"),
                uci_to_int("a8"),
                True,
                [
                    Move(uci_to_int("a8"), uci_to_int("b8"), MoveType.QUIET),
                    Move(uci_to_int("a8"), uci_to_int("a7"), MoveType.QUIET),
                    Move(uci_to_int("a8"), uci_to_int("b7"), MoveType.QUIET)
                ],
                "Edge case: Expected a king in the top-left corner to have only 3 moves"
            )
        ]
)
def test_king_move(move_generator, board, king_to_move, white_to_move, expected, fail_message):
    generated_moves = move_generator.generate_king_moves(king_to_move, board, white_to_move)

    assert len(generated_moves) == len(expected), fail_message

    for move in expected:
        assert move in generated_moves, fail_message