import random
from typing import List

Cell = int  # 0 for dead, 1 for alive
Grid = List[List[Cell]]


def make_grid(rows: int, cols: int, alive_chance: float = 0.3) -> Grid:
    """Create an initial random grid.

    alive_chance is the probability that a cell starts alive.
    """
    return [
        [1 if random.random() < alive_chance else 0 for _ in range(cols)]
        for _ in range(rows)
    ]


def count_neighbors(grid: Grid, r: int, c: int) -> int:
    rows, cols = len(grid), len(grid[0])
    count = 0
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            if dr == 0 and dc == 0:
                continue
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                count += grid[nr][nc]
    return count


def step(grid: Grid) -> Grid:
    rows, cols = len(grid), len(grid[0])
    new_grid: Grid = [[0] * cols for _ in range(rows)]
    for r in range(rows):
        for c in range(cols):
            neighbors = count_neighbors(grid, r, c)
            if grid[r][c] == 1:
                # Any live cell with two or three live neighbours survives.
                new_grid[r][c] = 1 if neighbors in (2, 3) else 0
            else:
                # Any dead cell with exactly three live neighbours becomes a live cell.
                new_grid[r][c] = 1 if neighbors == 3 else 0
    return new_grid


def render(grid: Grid) -> str:
    return "\n".join("".join("█" if cell else " " for cell in row) for row in grid)


def main() -> None:
    rows, cols = 20, 40
    steps = 100

    grid = make_grid(rows, cols)

    try:
        for _ in range(steps):
            print("\033[H\033[J", end="")  # clear screen
            print(render(grid))
            grid = step(grid)
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
