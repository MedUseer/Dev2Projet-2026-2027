
from model import Cell as c
from model import ErrorManage as e


class Grid:
    """Represent the game grid."""

    def __init__(self, height: int = 5, width: int = 5) -> None:
        if not (5 <= height <= 10):
            raise e.HeightGridDimensionsError()

        if not (5 <= width <= 10):
            raise e.WidthGridDimensionsError()

        self.__height = height
        self.__width = width
        self.__grid = []

    @property
    def height(self) -> int:
        return self.__height

    @property
    def width(self) -> int:
        return self.__width

    @property
    def grid(self) -> list:
        return self.__grid

    def init_grid(self) -> None:
        """Initialize the grid with empty cells."""

        self.__grid = []

        for row in range(self.__height):
            line = []

            for col in range(self.__width):
                line.append(c.Cell())

            self.__grid.append(line)

    def set_element_grid(self, row: int, col: int, type_cell: str) -> None:
        """Place an element in the grid."""

        if row < 0 or col < 0:
            raise e.NegativeValueError()

        if row >= self.__height:
            raise e.RowPositionError()

        if col >= self.__width:
            raise e.ColPositionError()

        if self.__grid[row][col].type_cell != "empty":
            raise e.NotAllowedPosition()

        self.__grid[row][col].type_cell = type_cell

    def get_count_cell_available(self, cell_type: str) -> int:
        """Count the number of cells of a given type."""

        count = 0

        for row in self.__grid:
            for cell in row:
                if cell.type_cell == cell_type:
                    count += 1

        return count
