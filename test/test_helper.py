import pytest
from Bots.ananas_bot.helpers.helpers import dist
from Bots.ananas_bot.helpers.translation_helpers import uci_to_int, int_to_uci

UCI_TO_SQUARES = [
    ("a8", 0), ("b8", 1), ("c8", 2), ("d8", 3), ("e8", 4), ("f8", 5), ("g8", 6), ("h8", 7),
    ("a7", 8), ("b7", 9), ("c7", 10), ("d7", 11), ("e7", 12), ("f7", 13), ("g7", 14), ("h7", 15),
    ("a6", 16), ("b6", 17), ("c6", 18), ("d6", 19), ("e6", 20), ("f6", 21), ("g6", 22), ("h6", 23),
    ("a5", 24), ("b5", 25), ("c5", 26), ("d5", 27), ("e5", 28), ("f5", 29), ("g5", 30), ("h5", 31),
    ("a4", 32), ("b4", 33), ("c4", 34), ("d4", 35), ("e4", 36), ("f4", 37), ("g4", 38), ("h4", 39),
    ("a3", 40), ("b3", 41), ("c3", 42), ("d3", 43), ("e3", 44), ("f3", 45), ("g3", 46), ("h3", 47),
    ("a2", 48), ("b2", 49), ("c2", 50), ("d2", 51), ("e2", 52), ("f2", 53), ("g2", 54), ("h2", 55),
    ("a1", 56), ("b1", 57), ("c1", 58), ("d1", 59), ("e1", 60), ("f1", 61), ("g1", 62), ("h1", 63),
]


@pytest.mark.parametrize(
    "uci, expected",
    UCI_TO_SQUARES,
)
def test_from_uci_to_square(uci, expected):
    assert uci_to_int(uci) == expected

@pytest.mark.parametrize(
    "pos,expected",
    [(pos, uci) for uci, pos in UCI_TO_SQUARES]
)
def test_from_square_to_uci(pos, expected):
    assert int_to_uci(pos) == expected

@pytest.mark.parametrize(
        "from_square,to_square,expected",
        [
            (uci_to_int("c3"), uci_to_int("d5"), 3),
            (uci_to_int("d1"), uci_to_int("h5"), 8),
            (uci_to_int("h2"), uci_to_int("a2"), 7),
            (uci_to_int("a2"), uci_to_int("h4"), 9)

        ]
)
def test_dist(from_square, to_square, expected):
    assert dist(from_square, to_square) == expected