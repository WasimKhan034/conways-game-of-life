# WARP.md

This file provides guidance to WARP (warp.dev) when working with code in this repository.

## Commands

### Run the simulation

From the repository root:

```bash
python src/main.py
```

This runs the Conway's Game of Life simulation in the terminal using a 20x40 grid for 100 steps (defaults defined in `src/main.py`). Adjust `rows`, `cols`, and `steps` in `main()` as needed.

### Build, lint, and tests

This repository is a single-file Python script with no configured build, lint, or test tooling:

- **Build**: No build process is required; the project runs directly with `python`.
- **Lint**: No linter configuration or dependency is present in the repo.
- **Tests**: There is no test suite or test runner configured (no `tests/` directory or test files).

If you introduce tooling (e.g., `pytest`, `ruff`, or `flake8`), update this section with the exact commands and how to run a single test.

## High-level architecture

### Overview

The codebase is a minimal, terminal-based implementation of Conway's Game of Life, implemented as a single Python module:

- `src/main.py`: Contains all game logic and the CLI entrypoint.

### Core concepts

- **Grid representation**: The world is a `Grid` type alias, defined as a list of lists of `Cell` (integers `0` for dead, `1` for alive).
- **Initialization**: `make_grid(rows, cols, alive_chance)` constructs a random starting grid using the given probability that a cell is alive.
- **Evolution rules**:
  - `count_neighbors(grid, r, c)` computes the number of live neighbors of a cell using the standard 8-neighborhood.
  - `step(grid)` produces the next generation according to Conway's rules (live cell survives with 2–3 neighbors; dead cell becomes live with exactly 3 neighbors).
- **Rendering**: `render(grid)` converts the grid to a string for terminal display, using `"█"` for live cells and a space for dead cells, joined into lines.
- **Main loop**: `main()` sets up `rows`, `cols`, and `steps`, creates the initial grid, then repeatedly:
  - Clears the terminal via an ANSI escape sequence.
  - Prints the rendered grid.
  - Advances the grid by one step.

KeyboardInterrupt is handled to allow the user to stop the simulation cleanly.

### Extending the project

When adding new functionality (e.g., different initial patterns, file-based configuration, or visualization backends), consider:

- Keeping pure game logic (grid representation, stepping rules) separate from I/O and rendering.
- Preserving the existing `Grid`/`Cell` types for compatibility with `step()` and `render()`.
