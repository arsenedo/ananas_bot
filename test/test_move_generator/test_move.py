import pytest
from Bots.ananas_bot.move_generator.Move import Move, MoveType
from Bots.ananas_bot.helpers.translation_helpers import uci_to_int

@pytest.mark.parametrize(
    "move,expected",
    [
        (Move(uci_to_int("c2"), uci_to_int("c3"), MoveType.QUIET), [False, False]),
        (Move(uci_to_int("f4"), uci_to_int("c7"), MoveType.CAPTURE), [True, False]),
        (Move(uci_to_int("b7"), uci_to_int("b8"), MoveType.PROMOTE_QUEEN), [False, True]),
        (Move(uci_to_int("b7"), uci_to_int("c8"), MoveType.PROMOTE_QUEEN_CAPTURE), [True, True])
    ]
)
def test_move(move, expected):
    is_capture = expected[0]
    is_promotion = expected[1]
    assert move.is_capture() == is_capture, f"Expected is_capture={is_capture} for {move}"
    assert move.is_promotion() == is_promotion, f"Expected is_promotion={is_promotion} for {move}"