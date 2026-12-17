import json
from pathlib import Path
import pytest
from Bots.ananas_bot.move_generator.MoveGenerator import MoveGenerator
from Bots.ananas_bot.search.Search import Search
from Bots.ananas_bot.helpers.generation_helpers import generate_board, generate_moves
from Bots.ananas_bot.helpers.translation_helpers import int_to_uci

def load_puzzles(path: str = "puzzles.json"):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return [
        pytest.param(item["puzzle"], id=f"{item['id']}_r{item['rating']}")
        for item in data
    ]

@pytest.fixture
def search():
    return Search()

@pytest.fixture
def move_generator():
    return MoveGenerator()

@pytest.mark.parametrize(
        "puzzle",
        load_puzzles("Bots/ananas_bot/test/test_metrics/puzzles.json")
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
            best_move = search.search_best_move(board, is_player_white, 3)
            assert best_move == moves[i]