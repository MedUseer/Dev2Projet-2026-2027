import unittest

from model.Grid import Grid
from model import ErrorManage as e


class TestGridInit(unittest.TestCase):
    """Tableau 1 : Grid.__init__()."""

    def test_l01_default_dimensions(self):
        """Ligne 1 : Valeurs par défaut."""
        grid = Grid()
        self.assertEqual(grid.height, 5)
        self.assertEqual(grid.width, 5)
        self.assertEqual(grid.grid, [])

    def test_l02_minimum_dimensions(self):
        """Ligne 2 : Bornes minimales."""
        grid = Grid(5, 5)
        self.assertEqual(grid.height, 5)
        self.assertEqual(grid.width, 5)
        self.assertEqual(grid.grid, [])

    def test_l03_maximum_dimensions(self):
        """Ligne 3 : Bornes maximales."""
        grid = Grid(10, 10)
        self.assertEqual(grid.height, 10)
        self.assertEqual(grid.width, 10)
        self.assertEqual(grid.grid, [])

    def test_l04_rectangular_dimensions(self):
        """Ligne 4 : Valeurs intermédiaires, grille non carrée."""
        grid = Grid(8, 7)
        self.assertEqual(grid.height, 8)
        self.assertEqual(grid.width, 7)
        self.assertEqual(grid.grid, [])

    def test_l05_height_str(self):
        """Ligne 5 : height de type str."""
        with self.assertRaises(TypeError):
            Grid("5", 5)

    def test_l06_width_float(self):
        """Ligne 6 : width de type float."""
        with self.assertRaises(TypeError):
            Grid(5, 5.5)

    def test_l07_height_bool(self):
        """Ligne 7 : Cas spécial : bool."""
        with self.assertRaises(TypeError):
            Grid(True, 5)

    def test_l08_height_below_minimum(self):
        """Ligne 8 : height juste sous le min."""
        with self.assertRaises(e.HeightGridDimensionsError):
            Grid(4, 5)

    def test_l09_height_above_maximum(self):
        """Ligne 9 : height juste au-dessus du max."""
        with self.assertRaises(e.HeightGridDimensionsError):
            Grid(11, 5)

    def test_l10_width_below_minimum(self):
        """Ligne 10 : width juste sous le min."""
        with self.assertRaises(e.WidthGridDimensionsError):
            Grid(5, 4)

    def test_l11_width_above_maximum(self):
        """Ligne 11 : width juste au-dessus du max."""
        with self.assertRaises(e.WidthGridDimensionsError):
            Grid(5, 11)

    def test_l12_both_dimensions_invalid(self):
        """Ligne 12 : Deux invalides : height vérifiée en premier."""
        with self.assertRaises(e.HeightGridDimensionsError):
            Grid(4, 11)



class TestGridReset(unittest.TestCase):
    """Tableau 2 : Grid.reset_grid()."""

    def test_l01_minimum_grid(self):
        """Ligne 1 : Première initialisation, taille min."""
        grid = Grid(5, 5)
        result = grid.reset_grid()

        self.assertIsNone(result)
        self.assertEqual((grid.height, grid.width), (5, 5))
        self.assertEqual(len(grid.grid), 5)
        for row in grid.grid:
            self.assertEqual(len(row), 5)
        self.assertEqual(grid.get_count_cell_available(None), 25)
        cells = [cell for row in grid.grid for cell in row]
        self.assertEqual(len(set(cells)), 25)

    def test_l02_maximum_grid(self):
        """Ligne 2 : Taille max."""
        grid = Grid(10, 10)
        result = grid.reset_grid()

        self.assertIsNone(result)
        self.assertEqual((grid.height, grid.width), (10, 10))
        self.assertEqual(len(grid.grid), 10)
        for row in grid.grid:
            self.assertEqual(len(row), 10)
        self.assertEqual(grid.get_count_cell_available(None), 100)
        cells = [cell for row in grid.grid for cell in row]
        self.assertEqual(len(set(cells)), 100)

    def test_l03_rectangular_grid(self):
        """Ligne 3 : Grille non carrée (lignes et colonnes non inversées)."""
        grid = Grid(8, 7)
        result = grid.reset_grid()

        self.assertIsNone(result)
        self.assertEqual((grid.height, grid.width), (8, 7))
        self.assertEqual(len(grid.grid), 8)
        for row in grid.grid:
            self.assertEqual(len(row), 7)
        self.assertEqual(grid.get_count_cell_available(None), 56)
        cells = [cell for row in grid.grid for cell in row]
        self.assertEqual(len(set(cells)), 56)

    def test_l04_filled_grid(self):
        """Ligne 4 : Réinitialisation d’une grille remplie."""
        grid = Grid(5, 5)
        grid.reset_grid()
        grid.put_element_at_element_position(0, 0, "gem")
        grid.put_element_at_element_position(4, 4, "wall")

        result = grid.reset_grid()

        self.assertIsNone(result)
        self.assertEqual((grid.height, grid.width), (5, 5))
        self.assertEqual(len(grid.grid), 5)
        for row in grid.grid:
            self.assertEqual(len(row), 5)
        self.assertEqual(grid.get_count_cell_available(None), 25)
        cells = [cell for row in grid.grid for cell in row]
        self.assertEqual(len(set(cells)), 25)



class TestGridPutElement(unittest.TestCase):
    """Tableau 3 : Grid.put_element_at_element_position()."""

    def setUp(self):
        self.grid = Grid(5, 5)
        self.grid.reset_grid()

    def test_l01_first_position(self):
        """Ligne 1 : Borne min, robot orienté vers le haut."""
        self.grid.put_element_at_element_position(0, 0, "up")
        self.assertEqual(self.grid.grid[0][0].type_cell, "up")
        self.assertEqual(self.grid.get_count_cell_available(None), 24)

    def test_l02_middle_position(self):
        """Ligne 2 : Position intermédiaire."""
        self.grid.put_element_at_element_position(2, 3, "gem")
        self.assertEqual(self.grid.grid[2][3].type_cell, "gem")
        self.assertEqual(self.grid.get_count_cell_available(None), 24)

    def test_l03_last_position(self):
        """Ligne 3 : Borne max."""
        self.grid.put_element_at_element_position(4, 4, "wall")
        self.assertEqual(self.grid.grid[4][4].type_cell, "wall")
        self.assertEqual(self.grid.get_count_cell_available(None), 24)

    def test_l04_none_type(self):
        """Ligne 4 : Cas spécial : placer None."""
        self.grid.put_element_at_element_position(1, 2, None)
        self.assertIsNone(self.grid.grid[1][2].type_cell)
        self.assertEqual(self.grid.get_count_cell_available(None), 25)

    def test_l05_negative_row(self):
        """Ligne 5 : row juste sous le min."""
        with self.assertRaises(e.NegativeValueError):
            self.grid.put_element_at_element_position(-1, 2, "gem")
        self.assertEqual(self.grid.get_count_cell_available(None), 25)

    def test_l06_negative_column(self):
        """Ligne 6 : col juste sous le min."""
        with self.assertRaises(e.NegativeValueError):
            self.grid.put_element_at_element_position(2, -1, "gem")
        self.assertEqual(self.grid.get_count_cell_available(None), 25)

    def test_l07_row_above_maximum(self):
        """Ligne 7 : row juste au-dessus du max."""
        with self.assertRaises(e.RowPositionError):
            self.grid.put_element_at_element_position(5, 2, "gem")
        self.assertEqual(self.grid.get_count_cell_available(None), 25)

    def test_l08_column_above_maximum(self):
        """Ligne 8 : col juste au-dessus du max."""
        with self.assertRaises(e.ColPositionError):
            self.grid.put_element_at_element_position(2, 5, "gem")
        self.assertEqual(self.grid.get_count_cell_available(None), 25)

    def test_l09_both_out_of_bounds(self):
        """Ligne 9 : Deux hors limites : row vérifiée en premier."""
        with self.assertRaises(e.RowPositionError):
            self.grid.put_element_at_element_position(5, 5, "gem")
        self.assertEqual(self.grid.get_count_cell_available(None), 25)

    def test_l10_float_row(self):
        """Ligne 10 : row de type float."""
        with self.assertRaises(TypeError):
            self.grid.put_element_at_element_position(1.5, 2, "gem")
        self.assertEqual(self.grid.get_count_cell_available(None), 25)

    def test_l11_str_column(self):
        """Ligne 11 : col de type str."""
        with self.assertRaises(TypeError):
            self.grid.put_element_at_element_position(1, "2", "gem")
        self.assertEqual(self.grid.get_count_cell_available(None), 25)

    def test_l12_bool_row(self):
        """Ligne 12 : Cas spécial : bool."""
        with self.assertRaises(TypeError):
            self.grid.put_element_at_element_position(True, 2, "gem")
        self.assertEqual(self.grid.get_count_cell_available(None), 25)

    def test_l13_occupied_cell(self):
        """Ligne 13 : Cellule déjà occupée."""
        self.grid.put_element_at_element_position(1, 1, "gem")
        with self.assertRaises(e.NotAllowedPosition):
            self.grid.put_element_at_element_position(1, 1, "wall")
        self.assertEqual(self.grid.grid[1][1].type_cell, "gem")
        self.assertEqual(self.grid.get_count_cell_available(None), 24)

    def test_l14_erase_occupied_cell(self):
        """Ligne 14 : On ne peut pas vider une cellule avec None."""
        self.grid.put_element_at_element_position(1, 1, "wall")
        with self.assertRaises(e.NotAllowedPosition):
            self.grid.put_element_at_element_position(1, 1, None)
        self.assertEqual(self.grid.grid[1][1].type_cell, "wall")
        self.assertEqual(self.grid.get_count_cell_available(None), 24)

    def test_l15_unknown_type(self):
        """Ligne 15 : Type inconnu."""
        with self.assertRaises(e.NotAllowedDomainError):
            self.grid.put_element_at_element_position(2, 2, "banana")
        self.assertEqual(self.grid.get_count_cell_available(None), 25)

    def test_l16_removed_robot_type(self):
        """Ligne 16 : Ancien type "robot" supprimé."""
        with self.assertRaises(e.NotAllowedDomainError):
            self.grid.put_element_at_element_position(2, 2, "robot")
        self.assertEqual(self.grid.get_count_cell_available(None), 25)



class TestGridCount(unittest.TestCase):
    """Tableau 4 : Grid.get_count_cell_available()."""

    MIXED = {(0, 0): "gem", (0, 1): "gem", (0, 2): "wall",
             (1, 0): "up", (4, 4): "arrival"}

    def make_grid(self, cells):
        grid = Grid(5, 5)
        grid.reset_grid()
        for (row, col), type_cell in cells.items():
            grid.put_element_at_element_position(row, col, type_cell)
        return grid

    def check_count(self, grid, cell_type, expected):
        before = [cell.type_cell for row in grid.grid for cell in row]
        self.assertEqual(grid.get_count_cell_available(cell_type), expected)
        after = [cell.type_cell for row in grid.grid for cell in row]
        self.assertEqual(after, before)

    def test_l01_empty_grid(self):
        """Ligne 1 : Grille vide."""
        grid = self.make_grid({})
        self.check_count(grid, None, 25)

    def test_l02_unknown_type(self):
        """Ligne 2 : Type inconnu."""
        grid = self.make_grid({})
        self.check_count(grid, "banana", 0)

    def test_l03_gems(self):
        """Ligne 3 : Plusieurs occurrences."""
        grid = self.make_grid(self.MIXED)
        self.check_count(grid, "gem", 2)

    def test_l04_walls(self):
        """Ligne 4 : Une occurrence."""
        grid = self.make_grid(self.MIXED)
        self.check_count(grid, "wall", 1)

    def test_l05_robot_up(self):
        """Ligne 5 : Robot orienté vers le haut."""
        grid = self.make_grid(self.MIXED)
        self.check_count(grid, "up", 1)

    def test_l06_arrival(self):
        """Ligne 6 : Arrivée."""
        grid = self.make_grid(self.MIXED)
        self.check_count(grid, "arrival", 1)

    def test_l07_remaining_empty(self):
        """Ligne 7 : Cellules vides restantes."""
        grid = self.make_grid(self.MIXED)
        self.check_count(grid, None, 20)

    def test_l08_valid_type_absent(self):
        """Ligne 8 : Type valide mais absent."""
        grid = self.make_grid(self.MIXED)
        self.check_count(grid, "down", 0)

    def test_l09_full_grid(self):
        """Ligne 9 : Maximum : grille remplie."""
        walls = {(row, col): "wall" for row in range(5) for col in range(5)}
        grid = self.make_grid(walls)
        self.check_count(grid, "wall", 25)

    def test_l10_no_empty_cell(self):
        """Ligne 10 : Aucune cellule vide."""
        walls = {(row, col): "wall" for row in range(5) for col in range(5)}
        grid = self.make_grid(walls)
        self.check_count(grid, None, 0)

    def test_l11_not_initialized(self):
        """Ligne 11 : Grille non initialisée."""
        grid = Grid(5, 5)
        self.check_count(grid, None, 0)



if __name__ == "__main__":
    unittest.main()