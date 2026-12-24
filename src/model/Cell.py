from model import ErrorManage as e

TYPE_FOR_CELL = [None, "gem", "wall", "up", "arrival","down","right","left"]


class Cell:
    """Represent one cell of the grid."""

    def __init__(self, type_cell: TYPE_FOR_CELL = None) -> None:
        if type_cell not in TYPE_FOR_CELL:
            raise e.NotAllowedDomainError()

        self.__type_cell = type_cell

    @property
    def type_cell(self) -> str:
        """Return the type of the cell."""
        return self.__type_cell

    @type_cell.setter
    def type_cell(self, new_type_of_cell: TYPE_FOR_CELL) -> None:
        if new_type_of_cell not in TYPE_FOR_CELL:
            raise e.NotAllowedDomainError()

        self.__type_cell = new_type_of_cell
