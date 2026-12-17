def dist(from_square: int, to_square: int):
        vertical_distance = abs((from_square // 8 + 1) - (to_square // 8 + 1))
        horizontal_distance = abs((from_square % 8) - (to_square % 8))

        return vertical_distance + horizontal_distance

def debug_print_board(board: list[str], cols: int = 8) -> None:
    if not board:
        print("(empty board)")
        return

    cell_width = max(len(str(piece)) for piece in board)
    padded = [str(piece).center(cell_width) for piece in board]

    horizontal_border = "+" + "+".join("-" * (cell_width + 2) for _ in range(cols)) + "+"

    for row_start in range(0, len(padded), cols):
        row = padded[row_start : row_start + cols]
        if len(row) < cols:
            row.extend([" " * cell_width] * (cols - len(row)))
        print(horizontal_border)
        print("| " + " | ".join(row) + " |")
    print(horizontal_border)

