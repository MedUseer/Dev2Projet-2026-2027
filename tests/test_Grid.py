import unittest
from model.Grid import Grid
from model import ErrorManage as e


class TestGrid(unittest.TestCase):

    def setUp(self):
        # Create a 5x5 grid before each test
        self.grid = Grid(5, 5)
        self.grid.init_grid()

    # --- Initialization tests ---

    def test_init_dimensions(self):
        # Default / minimum valid dimensions (5x5)
        g_default = Grid()
        self.assertEqual(g_default.height, 5)
        self.assertEqual(g_default.width, 5)
        self.assertEqual(g_default.grid, [])

        # Maximum valid dimensions (10x10)
        g_max = Grid(10, 10)
        self.assertEqual(g_max.height, 10)
        self.assertEqual(g_max.width, 10)
        self.assertEqual(g_max.grid, [])

        # Custom dimensions
        g_custom = Grid(8, 7)
        self.assertEqual(g_custom.height, 8)
        self.assertEqual(g_custom.width, 7)
        self.assertEqual(g_custom.grid, [])

    def test_init_invalid_dimensions(self):
        # Non-integer dimensions
        with self.assertRaises(TypeError):
            Grid("5", 5)
        with self.assertRaises(TypeError):
            Grid(5, 5.5)

        # Height out of bounds (min 5, max 10)
        with self.assertRaises(e.HeightGridDimensionsError):
            Grid(4, 5)
        with self.assertRaises(e.HeightGridDimensionsError):
            Grid(11, 5)

        # Width out of bounds
        with self.assertRaises(e.WidthGridDimensionsError):
            Grid(5, 4)
        with self.assertRaises(e.WidthGridDimensionsError):
            Grid(5, 11)

        # Both invalid (height is checked first)
        with self.assertRaises(e.HeightGridDimensionsError):
            Grid(4, 11)

    def test_init_grid_content(self):
        self.assertEqual(len(self.grid.grid), 5)
        for row in self.grid.grid:
            self.assertEqual(len(row), 5)
            for cell in row:
                self.assertEqual(cell.type_cell, "empty")

        # Check that cells are independent objects
        self.grid.grid[0][0].type_cell = "gem"
        self.assertEqual(self.grid.grid[0][1].type_cell, "empty")

    def test_init_grid_reset(self):
        new_grid = Grid(5, 5)
        self.assertIsNone(new_grid.init_grid())

        # Re-init an existing grid
        self.grid.init_grid()
        self.assertEqual(len(self.grid.grid), 5)
        self.assertEqual(len(self.grid.grid[0]), 5)


if __name__ == "__main__":
    unittest.main()
