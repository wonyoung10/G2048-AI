class Board:
    def __init__(self, size: int = 4):
        self.size = size
        self.grid = [[0] * size for _ in range(size)]

    def clone(self) -> "Board":
        new_board = Board(self.size)
        new_board.grid = [row[:] for row in self.grid]
        return new_board

    def get_empty_cells(self) -> list[tuple[int, int]]:
        empty = []
        for r in range(self.size):
            for c in range(self.size):
                if self.grid[r][c] == 0:
                    empty.append((r, c))
        return empty

    def set_cell(self, row: int, col: int, value: int) -> None:
        self.grid[row][col] = value

    def get_cell(self, row: int, col: int) -> int:
        return self.grid[row][col]