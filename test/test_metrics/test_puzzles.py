import pytest
from Bots.ananas_bot.move_generator.MoveGenerator import MoveGenerator
from Bots.ananas_bot.search.Search import Search
from Bots.ananas_bot.helpers.generation_helpers import generate_board, generate_moves
from Bots.ananas_bot.helpers.translation_helpers import int_to_uci
@pytest.fixture
def search():
    return Search()

@pytest.fixture
def move_generator():
    return MoveGenerator()

@pytest.mark.parametrize(
        "puzzle",
        [
            ("5rk1/1p3ppp/pq3b2/8/8/1P1Q1N2/P4PPP/3R2K1 w,d3d6 f8d8 d6d8 f6d8")
        ]
)
def test_puzzles(move_generator, search, puzzle: str):
    split_puzzle = puzzle.split(",")
    board_str = split_puzzle[0].split(" ")
    moves_str = split_puzzle[1]

    is_player_white = board_str[1] != "w" # counter intuitive, but all puzzles start with an enemy move. So if the board contains a w, it means the ENEMY is white
    board = generate_board(board_str[0])
    moves = generate_moves(board, moves_str)

    for i, move in enumerate(moves):
        if i % 2 == 0:
            move_generator.make_move(board, move)
        else:
            best_move = search.search_best_move(board, is_player_white, 4)
            assert best_move == moves[i], f"Player did not perform the best move! Ananas tried: {int_to_uci(best_move)}, actual best move is: {moves[i]}"