import unittest
from unittest.mock import patch

from src.main import make_grid, count_neighbors, step, render


class TestGameOfLife(unittest.TestCase):
    @patch("src.main.random.random")
    def test_make_grid_dimensions_and_probability(self, mock_random):
        """make_grid creates a grid with the right shape and alive probability logic.

        We fake random.random() so we know exactly which cells should be alive
        for a given alive_chance.
        """
        rows, cols = 2, 3
        alive_chance = 0.5

        # Six calls to random.random for a 2x3 grid.
        # Values < 0.5 should become alive (1), others dead (0).
        mock_random.side_effect = [0.1, 0.6, 0.4, 0.7, 0.49, 0.51]

        grid = make_grid(rows, cols, alive_chance)

        # Dimensions
        self.assertEqual(len(grid), rows)
        self.assertTrue(all(len(row) == cols for row in grid))

        # Probability behavior
        expected = [
            [1, 0, 1],
            [0, 1, 0],
        ]
        self.assertEqual(grid, expected)

    def test_count_neighbors_center_edge_corner(self):
        """count_neighbors should work for center, edge, and corner cells."""
        grid = [
            [1, 0, 1],
            [0, 1, 0],
            [1, 0, 1],
        ]

        # Center cell (1,1) has four live neighbors (all corners)
        self.assertEqual(count_neighbors(grid, 1, 1), 4)

        # Edge cell (0,1) has three live neighbors
        self.assertEqual(count_neighbors(grid, 0, 1), 3)

        # Corner cell (0,0) has one live neighbor
        self.assertEqual(count_neighbors(grid, 0, 0), 1)

    def test_step_still_life_block(self):
        """A 2x2 block (still life) should remain unchanged after a step."""
        grid = [
            [0, 0, 0, 0],
            [0, 1, 1, 0],
            [0, 1, 1, 0],
            [0, 0, 0, 0],
        ]

        next_grid = step(grid)
        self.assertEqual(next_grid, grid)

    def test_step_blinker_oscillator(self):
        """A blinker oscillator should flip between horizontal and vertical states."""
        # Horizontal blinker
        grid = [
            [0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0],
            [0, 1, 1, 1, 0],
            [0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0],
        ]

        # After one step, it should become vertical
        expected = [
            [0, 0, 0, 0, 0],
            [0, 0, 1, 0, 0],
            [0, 0, 1, 0, 0],
            [0, 0, 1, 0, 0],
            [0, 0, 0, 0, 0],
        ]

        next_grid = step(grid)
        self.assertEqual(next_grid, expected)

    def test_render_string_representation(self):
        """render should produce the expected string for a small grid."""
        grid = [
            [1, 0, 1],
            [0, 1, 0],
        ]

        expected = "█ █\n █ "
        self.assertEqual(render(grid), expected)


if __name__ == "__main__":
    unittest.main()
