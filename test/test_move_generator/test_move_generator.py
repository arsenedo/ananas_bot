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
                generate_board("rnbqkb1r/ppp1pppp/3p4/3nP3/3P4/5N2/PPP2PPP/RNBQKB1R"),
                uci_to_int("e5"),
                True,
                [Move(uci_to_int("e5"), uci_to_int("e6"), MoveType.QUIET), Move(uci_to_int("e5"), uci_to_int("d6"), MoveType.CAPTURE)],
                "Expected the white pawn to move forward and capture"
            ),
            (
                generate_board("rnbqkb1r/ppp1pppp/3p4/3nP3/3P4/5N2/PPP2PPP/RNBQKB1R"),
                uci_to_int("d4"),
                True,
                [],
                "Expected pawn to not be able to move as it's blocked"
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
            )
        ]
)
def test_pawm_move(move_generator, board, pawn_to_move, white_to_move, expected, fail_message):
    generated_moves = move_generator.generate_pawn_moves(pawn_to_move, board, white_to_move)

    assert len(generated_moves) == len(expected)

    for move in expected:
        assert move in generated_moves, fail_message