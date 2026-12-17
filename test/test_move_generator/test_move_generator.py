from Bots.ananas_bot.helpers.generation_helpers import generate_board
from Bots.ananas_bot.helpers.translation_helpers import uci_to_int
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
            ),
            (
                generate_board("8/8/8/8/8/3pp3/4P3/8"),
                uci_to_int("e2"),
                True,
                [Move(uci_to_int("e2"), uci_to_int("d3"), MoveType.CAPTURE)],
                "Expected the pawn to be blocked forward but still able to capture diagonally"
            ),
            (
                generate_board("8/8/8/8/8/4N3/4P3/8"),
                uci_to_int("e2"),
                True,
                [],
                "Expected the pawn to be blocked by its own piece"
            ),
            (
                generate_board("8/8/8/8/8/3N1N2/4P3/8"),
                uci_to_int("e2"),
                True,
                [Move(uci_to_int("e2"), uci_to_int("e3"), MoveType.QUIET)],
                "Expected the pawn to not capture its own pieces diagonally"
            ),
            (
                generate_board("8/8/8/8/4P3/3ppp2/8/8"),
                uci_to_int("e4"),
                True,
                [Move(uci_to_int("e4"), uci_to_int("e5"), MoveType.QUIET)],
                "Expected the white pawn to never move or capture backwards (down the board)"
            ),
            (
                generate_board("8/8/8/3p4/4P3/8/8/8"),
                uci_to_int("e4"),
                True,
                [
                    Move(uci_to_int("e4"), uci_to_int("e5"), MoveType.QUIET),
                    Move(uci_to_int("e4"), uci_to_int("d5"), MoveType.CAPTURE),
                ],
                "Expected the pawn to move forward and capture only on the left"
            ),
            # --- promotion edge cases ---
            (
                generate_board("1r6/1P6/8/8/8/8/8/8"),
                uci_to_int("b7"),
                True,
                [],
                "Expected the promoting pawn to be blocked by an enemy piece directly ahead"
            ),
            (
                generate_board("rr6/1P6/8/8/8/8/8/8"),
                uci_to_int("b7"),
                True,
                [Move(uci_to_int("b7"), uci_to_int("a8"), MoveType.PROMOTE_QUEEN_CAPTURE)],
                "Expected a blocked promoting pawn to still promote by capturing diagonally"
            ),
            (
                generate_board("N1N5/1P6/8/8/8/8/8/8"),
                uci_to_int("b7"),
                True,
                [Move(uci_to_int("b7"), uci_to_int("b8"), MoveType.PROMOTE_QUEEN)],
                "Expected the promoting pawn to not capture its own pieces diagonally"
            ),
            (
                generate_board("1r6/P7/8/8/8/8/8/7r"),
                uci_to_int("a7"),
                True,
                [
                    Move(uci_to_int("a7"), uci_to_int("a8"), MoveType.PROMOTE_QUEEN),
                    Move(uci_to_int("a7"), uci_to_int("b8"), MoveType.PROMOTE_QUEEN_CAPTURE),
                ],
                "Edge case: a7 left capture is index -1, which must not wrap to h1"
            ),
            (
                generate_board("6r1/r6P/8/8/8/8/8/8"),
                uci_to_int("h7"),
                True,
                [
                    Move(uci_to_int("h7"), uci_to_int("h8"), MoveType.PROMOTE_QUEEN),
                    Move(uci_to_int("h7"), uci_to_int("g8"), MoveType.PROMOTE_QUEEN_CAPTURE),
                ],
                "Edge case: h7 right capture must not wrap onto a7"
            ),
            # --- valid captures on the edge files ---
            (
                generate_board("8/8/8/8/8/1p6/P7/8"),
                uci_to_int("a2"),
                True,
                [
                    Move(uci_to_int("a2"), uci_to_int("a3"), MoveType.QUIET),
                    Move(uci_to_int("a2"), uci_to_int("b3"), MoveType.CAPTURE),
                ],
                "Expected the a-file pawn to still capture toward the center"
            ),
            (
                generate_board("8/8/8/8/8/6p1/7P/8"),
                uci_to_int("h2"),
                True,
                [
                    Move(uci_to_int("h2"), uci_to_int("h3"), MoveType.QUIET),
                    Move(uci_to_int("h2"), uci_to_int("g3"), MoveType.CAPTURE),
                ],
                "Expected the h-file pawn to still capture toward the center"
            ),
        ]
)
def test_white_pawn_move(move_generator, board, pawn_to_move, white_to_move, expected, fail_message):
    generated_moves = move_generator.generate_pawn_moves(pawn_to_move, board, white_to_move)

    assert len(generated_moves) == len(expected)

    for move in expected:
        assert move in generated_moves, fail_message

@pytest.mark.parametrize(
    "board,pawn_to_move,white_to_move,expected,fail_message",
    [
        (
            generate_board("rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR"),
            uci_to_int("e7"),
            False,
            [Move(uci_to_int("e7"), uci_to_int("e6"), MoveType.QUIET)],
            "Expected the black pawn to only move forward (down the board)"
        ),
        (
            generate_board("8/8/8/8/4p3/3P1P2/8/8"),
            uci_to_int("e4"),
            False,
            [
                Move(uci_to_int("e4"), uci_to_int("e3"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("d3"), MoveType.CAPTURE),
                Move(uci_to_int("e4"), uci_to_int("f3"), MoveType.CAPTURE),
            ],
            "Expected the black pawn to be able to move forward, capture on the left and on the right"
        ),
        (
            generate_board("8/8/8/3p4/3P4/8/8/8"),
            uci_to_int("d5"),
            False,
            [],
            "Expected the black pawn to not be able to move as it's blocked by an enemy pawn"
        ),
        (
            generate_board("8/8/8/3p4/2ppp3/8/8/8"),
            uci_to_int("d5"),
            False,
            [],
            "Expected the black pawn to be blocked by its own piece and not capture its own pieces diagonally"
        ),
        (
            generate_board("8/8/3PPP2/4p3/8/8/8/8"),
            uci_to_int("e5"),
            False,
            [Move(uci_to_int("e5"), uci_to_int("e4"), MoveType.QUIET)],
            "Expected the black pawn to never move or capture backwards (up the board)"
        ),
        (
            generate_board("8/8/8/8/8/K7/1p6/7k"),
            uci_to_int("b2"),
            False,
            [Move(uci_to_int("b2"), uci_to_int("b1"), MoveType.PROMOTE_QUEEN)],
            "Expected the black pawn to be able to promote"
        ),
        (
            generate_board("1K6/8/8/8/8/1k6/1p6/R1Q5"),
            uci_to_int("b2"),
            False,
            [
                Move(uci_to_int("b2"), uci_to_int("b1"), MoveType.PROMOTE_QUEEN),
                Move(uci_to_int("b2"), uci_to_int("a1"), MoveType.PROMOTE_QUEEN_CAPTURE),
                Move(uci_to_int("b2"), uci_to_int("c1"), MoveType.PROMOTE_QUEEN_CAPTURE),
            ],
            "Expected the black pawn to be able to promote by advancing and by capturing on the left and on the right"
        ),
        (
            generate_board("8/7p/8/R7/8/8/8/8"),
            uci_to_int("h7"),
            False,
            [Move(uci_to_int("h7"), uci_to_int("h6"), MoveType.QUIET)],
            "Edge case: Expected the pawn to only move forward (detection of the board's right wrap-around, h7 +9 lands on a5)"
        ),
        (
            generate_board("8/p6R/8/8/8/8/8/8"),
            uci_to_int("a7"),
            False,
            [Move(uci_to_int("a7"), uci_to_int("a6"), MoveType.QUIET)],
            "Edge case: Expected the pawn to only move forward (detection of the board's left wrap-around, a7 +7 lands on h7)"
        ),
        (
            generate_board("8/8/8/8/8/8/7p/6R1"),
            uci_to_int("h2"),
            False,
            [
                Move(uci_to_int("h2"), uci_to_int("h1"), MoveType.PROMOTE_QUEEN),
                Move(uci_to_int("h2"), uci_to_int("g1"), MoveType.PROMOTE_QUEEN_CAPTURE),
            ],
            "Edge case: Expected the h-file pawn to promote and capture left without a right capture going out of bounds (h2 +9 = 64)"
        ),
        (
            generate_board("8/8/8/8/8/8/p6R/8"),
            uci_to_int("a2"),
            False,
            [Move(uci_to_int("a2"), uci_to_int("a1"), MoveType.PROMOTE_QUEEN)],
            "Edge case: Expected the a-file pawn to promote without a left-wrap capture onto h2 (a2 +7 = 55)"
        ),
                (
            generate_board("8/8/8/8/8/8/1p6/RR6"),
            uci_to_int("b2"),
            False,
            [Move(uci_to_int("b2"), uci_to_int("a1"), MoveType.PROMOTE_QUEEN_CAPTURE)],
            "Expected a blocked promoting pawn to still be able to promote by capturing diagonally"
        ),
    ]
)
def test_black_pawn_move(move_generator, board, pawn_to_move, white_to_move, expected, fail_message):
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

@pytest.mark.parametrize(
    "board,bishop_to_move,expected,fail_message",
    [
        (
            generate_board("8/8/8/8/4B3/8/8/8"),
            uci_to_int("e4"),
            [
                # South-West moves
                Move(uci_to_int("e4"), uci_to_int("d3"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("c2"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("b1"), MoveType.QUIET),

                # North-East moves
                Move(uci_to_int("e4"), uci_to_int("f5"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("g6"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("h7"), MoveType.QUIET),

                # Nort-West moves
                Move(uci_to_int("e4"), uci_to_int("d5"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("c6"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("b7"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("a8"), MoveType.QUIET),

                # South-East moves
                Move(uci_to_int("e4"), uci_to_int("f3"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("g2"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("h1"), MoveType.QUIET),
            ],
            "Expected the bishop to move to correctly in all directions, avoiding wraparounds"
        ),
        (
            generate_board("r1bqkbnr/pppppp1p/2n3p1/8/4B3/4P3/PPPP1PPP/RNBQK1NR"),
            uci_to_int("e4"),
            [
                Move(uci_to_int("e4"), uci_to_int("d3"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("f5"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("g6"), MoveType.CAPTURE),

                Move(uci_to_int("e4"), uci_to_int("f3"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("d5"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("c6"), MoveType.CAPTURE)
            ],
            "Expected the bishop to be blocked by it's own pieces while retreating and be able to capture pieces while advancing"
        ),
        (
            generate_board("8/p7/B7/1p6/8/8/8/8"),
            uci_to_int("a6"),
            [
                Move(uci_to_int("a6"), uci_to_int("b5"), MoveType.CAPTURE),
                Move(uci_to_int("a6"), uci_to_int("b7"), MoveType.QUIET),
                Move(uci_to_int("a6"), uci_to_int("c8"), MoveType.QUIET),
            ],
            "Expected the bishop to be blocked by the left wall, and capture while retreating"
        ),
        (
            generate_board("8/5p2/6B1/5p2/8/8/8/8"),
            uci_to_int("g6"),
            [
                Move(uci_to_int("g6"), uci_to_int("f7"), MoveType.CAPTURE),
                Move(uci_to_int("g6"), uci_to_int("f5"), MoveType.CAPTURE),
                Move(uci_to_int("g6"), uci_to_int("h7"), MoveType.QUIET),
                Move(uci_to_int("g6"), uci_to_int("h5"), MoveType.QUIET)
            ],
            "Expected the bishop to be blocked by the right wall, and allowed to capture 2 pieces"
        )
    ]
)
def test_bishop_move(move_generator, board, bishop_to_move, expected, fail_message):
    generated_moves = move_generator.generate_sliding_piece_moves(bishop_to_move, board)

    assert len(generated_moves) == len(expected)

    for move in expected:
        assert move in generated_moves, fail_message

@pytest.mark.parametrize(
    "board,rook_to_move,expected,fail_message",
    [
        (
            generate_board("8/8/8/8/4R3/8/8/8"),
            uci_to_int("e4"),
            [
                # Down the e-file
                Move(uci_to_int("e4"), uci_to_int("e3"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("e2"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("e1"), MoveType.QUIET),
                # Up the e-file
                Move(uci_to_int("e4"), uci_to_int("e5"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("e6"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("e7"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("e8"), MoveType.QUIET),

                # Left along the 4th rank
                Move(uci_to_int("e4"), uci_to_int("d4"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("c4"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("b4"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("a4"), MoveType.QUIET),
                # Right along the 4th rank
                Move(uci_to_int("e4"), uci_to_int("f4"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("g4"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("h4"), MoveType.QUIET),
            ],
            "Expected the rook to move correctly along its rank and file, avoiding wraparounds"
        ),
        (
            generate_board("8/8/4p3/8/1P2R1p1/4P3/8/8"),
            uci_to_int("e4"),
            [
                # Up: quiet move, then capture
                Move(uci_to_int("e4"), uci_to_int("e5"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("e6"), MoveType.CAPTURE),

                # Left: blocked by own pawn on b4
                Move(uci_to_int("e4"), uci_to_int("d4"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("c4"), MoveType.QUIET),

                # Right: quiet move, then capture
                Move(uci_to_int("e4"), uci_to_int("f4"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("g4"), MoveType.CAPTURE),

                # Down: immediately blocked by own pawn on e3 (no moves)
            ],
            "Expected the rook to be blocked by its own pieces and to stop after capturing enemy pieces"
        ),
        (
            generate_board("8/8/8/4P3/3PRP2/4P3/8/8"),
            uci_to_int("e4"),
            [],
            "Expected the rook to have no moves when surrounded by its own pieces"
        ),
        (
            generate_board("8/8/8/4p3/3pRp2/4p3/8/8"),
            uci_to_int("e4"),
            [
                Move(uci_to_int("e4"), uci_to_int("e5"), MoveType.CAPTURE),
                Move(uci_to_int("e4"), uci_to_int("e3"), MoveType.CAPTURE),
                Move(uci_to_int("e4"), uci_to_int("d4"), MoveType.CAPTURE),
                Move(uci_to_int("e4"), uci_to_int("f4"), MoveType.CAPTURE),
            ],
            "Expected the rook to capture adjacent enemy pieces in all four directions and not move past them"
        ),
        (
            generate_board("8/8/8/8/8/8/p7/R7"),
            uci_to_int("a1"),
            [
                Move(uci_to_int("a1"), uci_to_int("a2"), MoveType.CAPTURE),
                Move(uci_to_int("a1"), uci_to_int("b1"), MoveType.QUIET),
                Move(uci_to_int("a1"), uci_to_int("c1"), MoveType.QUIET),
                Move(uci_to_int("a1"), uci_to_int("d1"), MoveType.QUIET),
                Move(uci_to_int("a1"), uci_to_int("e1"), MoveType.QUIET),
                Move(uci_to_int("a1"), uci_to_int("f1"), MoveType.QUIET),
                Move(uci_to_int("a1"), uci_to_int("g1"), MoveType.QUIET),
                Move(uci_to_int("a1"), uci_to_int("h1"), MoveType.QUIET),
            ],
            "Expected the rook in the corner to be bounded by the left and bottom walls and capture upwards"
        ),
        (
            generate_board("8/7p/8/7R/8/8/8/8"),
            uci_to_int("h5"),
            [
                # Up: quiet move, then capture
                Move(uci_to_int("h5"), uci_to_int("h6"), MoveType.QUIET),
                Move(uci_to_int("h5"), uci_to_int("h7"), MoveType.CAPTURE),

                # Down
                Move(uci_to_int("h5"), uci_to_int("h4"), MoveType.QUIET),
                Move(uci_to_int("h5"), uci_to_int("h3"), MoveType.QUIET),
                Move(uci_to_int("h5"), uci_to_int("h2"), MoveType.QUIET),
                Move(uci_to_int("h5"), uci_to_int("h1"), MoveType.QUIET),

                # Left
                Move(uci_to_int("h5"), uci_to_int("g5"), MoveType.QUIET),
                Move(uci_to_int("h5"), uci_to_int("f5"), MoveType.QUIET),
                Move(uci_to_int("h5"), uci_to_int("e5"), MoveType.QUIET),
                Move(uci_to_int("h5"), uci_to_int("d5"), MoveType.QUIET),
                Move(uci_to_int("h5"), uci_to_int("c5"), MoveType.QUIET),
                Move(uci_to_int("h5"), uci_to_int("b5"), MoveType.QUIET),
                Move(uci_to_int("h5"), uci_to_int("a5"), MoveType.QUIET),
            ],
            "Expected the rook to be blocked by the right wall (no wrap to the a-file) and capture while advancing"
        ),
    ]
)
def test_rook_move(move_generator, board, rook_to_move, expected, fail_message):
    generated_moves = move_generator.generate_sliding_piece_moves(rook_to_move, board)

    assert len(generated_moves) == len(expected)

    for move in expected:
        assert move in generated_moves, fail_message

@pytest.mark.parametrize(
    "board,queen_to_move,expected,fail_message",
    [
        (
            generate_board("8/8/8/8/4Q3/8/8/8"),
            uci_to_int("e4"),
            [
                # Up the e-file
                Move(uci_to_int("e4"), uci_to_int("e5"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("e6"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("e7"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("e8"), MoveType.QUIET),
                # Down the e-file
                Move(uci_to_int("e4"), uci_to_int("e3"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("e2"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("e1"), MoveType.QUIET),
                # Left along the 4th rank
                Move(uci_to_int("e4"), uci_to_int("d4"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("c4"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("b4"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("a4"), MoveType.QUIET),
                # Right along the 4th rank
                Move(uci_to_int("e4"), uci_to_int("f4"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("g4"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("h4"), MoveType.QUIET),
                # Up-right diagonal
                Move(uci_to_int("e4"), uci_to_int("f5"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("g6"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("h7"), MoveType.QUIET),
                # Up-left diagonal
                Move(uci_to_int("e4"), uci_to_int("d5"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("c6"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("b7"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("a8"), MoveType.QUIET),
                # Down-right diagonal
                Move(uci_to_int("e4"), uci_to_int("f3"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("g2"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("h1"), MoveType.QUIET),
                # Down-left diagonal
                Move(uci_to_int("e4"), uci_to_int("d3"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("c2"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("b1"), MoveType.QUIET),
            ],
            "Expected the queen to move correctly in all 8 directions on an empty board, avoiding wraparounds"
        ),
        (
            generate_board("8/7p/4p3/8/1P2Q1p1/8/2P5/8"),
            uci_to_int("e4"),
            [
                # Up: quiet move, then capture
                Move(uci_to_int("e4"), uci_to_int("e5"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("e6"), MoveType.CAPTURE),

                # Down: open
                Move(uci_to_int("e4"), uci_to_int("e3"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("e2"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("e1"), MoveType.QUIET),

                # Left: blocked by own pawn on b4
                Move(uci_to_int("e4"), uci_to_int("d4"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("c4"), MoveType.QUIET),

                # Right: quiet move, then capture
                Move(uci_to_int("e4"), uci_to_int("f4"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("g4"), MoveType.CAPTURE),

                # Up-right: two quiet moves, then capture
                Move(uci_to_int("e4"), uci_to_int("f5"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("g6"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("h7"), MoveType.CAPTURE),

                # Up-left: open
                Move(uci_to_int("e4"), uci_to_int("d5"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("c6"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("b7"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("a8"), MoveType.QUIET),

                # Down-right: open
                Move(uci_to_int("e4"), uci_to_int("f3"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("g2"), MoveType.QUIET),
                Move(uci_to_int("e4"), uci_to_int("h1"), MoveType.QUIET),

                # Down-left: blocked by own pawn on c2
                Move(uci_to_int("e4"), uci_to_int("d3"), MoveType.QUIET),
            ],
            "Expected the queen to be blocked by its own pieces, stop after captures, and slide freely in open directions"
        ),
        (
            generate_board("8/8/8/3PPP2/3PQP2/3PPP2/8/8"),
            uci_to_int("e4"),
            [],
            "Expected the queen to have no moves when surrounded by its own pieces"
        ),
        (
            generate_board("8/8/8/3ppp2/3pQp2/3ppp2/8/8"),
            uci_to_int("e4"),
            [
                Move(uci_to_int("e4"), uci_to_int("e5"), MoveType.CAPTURE),
                Move(uci_to_int("e4"), uci_to_int("e3"), MoveType.CAPTURE),
                Move(uci_to_int("e4"), uci_to_int("d4"), MoveType.CAPTURE),
                Move(uci_to_int("e4"), uci_to_int("f4"), MoveType.CAPTURE),
                Move(uci_to_int("e4"), uci_to_int("d5"), MoveType.CAPTURE),
                Move(uci_to_int("e4"), uci_to_int("f5"), MoveType.CAPTURE),
                Move(uci_to_int("e4"), uci_to_int("d3"), MoveType.CAPTURE),
                Move(uci_to_int("e4"), uci_to_int("f3"), MoveType.CAPTURE),
            ],
            "Expected the queen to capture adjacent enemy pieces in all 8 directions and not move past them"
        ),
        (
            generate_board("8/8/8/8/8/8/pp6/Qp6"),
            uci_to_int("a1"),
            [
                Move(uci_to_int("a1"), uci_to_int("a2"), MoveType.CAPTURE),
                Move(uci_to_int("a1"), uci_to_int("b2"), MoveType.CAPTURE),
                Move(uci_to_int("a1"), uci_to_int("b1"), MoveType.CAPTURE),
            ],
            "Expected the queen in the corner to be bounded by the left and bottom walls and capture all three adjacent pieces"
        ),
        (
            generate_board("8/8/8/8/7Q/8/8/8"),
            uci_to_int("h4"),
            [
                # Up the h-file
                Move(uci_to_int("h4"), uci_to_int("h5"), MoveType.QUIET),
                Move(uci_to_int("h4"), uci_to_int("h6"), MoveType.QUIET),
                Move(uci_to_int("h4"), uci_to_int("h7"), MoveType.QUIET),
                Move(uci_to_int("h4"), uci_to_int("h8"), MoveType.QUIET),
                # Down the h-file
                Move(uci_to_int("h4"), uci_to_int("h3"), MoveType.QUIET),
                Move(uci_to_int("h4"), uci_to_int("h2"), MoveType.QUIET),
                Move(uci_to_int("h4"), uci_to_int("h1"), MoveType.QUIET),
                # Left along the 4th rank
                Move(uci_to_int("h4"), uci_to_int("g4"), MoveType.QUIET),
                Move(uci_to_int("h4"), uci_to_int("f4"), MoveType.QUIET),
                Move(uci_to_int("h4"), uci_to_int("e4"), MoveType.QUIET),
                Move(uci_to_int("h4"), uci_to_int("d4"), MoveType.QUIET),
                Move(uci_to_int("h4"), uci_to_int("c4"), MoveType.QUIET),
                Move(uci_to_int("h4"), uci_to_int("b4"), MoveType.QUIET),
                Move(uci_to_int("h4"), uci_to_int("a4"), MoveType.QUIET),
                # Up-left diagonal
                Move(uci_to_int("h4"), uci_to_int("g5"), MoveType.QUIET),
                Move(uci_to_int("h4"), uci_to_int("f6"), MoveType.QUIET),
                Move(uci_to_int("h4"), uci_to_int("e7"), MoveType.QUIET),
                Move(uci_to_int("h4"), uci_to_int("d8"), MoveType.QUIET),
                # Down-left diagonal
                Move(uci_to_int("h4"), uci_to_int("g3"), MoveType.QUIET),
                Move(uci_to_int("h4"), uci_to_int("f2"), MoveType.QUIET),
                Move(uci_to_int("h4"), uci_to_int("e1"), MoveType.QUIET),
            ],
            "Expected the queen to be blocked by the right wall, with no wrap to the a-file on the rank or diagonals"
        ),
        (
            generate_board("rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR"),
            uci_to_int("d1"),
            [],
            "Expected the queen to have no moves in the starting position"
        ),
    ]
)
def test_queen_move(move_generator, board, queen_to_move, expected, fail_message):
    generated_moves = move_generator.generate_sliding_piece_moves(queen_to_move, board)

    assert len(generated_moves) == len(expected)

    for move in expected:
        assert move in generated_moves, fail_message